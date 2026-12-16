# -*- coding: utf-8 -*-
"""shop.pie-up.kr 제품·후기 데이터.
가격·평점·후기 수: pie-up.com 공식몰 2026-12-10 조회 기준.
후기 발췌: 공식몰 '구매 확인' 후기 원문 일부(효능 단정 표현이 있는 후기는 제외), 닉네임은 공식몰 마스킹 그대로.
"""

REF = "5KKFMDFC"
OFFICIAL = "https://pie-up.com"
IMG = OFFICIAL + "/static/products/"
RV = OFFICIAL + "/static/reviews/"
AS_OF = "2026-12-10"


def buy_url(slug):
    return f"{OFFICIAL}/p/{slug}?ref={REF}"


def home_ref():
    return f"{OFFICIAL}/?ref={REF}"


PACK_URL = f"{OFFICIAL}/pack?ref={REF}"
KAKAO = "https://pf.kakao.com/_ysTeX/chat"
KAKAO_CH = "https://pf.kakao.com/_ysTeX"
MENTOR_SITE = "https://pie-up.kr"

# 카테고리 (탭 순서)
CATS = [
    ("all", "ALL"),
    ("nkcell", "엔케이셀"),
    ("infugen", "인퓨젠"),
    ("mela", "멜라클리닉"),
    ("sun", "선케어"),
    ("clean", "세안·필링"),
    ("mask", "마스크팩"),
    ("set", "세트"),
]

# slug, cat, line, name, sub(짧은 설명, 자체 작성·효능 단정 없음), price, orig, rating, count, imgs, soldout, kind, keywords
P = [
    dict(slug="nkcell-reborn-cream", cat="nkcell", line="룰루뷰 엔케이셀", name="엔케이셀 리본 크림",
         sub="시어버터와 식물성 오일을 담은 묵직한 고영양 크림", price=100000, orig=200000, rating="4.83", count=216,
         imgs=["thumb.jpg", "d01.jpg", "d02.gif", "d03.jpg", "d04.gif", "d05.gif", "d06.gif", "d07.jpg", "d08.gif", "d09.jpg"],
         kind="크림", badge="BEST",
         about="엔케이셀 라인의 마무리 크림입니다. 공식몰 후기에서는 쫀쫀한 제형과 바른 뒤의 보습감, 다른 엔케이셀 제품과 함께 쓰는 루틴이 자주 언급됩니다. 건조함을 느끼는 분들이 저녁 루틴 마지막 단계로 많이 고릅니다."),
    dict(slug="nkcell-kit", cat="nkcell", line="룰루뷰 엔케이셀", name="엑티브 엔케이셀 키트",
         sub="부스터·세럼·크림을 단계별로 묶은 베스트 키트", price=220000, orig=440000, rating="4.92", count=65,
         imgs=["thumb.jpg", "d01.png", "d02.png"], kind="키트", badge="BEST",
         about="엔케이셀 부스터, 스킨 트렌스포밍 세럼, 리본 크림을 순서대로 쓰도록 묶은 키트입니다. 처음 룰루뷰를 써 보는 분이나 가족 선물용으로 고르는 후기가 많습니다."),
    dict(slug="triple-active-mist", cat="nkcell", line="룰루뷰 엔케이셀", name="엔케이셀 트리플 액티브 미스트",
         sub="콜라겐 오일 보습막을 더하는 미스트", price=50000, orig=100000, rating="5.0", count=29,
         imgs=["thumb.jpg", "d01.png", "d02.gif"], kind="미스트", badge="BEST",
         about="외출 중이나 사무실에서 수시로 뿌리는 오일 미스트입니다. 후기에서는 뿌린 뒤 가볍게 마무리되는 사용감이 자주 언급됩니다."),
    dict(slug="nkcell-serum", cat="nkcell", line="룰루뷰 엔케이셀", name="엔케이셀 스킨 트렌스포밍 세럼",
         sub="피부에 부드럽게 밀착되는 세럼", price=68000, orig=136000, rating="4.78", count=23,
         imgs=["thumb.jpg", "d01.png", "d02.gif"], kind="세럼",
         about="엔케이셀 라인의 세럼 단계 제품입니다. 후기에서는 흡수감과 리본 크림을 함께 쓰는 조합이 자주 언급됩니다."),
    dict(slug="nkcell-booster", cat="nkcell", line="룰루뷰 엔케이셀", name="엔케이셀 엑티브 부스터",
         sub="촉촉하고 산뜻하게 흡수되는 첫 단계 부스터", price=52000, orig=104000, rating="4.62", count=13,
         imgs=["thumb.jpg", "d01.png", "d02.gif"], kind="부스터", soldout=True,
         about="세안 직후 가장 먼저 쓰는 부스터입니다. 후기에서는 스킨처럼 쓰지만 에센스처럼 촉촉하다는 사용감이 언급됩니다. 조회 시점 기준 품절 상태였습니다."),
    dict(slug="bubble-shot-ampoule", cat="nkcell", line="룰루뷰", name="딥포어 버블샷 스피큘 앰플",
         sub="미세 버블과 스피큘을 담은 앰플", price=42000, orig=84000, rating="5.0", count=22,
         imgs=["thumb.jpg", "d01.png", "d02.gif"], kind="앰플",
         about="바르면 미세 버블이 올라오는 스피큘 앰플입니다. 처음 쓸 때 따끔한 느낌이 있었다는 후기가 여럿 있어, 민감한 피부라면 소량으로 먼저 사용해 보길 권합니다."),
    dict(slug="infugen-bangah-toner", cat="infugen", line="인퓨젠", name="인퓨젠 방아 티 퀵 카밍 토너 150ml",
         sub="스킨케어 첫 단계, 시원한 방아 토너", price=32000, orig=64000, rating="5.0", count=10,
         imgs=["main.jpg", "d00.jpg", "d01.jpg"], kind="토너", badge="NEW",
         about="방아 추출물을 담은 인퓨젠 라인의 토너입니다. 후기에서는 시원한 사용감, 냉장 보관 후 쓰는 루틴이 자주 언급됩니다. 향에 대한 호불호가 있다는 이야기도 있어 향에 민감하면 참고하세요."),
    dict(slug="infugen-sorbet-cream", cat="infugen", line="인퓨젠", name="인퓨젠 방아 티 아이스 소르베 크림 50ml",
         sub="사르르 녹는 제형의 마무리 크림", price=38000, orig=76000, rating="", count=0,
         imgs=["thumb.jpg", "d00.jpg", "d01.jpg"], kind="크림", badge="NEW",
         about="소르베처럼 녹아드는 제형의 인퓨젠 크림입니다. 산뜻한 마무리를 원하는 복합성·지성 피부가 주로 찾습니다. 건조함이 크다면 리본 크림과 함께 쓰는 루틴을 함께 고려해 보세요."),
    dict(slug="infugen-cooldown-mist", cat="infugen", line="인퓨젠", name="인퓨젠 방아 티 쿨 다운 바디 미스트 200ml",
         sub="거꾸로도 뿌려지는 바디 미스트", price=36000, orig=72000, rating="", count=0,
         imgs=["thumb.jpg", "d00.jpg", "d01.jpg"], kind="바디 미스트", badge="NEW",
         about="샤워 후나 더운 날 몸에 뿌리는 인퓨젠 바디 미스트입니다. 용기를 거꾸로 들어도 분사되어 등이나 다리에 쓰기 편합니다."),
    dict(slug="mela-ampoule", cat="mela", line="멜라클리닉", name="엔케이셀 멜라클리닉 앰플",
         sub="[미백 기능성] 고민 부위에 바르는 앰플", price=58000, orig=116000, rating="5.0", count=4,
         imgs=["thumb.jpg", "d01.gif", "d02.png"], kind="앰플",
         about="공식몰 표기 기준 미백 기능성 화장품입니다. 기능성 화장품은 질병 치료 목적이 아니며 사용 결과에는 개인차가 있습니다."),
    dict(slug="mela-cream", cat="mela", line="멜라클리닉", name="엔케이셀 멜라클리닉 크림",
         sub="[미백 기능성] 촉촉한 보습 크림", price=53000, orig=106000, rating="5.0", count=13,
         imgs=["thumb.jpg", "d01.gif", "d02.png"], kind="크림",
         about="공식몰 표기 기준 미백 기능성 크림입니다. 갈색빛 제형이라 바른 직후 톤이 달라 보일 수 있어 저녁 사용을 선호하는 분이 많습니다. 사용 결과에는 개인차가 있습니다."),
    dict(slug="uv-tone-up-sun", cat="sun", line="썬케어", name="엔케이 유브이 엑티브 톤업 선크림 SPF50+ PA++++",
         sub="[미백·주름개선·자외선차단 기능성] 가벼운 로션 타입", price=52000, orig=104000, rating="5.0", count=14,
         imgs=["thumb.jpg", "d01.png", "d02.png"], kind="선크림",
         about="SPF50+ PA++++ 톤업 선크림으로, 공식몰 표기 기준 미백·주름개선·자외선차단 3중 기능성 제품입니다. 후기에서는 밀리지 않고 끈적임이 적은 발림성이 자주 언급됩니다."),
    dict(slug="peeling-gel", cat="clean", line="세안", name="엔케이셀 엑티브 케어 필링젤",
         sub="고마쥬 타입 필링 젤", price=48000, orig=96000, rating="5.0", count=5,
         imgs=["thumb.jpg", "d01.png", "d02.png"], kind="필링젤",
         about="문지르면 각질이 밀려 나오는 고마쥬 타입 필링 젤입니다. 주 1~2회처럼 간격을 두고 쓰는 경우가 많으며, 사용 빈도는 피부 상태에 맞게 조절하세요."),
    dict(slug="deep-cleanser", cat="clean", line="세안", name="엔케이 엑티브 딥 클렌저",
         sub="개운하고 촉촉하게 마무리되는 클렌저", price=52000, orig=104000, rating="5.0", count=13,
         imgs=["thumb.jpg", "d01.gif", "d02.png"], kind="클렌저", soldout=True,
         about="세안 후 당김이 적은 클렌저를 찾는 분들이 고르는 폼 타입 클렌저입니다. 조회 시점 기준 품절 상태였습니다."),
    dict(slug="bio-3step-mask-pack", cat="mask", line="마스크팩", name="룰루뷰 바이오 3스텝 마스크팩 (8매)",
         sub="클렌징·마스크팩·앰플 3단계를 한 장에", price=30000, orig=0, rating="", count=0,
         imgs=["thumb.jpg", "d01.jpg", "d02.jpg"], kind="마스크팩", badge="NEW",
         about="1단계 클렌징, 2단계 시트 마스크, 3단계 앰플이 한 세트로 들어 있는 마스크팩 8매입니다. 향에 대한 호불호와 처음 사용 시 따가움 문의가 있었다는 이야기가 있어, 민감하면 짧게 붙였다가 떼어 보세요."),
    dict(slug="starter-set", cat="set", line="크리에이터 세트", name="스타터 세트 (13종 20점)",
         sub="크리에이터 전용 대용량 구성 세트", price=1095000, orig=0, rating="5.0", count=4,
         imgs=["thumb_1203.jpg", "d01_1203.jpg", "d02_1203.jpg"], kind="세트",
         about="13종 20점으로 구성된 크리에이터 전용 세트입니다. 구매 조건과 크리에이터 혜택은 공식몰 기준이 적용되며, 고가 구성이므로 공식몰 안내와 환불 규정을 꼭 확인한 뒤 결정하세요. 사용 경험이 없다면 단품이나 키트로 먼저 써 보는 것을 권합니다."),
]

# 공식몰 포토후기 발췌 (slug -> [(닉네임, 날짜, 발췌, 사진파일)])
REVIEWS = {
    "nkcell-reborn-cream": [
        ("김혜*", "2026-12-09", "쫀쫀함이 다른 리본크림! 추가구매는 필수인거같아요! 비쁠때 이것만 바르고 나가도 건조함없이 보낼 수 있다는게 최고!", "261209-2ca8e36803df.jpg"),
        ("박소*", "2026-12-09", "크림은 진짜 제 최애입니다!! 다써서 재구매하러왔어요~", "261209-74fb8305df34.jpg"),
        ("서혜*", "2026-11-10", "속건조 심한 30대 후반 여성이에요! 지금 약 3주정도 되어가는데 … 이렇게 부들부들 할수가 없네요 ㅜㅜ", "261110-0e0fb125741b.jpg"),
    ],
    "nkcell-kit": [
        ("고선*", "2026-12-05", "시엄마,친정엄마 선물로 드렸는데 너무너무 좋다고 하시더라구요!!", "261205-52b4c35885cd.png"),
        ("김사*", "2026-11-29", "진짜.. 이제 이거 없으면 어떻데 사나 싶을 정도로 너무 좋아요ㅠㅠ!!!!!", "261129-5d424afdc508.jpg"),
        ("강혜*", "2026-11-05", "선물용으로도 너무 좋구,,,진짜 짱이에요👍🏻👍🏻", "261105-72ae2f2d7378.png"),
    ],
    "triple-active-mist": [
        ("서혜*", "2026-12-02", "인생 미스트를 드디어 만났어요!! 외출할때 챙기는 필수품이 되어버렸어요ㅎ", "261202-7cddaca1ea94.jpg"),
        ("김사*", "2026-11-29", "이거 진짜 너무 좋아요!!!! 뭔가 뿌린듯 안뿌린듯 이런 느낌이 드는데 …", "261129-0b3ec6cd5a71.jpg"),
        ("강혜*", "2026-11-05", "일할때 건조해서 미스트 쓰는데.. 이거 진짜 요물 입니담!!🙊 …", "261105-9e3eadfc4d5e.png"),
    ],
    "nkcell-serum": [
        ("한소*", "2026-12-02", "촉촉하게 흡수가 잘 되요! 리본크림이랑 사용하면 더 좋습니다!!", "261202-e2205e602a4c.jpg"),
        ("진하*", "2026-11-12", "말해 뭐해요 너무너무 좋아요👍👍👍👍👍👍", "261112-1fda4680ea73.jpg"),
    ],
    "nkcell-booster": [
        ("서혜*", "2026-12-02", "스킨인데 에센스처럼 촉촉해요~ …", "261202-763fa27cdd2c.jpg"),
        ("진하*", "2026-11-12", "다른 말이 필요 없어요. 망설이지 말고 써보세요", "261112-ba7bfe188efd.jpg"),
    ],
    "bubble-shot-ampoule": [
        ("김혜*", "2026-10-28", "처음에 발랐을때는 거품도 올라오고 따가워서 깜짝놀랬어요…!! …", "261028-d0b221c80845.jpeg"),
        ("고선*", "2026-12-05", "처음엔 콕콕 찌름이 아팠는데 …", "261205-3f11bab43cd4.jpg"),
        ("진하*", "2026-11-26", "타 제품써보고 룰루뷰 딥포어 버블샷 사용해봤는데 룰루뷰가 더 좋은거같아요", "261126-19403db96785.jpg"),
    ],
    "infugen-bangah-toner": [
        ("김사*", "2026-11-29", "와 이거 진짜 너무 시원한데.제품력도 좋고 여름에 쓰면 더 좋을 것 같은 …", "261129-7cd7493280d5.jpg"),
        ("김혜*", "2026-10-28", "그동안 써본 토너 중 완전 좋고 신세계예요…❤️", "261028-a4005a4f69c1.jpeg"),
    ],
    "mela-ampoule": [
        ("김사*", "2026-11-29", "품절이라 못사다가 구매했는데 제품력 말할 것도 없고 너무 좋습니다👍", "261129-5c0c7abd503f.jpg"),
    ],
    "mela-cream": [
        ("김사*", "2026-11-29", "데일리로 쓰고 있는데 무겁지도 않고 너무 좋아요!!!", "261129-2c64aa9ce3f4.jpg"),
        ("서성*", "2026-11-04", "이거도 잘 발려요. 향이참좋으네요 ㅎ", "261104-37a99175a746.jpg"),
    ],
    "uv-tone-up-sun": [
        ("강혜*", "2026-11-05", "톤up 끈적임 없어 너~~~무 좋아요 발림성도 진짜 굿굿!!!!!!!", "261105-2dca46846a2b.png"),
        ("박지*", "2026-10-29", "발림짱. 굳이파데안해도됨 번들거림 없고 .끈적임조차 느끼기전에피부에쏙~~", "261029-119f14e83b5a.jpg"),
        ("김사*", "2026-11-29", "썬크림 유목민이었는데 이거 쓰고 이거로 정착했습니다👍👍👍", "261129-a53634aee3bd.jpg"),
    ],
    "peeling-gel": [
        ("박한*", "2026-10-17", "필링젤 하면 피부가 더 부드러워져서 좋아요", "261017-9c578253d064.jpg"),
    ],
    "deep-cleanser": [
        ("김사*", "2026-11-29", "진짜 이거는... 제가 여러 폼킁 써봤지만 얘만큼 좋은 거 못봤어요ㅠㅠ …", "261129-934b7bbd34df.jpg"),
        ("이경*", "2026-12-07", "요즘 피부가 예민해져서 순하면서도 세정력 좋은 폼클렌징을 찾고 있었는데, …", "261207-84110044e6f4.jpg"),
    ],
    "starter-set": [
        ("이하*", "2026-12-03", "꼭필요한 제품들만 담았어요 엔케이셀세트는 기본이고 …", "261203-002288b67e17.webp"),
        ("박소*", "2026-11-16", "리본크림에 반해 결국 다 쓰고싶어 스타터세트로 질렀습니다!! …", "261116-7fae55c4dfac.jpg"),
    ],
}

BY = {p["slug"]: p for p in P}

# 공식몰 상세페이지(.detail-cuts) 이미지 순서 — 2026-12-10 조회
DETAIL = {'nkcell-reborn-cream': ['d01.jpg', 'd02.gif', 'd03.jpg', 'd04.gif', 'd05.gif', 'd06.gif', 'd07.jpg', 'd08.gif', 'd09.jpg'], 'nkcell-serum': ['d01.png', 'd02.gif', 'd03.png', 'd04.png', 'd05.png', 'd06.png', 'd07.png', 'd08.png'], 'nkcell-booster': ['d01.png', 'd02.gif', 'd03.png', 'd04.png', 'd05.png', 'd06.png', 'd07.png', 'd08.png'], 'nkcell-kit': ['d01.png', 'd02.png', 'd03.png', 'd04.png', 'd05.png', 'd06.png'], 'triple-active-mist': ['d01.png', 'd02.gif', 'd03.png', 'd04.png', 'd05.gif', 'd06.gif', 'd07.png'], 'bubble-shot-ampoule': ['d01.png', 'd02.gif', 'd03.gif', 'd04.gif', 'd05.gif', 'd06.png', 'd07.png', 'd08.gif', 'd09.png', 'd10.png', 'd11.png'], 'mela-ampoule': ['d01.gif', 'd02.png', 'd03.gif', 'd04.png', 'd05.png', 'd06.png', 'd07.gif', 'd08.png', 'd09.png'], 'mela-cream': ['d01.gif', 'd02.png', 'd03.gif', 'd04.png', 'd05.png', 'd06.gif', 'd07.png', 'd08.png', 'd09.png'], 'infugen-bangah-toner': ['d00.jpg', 'd01.jpg', 'd02.jpg', 'd03.jpg', 'd04.jpg', 'd05.jpg', 'd06.jpg', 'd07.jpg', 'd08.jpg', 'd09.jpg', 'd10.webp', 'd11.jpg', 'd12.webp', 'd13.jpg', 'd14.webp', 'd15.jpg', 'd16.jpg', 'd17.jpg', 'd18.jpg'], 'infugen-cooldown-mist': ['d00.jpg', 'd01.jpg', 'd02.jpg', 'd03.webp', 'd04.jpg', 'd05.jpg', 'd06.jpg', 'd07.webp', 'd08.webp', 'd09.jpg', 'd10.jpg', 'd11.jpg', 'd12.jpg', 'd13.jpg', 'd14.jpg', 'd15.jpg', 'd16.jpg', 'd17.jpg'], 'infugen-sorbet-cream': ['d00.jpg', 'd01.jpg', 'd02.jpg', 'd03.jpg', 'd04.webp', 'd05.jpg', 'd06.jpg', 'd07.jpg', 'd08.jpg', 'd09.webp', 'd10.webp', 'd11.webp', 'd12.webp', 'd13.webp', 'd14.webp', 'd15.jpg', 'd16.webp', 'd17.jpg', 'd18.jpg', 'd19.webp', 'd20.jpg', 'd21.jpg'], 'uv-tone-up-sun': ['d01.png', 'd02.png', 'd03.png', 'd04.png', 'd05.gif', 'd06.gif', 'd07.png', 'd08.png', 'd09.png'], 'peeling-gel': ['d01.png', 'd02.png', 'd03.gif', 'd04.gif', 'd05.png'], 'deep-cleanser': ['d01.gif', 'd02.png', 'd03.png'], 'bio-3step-mask-pack': ['d01.jpg', 'd02.jpg', 'd03.jpg', 'd04.jpg', 'd05.jpg', 'd06.jpg', 'd07.jpg', 'd08.jpg', 'd09.jpg', 'd10.jpg', 'd11.jpg', 'd12.jpg', 'd13.jpg'], 'starter-set': ['d01_1203.jpg', 'd02_1203.jpg']}
