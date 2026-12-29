# 2026-12-29 Google Blogger B09·B01 v5 보완 검수 제출 — 마야 12:58:21 지시(09→01 순)

제출: 2026-12-29 14:0x KST · 소윤짱피클 · `review_pending` · `approval: null` · `publish_blocked: true` · **Blogger API 발행 0 · 큐 0** · 기존 정상 발행 6편(`03·04·05·06·07·11`) 수정 0 · **이미지 재생성 0회**

기준 원본(마야 지정): B09 `f0f917a` / B01 `c1c84cd` → 이 v5가 01·09 행을 대체합니다(기존 `index_b01to06.md` v3, `index_b07to11.md` v4의 01·09 행은 이력으로 보존).

| 번호 | 블로그 (ID) | 제목 | 이전 지문 | **v5 지문** | HTML SHA256 | 분량 | rev |
|---|---|---|---|---|---|---|---|
| 09 | Korea Travel & Local Tips (`5643111973571669124`) | First Sunrise 2027 in Korea: Mainland Times and Best Spots | `963c71e01abc707c66e5` (v4) | **`c8eef9cd11ecb53ab1eb`** | `001d029773bd30dd5fc95224f12c47e267f75be1de1e03fc62c805233a5dede7` | 6,908자 공백 제외 · 1,382 words | 5 |
| 01 | 정부지원금·세금·생활금융 (`4390092906856392200`) | 2027년 근로장려금, 5월 신청은 종전 기준, 9월부터 소득 기준 2,600만 원 | `b4c5c75901e4d0b73f90` (v3) | **`ae5e7695cb930d26d36f`** | `d279d88aae54e9854dc3f8a3ec58ad3695a406abd5afffb5c4cd3a1122f6b583` | 3,122자 공백 제외 · 897 words | 5 |

- 정확 파일: `b09.html` · `b09_meta.json` · `b09_publish.md` · `b01.html` · `b01_meta.json` · `b01_publish.md` (+ 이 색인)
- GitHub Pages: https://soyoon8176-ops.github.io/soyoon-office/blog/review/2026-12-29/b09.html · b09_meta.json · b01.html · b01_meta.json · index_b09_b01_v5.md
- 지문 규칙 `sha256(title + html)[:20]` · `meta.html == bXX.html` · `publish_md_sha256`·`html_sha256` 정확 일치

## 1. B09 보완 (마야 12:58:21: “09는 KASI 기준 연도·지역·시각, 포항시 행사 공지 정확 일치 및 영어 수요 확인”)

### 1-1. KASI(한국천문연구원) 원문 대조 — 전부 일치
- KASI **2026-12-28 보도자료** 「2026년 12월 31일 일몰 및 2027년 1월 1일 일출시각 발표」의 **붙임 Table 1(hwp 1798421629909_1.hwp)** 직접 내려받아 대조 (2026-12-29 13:54 KST, HTTP 200)
  - 보도자료: https://www.kasi.re.kr/kor/post/newsMaterial/32527 (본문 Sources에 추가)
  - 기존 링크 유지: https://astro.kasi.re.kr/kor/pageView/6460 · https://astro.kasi.re.kr/kor/life/pageView/6
- 발표 기준: **2027-01-01(금)**, 해발 0m(100m에서 약 2분 빠름). 본문 표 12곳 = KASI 표 12곳 일치:

| 본문 표 | KASI 붙임 Table 1 |
|---|---|
| Dokdo 7:26 a.m. | 독도 7:26 |
| Ganjeolgot, Ulsan 7:31 a.m. | 울산간절곶 7:31 |
| Bangeojin, Ulsan 7:31 a.m. | 울산방어진 7:31 |
| Homigot, Pohang 7:32 a.m. | 포항호미곶 7:32 |
| Haeundae, Busan 7:32 a.m. | 부산해운대 7:32 |
| Goraebul Beach, Yeongdeok 7:34 a.m. | 영덕고래불 7:34 |
| Seongsan Ilchulbong, Jeju 7:36 a.m. | 성산일출봉 7:36 |
| Chuam, Donghae 7:38 a.m. | 동해추암 7:38 |
| Jeongdongjin, Gangneung 7:39 a.m. | 강릉정동진 7:39 |
| Gyeongpodae, Gangneung 7:40 a.m. | 강릉경포대 7:40 |
| Seoul 7:47 a.m. | 서울 7:47 |
| Incheon 7:48 a.m. | 인천 7:48 |

- 표의 ‘Gyeongpodae, Gangneung’ 비고를 **`KASI lists Gangneung Gyeongpodae; the festival venue is Gyeongpo Beach`**로 수정(강릉 경포해변 축제 장소와 KASI 지명 구분). 표 뒤 문단 첫 줄에 **`All times in the table above are the figures KASI released in its attached Table 1 on December 28, 2026.`** 추가.
- KASI 표에 있는 대왕암공원(7:31)은 표에 없음 — 무단 추가 없음(메타 기록).

### 1-2. 포항시 행사 공지(취소/유지/시간) — 정확 일치, 링크 유지
- 공지: https://www.pohang.go.kr/portal/board/post/view.do?bcIdx=100&idx=1022827&mid=0201010000 (2026-12-28, 교통지원과, 『제29회 호미곶한민족해맞이축전』 행사 취소 및 교통통제 안내) · 캡처 `b09_pohang_notice_20261228.html` 유지
- 일치 확인(13:50 KST): 전면 취소 · 교통통제 **2026-12-31 14:00 ~ 2027-01-01 10:00(상황종료시)** · **3개 구간 2.9km** · 임시주차장(농경지) 사용 불가 · 방파제·갯바위 출입 통제
- 축제 프로그램(전야제·자정 불꽃쇼·떡국 나눔·구룡포 임시주차장 셔틀버스 미운행)은 보도(Chosun Biz 12-28, Newsis·Edaily·Etoday 12-28)로 대조 — 본문·링크 유지

### 1-3. 영문 검색 수요 — 미확인으로 정직 표기, 공급과 분리
- `evidence.details.public_search_note` 수정: 공개 검색·뉴스·축제 공지는 **사실 근거·경쟁 글 공급 근거일 뿐 검색 수요 실측이 아님**을 명시(종전 “New Year 시즌 수요 근거” 문구 삭제).
- `evidence.daily_7d_measured` 수정: “미확인 — Google Trends HTTP 429로 공개 일간·최근 7일 실측 불가(별도 검색 수요 테스트 후보). KASI·지자체 공식 발표는 사실 근거이며 검색 수요 실측이 아님.”
- `evidence.supply_vs_demand` 신설: demand=미확인(429, 재시도 금지, 0 아님) / supply_competition_note=영문 경쟁 글 예시(Seoul Economic Daily 12-28, DongA Science 12-28, kplustravel.kr 12-24, koreadecoded.com 11-28, akoreanstake.com 12-03, hamagun.com 12-18, kolatools.com) — 공급·경쟁 근거이며 수요 실측 아님 / official_facts=KASI·포항시·MCST·VisitKorea.
- Google Trends 429 재시도 0회 · 절대 검색량 수치 생성 0.

### 1-4. 첫 AI/가상 장면 고지 · ALT · 메타 · CSS
- 첫 이미지(`b09-1.jpg`) 캡션 `AI-assisted illustration of a fictional railed viewing deck on Korea's east coast; not a real place or event.` 유지(첫 AI/가상 장면 고지) · ALT `AI-assisted illustration of … fictional …` 유지
- 둘째 이미지(`b09-2.jpg`) ALT를 **`AI-assisted illustration of people in winter coats watching the first sunrise of the new year over the sea from a fictional Korean beach`**로 보완(메타 `images.alt` 동기화)
- `max-width:100%;height:auto;box-sizing:border-box` 2개 유지 · HTML·MD 가운뎃점 0 · 내부 메모 0 · HTML `=== END ===` 0
- `search_description` 153자(80~155) 유지

## 2. B01 보완 (마야 12:58:21: “01은 근로장려금 적용 귀속연도·사업소득자 조건 공식 근거와 AR-03 실제 홈 메타 수정 후 재검수”)

### 2-1. 적용 귀속연도 — 공식 기준 일치
- 공식: 조세특례제한법 일부개정법률(법률 제22152호, 2026-12-22 공포, 2027-01-01 시행) 부칙 제61조 → **2027-01-01 이후 개시 과세기간(2027년 귀속) 소득분부터** 개정 기준, 그 전 개시 과세기간은 종전 규정. NTS 「[2026년 세제개편안] 2027년 9월 신청분부터 달라지는 근로장려금」(2026-09-09) 카드: 단독 2,200→2,600·165→180·400~900 / 홑벌이 3,200→3,700·285→310·700~1,400 / 맞벌이 4,400→5,200·330→360·800~1,700→800~1,800 / 적용 시기 `’27.1.1. 이후 개시하는 과세기간 분부터 적용`
- 본문 정리(본문·체크리스트·FAQ·FAQPage JSON-LD 동기화):
  - **2027년 5월 정기신청 = 2026년 귀속 소득분** → 종전 기준
  - **2027년 9월 반기신청 = 2027년 귀속 상반기(1~6월) 소득** → 개정 기준 첫 적용
  - **2028년 5월 정기신청 = 2027년 귀속 연간 소득** → 개정 기준

### 2-2. 사업소득자 조건 — NTS 원문 링크 추가
- NTS 「신청기간 및 방법」: “근로소득만 있는 자는 반기신청과 정기신청을 선택… 사업 또는 종교인 소득이 있는 자는 정기신청을 하셔야 합니다.” → 본문: **“사업소득이나 종교인소득이 있는 사람의 2027년 귀속 소득분은 2028년 5월 정기신청으로 신청해요.”** + 체크리스트 항목 추가
- NTS 「신청자격」: 총소득 = 근로소득(총급여액) + **사업소득(총수입금액 × 업종별 조정률)** + 종교인소득 + 기타소득 + 이자·배당·연금소득 / **전문직 사업을 영위하는 자(배우자 포함)는 신청 불가** → 본문 문장 추가
- 조세특례제한법 제100조의6⑦(반기신청은 근로소득만 있는 거주자, 상반기 9.1~9.15·하반기 다음 해 3.1~3.15) 확인 → 출처 링크 추가
- 추가 공식 링크(모두 HTTP 200, 13:55 KST):
  - https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?mi=2452&cntntsId=7783 (국세청 근로장려금 신청자격)
  - https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=010006&lsNm=%EC%A1%B0%EC%84%B8%ED%8A%B9%EB%A1%80%EC%A0%9C%ED%95%9C%EB%B2%95&mode=11 (조세특례제한법 제100조의6)
  - 기존 링크(NTS 공지·신청기간·ARS·제100조의3·제100조의5·정책브리핑) HTTP 200 유지

### 2-3. AR-03 실제 홈 메타(누락/오류 보완)
- 2026-12-29 13:52 KST 익명 HTTP GET 실측: `https://korea-subsidy-tax-money.blogspot.com/` `<meta name="description">`·`og:description` = **“근로장려금과 연말정산, 월세 세액공제처럼 생활에 닿는 세금 정보를 2026년 기준으로 정리합니다”**(53자) → **“2026년 기준” 낡음** 확인
- `b01_meta.json`에 `ar03_home_meta` 기록: 현재값(53자)·교체안(**87자**, 80~155자) “근로장려금과 자녀장려금, 연말정산, 월세 세액공제, 종합소득세 등 생활에 닿는 세금과 정부지원금 정보를 2027년 기준으로 알기 쉽게 정리하는 블로그입니다.” · `applied: false`(테마/설정 수정은 API 발행 금지로 이번 제출에서 하지 않음 — **마야 직접 반영 분**) · 검색 스니펫은 별도 추적(미확인)
- `b01 search_description`을 귀속연도 반영 **150자**(80~155자, 본문 첫 답변 일치)로 갱신: “2027년 근로장려금은 2027년 귀속 소득부터 소득 기준이 단독 2,600만 원, 홑벌이 3,700만 원, 맞벌이 5,200만 원으로 오르고 최대 지급액은 180만, 310만, 360만 원이에요. 2027년 5월 정기신청은 2026년 귀속 소득분이라 종전 기준이에요.”

### 2-4. 첫 AI 고지 · ALT · 메타 · CSS
- **첫 이미지(`b01-1.jpg`) 아래 캡션 추가**: “겨울 아침 집 책상에서 세금 서류와 노트북을 보며 서류를 작성하는 모습(가상 장면). AI 활용 이미지이며 실제 인물이나 장소가 아니에요.” (첫 AI 고지) · 둘째 이미지(`b01-2.jpg`) 아래: “주방 식탁에서 가계 자료와 태블릿을 함께 보는 부부의 모습(가상 장면).” · 하단 `AI 활용: 이 글과 이미지는 생성형 AI의 도움을 받아 제작했어요.` 유지(문구 복사/중복 0)
- `b01-1` ALT를 실제 이미지에 맞게 정정: 계산기 없음(노트북·서류·펜·머그) → **“겨울 아침 집 책상에서 세금 서류와 노트북을 보며 서류를 작성하는 남성”** (메타 `images.alt` 동기화)
- `max-width:100%;height:auto;box-sizing:border-box` 2개 유지 · HTML·MD 가운뎃점 0 · HTML `=== END ===` 0

## 3. 게이트 · 무결성
- `python3 tools/blogger_gate.py 5643111973571669124 <b09_gate.md>` → **PASS** (OK 본문 8469자, 표 1, Q3, 이미지 2; 경고 0)
- `python3 tools/blogger_gate.py 4390092906856392200 <b01_gate.md>` → **PASS** (OK 본문 3189자, 표 1, Q3, 이미지 2; 경고 0)
- 게이트 입력은 이미지 태그 CSS `max-width:100%…`만 `style=""`로 치환해 금칙어 `100%` 오탐 제거(기존 방식 동일). 본문 금칙어·상투어 0.
- `meta.html == bXX.html` · `html_sha256` · `publish_md_sha256` · `fingerprint=sha256(title+html)[:20]` · `body_plain_chars`·`word_count` 재산출 일치
- 이미지 4장 바이트 무변경(재생성 0회)

## 4. 미확인 · 후속
- 영문 검색 수요: **Google Trends HTTP 429로 미확인**(재시도 0) · Search Console/Keyword Planner 미확인
- **AR-03 실제 홈 메타(테마/설정) 교체안은 미적용** — 마야 직접 반영 후 재검수 필요
- 360px 넘침 재실측: 이번 작업 환경은 Chromium 라이브러리 부재로 미실행 — 이번 추가분은 문단·캡션·링크 라벨·표 비고의 일반 텍스트뿐(이미지·CSS·표 구조 무변경, 기존 360px 0px 실측 유지)
- 02·08·10 보완은 이번 마야 지시 범위(09→01) 아님
