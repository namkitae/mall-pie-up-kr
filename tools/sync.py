# -*- coding: utf-8 -*-
"""파이업 공식몰(pie-up.com) 제품·가격·평점·후기·상세이미지를 읽어 tools/catalog.json으로 저장.
GitHub Actions(.github/workflows/sync.yml)가 1시간마다 실행 → build.py → 변경 시 커밋.
robots.txt 기준 /shop, /p/ 는 수집 허용(2026-12-10 확인). 요청 간 1초 간격.
"""
import json, os, re, sys, time
from datetime import datetime, timezone, timedelta
import requests
from bs4 import BeautifulSoup

BASE = "https://pie-up.com"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "catalog.json")
UA = {"User-Agent": "Mozilla/5.0 (compatible; mall-pie-up-kr-sync/1.0; +https://mall.pie-up.kr)"}
KST = timezone(timedelta(hours=9))

# 일반 소비자용이 아닌 항목(크리에이터 자재·실적 기획 상품)은 제외
SKIP_CAT = ("크리에이터 자재",)
SKIP_SLUG = re.compile(r"^(pick-|catalog-|infuzen-leaflet|.*-sample-)")


def num(s):
    s = re.sub(r"[^\d]", "", s or "")
    return int(s) if s else 0


def get(path):
    r = requests.get(BASE + path, headers=UA, timeout=30)
    r.raise_for_status()
    time.sleep(1)
    return BeautifulSoup(r.text, "html.parser")


def shop_list():
    soup = get("/shop")
    items, seen = [], set()
    for a in soup.select("a.card[href^='/p/']"):
        slug = a["href"].split("/p/")[1].split("?")[0].strip("/")
        if not slug or slug in seen:
            continue
        seen.add(slug)
        cat = (a.select_one(".cat") or {}).get_text(" ", strip=True) if a.select_one(".cat") else ""
        if any(c in cat for c in SKIP_CAT) or SKIP_SLUG.match(slug):
            continue
        badge = a.select_one(".thumb .badge")
        items.append(dict(
            slug=slug,
            line=cat,
            name=a.select_one("h3").get_text(" ", strip=True) if a.select_one("h3") else slug,
            sub=a.select_one(".sum").get_text(" ", strip=True) if a.select_one(".sum") else "",
            price=num(a.select_one(".price b").get_text()) if a.select_one(".price b") else 0,
            orig=num(a.select_one(".price s").get_text()) if a.select_one(".price s") else 0,
            soldout=bool(badge and "품절" in badge.get_text()),
        ))
    return items


def product(slug):
    soup = get(f"/p/{slug}")
    d = {}
    og = soup.select_one('meta[property="og:image"]')
    d["thumb"] = og["content"].split("/static/products/")[-1].split("/", 1)[-1] if og and "/static/products/" in og.get("content", "") else ""
    d["detail"] = [img.get("src", "").split("?")[0].split(f"/static/products/{slug}/")[-1]
                   for img in soup.select(".detail-cuts img") if f"/static/products/{slug}/" in img.get("src", "")]
    head = soup.find(lambda t: t.name == "h2" and re.search(r"구매평\s*[\d,]+개", t.get_text()))
    d["count"] = num(re.search(r"([\d,]+)개", head.get_text()).group(1)) if head else 0
    rate = soup.find(lambda t: t.name == "span" and re.match(r"^★\s*[\d.]+$", t.get_text(strip=True)))
    d["rating"] = rate.get_text(strip=True).replace("★", "").strip() if rate and d["count"] else ""
    reviews = []
    for chip in soup.select("span.chip"):
        if chip.get_text(strip=True) != "구매 확인":
            continue
        box = chip.parent
        name = box.select_one("span.sm.b")
        date = box.select_one("span.xs.muted")
        text = box.select_one("p.sm")
        photos = [img.get("src", "").split("?")[0].split("/static/reviews/")[-1] for img in box.select("img") if "/static/reviews/" in img.get("src", "")]
        if not (name and date and text):
            continue
        reviews.append(dict(n=name.get_text(strip=True), dt=date.get_text(strip=True),
                            tx=re.sub(r"\s+", " ", text.get_text(" ", strip=True)), photos=photos))
    d["reviews"] = reviews
    return d


def stamp(n, soldout):
    """사이트가 화면에 보여 줄 '마지막 확인 시각'(매 실행마다 갱신, 작은 파일 하나만 바뀜)"""
    st = {"checked": datetime.now(KST).strftime("%Y-%m-%d %H:%M"), "products": n, "soldout": soldout}
    json.dump(st, open(os.path.join(os.path.dirname(HERE), "status.json"), "w", encoding="utf-8"), ensure_ascii=False)


def main():
    items = shop_list()
    if len(items) < 8:
        sys.exit(f"제품이 {len(items)}개만 읽혔습니다. 공식몰 구조가 바뀌었을 수 있어 기존 catalog.json을 유지합니다.")
    for it in items:
        try:
            it.update(product(it["slug"]))
        except Exception as e:  # 한 제품 실패는 건너뜀
            print("skip", it["slug"], e)
            it["skip"] = True
    items = [i for i in items if not i.get("skip") and i.get("thumb")]
    stamp(len(items), [i["slug"] for i in items if i.get("soldout")])
    old = {}
    if os.path.exists(OUT):
        old = json.load(open(OUT, encoding="utf-8"))
    new = {"as_of": datetime.now(KST).strftime("%Y-%m-%d %H:%M"), "products": items}
    # 내용이 같으면 기준일만 바뀌는 커밋을 만들지 않음
    if old.get("products") == items:
        print("변경 없음")
        return
    json.dump(new, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("updated", len(items), "products")


if __name__ == "__main__":
    main()
