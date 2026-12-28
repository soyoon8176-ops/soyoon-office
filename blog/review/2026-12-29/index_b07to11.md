# 2026-12-29 Google Blogger 배치 B (07~11) 검수 제출본 v2 (5편) — 마야 08:18:56 지적 반영

제출: 2026-12-29 **v2** (기존 `b2fa077` 대비 개정) · 소윤짱피클 · **라이브 발행 안 함(마야 검수 대기, Blogger API 발행 금지 · `review_pending` · `approval: null` · `publish_blocked: true`)**

대상: 홀수일 Blogger `rlatkfk6` 11편 중 배치 B `07~11` (예정 **11:30~12:30 KST 유지**) · 이미지 10장(2장/편, 1200×675 JPEG) — 대표 5장은 **후킹 텍스트 오버레이 + 우하단 AI 배지**, 나머지 5장은 AI 배지 유지

| 슬롯 | 번호 | 블로그 (ID) | 제목(v2 적용안) | 지문 (sha256(title+html)[:20]) | 분량 | rev |
|---|---|---|---|---|---|---:|
| 11:30 | 07 | 자동차·차량 관리 (`5365110064128477779`) | 자동차 와이퍼 교체 시기, 1년 주기와 그 전에 확인할 세 가지 | `4e0c2cdd006b8e49dcbd` | 공백 제외 2,846자 | 2 |
| 11:45 | 08 | K-Beauty & Korean Hair (`2321119432325648181`) | Korean Hair Care Order: Shampoo, Conditioner, Hair Oil | `4799b905b8f6194e25fe` | 1,343 words | 2 |
| 12:00 | 09 | Korea Travel & Local Tips (`5643111973571669124`) | First Sunrise of 2027 in Korea: Times, Best Spots and How to Plan | `ec081e7ed9ebcb5359fe` | 1,342 words | 2 |
| 12:15 | 10 | K-Food & Home Cooking (`326519846683757190`) | Galbijjim: Korean Braised Short Ribs for New Year, Sauce Ratio and Simmer Time | `9a548d7c55e09231ffbd` | 1,643 words | 2 |
| 12:30 | 11 | 하루 건강 습관 (`4907453234006120951`) | 거북목 스트레칭, 하루 3분 턱 당기기와 가슴 열기 순서 | `04ddc9708265b4849a88` | 공백 제외 2,659자 | 2 |

## v2 공통 보완 (5편 전부)

- **원자료 XLSX 업로드**: `datalab-batch-b-07.xlsx`(07 후보 5개, 12/15~27) · `datalab-batch-b-11.xlsx`(11 후보 5개, 12/15~27) · `datalab-batch-b-20261228-attempt.xlsx`(12/21~28 재조회).
  - https://soyoon8176-ops.github.io/soyoon-office/blog/review/2026-12-29/datalab-batch-b-07.xlsx
  - https://soyoon8176-ops.github.io/soyoon-office/blog/review/2026-12-29/datalab-batch-b-11.xlsx
  - https://soyoon8176-ops.github.io/soyoon-office/blog/review/2026-12-29/datalab-batch-b-20261228-attempt.xlsx
- **12/28 = 0 (미수집/미반영) 사유**: 2026-12-29 08:36 KST 재조회(`hashKey N_e7e07eadb52d08f972fda344497a56d9`, 12/21~28)에서 `07e_와이퍼 교체`·`11c_거북목 스트레칭` 모두 **2026-12-28 = 0.0**. DataLab 일간 집계가 12/28을 아직 반영하지 않은 상태로 보고 12/28 값은 쓰지 않고 **12/15~27(13일)** 수치를 유지했다. 같은 재조회(구간 내 최댓값=100)의 12/21~27: 07e 평균 82.68·최고 100.00(12-27) / 11c 평균 37.00·최고 48.20(12-23).
- **영문 08·09·10 Google Trends 실측 → `미확인` 명시**: 2026-12-29 08:39 KST Google Trends explore(now 7-d) 조회 시도, 세 키워드(`Korean hair care routine`, `first sunrise 2027`, `galbijjim recipe`) 모두 **HTTP 429**로 공개 조회 불가. 일간·최근 7일 실측 수치는 **미확인**으로 표기하고 숫자를 생성하지 않았다. 공식·시즌 출처(AAD·Vogue, KASI·지자체 공지, VisitKorea·KFP)만 근거로 유지.
- **제목 2안 + 선택 근거**: 아래 편별 항목 참조(5편 모두).
- **대표 이미지 2안(후킹 문구) + 선택 근거**: 아래 편별 항목 참조(5편 모두).
- **대표 5장 후킹 텍스트 오버레이**: 기존 고품질 사진 위 하단 그라데이션 + 좌측 노란 액센트 바 + 흰색 굵은 2줄 후킹 텍스트(자동 폭 맞춤, 모바일 360px에서도 판독 확인). 우하단 작은 `AI 활용`/`AI-assisted` 배지 유지. 본문 사진은 유지 가능 건 그대로.
- **모바일 축소 시트(1200×675 → 360px/180px)**: `mobile_shrink_b07to11_1.jpg`(07~09) · `mobile_shrink_b07to11_2.jpg`(10~11)
  - https://soyoon8176-ops.github.io/soyoon-office/blog/review/2026-12-29/mobile_shrink_b07to11_1.jpg
  - https://soyoon8176-ops.github.io/soyoon-office/blog/review/2026-12-29/mobile_shrink_b07to11_2.jpg
- **게이트**: `tools/blogger_gate.py` **5/5 PASS** (META 줄 경고만 정상 — 검색 설명은 `_meta.json`에만 보존).

---

## 07) 자동차·차량 관리 `5365110064128477779` (11:30) — 지문 `4e0c2cdd006b8e49dcbd`

### 마야 지적 반영
- `'휘어 있으면 조심스럽게 움직여 수평'` 자가 교정 문구 **삭제** → "와이퍼 암을 손으로 직접 움직이지 말고, 얼음을 완전히 녹인 뒤 차종 설명서에 적힌 서비스 위치에서 상태를 확인하세요."
- **수동 조작 금지**: 기아 사용설명서(SG2/2027 `t00909`) "와이퍼를 수동으로 움직이지 마십시오. 와이퍼 암 또는 기타 부품 손상의 위험이 있습니다."를 겨울철 관리·셀프 교체·체크리스트에 반영.
- **서비스 위치**: 기아 사용설명서(SG2/2027 `t00910`) "시동을 끈 뒤 약 20초 이내에 와이퍼가 최상단으로 올라갈 때까지 와이퍼 스위치를 약 2초 이상 MIST 위치로 조작" 안내를 본문에 반영(차종마다 다르니 내 차 설명서 확인).
- **얼음 완전히 녹인 뒤 점검**: 표 3행·본문·체크리스트·Q1 답변에 반영.
- **b07-1 교체(재합성)**: 얼어붙은 유리 위 손으로 와이퍼를 들어 올리는 장면 제거 → 성에에 제상 스프레이를 뿌리는 장면(와이퍼는 유리에 내려진 채)으로 교체. ALT·캡션 갱신.
- **b07-2 교체(재합성)**: 와이퍼 암 아래 유리 위에 **수건(보호재)을 받쳐 둔** 장면으로 교체. ALT·캡션 갱신.
- 출처: SG2/2027 `t00909`(와이퍼 블레이드의 교체·수동 조작 금지) · `t00908`(블레이드의 점검) · `t00910`(앞유리 와이퍼 블레이드 교체·서비스 위치) HTTP 200 (2026-12-29 08:39 KST 확인).

### 제목 2안
- **A안(적용)**: `자동차 와이퍼 교체 시기, 1년 주기와 그 전에 확인할 세 가지` (35자) — 검색 의도("교체 시기")를 앞에 두고, 국토교통부 1년 주기 + 증상 기준 두 축을 한 줄에 담아 클릭 이유가 분명함.
- **B안(대안)**: `자동차 와이퍼 교체 시기와 겨울철 관리, 얼음은 녹인 뒤 점검` — 겨울 관리·새 안전 조건을 제목에 노출하지만 "세 가지"라는 약속이 사라져 A안 채택.

### 대표 이미지(`b07-1.jpg`) 2안
- **A안(적용)**: `와이퍼, 1년이 기준` / `얼음은 녹인 뒤 설명서대로` — 기사 핵심 두 가지(1년 주기·안전 점검)를 2줄로 압축, 360px에서도 큰 글자로 읽힘.
- **B안(대안)**: `1년 주기 vs 증상 점검` / `서비스 위치 확인 필수` — 정보량은 많지만 첫 줄 대비가 약해 A안 채택.
- ALT: 겨울 아침 성에 낀 앞유리에 제상 스프레이를 뿌리는 장갑 낀 손, 와이퍼는 유리에 내려진 채
- `b07-2.jpg` ALT: 와이퍼 암 아래 유리 위에 수건을 받쳐 둔 채 새 와이퍼 블레이드를 끼우는 손
- 이미지 sha256: `b07-1.jpg` `14b34db14907b5b9d1c27927262b64d0526900a0f734fd8c3a908823f2c0724a` (199,945B) · `b07-2.jpg` `63d855cfa37dd71eb91e19cf6731b9e99389054aab51954b272824b620711f08` (192,944B)
- MD sha256 `51b6f2d4da4782a9…` · meta sha256 `388ad13d149ca35e…` · html sha256 `f9f9c273f6b4b8b0…`

### 근거
- DataLab 12/15~27 `07e_와이퍼 교체` 평균 19.56 · 최고 43.79(12-16) · 13/13일 (hashKey `N_da5ff31c6ccb6b09b91522a7b9beed99`). 12/28 재조회 0.0 → 미수집 처리. `datalab-batch-b-07.xlsx`.
- 후보 비교·중복 0·공식 출처는 `b07_meta.json` evidence.

---

## 08) K-Beauty & Korean Hair `2321119432325648181` (11:45) — 지문 `4799b905b8f6194e25fe`

### 마야 지적 반영
- **AAD 모발 유형별 컨디셔너 적용 범위**: 표 3행 `Ends for fine or straight hair; full length for dry or curly hair (AAD)` · 체크리스트 `Conditioner goes on the ends for fine or straight hair, and on the full length for dry or curly hair (AAD)` · 도입·Step 3·Q1 답변도 같은 기준으로 통일(가르마 "mid-lengths and ends" 일반화 제거 — Vogue 설명은 "제품이 두피용이 아니면 중간·끝에 바르고, 건조·곱슬이면 AAD는 전체 길이 권장"으로 한정).
- **hair mask 빈도 = 제품별 권장 주기**: 표 4행 `Follow the product's recommended frequency` · Step 4 제목·본문 "How often to use one depends on the product: follow the frequency recommended on its label" · 체크리스트 `I use a hair mask only as often as the product label recommends`.
- **영문 제목 75자 → 54자**: `Korean Hair Care Order: Shampoo, Conditioner, Hair Oil` (기준 50~60자).
- `b08-1.jpg` 대표 사진 유지 + 후킹 텍스트 오버레이.

### 제목 2안
- **A안(적용)**: `Korean Hair Care Order: Shampoo, Conditioner, Hair Oil` (**54자**) — 50~60자 기준 충족, 제품 3단계를 순서대로 담아 검색 의도와 일치.
- **B안(대안)**: `Korean Hair Care Order: Shampoo, Treatment, Hair Oil, Tonic` (59자) — 4단계로 늘어나지만 "Tonic"이 선택 단계라 핵심이 흐려져 A안 채택.

### 대표 이미지(`b08-1.jpg`) 2안
- **A안(적용)**: `Shampoo the scalp.` / `Condition the ends.` — 기사 핵심(두피 샴푸·끝 컨디셔너)을 짧고 큰 영문 2줄로, 사진의 샴푸 장면과 바로 연결.
- **B안(대안)**: `KOREAN HAIR CARE ORDER` / `Scalp → Ends → Oil` — 키워드 노출은 좋지만 글자가 작아지고 모바일 360px에서 두 번째 줄 판독이 약해 A안 채택.
- ALT: Woman massaging shampoo into her scalp with fingertips at a bathroom sink
- `b08-2.jpg` ALT: Bathroom shelf with shampoo, conditioner, hair oil and a scalp tonic bottle
- 이미지 sha256: `b08-1.jpg` `7ad9bed0dff5595756cd013e0c0feeee34650ddf2a03c8dcde5d212c16e7305b` (139,101B) · `b08-2.jpg` `f4b82fa68d25c100505448e29c2274c4fb4301ea8feb9447164540eb565a6f3b` (116,994B)
- MD sha256 `ccbecf48c11f0703…` · meta sha256 `b9d65f32dfa84c02…` · html sha256 `c06a69cf4f6b73bb…`

### 근거
- 공식·시즌 출처: AAD Tips for healthy hair · AAD 10 hair care habits · AAD Teaching your child healthy hair care habits · Vogue Korean hair wash (2026-10-28) — HTTP 200.
- **Google Trends 일간·최근 7일 실측: 미확인** (2026-12-29 08:39 KST HTTP 429). 숫자 생성 0.

---

## 09) Korea Travel & Local Tips `5643111973571669124` (12:00) — 지문 `ec081e7ed9ebcb5359fe`

### 마야 지적 반영
- **강릉 행사 일시 명확화**: "The event runs from 9 p.m. on December 31 to 12:30 a.m. on January 1 (**Dec 31, 21:00 – Jan 1, 00:30**, KST), with a sunrise program from 7 a.m. to 8 a.m. on January 1."로 수정(연도·날짜 넘김 오해 제거).
- **포항시 호미곶 취소·통제 공문 원문 확인**: 포항시 공지 `『제29회 호미곶한민족해맞이축전』 행사 취소 및 교통통제 안내`(등록 2026-12-28, 교통지원과) **HTTP 200 공개 조회 가능** — URL https://www.pohang.go.kr/portal/board/post/view.do?bcIdx=100&idx=1022827&mid=0201010000 · 원문 HTML 캡처 `b09_pohang_notice_20261228.html`. 본문에 공지 제목·부서·등록일, 전면 취소·교통통제 유지, 통제 2026-12-31 14:00~2027-01-01 10:00, 3개 구간 2.9km, 임시 농경지 주차 불가를 반영. (직접 조회 불가가 아님 — 공개 URL HTTP 200 확인)
- **b09-1 교체(재합성)**: 해안 바위 위 밀집 장면 → **안전 울타리(금속 난간) 안 전망대** 장면으로 교체 + 후킹 텍스트. ALT·캡션 갱신.
- **날씨/예보 기준 시각·링크**: 계획 1번에 KMA 단기예보 링크와 `checked December 29, 2026, 08:40 KST` 명시. 단정적 예보 문구("strong gusts and below freezing")는 "Late-December mornings on the east coast are usually below freezing and windy, so check the forecast for your spot"로 완화.

### 제목 2안
- **A안(적용)**: `First Sunrise of 2027 in Korea: Times, Best Spots and How to Plan` (65자, 기존 유지) — 연도·지역·검색 의도(시간·장소·계획) 모두 포함.
- **B안(대안)**: `First Sunrise 2027 in Korea: 7:31 a.m. Times and Festival Status` — 시간을 제목에 넣을 수 있지만 "Best Spots"를 잃어 A안 채택.

### 대표 이미지(`b09-1.jpg`) 2안
- **A안(적용)**: `First Sunrise 2027` / `7:31 a.m. at Ganjeolgot` — 시즌 키워드 + 대표 일출 시각을 큼직하게, 사진(난간 안 전망대)과 안전 메시지 일치.
- **B안(대안)**: `Sunrise 7:31 a.m.` / `Homigot Festival Canceled` — 뉴스성은 강하지만 축제 취소만 부각돼 A안 채택.
- ALT: People in winter coats watching the sunrise over the East Sea from a paved viewing deck behind a metal safety railing
- `b09-2.jpg` ALT: People in winter coats watching the first sunrise of the new year over the sea from a Korean beach
- 이미지 sha256: `b09-1.jpg` `cb34bae06a4f4a7b0e5d46f94e59abab38c5e21f7611a7b38560c9dd78ec6d6a` (173,602B) · `b09-2.jpg` `5ea3f7a19608bca694452d458fac05b712c7e61a1ca32f057b7e650ec26743c0` (167,692B)
- MD sha256 `cd62d33d752a75a5…` · meta sha256 `bc3ff9e63e594cd4…` · html sha256 `7c284aabc44a7546…`

### 근거
- KASI 12/28 발표 · VisitKorea·MCST 축제 공지 · 포항시 공지(HTTP 200) · 조선비즈 — 모두 HTTP 200.
- **Google Trends 일간·최근 7일 실측: 미확인** (2026-12-29 08:39 KST HTTP 429).

---

## 10) K-Food & Home Cooking `326519846683757190` (12:15) — 지문 `9a548d7c55e09231ffbd`

### 마야 지적 반영
- **생고기 흐르는 물 세척 지시 제거**: 1단계를 "Put 1 kg of bone-in beef short ribs in a bowl and cover them with cold water. Soak for 30 minutes to 1 hour in the refrigerator… **Do not rinse raw meat under running water**, because splashing can spread bacteria around the sink. Keep the raw meat and its bowl away from other foods, use a separate cutting board, and wash your hands, the bowl and utensils with hot soapy water after handling."로 교체(냉장 침지·교차오염 방지). 체크리스트도 동일 기준으로 수정.
- **익힘 = 식품 안전 온도계(USDA) vs 부드러움(조리 식감) 구분**: 새 표 `Food safety temperature vs. tenderness` 추가 —
  - Food safety(USDA): beef steaks, chops and roasts 최소 내부온도 **145°F (62.8°C)** + 3분 레스트, 식품 온도계로 측정.
  - Tenderness(texture): 포크로 부드럽게 갈라지고 꼬치가 쉽게 들어가는 조리 식감 기준(안전 온도 아님).
  - 6단계 문구는 "if it slides in easily, the ribs are tender. Check the meat with a food thermometer for safety"로 수정. 덤으로 USDA Short Ribs braise 안내(Beef From Farm to Table)는 배경 확인만.
- **전날 조리 시 2시간 이내 냉장·재가열 기준**: Tips에 "refrigerate within 2 hours of cooking (1 hour if the room is above 90°F) · reheat leftovers to 165°F (74°C) · use within 3 to 4 days" 추가. 체크리스트 2항목 추가. **FAQ에 4번째 질문**(day-before storage/reheat) 추가, Q1 답변도 온도계 기준으로 수정, FAQPage JSON-LD 4문항 동기화, 도입부 요약 문장도 같은 내용으로 정렬.
- 출처 추가: USDA FSIS `How do I handle leftovers safely` · `To what temperature should I cook beef` (ask.fsis.usda.gov, 2026-12-29 확인 · 페이지는 JS 셸로 본문 자동 추출 불가, 공식 FSIS 문서·검색 캐시로 145°F/3분·2시간·165°F·3~4일 확인).

### 제목 2안
- **A안(적용)**: `Galbijjim: Korean Braised Short Ribs for New Year, Sauce Ratio and Simmer Time` (78자, 기존 유지) — 요리명·시즌·비율·시간의 검색 의도 4개를 모두 포함.
- **B안(대안)**: `Galbijjim for New Year: 4:4:2 Sauce Ratio, Simmer Time and Safe Storage` — 새 안전·보관 내용을 담지만 78자보다 길고 요리명 설명이 빠져 A안 채택.

### 대표 이미지(`b10-1.jpg`) 2안
- **A안(적용)**: `Galbijjim for New Year` / `4 : 4 : 2 sauce ratio` — 요리 사진 위에 시즌 + 핵심 비율을 큼직하게, 저장성(저장 목록)에서 어그로가 분명.
- **B안(대안)**: `1 kg short ribs` / `4 soy · 4 pear · 2 sugar` — 재료 단위가 명시적이지만 두 번째 줄이 작아져 A안 채택.
- ALT: Korean braised beef short ribs with radish, carrot and shiitake mushrooms simmering in a dark pot
- `b10-2.jpg` ALT: Bowl of galbijjim garnished with jujubes and pine nuts on a Korean holiday table
- 이미지 sha256: `b10-1.jpg` `03c207fb283f5f8f034ccb644b345fa96f17e38dd835ffc4c708cf1a5f6b1540` (221,201B) · `b10-2.jpg` `6d6439b7e64331cabff7742fb60aa9afb8594654261fac63e4e6f486faa5c4b4` (218,756B)
- MD sha256 `ac8f5b8a1ec94c07…` · meta sha256 `9a94bd4f61175fd1…` · html sha256 `188b1bffa51d6dec…`

### 근거
- 공식·시즌 출처: VisitKorea·Korea Herald/KFP·KBS World·한국민속대백과·Korean Bapsang + USDA FSIS 2건 — HTTP 200.
- **Google Trends 일간·최근 7일 실측: 미확인** (2026-12-29 08:39 KST HTTP 429).

---

## 11) 하루 건강 습관 `4907453234006120951` (12:30) — 지문 `04ddc9708265b4849a88`

### 마야 지적 반영
- **'하루 3분' = 자체 예시 명시 + 동작별 합산 일치**: 도입부 "여기서 말하는 '하루 3분'은 이 글에서 제안하는 자체 예시예요." · 순서 앞 "아래 순서는 이 글에서 제안하는 하루 3분(180초) 자체 예시예요. 동작별 시간을 합하면 30초 + 30초 + 60초 + 60초 = 180초" · 동작 1·2 = 30초, 동작 3·4 = 좌우 각 30초(합 60초). 체크리스트도 "합 3분 예시"로 일치.
- **'자가진단' → '자가 점검'**: 소제목 `거북목 자가 점검, 귀와 어깨 선부터 보세요` · 본문 "자가 점검해 볼 수 있다고".
- **신경 증상 시 운동 전 진료를 도입부에도**: "목 통증이나 팔 저림 같은 신경 증상이 있으면 스트레칭 전에 먼저 의료기관에서 진료를 받으세요." + 체크리스트 첫 항목 추가.
- **b11-2 교체(재합성)**: 창가에서 어깨를 펴는 장면 → **문틀 양쪽에 팔을 대고 몸을 앞으로 기울여 가슴을 여는(문틀 가슴 열기) 동작**과 정확히 일치하는 그림으로 교체. ALT "문틀 양쪽에 팔을 대고 가슴을 여는 스트레칭을 하는 사람".
- 질병관리청 출처 3건·대한척추외과학회·정책브리핑 직접 열림 HTTP 200 확인.

### 제목 2안
- **A안(적용)**: `거북목 스트레칭, 하루 3분 턱 당기기와 가슴 열기 순서` (31자) — 대표 키워드+시간+동작 순서를 담고, 본문에서 3분이 자체 예시임을 명시.
- **B안(대안)**: `거북목 스트레칭 순서와 자가 점검, 턱 당기기부터 가슴 열기까지` — '자가 점검'이 들어가지만 "하루 3분" 훅이 빠져 A안 채택.

### 대표 이미지(`b11-1.jpg`) 2안
- **A안(적용)**: `거북목 스트레칭` / `턱 당기기 · 가슴 열기` — 주제·핵심 동작 2개를 짧고 큰 글씨로, 벽에 등 대고 턱 당기는 사진과 일치.
- **B안(대안)**: `턱 당기기 30초` / `가슴 열기 60초` — 시간이 구체적이지만 주제어가 첫 줄에 없어 A안 채택.
- ALT: 사무실 책상 앞에서 벽에 등을 대고 턱을 당기며 목 스트레칭하는 사람
- `b11-2.jpg` ALT: 문틀 양쪽에 팔을 대고 가슴을 여는 스트레칭을 하는 사람
- 이미지 sha256: `b11-1.jpg` `e2d1701cca93bd0177d427a464a905cca6b1404889476e346d7311fc1447ddd1` (121,130B) · `b11-2.jpg` `d348db8bd95465013cbbec0b0b3059227d02660d257155808a9f201d7a76ecf5` (109,077B)
- MD sha256 `943ee5338dcc331a…` · meta sha256 `c66eba5c49f463a2…` · html sha256 `b43fe871c1c1c647…`

### 근거
- DataLab 12/15~27 `11c_거북목 스트레칭` 평균 80.24 · 최고 100.00(12-23) · 13/13일 (hashKey `N_95aa5c4539b7d43c9851db1983c78cd2`). 12/28 재조회 0.0 → 미수집 처리. `datalab-batch-b-11.xlsx`.

---

## 이미지 10장 체크섬 (v2)

| 파일 | 크기 | sha256 |
|---|---|---|
| b07-1.jpg | 1200×675, 199,945B | `14b34db14907b5b9d1c27927262b64d0526900a0f734fd8c3a908823f2c0724a` |
| b07-2.jpg | 1200×675, 192,944B | `63d855cfa37dd71eb91e19cf6731b9e99389054aab51954b272824b620711f08` |
| b08-1.jpg | 1200×675, 139,101B | `7ad9bed0dff5595756cd013e0c0feeee34650ddf2a03c8dcde5d212c16e7305b` |
| b08-2.jpg | 1200×675, 116,994B | `f4b82fa68d25c100505448e29c2274c4fb4301ea8feb9447164540eb565a6f3b` |
| b09-1.jpg | 1200×675, 173,602B | `cb34bae06a4f4a7b0e5d46f94e59abab38c5e21f7611a7b38560c9dd78ec6d6a` |
| b09-2.jpg | 1200×675, 167,692B | `5ea3f7a19608bca694452d458fac05b712c7e61a1ca32f057b7e650ec26743c0` |
| b10-1.jpg | 1200×675, 221,201B | `03c207fb283f5f8f034ccb644b345fa96f17e38dd835ffc4c708cf1a5f6b1540` |
| b10-2.jpg | 1200×675, 218,756B | `6d6439b7e64331cabff7742fb60aa9afb8594654261fac63e4e6f486faa5c4b4` |
| b11-1.jpg | 1200×675, 121,130B | `e2d1701cca93bd0177d427a464a905cca6b1404889476e346d7311fc1447ddd1` |
| b11-2.jpg | 1200×675, 109,077B | `d348db8bd95465013cbbec0b0b3059227d02660d257155808a9f201d7a76ecf5` |

## A~F 체크 (v2)

- **A. 산출물·상태**: MD·메타·이미지 10장 새 SHA 갱신 · `status: review_pending` · `approval: null` · `publish_blocked: true` · **Blogger API 발행 0건** · 슬롯 11:30~12:30 유지 · 배치 A 파일 무변경.
- **B. 근거**: DataLab 12/15~27 + XLSX 원자료 3개 + 12/28=0 미수집 사유 명시(07·11) · 영문 08·09·10 Google Trends 실측 **미확인** 명시(HTTP 429) · 공식 출처 HTTP 200(포항시 공지 원문 캡처 포함) · 기준일 2026-12-29.
- **C. 중복**: 기발행(12/25·12/27)·배치 A(01~06)·kculturenote 5편과 주제·제목 중복 0.
- **D. 이미지**: 10장 1200×675 JPEG, 장면 중복·콜라주 0 · 대표 5장 후킹 텍스트 오버레이 · 우하단 `AI 활용`/`AI-assisted` 배지 · AI 고지 하단 캡션 1회 · 모바일 축소 시트 2장(360px/180px) 첨부.
- **E. 마야 08:18:56 지적 반영**: 07 휘어있으면 수평 문구 삭제·서비스 위치/수동 조작 금지/얼음 녹인 뒤 점검·b07-1·b07-2 교체 / 08 AAD 유형별 컨디셔너·마스크 제품별 주기·영문 제목 54자 / 09 강릉 21:00–00:30·포항시 공문 원문·b09-1 울타리 전망대·예보 기준 시각 / 10 생고기 세척 제거·냉장 침지·교차오염·USDA 온도 vs 식감·2시간 냉장·165°F 재가열·FAQ/표/체크리스트 일치 / 11 하루 3분 자체 예시(180초 합산)·자동점검→자가 점검·도입부 신경 증상 진료·b11-2 문틀 동작 — 전부 반영.
- **F. 품질·검증**: `tools/blogger_gate.py` **5/5 PASS** · 표 1 · Q&A 3(10편은 Q4) · 이미지 2 · 내부링크 2 · 공식 출처 · 해요체/영문 정보형 · 이모지·상투어·제휴 0 · FAQPage JSON-LD · 개인정보처리방침 링크 · GitHub Pages HTTP 200·새 SHA 일치 확인.
