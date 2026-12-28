# 2026-12-29 Google Blogger 배치 B (07~11) 검수 제출본 (5편)

제출: 2026-12-29 08:15 KST · 소윤짱피클 · **라이브 발행 안 함(마야 검수 대기, Blogger API 발행 금지)**

대상: 홀수일 Blogger `rlatkfk6` 11편 중 배치 B `07~11` (11:30~12:30 KST) · 이미지 10장(2장/편, 1200×675 JPEG, 우하단 AI 배지)

| 슬롯 | 번호 | 블로그 (ID) | 제목 | 지문 (sha256(title+html)[:20]) | 분량 |
|---|---|---|---|---|---|
| 11:30 | 07 | 자동차·차량 관리 (`5365110064128477779`) | 자동차 와이퍼 교체 시기, 1년 주기와 그 전에 확인할 세 가지 | `be97819aa05e8feb4a68` | 공백 제외 2,439자 |
| 11:45 | 08 | K-Beauty & Korean Hair (`2321119432325648181`) | Korean Hair Care Routine Order: Shampoo, Treatment, Hair Oil and Scalp Tonic | `184cd2fbbaf427c208ea` | 1,235 words |
| 12:00 | 09 | Korea Travel & Local Tips (`5643111973571669124`) | First Sunrise of 2027 in Korea: Times, Best Spots and How to Plan | `f57a1cf70ea9c50cab31` | 1,260 words |
| 12:15 | 10 | K-Food & Home Cooking (`326519846683757190`) | Galbijjim: Korean Braised Short Ribs for New Year, Sauce Ratio and Simmer Time | `0548555d1b4d2beb132e` | 1,188 words |
| 12:30 | 11 | 하루 건강 습관 (`4907453234006120951`) | 거북목 스트레칭, 하루 3분 턱 당기기와 가슴 열기 순서 | `16081c77b7a567b3133d` | 공백 제외 2,468자 |

## 공통 점검

- **구성**: 첫 문단 직답 + 요약 표 1 + 체크리스트 + Q&A 3개 + 관련 페이지(내부링크 2) + 공식 출처(HTTP 200 확인) + 개인정보처리방침 링크 + FAQPage JSON-LD.
- **어투**: 한국어 2편(`b07`, `b11`) 해요체 100% 통일(합니다/입니다/습니다 0건) · 영문 3편 자연스러운 정보형 톤. 이모지 0개, 상투어 0개, 제휴 링크 0건.
- **AI 고지**: 본문 상단 고지 없음. 하단(두 번째 이미지 아래) 캡션에 `AI 활용`(한국어) / `AI-assisted image`(영문) 1회만 표기. 이미지 우하단 배지에도 `AI 활용`/`AI-assisted` 표기.
- **이미지**: 편당 2장, 1200×675(16:9) JPEG, 서로 다른 장면(중복·콜라주 0), 실사형 `images` 도구 생성. 10장 모두 `blog/img/2026-12-29/b07-1.jpg`~`b11-2.jpg`.
- **게이트**: 5/5 PASS (`tools/blogger_gate.py`, 표 1 · Q&A 3 · 이미지 2 · 내부링크 2 · 공식 출처 · 금칙어/상투어 0; META 경고는 검색 설명이 `_meta.json`에만 있어 생기는 정상 경고).
- **발행 차단**: 각 `_meta.json` `status: review_pending`, `approval: null`, `publish_blocked: true`. 발행은 마야 PASS 후.
- **DataLab/시즌 근거 파일**: `datalab-batch-b.md` · `datalab-batch-b.json` (네이버 DataLab 공개 경로 2회 최소 호출 + 영문 3편 공개 검색·공식 시즌 자료).

## 07) 자동차·차량 관리 `5365110064128477779` (11:30)

- 제목: 자동차 와이퍼 교체 시기, 1년 주기와 그 전에 확인할 세 가지
- 슬러그: `car-wiper-replacement-interval`
- 라벨: 자동차와이퍼,와이퍼교체시기,겨울차량관리
- 검색 설명(126자): 국토교통부는 자동차 와이퍼 수명을 12개월 미만으로 보고 1년 주기 교체를 권해요. 소음, 줄 남음, 물 스밈이 있으면 유리와 블레이드를 먼저 닦고 그래도 그대로면 교체할 때예요. 겨울철 얼어붙은 와이퍼는 녹인 뒤 작동하세요.
- 본문 파일: `b07_publish.md` · 메타: `b07_meta.json` · 지문: `be97819aa05e8feb4a68`
- 분량: 공백 제외 2,439자
- 이미지 2장 (1200×675 JPEG):
  - https://soyoon8176-ops.github.io/soyoon-office/blog/img/2026-12-29/b07-1.jpg — ALT: 겨울 아침 성에 낀 앞유리 위로 와이퍼를 들어 올려 고무를 살피는 손
  - https://soyoon8176-ops.github.io/soyoon-office/blog/img/2026-12-29/b07-2.jpg — ALT: 새 와이퍼 블레이드를 와이퍼 암에 끼워 고정하는 손
- 수요 근거(DataLab 12/15~27 상대지수): `07e_와이퍼 교체` 평균 19.56 · 최고 43.79(12-16) · 0 초과 13/13일 · 호출 hashKey `N_da5ff31c6ccb6b09b91522a7b9beed99`
- 후보 비교: 07d_자동차세 연납 69.20(01 정부지원금·세금 블로그 12/4 기발행(세금 주제 중복)) / 07a_자동차 정기검사 20.49(12/6 기발행) / 07c_브레이크 패드 8.37(미사용 후보 2위) / 07b_타이어 교체 5.10(12/10 기발행(타이어 1.6mm))
- 중복 확인: 최근 12/25 자동차 리콜·12/27 엔진오일 및 RSS 29편 제목 대조 와이퍼 주제 0편
- 공식 출처(HTTP 200):
  - https://www.korea.kr/multi/visualNewsView.do?newsId=148879941
  - https://www.korea.kr/multi/visualNewsView.do?newsId=148867202
  - https://ownersmanual.kia.com/full_webhelp/SP3/2026/ko_KR/topics/t00987.html

## 08) K-Beauty & Korean Hair `2321119432325648181` (11:45)

- 제목: Korean Hair Care Routine Order: Shampoo, Treatment, Hair Oil and Scalp Tonic
- 슬러그: `korean-hair-care-routine-order`
- 라벨: Korean Hair Care,Hair Care Routine,Scalp Care
- 검색 설명(143자): Korean hair care routine order: shampoo the scalp first, condition the ends, then hair oil and an optional leave-in scalp tonic, plus AAD tips.
- 본문 파일: `b08_publish.md` · 메타: `b08_meta.json` · 지문: `184cd2fbbaf427c208ea`
- 분량: 1,235 words (공백 제외 5,729자)
- 이미지 2장 (1200×675 JPEG):
  - https://soyoon8176-ops.github.io/soyoon-office/blog/img/2026-12-29/b08-1.jpg — ALT: Woman massaging shampoo into her scalp with fingertips at a bathroom sink
  - https://soyoon8176-ops.github.io/soyoon-office/blog/img/2026-12-29/b08-2.jpg — ALT: Bathroom shelf with shampoo, conditioner, hair oil and a scalp tonic bottle
- 수요 근거(공개 검색·공식 시즌 자료, 2026-12-29 확인): 공개 웹 검색(2026-12-29): Korean hair care routine order, Korean hair wash routine, Korean hair care steps — AAD·Vogue 등 최신 공식·기사 자료가 2026-10에도 갱신되어 있어 상시 수요가 확인됨. 뉴스·공식 자료 날짜 기준 기록(절대 검색량 수치 생성 0).
- 공식·공개 출처(HTTP 200 확인):
  - AAD: Tips for healthy hair — https://www.aad.org/public/everyday-care/hair-scalp-care/hair/healthy-hair-tips
  - AAD: 10 hair care habits that can damage your hair — https://www.aad.org/public/everyday-care/hair-scalp-care/hair/habits-that-damage-hair
  - Vogue: For Sleek Shine, Wash Your Hair the Korean Way — https://www.vogue.com/article/for-sleek-shine-wash-your-hair-the-korean-way

## 09) Korea Travel & Local Tips `5643111973571669124` (12:00)

- 제목: First Sunrise of 2027 in Korea: Times, Best Spots and How to Plan
- 슬러그: `first-sunrise-2027-korea-times-spots`
- 라벨: Korea Travel,First Sunrise 2027,New Year Korea
- 검색 설명(148자): First sunrise of 2027 in Korea: 7:31 a.m. at Ganjeolgot in Ulsan and 7:39 a.m. at Jeongdongjin. Check times, festivals and the Homigot cancellation.
- 본문 파일: `b09_publish.md` · 메타: `b09_meta.json` · 지문: `f57a1cf70ea9c50cab31`
- 분량: 1,260 words (공백 제외 6,282자)
- 이미지 2장 (1200×675 JPEG):
  - https://soyoon8176-ops.github.io/soyoon-office/blog/img/2026-12-29/b09-1.jpg — ALT: Crowd in winter coats watching the sun rise over the East Sea from a Korean cape
  - https://soyoon8176-ops.github.io/soyoon-office/blog/img/2026-12-29/b09-2.jpg — ALT: People in winter coats watching the first sunrise of the new year over the sea from a Korean beach
- 수요 근거(공개 검색·공식 시즌 자료, 2026-12-29 확인): 공개 웹 검색(2026-12-29): 'first sunrise 2027 Korea', 'Ganjeolgot sunrise festival 2027', 'Jeongdongjin sunrise 2027', 'Homigot sunrise festival canceled' — KASI 12/28 발표, 포항시 12/28 취소 공지, 강릉·울주 축제 공지가 모두 12/28~29 최신 상태. New Year 시즌 수요 근거(공식 발표·시즌 행사). 절대 검색량 수치 생성 0.
- 공식·공개 출처(HTTP 200 확인):
  - KASI: 2026-12-31 sunset and 2027-01-01 sunrise announcement — https://astro.kasi.re.kr/kor/pageView/6460
  - KASI Cosmos Hub: sunrise and sunset lookup — https://astro.kasi.re.kr/kor/life/pageView/6
  - VisitKorea: Ganjeolgot Sunrise Festival — https://english.visitkorea.or.kr/svc/contents/contentsView.do?vcontsId=88928
  - MCST: Ganjeolgot Sunrise — https://www.mcst.go.kr/site/s_culture/festival/festivalView.jsp?pRo=-1&pSeq=13574
  - VisitKorea: Jumunjin Sunrise and Goblin Fireworks Festival — https://english.visitkorea.or.kr/svc/contents/contentsView.do?vcontsId=89955
  - MCST: Gangneung New Year event — https://www.mcst.go.kr/site/s_culture/festival/festivalView.jsp?pRo=5&pSeq=13573
  - VisitKorea: 2027 Jeongdongjin sunrise guide — https://korean.visitkorea.or.kr/detail/rem_detail.do?cotid=30cfc5ef-2ce4-40f7-8d17-b5ea3e690225
  - Pohang City: 29th Homigot Sunrise Festival cancellation and traffic control notice — https://www.pohang.go.kr/portal/board/post/view.do?bcIdx=100&idx=1022827&mid=0201010000
  - Chosun Biz: Pohang cancels Homigot sunrise festival over severe weather forecast — https://biz.chosun.com/en/en-society/2026/12/28/7RQD7QEYHNEFJHTPEEBB7X62BQ/

## 10) K-Food & Home Cooking `326519846683757190` (12:15)

- 제목: Galbijjim: Korean Braised Short Ribs for New Year, Sauce Ratio and Simmer Time
- 슬러그: `galbijjim-korean-braised-short-ribs-recipe`
- 라벨: Galbijjim,Korean Food,New Year Recipe
- 검색 설명(147자): Galbijjim is a Korean braised short rib dish served on holidays. Get a simple sauce ratio for 1 kg of ribs, simmer times and tips for a tender pot.
- 본문 파일: `b10_publish.md` · 메타: `b10_meta.json` · 지문: `0548555d1b4d2beb132e`
- 분량: 1,188 words (공백 제외 5,401자)
- 이미지 2장 (1200×675 JPEG):
  - https://soyoon8176-ops.github.io/soyoon-office/blog/img/2026-12-29/b10-1.jpg — ALT: Korean braised beef short ribs with radish, carrot and shiitake mushrooms simmering in a dark pot
  - https://soyoon8176-ops.github.io/soyoon-office/blog/img/2026-12-29/b10-2.jpg — ALT: Bowl of galbijjim garnished with jujubes and pine nuts on a Korean holiday table
- 수요 근거(공개 검색·공식 시즌 자료, 2026-12-29 확인): 공개 웹 검색(2026-12-29): 'galbijjim recipe', 'Korean New Year food galbijjim' — VisitKorea·KFP·KBS World 등 공식/공신력 있는 조리 자료가 모두 확인되고, VisitKorea가 한국 명절 대표 음식으로 갈비찜을 소개해 연말·새해 시즌 수요 근거 확보. 절대 검색량 수치 생성 0.
- 공식·공개 출처(HTTP 200 확인):
  - VisitKorea: 6 Signature Foods Made for Traditional Korean Holidays — https://english.visitkorea.or.kr/svc/contents/contentsView.do?vcontsId=231916
  - Korea Herald / Korean Food Promotion Institute: Galbijjim — https://www.koreaherald.com/article/10596022
  - KBS World: Soegalbi-jjim — https://rki.kbs.co.kr/service/contents_view.htm?board_code=korean_cook&board_seq=337340&id=&lang=e&menu_cate=lifestyle&page=0
  - Encyclopedia of Korean Folk Culture: Galbijjim — https://folkency.nfm.go.kr/en/topic/detail/7307
  - Korean Bapsang: Galbijjim — https://www.koreanbapsang.com/galbijjim-korean-braised-beef-short/

## 11) 하루 건강 습관 `4907453234006120951` (12:30)

- 제목: 거북목 스트레칭, 하루 3분 턱 당기기와 가슴 열기 순서
- 슬러그: `forward-head-posture-stretching`
- 라벨: 거북목스트레칭,거북목교정,목통증
- 검색 설명(124자): 거북목 증후군은 고개를 숙인 자세가 쌓여 생겨요. 질병관리청 국가건강정보포털과 대한척추외과학회 안내를 바탕으로 턱 당기기, 날개뼈 모으기, 가슴 열기 스트레칭을 하루 3분 순서로 정리했어요. 통증이 있으면 진료를 받으세요.
- 본문 파일: `b11_publish.md` · 메타: `b11_meta.json` · 지문: `16081c77b7a567b3133d`
- 분량: 공백 제외 2,468자
- 이미지 2장 (1200×675 JPEG):
  - https://soyoon8176-ops.github.io/soyoon-office/blog/img/2026-12-29/b11-1.jpg — ALT: 사무실 책상 앞에서 벽에 등을 대고 턱을 당기며 목 스트레칭하는 사람
  - https://soyoon8176-ops.github.io/soyoon-office/blog/img/2026-12-29/b11-2.jpg — ALT: 창가에 서서 어깨를 펴고 가슴을 여는 스트레칭을 하는 사람
- 수요 근거(DataLab 12/15~27 상대지수): `11c_거북목 스트레칭` 평균 80.24 · 최고 100.00(12-23) · 0 초과 13/13일 · 호출 hashKey `N_95aa5c4539b7d43c9851db1983c78cd2`
- 후보 비교: 11d_수면 시간 29.89(최근 수면 관련 글 다수로 주제 반복 위험) / 11a_새해 금연 7.01(평균 7.01로 낮음) / 11e_아침 산책 1.19(평균 1.19(0 초과 6일)) / 11b_겨울 환기 0.58(평균 0.58(0 초과 3일))
- 중복 확인: 최근 12/25 20-20-20 규칙·12/27 치실 및 RSS 27편 제목 대조 거북목 주제 0편
- 공식 출처(HTTP 200):
  - https://health.kdca.go.kr/healthinfo/biz/health/gnrlzHealthInfo/gnrlzHealthInfo/gnrlzHealthInfoView.do?cntnts_sn=5972
  - https://health.kdca.go.kr/healthinfo/biz/health/ntcnInfo/healthSourc/thtimtCntnts/thtimtCntntsView.do?thtimt_cntnts_sn=33
  - https://health.kdca.go.kr/healthinfo/biz/health/ntcnInfo/healthSourc/thtimtCntnts/thtimtCntntsView.do?thtimt_cntnts_sn=121
  - https://www.spine.or.kr/diseases/straightneck
  - https://www.korea.kr/news/healthView.do?newsId=148816696

## 이미지 10장 체크섬

| 파일 | 크기 | sha256 |
|---|---|---|
| b07-1.jpg | 1200×675, 233,395B | `489a8713fd8dc403` |
| b07-2.jpg | 1200×675, 157,148B | `af74ed4f433a869e` |
| b08-1.jpg | 1200×675, 144,984B | `50f01c48b297ab0e` |
| b08-2.jpg | 1200×675, 131,426B | `aa9390ad545a1814` |
| b09-1.jpg | 1200×675, 192,275B | `c6cebf36ca05f31c` |
| b09-2.jpg | 1200×675, 186,308B | `c1448617a90391a1` |
| b10-1.jpg | 1200×675, 244,179B | `98646ca68f7fabf8` |
| b10-2.jpg | 1200×675, 240,910B | `906bb9037d33d075` |
| b11-1.jpg | 1200×675, 123,302B | `ad31f82103e66ff4` |
| b11-2.jpg | 1200×675, 168,933B | `9d0b8f31d296ed90` |

