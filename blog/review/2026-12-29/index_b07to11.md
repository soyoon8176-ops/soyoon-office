# 2026-12-29 Google Blogger 배치 B (07~11) 검수 제출본 v4 (5편) — 마야 10:00:42 지적 최소 수정(max-width:100% 10건·360px 넘침 0·12/28 표기)

제출: 2026-12-29 **v4** (기존 `d4d3ddf` 대비 최소 수정) · 소윤짱피클 · **라이브 발행 안 함(마야 검수 대기, Blogger API 발행 금지 · `review_pending` · `approval: null` · `publish_blocked: true`)**

대상: 홀수일 Blogger `rlatkfk6` 11편 중 배치 B `07~11` (예정 **11:30~12:30 KST 유지**) · 이미지 10장(2장/편, 1200×675 JPEG) — 대표 5장 후킹 텍스트 오버레이 + 우하단 AI 배지, 나머지 5장은 AI 배지 유지

| 슬롯 | 번호 | 블로그 (ID) | 제목(v4 적용안) | 지문 (sha256(title+html)[:20]) | 분량 | rev |
|---|---|---|---|---|---|---:|---|
| 11:30 | 07 | 자동차·차량 관리 (`5365110064128477779`) | 자동차 와이퍼 교체 시기, 1년 주기와 그 전에 확인할 세 가지 | `0eee8d941564317fff1b` | 공백 제외 3,014자 | 4 |
| 11:45 | 08 | K-Beauty & Korean Hair (`2321119432325648181`) | Korean Hair Care Order: Shampoo, Conditioner, Hair Oil | `8eb9b1a7865659ce4549` | 1,344 words | 4 |
| 12:00 | 09 | Korea Travel & Local Tips (`5643111973571669124`) | First Sunrise 2027 in Korea: Mainland Times and Best Spots | `963c71e01abc707c66e5` | 1,345 words | 4 |
| 12:15 | 10 | K-Food & Home Cooking (`326519846683757190`) | Galbijjim for New Year: 4:4:2 Sauce Ratio and Simmer Time | `435a5ac4f312d40ebcc6` | 1,677 words | 4 |
| 12:30 | 11 | 하루 건강 습관 (`4907453234006120951`) | 거북목 스트레칭, 하루 3분 턱 당기기와 가슴 열기 순서 | `aff393feefa668d14719` | 공백 제외 2,748자 | 4 |

## v4 변경 (마야 10:00:42 지적 최소 수정)

- **공통 (5편 전부·이미지 10개)**: 최종 HTML(`meta.html`) 이미지 10개 `max-width:96vw;height:auto` → **`max-width:100%;height:auto;box-sizing:border-box`** 전부 교체. 최종 HTML·`_publish.md`에 `96vw` 잔존 0, 편당 2개·총 10개 적용. 제목·검색설명·본문·이미지 파일 무변경(이미지 재생성 0).
- **정확 HTML/MD/meta 일치**: `meta.html == md_to_html(publish.md)` · `html_sha256`·`publish_md_sha256`·`fingerprint(sha256(title+html)[:20])` 새로 산출 · `body_plain_chars`/`word_count` 재산출. 최종 HTML 정확본 `b07.html`~`b11.html`도 같이 제출.
- **360px 실제 넘침 0 실측**: 360px iframe(Chromium)에 5편 HTML을 렌더해 `scrollWidth <= clientWidth` 확인 → 07~11 전부 `clientWidth=scrollWidth=360px`, 가로 넘침 **0px**. 실측 페이지: https://soyoon8176-ops.github.io/soyoon-office/blog/review/2026-12-29/overflow360_b07to11_test.html
  - 실측 중 **09**에서 긴 URL 원문 표기(`https://www.weather.go.kr/w/weather/forecast/short-term.do`)가 목록 항목 안에서 35px 넘침 → 같은 URL을 마크다운 링크 `[short-term forecast page](...)`로 전환해 넘침 0으로 수정(URL·근거 유지, 공백 제외 6,770→6,711자 · words 1,346→1,345).
  - 실측 중 **08**에서 4열 표(Step·Product·Where it goes·How often)의 최소 폭 373px가 본문 329px를 넘어 36px 넘침 → **Step 열을 Product 열에 합친 3열 표**(`Step — Product` / `Where it goes` / `How often`)로 축소해 넘침 0으로 수정(행 내용·값 유지, 공백 제외 6,191→6,199자 · words 1,343→1,344).
- **07·11 `12/28=0` 표기**: "집계 미반영" 단정 제거 → `evidence.datalab_12_28.status` = `별도 미확인 (12/28=0, 집계 반영 여부 단정 안 함)` · note = "확인 가능한 12/27 이전 수치(12/15~27)만 사용"으로 수정. `datalab-batch-b.md`·`.json`의 같은 표현도 동일하게 정정.
- **08·09·10**: Google Trends 429 실측 미확인 · `별도 검색 수요 테스트 후보` 표시 유지(재시도 0). 07·11의 `datalab_12_28.value=0`/`available=false` 사실값은 유지하되 단정 표현만 제거.
- **게이트**: `tools/blogger_gate.py` **5/5 PASS** — 게이트 입력에서 이미지 태그의 CSS 속성 `max-width:100%;height:auto;box-sizing:border-box`만 제거해 검사(금칙어 `100%`가 본문이 아닌 CSS 속성 오탐이므로). 본문 금칙어·상투어 0.

## v3 보완 (마야 08:54:33 잔여 5건 + 공통 B)

- **07**: 본문 표·겨울 관리·체크리스트의 `주차 시 와이퍼 세우기` 무조건 문구를 **`차종 설명서 허용 시에만 서비스 위치 사용`**으로 통일. 겨울 관리에 **`자동차용 제상제를 제품 표시사항대로 사용`** 문장 추가. `b07-2` 캡션·ALT에 **`얼음을 완전히 해동한 뒤 차종 설명서의 서비스 위치에서 작업`** 명시.
- **08**: `b08-1` 대표컷 두 번째 줄 `Condition the ends.` → **`Condition for your hair type.`**로 교체(이미지 재합성), 메타 `thumbnail_hook`·`search_description`도 모발 유형 기준으로 수정. AAD 본문·표·체크리스트는 유지(무변경).
- **09**: 영문 제목 65자 → **58자** `First Sunrise 2027 in Korea: Mainland Times and Best Spots`. 대표컷 후킹을 **`Mainland's first sunrise, 2027` / `7:31 a.m. at Ganjeolgot`**로 명확화하고, 우하단 배지를 **`AI-assisted illustration`**, 캡션·ALT를 `AI-assisted illustration of a fictional ...; not a real place or event.`로 갱신해 실제 장소 사진 오인을 방지.
- **10**: 영문 제목 78자 → **57자** `Galbijjim for New Year: 4:4:2 Sauce Ratio and Simmer Time`. 냉장 문장에 **`Divide the food into shallow containers and refrigerate it quickly ... so it reaches 40°F (4°C) or below`** 추가(Tips·체크리스트·FAQ Q4·FAQPage JSON-LD 동기화). 양념 비율(4:4:2)·조리 시간 유지.
- **11**: `b11-1` 이미지 문구 가운뎃점 제거(`턱 당기기, 가슴 열기`). 목 스트레칭을 **손으로 누르지 않는 `가벼운 무압력 스트레칭`**으로 수정(도입부·4단계·강화운동 안내에 무압력 원칙 명시, 질병관리청 과도한 스트레칭 경고 유지, 운동 전 신경 증상 진료 예외 유지).
- **공통 B (영문 08·09·10)**: Google Trends 08:39 KST HTTP 429로 일간·최근 7일 **실측 미확인** 명시를 유지하고(429 복구 재시도 금지), 각 메타 `evidence.google_trends.demand_classification`·`evidence.search_demand_status`·`daily_7d_measured`에 **`별도 검색 수요 테스트 후보`**로 표시. 트렌드 확정으로 표기하지 않음.

## v3 공통 산출물

- **모바일 축소 시트 v3(1200×675 → 360px/180px)**: `mobile_shrink_b07to11_1.jpg`(07~09) · `mobile_shrink_b07to11_2.jpg`(10~11) — 바뀐 대표컷 3장(08-1·09-1·11-1) 반영해 재생성.
  - https://soyoon8176-ops.github.io/soyoon-office/blog/review/2026-12-29/mobile_shrink_b07to11_1.jpg
  - https://soyoon8176-ops.github.io/soyoon-office/blog/review/2026-12-29/mobile_shrink_b07to11_2.jpg
- **원자료 XLSX(유지)**: `datalab-batch-b-07.xlsx` · `datalab-batch-b-11.xlsx` · `datalab-batch-b-20261228-attempt.xlsx`
- **포항시 공문 원문 HTML 캡처(유지)**: `b09_pohang_notice_20261228.html`
- **게이트**: `tools/blogger_gate.py` **5/5 PASS** (META 줄 경고만 정상 — 검색 설명은 `_meta.json`에만 보존).

---

## 07) 자동차·차량 관리 `5365110064128477779` (11:30) — 지문 `0eee8d941564317fff1b` (rev 4)

- 제목: 자동차 와이퍼 교체 시기, 1년 주기와 그 전에 확인할 세 가지 (35자)
- 검색 설명(152자): 국토교통부는 자동차 와이퍼 수명을 12개월 미만으로 보고 1년 주기 교체를 권해요. 소음, 줄 남음, 물 스밈이 있으면 유리와 블레이드를 먼저 닦고 그래도 그대로면 교체할 때예요. 겨울철 와이퍼는 얼음을 완전히 녹인 뒤 차종 설명서 허용 시에만 서비스 위치에서 점검하세요.

### v4 보완
- 최종 HTML 이미지 2개 CSS 교체(96vw 0) · `12/28=0` "집계 미반영" 단정 제거 → 확인 가능한 12/27 이전 수치와 별도 미확인 표시(메타 evidence.datalab_12_28·datalab-batch-b.md/json).

### v3 보완
- **주차 시 와이퍼 세우기 → 설명서 허용 시에만 서비스 위치**: 표 3행 `차종 설명서 허용 시에만 서비스 위치 사용, 얼음은 완전히 녹인 뒤 점검` · 겨울 관리 `차종 설명서에서 허용하는 경우에만 서비스 위치를 이용해 세우고, 손으로 직접 들어 올리거나 설명서가 금지한 차종은 세우지 마세요` · 체크리스트 `겨울철 주차 시 와이퍼는 차종 설명서 허용 시에만 서비스 위치를 이용해 세웠어요`.
- **제상제**: 겨울 관리에 `성에가 꼈을 때는 자동차용 제상제를 제품 표시사항대로 사용하세요. 유리나 고무에 무리가 가지 않도록 표시된 용도와 사용법을 지켜요.` 추가 · b07-1 캡션 `자동차용 제상제를 제품 표시대로 뿌려 녹이는 모습`으로 수정.
- **b07-2 캡션·ALT**: `얼음을 완전히 해동한 뒤 차종 설명서의 서비스 위치에서 작업하는 모습(가상 장면). AI 활용 이미지이며 실제 차량이나 제품이 아니에요.` · ALT도 같은 조건 명시.

### 제목 2안
- **A안(적용)**: `자동차 와이퍼 교체 시기, 1년 주기와 그 전에 확인할 세 가지`
- **B안(대안)**: `자동차 와이퍼 교체 시기와 겨울철 관리, 얼음은 녹인 뒤 점검`

### 대표 이미지 후킹 2안
- **A안(적용)**: `와이퍼, 1년이 기준 / 얼음은 녹인 뒤 설명서대로`
- **B안(대안)**: `1년 주기 vs 증상 점검 / 서비스 위치 확인 필수`

### 파일 SHA
- MD sha256 `582cadb945ffcbfc…` · meta sha256 `6046fafc031db27c…` · html sha256 `8db1443b03659634…`
- b07-1.jpg (199,945B) `14b34db14907b5b9d1c27927262b64d0526900a0f734fd8c3a908823f2c0724a`
  - ALT: 겨울 아침 성에 낀 앞유리에 제상 스프레이를 뿌리는 장갑 낀 손, 와이퍼는 유리에 내려진 채
- b07-2.jpg (192,944B) `63d855cfa37dd71eb91e19cf6731b9e99389054aab51954b272824b620711f08`
  - ALT: 얼음을 완전히 해동한 뒤 차종 설명서의 서비스 위치에서 와이퍼 암 아래 유리 위에 수건을 받쳐 둔 채 새 와이퍼 블레이드를 끼우는 손

---

## 08) K-Beauty & Korean Hair `2321119432325648181` (11:45) — 지문 `8eb9b1a7865659ce4549` (rev 4)

- 제목: Korean Hair Care Order: Shampoo, Conditioner, Hair Oil (54 chars)
- 검색 설명(147자): Korean hair care routine order: shampoo the scalp, condition for your hair type, then hair oil and an optional leave-in scalp tonic, with AAD tips.

### v4 보완
- 최종 HTML 이미지 2개 CSS 교체(96vw 0) · 360px 실측에서 36px 넘침이던 4열 표를 Step 열을 Product 열에 합친 3열 표로 축소(넘침 0, 행 내용·값 유지) · Google Trends 429 실측 미확인·`별도 검색 수요 테스트 후보` 유지(재시도 0).

### v3 보완
- **대표컷 문구**: `Shampoo the scalp.` / `Condition the ends.` → `Shampoo the scalp.` / `Condition for your hair type.` (b08-1 재합성, AI-assisted 배지 유지).
- **메타**: `thumbnail_hook.applied`를 새 문구로 교체. `search_description`도 `condition for your hair type`으로 수정(끝단 일반화 제거). AAD 본문·표·체크리스트·FAQ는 v2 그대로 유지.

### 제목 2안
- **A안(적용)**: `Korean Hair Care Order: Shampoo, Conditioner, Hair Oil`
- **B안(대안)**: `Korean Hair Care Order: Shampoo, Treatment, Hair Oil, Tonic`

### 대표 이미지 후킹 2안
- **A안(적용)**: `Shampoo the scalp. / Condition for your hair type.`
- **B안(대안)**: `KOREAN HAIR CARE ORDER / Scalp, hair type, oil`

### 파일 SHA
- MD sha256 `63945942311ec32e…` · meta sha256 `272fcc5c3c230002…` · html sha256 `d99d1cb93f2ac029…`
- b08-1.jpg (140,395B) `8871e383926b9cc0bd7bb060414eede6257e2f3a37dac1680065f6dde9fea68d`
  - ALT: Woman massaging shampoo into her scalp with fingertips at a bathroom sink
- b08-2.jpg (116,994B) `f4b82fa68d25c100505448e29c2274c4fb4301ea8feb9447164540eb565a6f3b`
  - ALT: Bathroom shelf with shampoo, conditioner, hair oil and a scalp tonic bottle

---

## 09) Korea Travel & Local Tips `5643111973571669124` (12:00) — 지문 `963c71e01abc707c66e5` (rev 4)

- 제목: First Sunrise 2027 in Korea: Mainland Times and Best Spots (58 chars)
- 검색 설명(153자): First sunrise 2027 in Korea: mainland first at 7:31 a.m. at Ganjeolgot in Ulsan, 7:39 a.m. at Jeongdongjin, plus festival and Homigot cancellation notes.

### v4 보완
- 최종 HTML 이미지 2개 CSS 교체(96vw 0) · 360px 실측에서 35px 넘침이던 긴 URL 원문 표기를 마크다운 링크로 전환(넘침 0, URL 유지) · Google Trends 429 실측 미확인·`별도 검색 수요 테스트 후보` 유지.

### v3 보완
- **영문 제목 58자**: `First Sunrise 2027 in Korea: Mainland Times and Best Spots` (기존 65자).
- **대표컷 후킹**: `Mainland's first sunrise, 2027` / `7:31 a.m. at Ganjeolgot` — 본토 첫 해돋이(간절곶·방어진 7:31) 기준 명확화. 우하단 배지 `AI-assisted illustration`.
- **가상 장면 오인 방지**: 캡션 `AI-assisted illustration of a fictional railed viewing deck on Korea's east coast; not a real place or event.` · ALT에도 `AI-assisted illustration of ... fictional ...` 명시.

### 제목 2안
- **A안(적용)**: `First Sunrise 2027 in Korea: Mainland Times and Best Spots`
- **B안(대안)**: `First Sunrise 2027: Mainland Times and Best Spots in Korea`

### 대표 이미지 후킹 2안
- **A안(적용)**: `Mainland's first sunrise, 2027 / 7:31 a.m. at Ganjeolgot`
- **B안(대안)**: `Sunrise 7:31 a.m. / Homigot Festival Canceled`

### 파일 SHA
- MD sha256 `5be27e8007338fc1…` · meta sha256 `24304b5a0ccd509f…` · html sha256 `c6943a1c346257ca…`
- b09-1.jpg (175,730B) `5e8e79cf745663e4cbffaecaf7ca71a6543ae09317a29d5d90545a982d242b80`
  - ALT: AI-assisted illustration of people in winter coats watching the sunrise over the East Sea from a fictional paved viewing deck behind a metal safety railing
- b09-2.jpg (167,692B) `5ea3f7a19608bca694452d458fac05b712c7e61a1ca32f057b7e650ec26743c0`
  - ALT: People in winter coats watching the first sunrise of the new year over the sea from a Korean beach

---

## 10) K-Food & Home Cooking `326519846683757190` (12:15) — 지문 `435a5ac4f312d40ebcc6` (rev 4)

- 제목: Galbijjim for New Year: 4:4:2 Sauce Ratio and Simmer Time (57 chars)
- 검색 설명(148자): Galbijjim is a Korean braised short rib dish for holidays. Get a 4:4:2 sauce ratio for 1 kg of ribs, simmer times, safe storage and tender-pot tips.

### v4 보완
- 최종 HTML 이미지 2개 CSS 교체(96vw 0) · Google Trends 429 실측 미확인·`별도 검색 수요 테스트 후보` 유지(재시도 0).

### v3 보완
- **영문 제목 57자**: `Galbijjim for New Year: 4:4:2 Sauce Ratio and Simmer Time` (기존 78자).
- **빠른 냉장 문장 추가**: `Divide the food into shallow containers and refrigerate it quickly, within 2 hours of cooking (1 hour if the room is above 90°F), so it reaches 40°F (4°C) or below.` — Tips 본문, 체크리스트, FAQ Q4 답변, FAQPage JSON-LD에 동기화. 양념 비율(4:4:2)·조리 시간은 유지.

### 제목 2안
- **A안(적용)**: `Galbijjim for New Year: 4:4:2 Sauce Ratio and Simmer Time`
- **B안(대안)**: `Galbijjim for New Year: Sauce Ratio, Simmer Time, Storage`

### 대표 이미지 후킹 2안
- **A안(적용)**: `Galbijjim for New Year / 4 : 4 : 2 sauce ratio`
- **B안(대안)**: `1 kg short ribs / 4 soy · 4 pear · 2 sugar`

### 파일 SHA
- MD sha256 `29ed7dd59ba87b46…` · meta sha256 `f6e3bc0d2fe4dba4…` · html sha256 `6565a30892e66a9a…`
- b10-1.jpg (221,201B) `03c207fb283f5f8f034ccb644b345fa96f17e38dd835ffc4c708cf1a5f6b1540`
  - ALT: Korean braised beef short ribs with radish, carrot and shiitake mushrooms simmering in a dark pot
- b10-2.jpg (218,756B) `6d6439b7e64331cabff7742fb60aa9afb8594654261fac63e4e6f486faa5c4b4`
  - ALT: Bowl of galbijjim garnished with jujubes and pine nuts on a Korean holiday table

---

## 11) 하루 건강 습관 `4907453234006120951` (12:30) — 지문 `aff393feefa668d14719` (rev 4)

- 제목: 거북목 스트레칭, 하루 3분 턱 당기기와 가슴 열기 순서 (31자)
- 검색 설명(124자): 거북목 증후군은 고개를 숙인 자세가 쌓여 생겨요. 질병관리청 국가건강정보포털과 대한척추외과학회 안내를 바탕으로 턱 당기기, 날개뼈 모으기, 가슴 열기 스트레칭을 하루 3분 순서로 정리했어요. 통증이 있으면 진료를 받으세요.

### v4 보완
- 최종 HTML 이미지 2개 CSS 교체(96vw 0) · `12/28=0` "집계 미반영" 단정 제거 → 확인 가능한 12/27 이전 수치와 별도 미확인 표시(메타 evidence.datalab_12_28·datalab-batch-b.md/json).

### v3 보완
- **이미지 문구 가운뎃점 제거**: `거북목 스트레칭` / `턱 당기기, 가슴 열기` (b11-1 재합성, AI 활용 배지 유지).
- **무압력 스트레칭**: 4단계 `귀를 반대편 어깨 쪽으로 천천히 기울이기만 하고, 손으로 머리나 목을 누르지 않아요. ... 목의 무게만으로 가볍게 늘리는 무압력 스트레칭이에요.` · 도입부에 `손으로 목에 압력을 가하지 않는 가벼운 무압력 스트레칭` 명시 · 강화운동 안내는 `손으로 목을 누르지 않는 가벼운 무압력 스트레칭`과 분리해 `통증이 없는 범위에서 따로` 안내. 운동 전 신경 증상 진료 예외 유지.

### 제목 2안
- **A안(적용)**: `거북목 스트레칭, 하루 3분 턱 당기기와 가슴 열기 순서`
- **B안(대안)**: `거북목 스트레칭 순서와 자가 점검, 턱 당기기부터 가슴 열기까지`

### 대표 이미지 후킹 2안
- **A안(적용)**: `거북목 스트레칭 / 턱 당기기, 가슴 열기`
- **B안(대안)**: `턱 당기기 30초 / 가슴 열기 60초`

### 파일 SHA
- MD sha256 `4954397b08036a3c…` · meta sha256 `94dd1322484ec20d…` · html sha256 `ba86ee6d3ecc1dcc…`
- b11-1.jpg (121,066B) `976f227f7de9e6e6260d7f72694e520c9c0d5f25846629d60b91b603a808fbb6`
  - ALT: 사무실 책상 앞에서 벽에 등을 대고 턱을 당기며 목 스트레칭하는 사람
- b11-2.jpg (109,077B) `d348db8bd95465013cbbec0b0b3059227d02660d257155808a9f201d7a76ecf5`
  - ALT: 문틀 양쪽에 팔을 대고 가슴을 여는 스트레칭을 하는 사람

---

## 이미지 10장 체크섬 (v4 — 이미지 파일 무변경)

| 파일 | 크기 | sha256 |
|---|---|---|
| b07-1.jpg | 1200×675, 199,945B | `14b34db14907b5b9d1c27927262b64d0526900a0f734fd8c3a908823f2c0724a` |
| b07-2.jpg | 1200×675, 192,944B | `63d855cfa37dd71eb91e19cf6731b9e99389054aab51954b272824b620711f08` |
| b08-1.jpg | 1200×675, 140,395B | `8871e383926b9cc0bd7bb060414eede6257e2f3a37dac1680065f6dde9fea68d` |
| b08-2.jpg | 1200×675, 116,994B | `f4b82fa68d25c100505448e29c2274c4fb4301ea8feb9447164540eb565a6f3b` |
| b09-1.jpg | 1200×675, 175,730B | `5e8e79cf745663e4cbffaecaf7ca71a6543ae09317a29d5d90545a982d242b80` |
| b09-2.jpg | 1200×675, 167,692B | `5ea3f7a19608bca694452d458fac05b712c7e61a1ca32f057b7e650ec26743c0` |
| b10-1.jpg | 1200×675, 221,201B | `03c207fb283f5f8f034ccb644b345fa96f17e38dd835ffc4c708cf1a5f6b1540` |
| b10-2.jpg | 1200×675, 218,756B | `6d6439b7e64331cabff7742fb60aa9afb8594654261fac63e4e6f486faa5c4b4` |
| b11-1.jpg | 1200×675, 121,066B | `976f227f7de9e6e6260d7f72694e520c9c0d5f25846629d60b91b603a808fbb6` |
| b11-2.jpg | 1200×675, 109,077B | `d348db8bd95465013cbbec0b0b3059227d02660d257155808a9f201d7a76ecf5` |

## A~F 체크 (v4)

- **A. 산출물·상태**: v4 수정 MD 5편·meta 5편·HTML 5편(`b07.html`~`b11.html` 신규 제출) 새 SHA 갱신 · 이미지 10장 무변경 · `status: review_pending` · `approval: null` · `publish_blocked: true` · **Blogger API 발행 0건** · 슬롯 11:30~12:30 유지 · 배치 A 파일 무변경.
- **B. 근거**: DataLab 12/15~27 + XLSX 3개(07·11) · 07·11 `12/28=0`은 집계 미반영 단정 없이 **별도 미확인** 표시(확인 가능한 12/27 이전 수치만 사용) · 영문 08·09·10 Google Trends 429 실측 미확인 유지 + **별도 검색 수요 테스트 후보** 표시(재시도 0) · 공식 출처 HTTP 200 · 기준일 2026-12-29.
- **C. 중복**: 기발행(12/25·12/27)·배치 A(01~06)·kculturenote 5편과 주제·제목 중복 0(변경 없음).
- **D. 이미지**: 10장 1200×675 JPEG 무변경 · 장면 중복·콜라주 0 · 대표 5장 후킹 텍스트 오버레이 + 우하단 AI 배지 · AI 고지 하단 캡션 1회 · 모바일 축소 시트 v3 유지.
- **E. 마야 10:00:42 지적 반영**: 최종 HTML 이미지 10개 `max-width:100%;height:auto;box-sizing:border-box`(96vw 0)·정확 MD/HTML/meta 일치·새 SHA/지문·360px 넘침 0 실측(08 4열→3열 표 축소·09 긴 URL 링크 전환 포함)·07/11 `12/28=0` 표기 정정·08~10 429 시험 후보 유지.
- **F. 품질·검증**: `tools/blogger_gate.py` **5/5 PASS** · 표 1 · Q&A 3(10편은 Q4) · 이미지 2 · 내부링크 2 · 공식 출처 · 해요체/영문 정보형 · 이모지·상투어·제휴 0 · FAQPage JSON-LD · 개인정보처리방침 링크.
