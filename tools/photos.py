"""사이트에 쓰는 공식몰 후기 사진을 내려받아 정리해 assets/img/rv/ 에 저장.
- 휴대폰 사진의 회전 정보(EXIF)를 실제 픽셀에 반영 → 옆으로 누운 사진 해결
- HDR(게인맵) 정보를 버리고 일반 JPEG로 다시 저장 → 브라우저에서 밝기가 깜박이는 문제 해결
- 긴 변 900px로 줄여 용량 감소
build.py 가 tools/used_photos.txt 에 쓴 목록만 처리하고, 이미 있는 파일은 건너뜀.
"""
import os, io, sys, time
import requests
from PIL import Image, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "img", "rv")
SRC = "https://pie-up.com/static/reviews/"
os.makedirs(OUT, exist_ok=True)

names = [l.strip() for l in open(os.path.join(HERE, "used_photos.txt"), encoding="utf-8") if l.strip()]
done = 0
for n in names:
    dst = os.path.join(OUT, n + ".jpg")
    if os.path.exists(dst):
        continue
    try:
        r = requests.get(SRC + n, timeout=30, headers={"User-Agent": "mall.pie-up.kr photo sync"})
        r.raise_for_status()
        im = ImageOps.exif_transpose(Image.open(io.BytesIO(r.content)))
        if im.mode != "RGB":
            bg = Image.new("RGB", im.size, "white")
            bg.paste(im, mask=im.convert("RGBA").split()[-1])
            im = bg
        im.thumbnail((900, 900), Image.LANCZOS)
        im.save(dst, "JPEG", quality=82, optimize=True, progressive=True)
        done += 1
        time.sleep(0.5)
    except Exception as e:
        print("skip", n, e, file=sys.stderr)
print("photos saved", done, "of", len(names))
