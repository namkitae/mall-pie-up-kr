# -*- coding: utf-8 -*-
"""mall.pie-up.kr 정적 사이트 생성기 (한국화장품형 레이아웃).
python3 tools/build.py
- 데이터: tools/catalog.json(공식몰 1시간 동기화) + tools/data.py(손으로 쓴 설명·분류)
- 구매 버튼은 모두 가치부업멘토팀 파이업 소개 링크(ref)
"""
import json, os, re, html, shutil
from data import P, REVIEWS, DETAIL, CATS, IMG, RV, AS_OF, buy_url, home_ref, PACK_URL, KAKAO, KAKAO_CH, MENTOR_SITE, REF

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://mall.pie-up.kr"
SITE = "가치 × 파이업 MALL"
ORG = "가치부업멘토팀"
VER = "20261216f"
E = html.escape
SHOP = "https://shop.pie-up.kr"

# ---------------- 공식몰 동기화 데이터 병합 ----------------
BAN = re.compile(r"주름|미백|기미|잡티|밝아|화이트닝|탄력|리프팅|붓기|부기|여드름|트러블|아토피|치료|효과|개선|재생|흉터|모공|피부과|시술|보톡스|작아|안티에이징|세포|수익|돈 ?벌|부업|원금|장려금|적립")
EXCLUDE_PHOTOS = {"261108-144f5ac18c3c.jpeg", "261024-3d3eca6ae3dc.jpeg", "261205-ca60cbe9d7a9.jpg", "261102-64e8b0761dca.png",
                  "261028-cb719b97f2e0.png",  # 얼굴(코) 클로즈업·작성자 이름 노출 (2026-12-16 육안 점검)
                  "261104-6c7d1678006d.jpg"}  # 효능·효과 문구가 찍힌 포장 사진
USED_PHOTOS = set()
ALLRV = []   # (slug, 닉네임, 날짜, 글, 사진목록)


def rvsrc(ph):
    USED_PHOTOS.add(ph)
    return f"/assets/img/rv/{ph}.jpg" if os.path.exists(os.path.join(ROOT, "assets", "img", "rv", ph + ".jpg")) else f"{RV}{ph}"


def _auto_cat(line, name, slug):
    t = line + " " + name
    if "세트" in t or slug.startswith(("pack", "starter")): return "set"
    if "인퓨젠" in t: return "infugen"
    if "멜라" in t: return "mela"
    if "선크림" in t or "썬" in t: return "sun"
    if any(k in t for k in ("클렌저", "필링", "세안")): return "clean"
    if "마스크" in t: return "mask"
    return "nkcell"


def _kind(name):
    for k in ("바디 미스트", "미스트", "선크림", "클렌저", "필링젤", "마스크팩", "토너", "앰플", "세럼", "부스터", "크림", "키트", "세트"):
        if k in name: return k
    return "스킨케어"


def _load():
    global P, DETAIL, AS_OF
    cat = json.load(open(os.path.join(ROOT, "tools", "catalog.json"), encoding="utf-8"))
    cur = {p["slug"]: p for p in P}
    out, det = [], {}
    for c in cat["products"]:
        b = cur.get(c["slug"], {})
        if "크리에이터 세트" in c.get("line", ""):
            comp = c["line"].split("·", 1)[-1].strip()
            b = dict(b, line="크리에이터 세트", sub=f"구성: {comp}",
                     about=f"{c['name']}는 파이업 공식몰의 크리에이터 세트입니다(공식몰 기준 1인 1회 구매). 화장품 구성({comp})이 함께 들어 있고, 크리에이터 신청은 선택입니다. "
                           "구매 금액 회수나 수익은 보장되지 않습니다. 구성과 환불 규정은 공식 상세정보와 공식몰 안내를 꼭 확인하세요.")
        sub = b.get("sub") or (c["sub"] if c.get("sub") and not BAN.search(c["sub"]) else "")
        p = dict(slug=c["slug"], cat=b.get("cat") or _auto_cat(c.get("line", ""), c["name"], c["slug"]),
                 line=b.get("line") or c.get("line") or "룰루뷰", name=c["name"], sub=sub,
                 price=c["price"], orig=c["orig"] if c["orig"] > c["price"] else 0,
                 rating=c.get("rating", ""), count=c.get("count", 0), thumb=c["thumb"],
                 kind=b.get("kind") or _kind(c["name"]), soldout=c.get("soldout", False),
                 badge=b.get("badge") if c["slug"] in cur else "NEW",
                 about=b.get("about") or f"{c['name']}은(는) 파이업 공식몰에서 판매하는 {c.get('line') or '룰루뷰'} 제품입니다. 성분·용량·사용법은 공식 상세정보에서 확인하세요.")
        rv = []
        for r in c.get("reviews", []):
            if BAN.search(r["tx"]):
                continue
            ph = [x for x in r.get("photos", []) if x not in EXCLUDE_PHOTOS]
            rv.append((r["n"], r["dt"], r["tx"], ph))
            if ph:
                ALLRV.append((c["slug"], r["n"], r["dt"], r["tx"], ph))
        p["reviews"] = rv
        out.append(p)
        det[c["slug"]] = c.get("detail", [])
    P, DETAIL, AS_OF = out, det, cat["as_of"]


_load()
BY = {p["slug"]: p for p in P}

LINES = [  # cat, 국문, 영문, 한 줄 소개(효능 단정 없음)
    ("nkcell", "엔케이셀", "NK CELL", "부스터부터 크림까지 순서대로 이어 쓰는 룰루뷰 대표 라인"),
    ("mela", "멜라클리닉", "MELA CLINIC", "엔케이셀 멜라클리닉 앰플·크림 [미백기능성] 라인"),
    ("infugen", "인퓨젠", "INFUZEN", "방아 티를 담은 토너·바디 미스트·소르베 크림"),
    ("sun", "선케어", "SUN CARE", "SPF50+ PA++++ 톤업 선크림"),
    ("clean", "세안·필링", "CLEANSING", "딥 클렌저와 필링젤로 시작하는 세안 단계"),
    ("mask", "마스크팩", "MASK", "3단계로 나뉜 바이오 마스크팩"),
    ("set", "크리에이터 세트", "CREATOR SET", "공식몰 기준 1인 1회 구매, 화장품 구성 + AI 프로그램 2종"),
]
LN = {c: (k, e, d) for c, k, e, d in LINES}
STEP = {"클렌저": "1 세안", "필링젤": "1 세안", "토너": "2 토너·부스터", "부스터": "2 토너·부스터", "미스트": "2 토너·부스터",
        "세럼": "3 세럼·앰플", "앰플": "3 세럼·앰플", "크림": "4 크림", "선크림": "5 선케어", "마스크팩": "6 스페셜 케어",
        "바디 미스트": "7 바디", "키트": "8 세트·키트", "세트": "8 세트·키트"}
for p in P:
    p["step"] = STEP.get(p["kind"], "6 스페셜 케어")
KINDS = sorted({p["kind"] for p in P})
STEPS = sorted({p["step"] for p in P})


def won(n): return f"{n:,}원"
def pimg(p): return f"{IMG}{p['slug']}/{p['thumb']}"
def off(p): return round((1 - p["price"] / p["orig"]) * 100) if p["orig"] else 0
def ld(o): return '<script type="application/ld+json">' + json.dumps(o, ensure_ascii=False) + "</script>"
def rel(u): return f'href="{E(u)}" target="_blank" rel="sponsored noopener"'


ICON = {
    "search": '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg>',
    "menu": '<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M3 6h18M3 12h18M3 18h18"/></svg>',
    "prev": '<svg viewBox="0 0 24 24" width="30" height="30" fill="none" stroke="currentColor" stroke-width="1.2"><path d="M15 4l-8 8 8 8"/></svg>',
    "next": '<svg viewBox="0 0 24 24" width="30" height="30" fill="none" stroke="currentColor" stroke-width="1.2"><path d="M9 4l8 8-8 8"/></svg>',
    "up": '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.4"><path d="M5 15l7-7 7 7"/></svg>',
    "arr": '<svg viewBox="0 0 24 24" width="12" height="12" fill="none" stroke="currentColor" stroke-width="2"><path d="M9 5l7 7-7 7"/></svg>',
}

NAV = [
    ("브랜드", "/brand/", [(LN[c][0], f"/brand/{c}/") for c, *_ in LINES]),
    ("제품", "/product/", [("전체 제품", "/product/")] + [(s.split(" ", 1)[1], f"/product/?step={E(s)}") for s in STEPS]),
    ("베스트셀러", "/bestseller/", [("베스트셀러", "/bestseller/"), ("신제품", "/product/?new=1")]),
    ("커뮤니티", "/reviews/", [("공식몰 포토후기", "/reviews/"), ("크리에이터 톡 후기", f"{SHOP}/reviews/kakao/")]),
    ("고객센터", "/customer/", [("구입처 안내", "/customer/"), ("자주 묻는 질문", "/customer/faq/"), ("1:1 카톡 상담", KAKAO)]),
    ("가치부업멘토팀", "/about/", [("팀 소개", "/about/"), ("멘토팀 홈", MENTOR_SITE)]),
]


def head(title, desc, path, og="/assets/img/og.jpg", extra=None, robots="index,follow"):
    url = BASE + path
    lds = [ld({"@context": "https://schema.org", "@type": "Organization", "name": ORG, "url": BASE, "logo": BASE + "/assets/img/favicon.svg", "sameAs": [KAKAO_CH, MENTOR_SITE, SHOP]})]
    if path == "/":
        lds.append(ld({"@context": "https://schema.org", "@type": "WebSite", "name": SITE, "url": BASE + "/", "inLanguage": "ko-KR"}))
    lds += extra or []
    return f'''<!doctype html><html lang="ko"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}">
<meta name="robots" content="{robots}"><link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:site_name" content="{SITE}"><meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{og if og.startswith('http') else BASE + og}">
<meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#2a2a2a">
<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">
<link rel="manifest" href="/app-mall.webmanifest"><link rel="apple-touch-icon" href="/assets/icon/mall-180.png"><meta name="apple-mobile-web-app-title" content="파이업 MALL">
<script>addEventListener('beforeinstallprompt',function(e){{e.preventDefault();window.__a2hsDeferred=e}})</script>
<link rel="preconnect" href="https://cdn.jsdelivr.net"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500&family=Cormorant+Garamond:wght@500;600&display=swap">
<link rel="stylesheet" href="/assets/site.css?v={VER}">{"".join(lds)}</head><body>'''


def header():
    gnb = "".join(f'<li><a href="{u}">{E(n)}</a><ul>' + "".join(
        f'<li><a href="{E(su)}"{" target=_blank rel=noopener" if su.startswith("http") else ""}>{E(sn)}</a></li>' for sn, su in subs) + "</ul></li>"
        for n, u, subs in NAV)
    gnb += '<li class="em"><a href="/creator/">크리에이터 안내</a><ul><li><a href="/creator/">크리에이터 세트 안내</a></li><li><a href="' + KAKAO + '" target=_blank rel=noopener>상담 신청</a></li></ul></li>'
    return f'''<header class="hd"><div class="util wrap"><a class="off" {rel(home_ref())}>파이업 공식몰 바로가기</a>
<div class="ur"><a href="/customer/">구입처 안내</a><span></span><form class="sch" action="/product/" role="search"><input name="q" placeholder="제품 검색" aria-label="제품 검색"><button aria-label="검색">{ICON["search"]}</button></form></div></div>
<div class="logo"><a href="/" aria-label="{SITE} 홈"><b>GACHI <i>×</i> PIE-UP</b><small>가치 × 파이업 MALL</small></a></div>
<button class="mb" aria-label="메뉴 열기">{ICON["menu"]}</button>
<nav class="gnb" aria-label="주 메뉴" style="--mega-h:{max(len(s) for _, _, s in NAV) * 28 + 56}px"><ul class="wrap">{gnb}</ul><div class="mega"></div></nav></header><main>'''


def footer():
    fam = "".join(f'<li><a href="{u}" target=_blank rel=noopener>{n}</a></li>' for n, u in [("shop.pie-up.kr", SHOP), ("가치부업멘토팀", MENTOR_SITE), ("카카오톡 채널", KAKAO_CH)])
    brand = "".join(f'<li><a href="/brand/{c}/">{e}</a></li>' for c, k, e, d in LINES)
    return f'''</main><footer class="ft"><div class="wrap"><div class="ft1"><a href="/customer/faq/">자주 묻는 질문</a><a href="/about/">팀 소개</a><a href="/customer/">구입처 안내</a>
<div class="dd"><button>BRAND SITE</button><ul>{brand}</ul></div><div class="dd"><button>FAMILY SITE</button><ul>{fam}</ul></div></div>
<p class="sync">본사 공식 홈페이지와 실시간 연동 · 신제품·품절·새 사용후기를 <b>1시간마다</b> 자동 업데이트합니다 · 마지막 확인 <b class="chk">{E(AS_OF)}</b> (KST)</p>
<p>이 사이트는 가치부업멘토팀이 운영하는 파이업 제품 안내 사이트이며, 파이업 공식 사이트가 아닙니다. 구매 버튼은 가치부업멘토팀의 파이업 소개 링크로 연결되며 소개 적립이 발생할 수 있습니다. 결제 금액은 공식몰과 같습니다.
판매·결제·배송·교환·환불은 파이업 공식몰(주식회사 제이비엠파트너스)에서 진행합니다. 후기는 공식몰 '구매 확인' 후기 원문 발췌(닉네임 공식몰 마스킹)이며 사용감에는 개인차가 있습니다. 일부 이미지는 AI로 만든 연출 이미지입니다.</p>
<p>문의 <a href="{KAKAO}" target=_blank rel=noopener>카카오톡 채널 가치부업멘토팀</a> · © 2026 가치부업멘토팀</p></div></footer>
<a class="top" href="#" aria-label="맨 위로">{ICON["up"]}</a><script src="/assets/site.js?v={VER}" defer></script>
<script>window.A2HS_CONF={{name:"가치 × 파이업 MALL",short:"파이업 MALL",color:"#2a2a2a",icon:"https://mall.pie-up.kr/assets/icon/mall-180.png",sw:"/sw.js"}}</script>
<script src="/assets/a2hs.js?v={VER}" defer></script></body></html>'''


def write(path, s):
    f = os.path.join(ROOT, path.lstrip("/"))
    if f.endswith("/"): f += "index.html"
    os.makedirs(os.path.dirname(f), exist_ok=True)
    open(f, "w", encoding="utf-8").write(s)


def crumbs(items):
    return ld({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + u} for i, (n, u) in enumerate(items)]})


def price_html(p, big=False):
    s = f'<span class="pr">{"<em>" + str(off(p)) + "%</em>" if off(p) else ""}<b>{won(p["price"])}</b>{"<s>" + won(p["orig"]) + "</s>" if p["orig"] else ""}</span>'
    return s


def card(p, eager=False):
    flags = ('<i class="so">품절</i>' if p["soldout"] else "") + (f'<i class="bd">{E(p["badge"])}</i>' if p.get("badge") else "")
    star = f'<span class="st">★ {E(p["rating"])} · 후기 {p["count"]:,}</span>' if p["count"] else '<span class="st">신규</span>'
    q = " ".join([p["name"], p["line"], p["kind"], p["sub"]]).lower()
    return (f'<li class="card" data-line="{p["cat"]}" data-kind="{E(p["kind"])}" data-step="{E(p["step"])}" data-new="{1 if p.get("badge") == "NEW" else 0}" data-q="{E(q)}">'
            f'<a href="/p/{p["slug"]}/"><div class="th{" out" if p["soldout"] else ""}"><img src="{pimg(p)}" alt="{E(p["name"])}" loading="{"eager" if eager else "lazy"}">{flags}</div>'
            f'<span class="ln">{E(LN[p["cat"]][1])}</span><strong>{E(p["name"])}</strong><span class="sb">{E(p["sub"])}</span>{price_html(p)}{star}</a></li>')


def finder(cur_line="", cur_kind="", cur_step=""):
    o1 = "".join(f'<option value="{c}"{" selected" if c == cur_line else ""}>{k}</option>' for c, k, e, d in LINES)
    o2 = "".join(f'<option{" selected" if k == cur_kind else ""}>{E(k)}</option>' for k in KINDS)
    o3 = "".join(f'<option value="{E(s)}"{" selected" if s == cur_step else ""}>{E(s.split(" ", 1)[1])}</option>' for s in STEPS)
    return f'''<div class="finder"><form class="wrap" action="/product/"><span class="fl">PRODUCT FINDER</span>
<label><select name="line" aria-label="라인별"><option value="">라인별</option>{o1}</select></label>
<label><select name="kind" aria-label="유형별"><option value="">유형별</option>{o2}</select></label>
<label><select name="step" aria-label="사용 단계별"><option value="">사용 단계별</option>{o3}</select></label>
<button>찾기</button></form></div>'''


def sec_title(en, ko=""):
    return f'<div class="stt"><h2>{en}</h2>{"<p>" + ko + "</p>" if ko else ""}<span></span></div>'


# ---------------- 페이지 ----------------
def home():
    best = sorted(P, key=lambda x: -x["count"])
    hero_spec = [
        ("hero1", "nkcell-reborn-cream", "NK CELL", "엔케이셀 리본 크림", "시어버터와 식물성 오일을 담은 묵직한 마무리 크림. 공식몰 구매 후기를 먼저 읽어 보세요."),
        ("hero2", "nkcell-kit", "ACTIVE NK CELL KIT", "엑티브 엔케이셀 키트", "부스터 · 세럼 · 크림을 순서대로 묶은 룰루뷰 베스트 키트"),
        ("hero3", "mela-cream", "MELA CLINIC", "엔케이셀 멜라클리닉 크림", "[미백기능성] 멜라클리닉 라인의 크림 단계"),
        ("hero4", "infugen-bangah-toner", "INFUZEN", "인퓨젠 방아 티 퀵 카밍 토너", "방아 티를 담은 인퓨젠 라인의 토너"),
        ("hero5", "uv-tone-up-sun", "SUN CARE", "엔케이 유브이 엑티브 톤업 선크림", "SPF50+ PA++++ 데일리 톤업 선크림"),
    ]
    slides = ""
    for i, (img, slug, en, ko, d) in enumerate(hero_spec):
        if slug not in BY: continue
        p = BY[slug]
        slides += (f'<div class="sl{" on" if i == 0 else ""}"><picture><source media="(max-width:760px)" srcset="/assets/img/{img}-m.jpg"><img src="/assets/img/{img}.jpg" alt="{E(ko)} 연출 이미지" {"fetchpriority=high" if i == 0 else "loading=lazy"}></picture>'
                   f'<div class="cp"><span>{en}</span><h2>{E(ko)}</h2><p>{E(d)}</p><div class="bt"><a class="ob" href="/p/{slug}/">제품 보기</a><a class="ob dk" {rel(buy_url(slug))}>공식몰 구매</a></div></div></div>')
    lines = ""
    for c, k, e, d in LINES:
        ps = sorted([p for p in P if p["cat"] == c], key=lambda x: -x["count"])
        if not ps: continue
        lines += f'<li><a href="/brand/{c}/"><img src="{pimg(ps[0])}" alt="{E(k)} 대표 제품" loading="lazy"><b>{e}</b><span>{E(k)} · {len(ps)}종</span></a></li>'
    top = best[0]
    rvs = sorted(ALLRV, key=lambda r: r[2], reverse=True)[:2]
    rvcards = "".join(f'<a class="bx rv" href="/p/{s}/#review"><img src="{rvsrc(ph[0])}" alt="{E(BY[s]["name"])} 구매 후기 사진" loading="lazy"><div><p>{E(tx[:46] + ("…" if len(tx) > 46 else ""))}</p><small>REVIEW | {E(dt)} · {E(n)}</small></div></a>'
                      for s, n, dt, tx, ph in rvs if s in BY)
    newp = next((p for p in P if p.get("badge") == "NEW"), best[1])
    body = f'''<section class="hero"><div class="slides">{slides}</div>
<button class="ar l" aria-label="이전">{ICON["prev"]}</button><button class="ar r" aria-label="다음">{ICON["next"]}</button>
<div class="dots"></div><button class="pz" aria-label="자동 넘김 멈춤">Ⅱ</button></section>
<section class="allb wrap">{sec_title("ALL LINE")}<div class="crs"><button class="ca l" aria-label="이전">{ICON["prev"]}</button><ul class="trk">{lines}</ul><button class="ca r" aria-label="다음">{ICON["next"]}</button></div></section>
<section class="promise"><div class="wrap pg"><div class="pimg"><img src="/assets/img/team.jpg" alt="가치부업멘토팀 작업 공간 연출 이미지" loading="lazy"><div class="box"><b>TEAM PROMISE</b><i></i><span>가치부업멘토팀의 약속</span></div></div>
<div class="ptx"><h2><em>WITH MARKETING TEAM</em>한 명의 멘토가 아니라<br>전문 마케팅팀이 함께합니다</h2>
<p>가치부업멘토팀은 콘텐츠 · 광고 · 디자인을 나눠 맡은 마케팅팀이 함께 운영합니다. 이 MALL은 파이업 공식몰의 제품 정보와 실제 구매 후기를 한곳에 모아, 고르기 쉽게 정리한 안내 사이트입니다.</p>
<a class="ob sm" href="/about/">MORE {ICON["arr"]}</a></div></div></section>
<section class="bento wrap">
<a class="bx feat" href="/p/{top["slug"]}/"><div class="fi"><img src="{pimg(top)}" alt="{E(top["name"])}" loading="lazy"></div><div class="ftx"><span>BEST No.1</span><h3>{E(top["name"])}</h3><p>{E(top["sub"])}</p><em>공식몰 후기 {top["count"]:,}개 · ★ {E(top["rating"])}</em><i class="gb">MORE {ICON["arr"]}</i></div></a>
{rvcards}
<a class="bx feat sm2" href="/p/{newp["slug"]}/"><div class="fi"><img src="{pimg(newp)}" alt="{E(newp["name"])}" loading="lazy"></div><div class="ftx"><span>{"NEW ARRIVAL" if newp.get("badge") == "NEW" else "PICK"}</span><h3>{E(newp["name"])}</h3><p>{E(LN[newp["cat"]][0])} · {E(newp["kind"])}</p><i class="gb">MORE {ICON["arr"]}</i></div></a>
<a class="bx tex" href="/p/nkcell-reborn-cream/"><video src="/assets/video/texture.mp4" poster="/assets/img/texture.jpg" muted loop playsinline autoplay preload="none" aria-label="크림 제형 연출 영상"></video><div><p>TEXTURE | 리본 크림 제형 보기</p><small>연출 영상</small></div></a>
<div class="bx ql"><a href="/customer/"><b>SALES SPOT</b><span>구입처 안내</span></a><a href="{KAKAO}" target=_blank rel=noopener><b>1:1 REQUEST</b><span>카톡 상담</span></a><a href="/customer/faq/"><b>FAQ</b><span>자주 묻는 질문</span></a></div>
</section>'''
    il = ld({"@context": "https://schema.org", "@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f"{BASE}/p/{p['slug']}/"} for i, p in enumerate(best[:10])]})
    write("/", head("가치 × 파이업 MALL | 파이업 화장품 · 룰루뷰 제품과 구매 후기", "파이업 공식몰 룰루뷰 화장품을 라인별로 정리하고 실제 구매 후기를 모은 가치부업멘토팀 안내 MALL. 가격·품절은 공식몰을 1시간마다 확인해 반영합니다.", "/", extra=[il]) + header() + body + footer())


def subvis(en, ko, desc=""):
    return f'<section class="sv"><h1>{en}</h1><p class="ko">{E(ko)}</p>{"<p class=d>" + E(desc) + "</p>" if desc else ""}<span></span></section>'


def brand_index():
    items = ""
    for c, k, e, d in LINES:
        ps = sorted([p for p in P if p["cat"] == c], key=lambda x: -x["count"])
        if not ps: continue
        items += f'<li><a href="/brand/{c}/"><div class="bi"><img src="{pimg(ps[0])}" alt="{E(k)}" loading="lazy"></div><b>{e}</b><strong>{E(k)}</strong><p>{E(d)}</p><span>{len(ps)}종 보기 {ICON["arr"]}</span></a></li>'
    write("/brand/", head("브랜드 라인 | 가치 × 파이업 MALL", "룰루뷰 엔케이셀, 멜라클리닉, 인퓨젠, 선케어, 세안, 마스크팩, 크리에이터 세트 라인 안내", "/brand/", extra=[crumbs([("홈", "/"), ("브랜드", "/brand/")])])
          + header() + subvis("BRAND", "라인별로 만나는 파이업 제품") + f'<section class="wrap blist"><ul>{items}</ul></section>' + footer())
    for c, k, e, d in LINES:
        ps = sorted([p for p in P if p["cat"] == c], key=lambda x: (x["soldout"], -x["count"]))
        if not ps: continue
        extra = '<p class="note">크리에이터 세트는 공식몰 기준 1인 1회 구매 상품입니다. 크리에이터 신청은 선택이며, 구매 금액 회수나 수익은 보장되지 않습니다.</p>' if c == "set" else ""
        write(f"/brand/{c}/", head(f"{k} ({e}) | 가치 × 파이업 MALL", f"{k} 라인 {len(ps)}종 — {d}. 가격·품절은 공식몰 기준 1시간마다 반영.", f"/brand/{c}/",
                                     extra=[crumbs([("홈", "/"), ("브랜드", "/brand/"), (k, f"/brand/{c}/")])])
              + header() + subvis(e, k, d) + finder(cur_line=c) + f'<section class="wrap">{extra}<ul class="grid">{"".join(card(p) for p in ps)}</ul></section>' + footer())


def product_list():
    ps = sorted(P, key=lambda x: (x["soldout"], -x["count"]))
    tabs = '<button class="on" data-f="">ALL</button>' + "".join(f'<button data-f="{c}">{k}</button>' for c, k, e, d in LINES)
    body = (subvis("PRODUCT", "전체 제품", f"총 {len(P)}종 · 마지막 변경 반영 {AS_OF}") + finder() +
            f'<section class="wrap plist"><div class="ptab">{tabs}</div><div class="pbar"><span class="cnt"><b>{len(ps)}</b>개 제품</span>'
            '<select class="sort" aria-label="정렬"><option value="pop">후기 많은 순</option><option value="low">낮은 가격 순</option><option value="high">높은 가격 순</option><option value="rate">평점 순</option></select></div>'
            f'<ul class="grid" id="plist">{"".join(card(p, i < 8) for i, p in enumerate(ps))}</ul><p class="empty" hidden>조건에 맞는 제품이 없습니다. <a href="/product/">전체 보기</a></p></section>')
    write("/product/", head("전체 제품 | 가치 × 파이업 MALL", f"파이업 공식몰 룰루뷰 제품 {len(P)}종을 라인·유형·사용 단계로 찾기. 가격·품절 1시간마다 반영.", "/product/",
                            extra=[crumbs([("홈", "/"), ("제품", "/product/")])]) + header() + body + footer())


def product(p):
    k, e, d = LN[p["cat"]]
    det = DETAIL.get(p["slug"], [])
    cuts = "".join(f'<img src="{IMG}{p["slug"]}/{x}" alt="{E(p["name"])} 공식 상세정보 {i + 1}" loading="lazy">' for i, x in enumerate(det))
    rel_ps = [x for x in P if x["cat"] == p["cat"] and x["slug"] != p["slug"]] or [x for x in P if x["slug"] != p["slug"]]
    rel_ps = sorted(rel_ps, key=lambda x: (x["soldout"], -x["count"]))[:6]
    with_ = "".join(f'<li><a href="/p/{x["slug"]}/"><img src="{pimg(x)}" alt="{E(x["name"])}" loading="lazy"><span>{E(x["name"])}</span></a></li>' for x in rel_ps)
    rv = p["reviews"][:8]
    rvh = "".join(f'<li>{"<img src=" + chr(34) + rvsrc(ph[0]) + chr(34) + " alt=" + chr(34) + E(p["name"]) + " 구매 후기 사진" + chr(34) + " loading=lazy>" if ph else ""}<div><p>{E(tx)}</p><small>{E(n)} · {E(dt)} · 공식몰 구매 확인</small></div></li>' for n, dt, tx, ph in rv)
    rvsec = f'<ul class="rvl">{rvh}</ul>' if rv else '<p class="none">아직 게시할 수 있는 공식몰 후기가 없습니다.</p>'
    stock = '<span class="sk out">품절 · 공식몰 재입고 확인 필요</span>' if p["soldout"] else '<span class="sk">판매 중</span>'
    btn = (f'<a class="buy out" {rel(buy_url(p["slug"]))}>공식몰에서 재입고 확인</a>' if p["soldout"] else f'<a class="buy" {rel(buy_url(p["slug"]))}>공식몰에서 구매하기</a>')
    spec = [("라인", f"{k} ({e})"), ("유형", p["kind"]), ("사용 단계", p["step"].split(" ", 1)[1]), ("판매가", won(p["price"])),
            ("정가", won(p["orig"]) if p["orig"] else "-"), ("공식몰 후기", f'★ {p["rating"]} · {p["count"]:,}개' if p["count"] else "아직 없음"), ("재고 상태", "품절" if p["soldout"] else "판매 중")]
    spec_h = "".join(f"<tr><th>{a}</th><td>{E(b)}</td></tr>" for a, b in spec)
    set_note = '<p class="note">공식몰 기준 1인 1회 구매 상품입니다. 크리에이터 신청은 선택이며 구매 금액 회수·수익은 보장되지 않습니다.</p>' if p["cat"] == "set" else ""
    body = f'''{finder(cur_line=p["cat"])}<section class="pd wrap"><div class="pname"><span>{e}</span><h1>{E(p["name"])}</h1><i>◇</i></div>
<div class="pg2"><div class="pv{" out" if p["soldout"] else ""}"><img src="{pimg(p)}" alt="{E(p["name"])}" fetchpriority="high">{"<em>품절</em>" if p["soldout"] else ""}</div>
<div class="pi"><p class="one">{E(p["sub"])}</p>{price_html(p, True)}<p class="rt">{("★ " + E(p["rating"]) + " · 공식몰 후기 " + format(p["count"], ",") + "개") if p["count"] else "공식몰 신규 제품"}</p>
<dl><dt>재고</dt><dd>{stock}</dd><dt>확인 시각</dt><dd><span class="chk">{E(AS_OF)}</span> · 1시간마다 확인</dd><dt>구매처</dt><dd>파이업 공식몰 (결제 금액 동일)</dd></dl>
{btn}<a class="cs" href="{KAKAO}" target=_blank rel=noopener>카톡으로 상담하기</a>{set_note}
<p class="disc">구매 버튼은 가치부업멘토팀의 파이업 소개 링크입니다. 판매·결제·배송·환불은 공식몰에서 진행됩니다.</p>
<div class="with"><h3>함께 보면 좋은 제품</h3><ul>{with_}</ul></div></div></div></section>
<section class="tabs wrap"><nav><a href="#info" class="on">제품특징</a><a href="#detail">공식 상세정보</a><a href="#review">구매 후기 ({len(rv)})</a><a href="#guide">구매 안내</a></nav>
<div id="info" class="tb"><div class="ic">{"".join(f'<span class="ico">{E(x)}</span>' for x in dict.fromkeys([p["kind"], p["step"].split(" ", 1)[1], LN[p["cat"]][0]]))}</div>
<div class="tx"><b>{e}</b><h2>{E(p["name"])}</h2><i></i><p class="lead">{E(p["sub"])}</p><p>{E(p["about"])}</p><table class="spec">{spec_h}</table></div></div>
<div id="detail" class="tb"><h2 class="th2">공식 상세정보</h2><p class="src">아래 이미지는 파이업 공식몰 상세정보 원문입니다. 효능·성분 표기는 공식몰 기준입니다.</p><div class="cuts">{cuts or "<p class=none>공식 상세 이미지가 없습니다. 공식몰에서 확인하세요.</p>"}</div></div>
<div id="review" class="tb"><h2 class="th2">공식몰 구매 후기</h2><p class="src">공식몰 '구매 확인' 후기 원문 발췌 · 닉네임 공식몰 마스킹 · 사용감에는 개인차가 있습니다.</p>{rvsec}
<a class="ob" {rel(buy_url(p["slug"]))}>공식몰 후기 전체 보기</a></div>
<div id="guide" class="tb"><h2 class="th2">구매 안내</h2><ul class="gd"><li>판매·결제·배송·교환·환불은 파이업 공식몰(주식회사 제이비엠파트너스)에서 진행합니다.</li><li>이 사이트의 구매 버튼은 소개 링크이며, 공식몰에서 직접 사는 것과 결제 금액이 같습니다.</li><li>가격·품절 상태는 공식몰을 1시간마다 확인해 반영하므로, 결제 직전 공식몰 화면이 최종 기준입니다.</li><li>궁금한 점은 <a href="{KAKAO}" target=_blank rel=noopener>카카오톡 상담</a>으로 물어보세요.</li></ul></div></section>'''
    prod = {"@context": "https://schema.org", "@type": "Product", "name": p["name"], "image": pimg(p), "description": p["sub"] or p["about"], "brand": {"@type": "Brand", "name": "룰루뷰"},
            "offers": {"@type": "Offer", "priceCurrency": "KRW", "price": p["price"], "url": buy_url(p["slug"]),
                       "availability": "https://schema.org/OutOfStock" if p["soldout"] else "https://schema.org/InStock", "seller": {"@type": "Organization", "name": "파이업 공식몰"}}}
    write(f"/p/{p['slug']}/", head(f"{p['name']} | {k} | 가치 × 파이업 MALL", f"{p['name']} — {p['sub']} 판매가 {won(p['price'])}{', 현재 품절' if p['soldout'] else ''}. 공식몰 구매 후기와 공식 상세정보.",
                                   f"/p/{p['slug']}/", og=pimg(p), extra=[ld(prod), crumbs([("홈", "/"), (k, f"/brand/{p['cat']}/"), (p["name"], f"/p/{p['slug']}/")])]) + header() + body + footer())


def bestseller():
    best = sorted([p for p in P if p["count"]], key=lambda x: -x["count"])[:9]
    cells = "".join(f'<a class="bs b{i}" href="/p/{p["slug"]}/"><img src="{pimg(p)}" alt="{E(p["name"])}" loading="{"eager" if i < 3 else "lazy"}"><div><span>No.{i + 1} {E(LN[p["cat"]][1])}</span><b>{E(p["name"])}</b><small>후기 {p["count"]:,} · ★ {E(p["rating"])}{" · 품절" if p["soldout"] else ""}</small></div></a>' for i, p in enumerate(best))
    write("/bestseller/", head("베스트셀러 | 가치 × 파이업 MALL", "파이업 공식몰 구매 후기가 많은 순으로 정리한 룰루뷰 베스트셀러", "/bestseller/", extra=[crumbs([("홈", "/"), ("베스트셀러", "/bestseller/")])])
          + header() + subvis("BESTSELLER", "공식몰 후기가 많은 순", f"공식몰 후기 수 기준 · {AS_OF} 반영") + f'<section class="wrap bsg">{cells}</section>' + footer())


def reviews():
    rv = sorted(ALLRV, key=lambda r: r[2], reverse=True)
    chips = '<button class="on" data-f="">전체</button>' + "".join(f'<button data-f="{c}">{k}</button>' for c, k, e, d in LINES if any(BY[s]["cat"] == c for s, *_ in rv))
    items = "".join(f'<li data-line="{BY[s]["cat"]}"><img src="{rvsrc(ph[0])}" alt="{E(BY[s]["name"])} 구매 후기 사진" loading="lazy"><div><p>{E(tx)}</p><small>{E(n)} · {E(dt)}</small>'
                    f'<a href="/p/{s}/">{E(BY[s]["name"])} {ICON["arr"]}</a></div></li>' for s, n, dt, tx, ph in rv if s in BY)
    body = (subvis("REVIEW", "공식몰 포토후기", f"공식몰 '구매 확인' 후기 {len(rv)}건 · 1시간마다 새 후기 확인") +
            f'''<section class="wrap rvw"><div class="notice">후기는 파이업 공식몰 '구매 확인' 후기의 원문을 그대로 옮겼습니다(닉네임 공식몰 마스킹). 사진이 있는 후기만 싣고, 효능을 단정하거나 사진에 얼굴·사용 전후 비교가 담긴 후기는 싣지 않습니다. 사용감에는 개인차가 있습니다.
<a href="{SHOP}/reviews/kakao/" target=_blank rel=noopener>크리에이터 톡 후기 보기(경제적 이해관계 있음)</a></div><div class="ptab rvf">{chips}</div><ul class="wall">{items}</ul></section>''')
    write("/reviews/", head("공식몰 포토후기 | 가치 × 파이업 MALL", f"파이업 공식몰 룰루뷰 구매 확인 포토후기 {len(rv)}건 모음", "/reviews/", extra=[crumbs([("홈", "/"), ("포토후기", "/reviews/")])]) + header() + body + footer())


FAQ = [
    ("이 사이트에서 바로 결제하나요?", "아니요. 이 사이트는 제품 안내 사이트이고, 구매 버튼을 누르면 파이업 공식몰로 이동해 결제합니다. 배송·교환·환불도 공식몰에서 진행합니다."),
    ("소개 링크로 사면 가격이 달라지나요?", "아니요. 결제 금액은 공식몰에서 직접 사는 것과 같습니다. 구매 버튼은 가치부업멘토팀의 파이업 소개 링크입니다."),
    ("품절 표시는 얼마나 정확한가요?", "공식몰을 1시간마다 확인해 바뀐 내용을 반영합니다. 그 사이에 바뀔 수 있으니 결제 직전 공식몰 화면을 최종 기준으로 봐 주세요."),
    ("후기는 어디서 가져왔나요?", "공식몰 '구매 확인' 후기의 원문을 옮겼습니다. 효능을 단정하는 문장이나 얼굴·사용 전후 비교 사진이 있는 후기는 싣지 않습니다."),
    ("처음이라 무엇부터 써야 할지 모르겠어요.", "제품 찾기에서 사용 단계(세안 → 토너·부스터 → 세럼·앰플 → 크림 → 선케어)로 골라 보거나, 카카오톡으로 상담해 주세요."),
    ("크리에이터 세트는 무엇인가요?", "공식몰 기준 1인 1회 구매하는 세트로, 화장품 구성과 AI 프로그램 2종이 함께 들어 있습니다. 크리에이터 신청은 선택이며, 구매 금액 회수나 수익은 보장되지 않습니다."),
]


def customer():
    off_h = f'''<div class="cbox"><img src="/assets/img/hero2-m.jpg" alt="" loading="lazy"><div><b>파이업 공식몰</b><h2>온라인 구입처</h2><p>룰루뷰 전 제품은 파이업 공식몰에서 판매합니다. 아래 버튼은 가치부업멘토팀의 소개 링크이며 결제 금액은 같습니다.</p>
<a class="ob dk" {rel(home_ref())}>구매하러 가기</a></div></div>
<div class="cbox lt"><div><b>KAKAO CHANNEL</b><h2>1:1 카톡 상담</h2><p>제품 고르기, 주문 전 궁금한 점을 가치부업멘토팀이 답해 드립니다.</p><a class="ob" href="{KAKAO}" target=_blank rel=noopener>카톡 상담하기</a></div></div>'''
    write("/customer/", head("구입처 안내 | 가치 × 파이업 MALL", "파이업 룰루뷰 제품 구입처(파이업 공식몰)와 카카오톡 상담 안내", "/customer/", extra=[crumbs([("홈", "/"), ("구입처 안내", "/customer/")])])
          + header() + subvis("SALES SPOT", "구입처 안내") + f'<section class="wrap cus">{off_h}</section>' + footer())
    qa = "".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in FAQ)
    fq = ld({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]})
    write("/customer/faq/", head("자주 묻는 질문 | 가치 × 파이업 MALL", "구매처, 소개 링크, 품절 반영, 후기 출처, 크리에이터 세트 FAQ", "/customer/faq/", extra=[fq, crumbs([("홈", "/"), ("FAQ", "/customer/faq/")])])
          + header() + subvis("FAQ", "자주 묻는 질문") + f'<section class="wrap faq">{qa}</section>' + footer())


def about():
    body = subvis("ABOUT", "가치부업멘토팀") + f'''<section class="wrap ab"><img src="/assets/img/team.jpg" alt="가치부업멘토팀 작업 공간 연출 이미지" loading="lazy">
<div><h2><em>TEAM PROMISE</em>혼자 하는 부업이 아니라,<br>마케팅팀과 함께하는 가치부업</h2>
<p>가치부업멘토팀은 한 명의 멘토가 아니라 콘텐츠 · 광고 · 디자인을 나눠 맡은 전문 마케팅팀이 함께 운영합니다.</p>
<p>이 MALL은 파이업 공식몰의 제품 정보와 실제 구매 후기를 라인별로 정리한 안내 사이트입니다. 판매·결제·배송은 파이업 공식몰에서 진행합니다.</p>
<div class="bt"><a class="ob dk" href="{MENTOR_SITE}" target=_blank rel=noopener>멘토팀 홈 보기</a><a class="ob" href="{KAKAO}" target=_blank rel=noopener>카톡 상담</a></div></div></section>'''
    write("/about/", head("가치부업멘토팀 | 가치 × 파이업 MALL", "전문 마케팅팀이 함께하는 가치부업멘토팀 소개", "/about/", extra=[crumbs([("홈", "/"), ("팀 소개", "/about/")])]) + header() + body + footer())


def creator():
    sets = sorted([p for p in P if p["cat"] == "set"], key=lambda x: -x["count"])
    body = subvis("CREATOR", "크리에이터 세트 안내", "공식몰 기준 1인 1회 구매 · 크리에이터 신청은 선택") + f'''<section class="wrap">
<div class="notice">크리에이터 세트는 파이업 공식몰의 상품으로, 화장품 구성과 AI 프로그램 2종(영상 촬영 가이드, 홍보글 자동 작성)이 함께 들어 있습니다. 크리에이터 신청은 선택이며 신청하지 않아도 제품과 AI 프로그램을 쓸 수 있습니다. <b>구매 금액 회수나 수익은 보장되지 않습니다.</b> 세부 조건은 공식몰 안내가 기준입니다.</div>
<ul class="grid">{"".join(card(p) for p in sets)}</ul>
<div class="bt c"><a class="ob dk" {rel(PACK_URL)}>공식몰 크리에이터 세트 보기</a><a class="ob" href="{KAKAO}" target=_blank rel=noopener>상담 신청</a></div></section>'''
    write("/creator/", head("크리에이터 세트 안내 | 가치 × 파이업 MALL", "파이업 크리에이터 세트 구성 안내 — 공식몰 기준 1인 1회, 크리에이터 신청은 선택", "/creator/", extra=[crumbs([("홈", "/"), ("크리에이터 안내", "/creator/")])]) + header() + body + footer())


def seo():
    urls = ["/", "/brand/", "/product/", "/bestseller/", "/reviews/", "/customer/", "/customer/faq/", "/about/", "/creator/"] + [f"/brand/{c}/" for c, *_ in LINES] + [f"/p/{p['slug']}/" for p in P]
    d = AS_OF[:10]
    write("/sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{BASE}{u}</loc><lastmod>{d}</lastmod></url>" for u in urls) + "</urlset>\n")
    write("/robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
    lines = [f"# {SITE}", "", f"> 가치부업멘토팀이 운영하는 파이업(pie-up.com) 룰루뷰 제품 안내 MALL. 파이업 공식 사이트가 아니며 판매·결제·배송·환불은 파이업 공식몰에서 진행. 가격·품절은 공식몰을 1시간마다 확인해 반영(마지막 변경 {AS_OF}).", "", "## 제품"]
    lines += [f"- [{p['name']}]({BASE}/p/{p['slug']}/): {p['sub']} — {won(p['price'])}" + (" / 품절" if p["soldout"] else "") for p in sorted(P, key=lambda x: -x["count"])]
    write("/llms.txt", "\n".join(lines) + "\n")
    write("/CNAME", "mall.pie-up.kr\n")
    write("/.nojekyll", "")
    write("/404.html", head("페이지를 찾을 수 없어요 | 가치 × 파이업 MALL", "요청한 페이지가 없습니다.", "/404.html", robots="noindex") + header()
          + subvis("404", "페이지를 찾을 수 없어요") + '<p class="c" style="text-align:center;margin:40px 0 80px"><a class="ob dk" href="/product/">전체 제품 보기</a></p>' + footer())


if __name__ == "__main__":
    home(); brand_index(); product_list(); bestseller(); reviews(); customer(); about(); creator()
    for p in P:
        product(p)
    pdir = os.path.join(ROOT, "p")
    keep = {p["slug"] for p in P}
    for d in os.listdir(pdir):
        if d not in keep:
            shutil.rmtree(os.path.join(pdir, d))
    seo()
    open(os.path.join(ROOT, "tools", "used_photos.txt"), "w", encoding="utf-8").write("\n".join(sorted(USED_PHOTOS)) + "\n")
    print("built", len(P), "products,", len(ALLRV), "photo reviews")
