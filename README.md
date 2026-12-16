# mall.pie-up.kr — 가치 × 파이업 MALL (한국화장품형)

- 파이업 공식몰(pie-up.com) 제품·가격·품절·후기·상세이미지를 **1시간마다** 읽어(`tools/sync.py`) 정적 사이트를 다시 만듭니다(`tools/build.py`).
- 구매 버튼은 모두 가치부업멘토팀 소개 링크(`?ref=5KKFMDFC`, `tools/data.py` REF).
- 손으로 쓴 설명·분류: `tools/data.py` / 템플릿: `tools/build.py` / 스타일 `assets/site.css` / 스크립트 `assets/site.js` (캐시 버전 build.py `VER`).
- 자동 동기화가 커밋하므로 수정 전 `git pull` 필수.
- 후기 사진 제외 목록: build.py `EXCLUDE_PHOTOS` (얼굴·전후 비교·무관 사진 발견 시 추가).
- 이미지: hero1~5, team, texture(사진·영상)는 Higgsfield 생성 연출 이미지.
