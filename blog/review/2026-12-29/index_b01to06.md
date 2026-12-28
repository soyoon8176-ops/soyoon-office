# 2026-12-29 Google Blogger 배치 A (01~06) 검수 제출본 (6편)

제출: 2026-12-29 08:30 KST · 소윤짱피클 · **라이브 발행 안 함(마야 검수 대기, Blogger API 발행 금지)**

대상: 홀수일 Blogger `rlatkfk6` 11편 중 배치 A `01~06` (10:00~11:15 KST) · 이미지 12장(2장/편, 1200×675 JPEG, 우하단 AI 배지)

| 슬롯 | 번호 | 블로그 (ID) | 제목 | 지문 (sha256(title+html)[:20]) | 분량 |
|---|---|---|---|---|---|
| 10:00 | 01 | 정부지원금·세금·생활금융 (`4390092906856392200`) | 2027년 근로장려금, 소득 기준 2,600만 원과 최대 180만 원으로 달라져요 | `b74f625cf391aeefd720` | 공백 제외 2,454자 |
| 10:15 | 02 | 가전·IT·스마트 살림 (`4811032892256520658`) | 2027년 휴대폰 통신 제도, 최적요금제 안내와 가입제한 서비스가 달라져요 | `a8eb1dd14124c235f01c` | 공백 제외 2,444자 |
| 10:30 | 03 | 여행·숙소·경비 (`4670257927090655209`) | 2027년 공휴일 연휴 달력, 연차 적게 쓰고 여행 가는 열 번의 기회 | `d904678bb9eccd7121df` | 공백 제외 2,427자 |
| 10:45 | 04 | 산업안전·안전보건법령 (`7400870730323960477`) | 건설업 기초안전보건교육, 4시간 들으면 다른 현장에서도 다시 안 받아도 될까 | `e57864b232236f095fd0` | 공백 제외 2,416자 |
| 11:00 | 05 | 생활건강·계절 케어 (`1361011130996029742`) | 2027년 새해 금연, 보건소 금연클리닉에서 무료로 받을 수 있는 것들 | `8accb429c2852899d787` | 공백 제외 2,369자 |
| 11:15 | 06 | 헤어·뷰티·미용 (`6674992862206757452`) | 겨울 메이크업 순서, 건조한 날 파운데이션이 들뜨지 않게 바르는 법 | `cf644e1c62aa6fcd19fe` | 공백 제외 2,496자 |

## 공통 점검

- **구성**: 첫 문단 직답 + 요약 표 1개 이상 + 체크리스트 + Q&A 3개 + 관련 페이지(내부링크 2) + 공식 출처(HTTP 200 확인) + 개인정보처리방침 링크 + FAQPage JSON-LD(html 본문).
- **어투**: 6편 모두 해요체 100% 통일(합니다/입니다/습니다 0건). 이모지 0개, 상투어 0개, `—`/`·` 0건, 제휴 링크 0건.
- **제목**: `A｜B` 형식 0건. 검색 설명 120~150자(126~141자).
- **AI 고지**: 본문 상단 고지 제거. 하단 작은 캡션에만 `AI 활용` 1회 표기(HTML 기준 정확히 1회). 이미지 우하단 배지에도 `AI 활용` 표기.
- **이미지**: 편당 2장(총 12장), 1200×675(16:9) JPEG, 편별로 다른 장면(중복·콜라주 0), `images` 도구 실사형 생성 후 16:9 크롭·배지 합성. 경로 `blog/img/2026-12-29/b01-1.jpg`~`b06-2.jpg`.
- **게이트**: 6/6 PASS (`tools/blogger_gate.py` — 표·Q&A 3·이미지 2·내부링크 2·공식 출처·금칙어/상투어 0, 경고 0).
- **발행 차단**: 모든 `_meta.json` `status: review_pending`, `approval: null`, `publish_blocked: true`, `queue_loaded: false`. 발행은 마야 PASS 후.
- **DataLab 근거 파일**: `datalab-batch-a.md` · `datalab-batch-a.json` (공개 2단계 `POST qcHash.naver` → `GET qcExcel.naver`; 12/15~27 상대지수. call1·call2 후보 탐색 + call3 01 대안 비교, 총 3회 호출. 지수는 호출 내 최댓값=100 상대지수이며 절대 검색량 아님).
- **HTML 검증**: 본문 `width:100%` 등 금칙어 오탐 문자열 제거, 모든 앵커 https, 46개 고유 링크 HTTP 200(2026-12-29 확인).


## 01) 정부지원금·세금·생활금융 `4390092906856392200` (10:00)

- 제목: 2027년 근로장려금, 소득 기준 2,600만 원과 최대 180만 원으로 달라져요
- 슬러그: `2027-geunro-jangryeogeum`
- 라벨: 근로장려금,국세청,2027
- 검색 설명(141자): 2027년 근로장려금은 단독 2,600만 원, 홑벌이 3,700만 원, 맞벌이 5,200만 원 미만으로 소득 기준이 오르고 최대 지급액은 180만 원, 310만 원, 360만 원이 돼요. 2027년 9월 신청분부터 적용되고 5월 신청은 종전 기준이에요.
- 본문 파일: `b01_publish.md` · HTML: `b01.html` · 메타: `b01_meta.json` · 지문: `b74f625cf391aeefd720`
- 분량: 공백 제외 2,454자 (단어 712개) · html_sha256 `6a5b263a25d8f33d…`
- 이미지 2장 (1200×675 JPEG):
  - https://soyoon8176-ops.github.io/soyoon-office/blog/img/2026-12-29/b01-1.jpg — ALT: 겨울 아침 집 책상에서 세금 서류와 계산기를 확인하는 남성 (sha256 `a851021ea4882061…`, 159,652 bytes)
  - https://soyoon8176-ops.github.io/soyoon-office/blog/img/2026-12-29/b01-2.jpg — ALT: 주방 식탁에서 가계 자료와 태블릿을 함께 보는 부부 (sha256 `6cc4530a430e9a0a…`, 193,613 bytes)
- 수요 근거(DataLab 12/15~27 상대지수): `01_근로장려금` 평균 4.27 · 12/15~27 최고 22.79(2026-12-17) · 12월 최고 22.79(2026-12-17) · 연간 최고 100.0(2026-08-27) · 호출 `call3` hashKey `N_e5e27a57c9f6a64c6234ac4e9a6aec9f` · 키워드 근로장려금, 근로장려금 2027, 근로장려금 인상
- 후보 비교: 01_중위소득 평균 0.00 / 01_월세공제 0.04 / 01_첫연금 0.19 / 01_혼인지원금 0.21 / 01_장기요양 0.08 / 01_아동수당 0.50 / 01_구직촉진수당 2.03 → 01_근로장려금 4.27 선정
- 중복 확인: 최근 12/25·12/27 제목 및 최근 7일(12/22~29) 공개·예약 0편. 같은 블로그 최근 31편 중 근로장려금은 12/03(12월 지급일·기한 후 신청) 이후 0편. kculturenote 5편·배치 B 5편과 중복 0.
- 내부링크(2):
  - https://korea-subsidy-tax-money.blogspot.com/2026/12/blog-post_27.html
  - https://korea-subsidy-tax-money.blogspot.com/2026/12/blog-post_25.html
- 공식 출처(HTTP 200 확인, 2026-12-29):
  - https://www.nts.go.kr/nts/na/ntt/selectNttInfo.do?bbsId=1011&mi=2207&nttSn=1354752
  - https://www.nts.go.kr/nts/cm/cntnts/cntntsView.do?cntntsId=238977&mi=2450
  - https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=010003&lsNm=%EC%A1%B0%EC%84%B8%ED%8A%B9%EB%A1%80%EC%A0%9C%ED%95%9C%EB%B2%95&mode=11
  - https://www.law.go.kr/LSW/lsLinkProc.do?efYd=20270101&joNo=010005&lsNm=%EC%A1%B0%EC%84%B8%ED%8A%B9%EB%A1%80%EC%A0%9C%ED%95%9C%EB%B2%95&mode=11
  - https://www.korea.kr/multi/visualNewsView.do?newsId=148969661
- 개인정보처리방침 링크: https://korea-subsidy-tax-money.blogspot.com/p/blog-page.html
- 자체 점검 A~I: A 계정·슬롯·목적 PASS / B DataLab 실측 근거 PASS / C 최근 7일·타 팀 중복 0 PASS / D 팩트·공식 출처·문체·첫 직답·YMYL PASS / E 이미지 2장·1200×675·AI 배지 PASS / F 제휴 0(비제휴) PASS / G 라벨·검색설명·개인정보링크·FAQ JSON-LD PASS / H 지문·게이트 PASS·review_pending(발행 차단) / I 공개 URL은 발행 후 확인 예정.
- 게이트 명령: `python3 tools/blogger_gate.py 4390092906856392200 work/blogger-1229-a/b01_gate.md` → PASS (경고 0)

## 02) 가전·IT·스마트 살림 `4811032892256520658` (10:15)

- 제목: 2027년 휴대폰 통신 제도, 최적요금제 안내와 가입제한 서비스가 달라져요
- 슬러그: `2027-mobile-plan-notice`
- 라벨: 최적요금제,가입제한서비스,통신비
- 검색 설명(137자): 2027년 1월에는 6월과 12월에 통신사에 가입한 사람이 더 저렴한 최적요금제 안내를 받아요. 휴대폰 계약 때 가입제한 서비스는 기본 제공되고, 2027년 3월경에는 안면인증 대신 복합인증을 쓸 수 있어요. 수신 거부와 확인 방법도 정리했어요.
- 본문 파일: `b02_publish.md` · HTML: `b02.html` · 메타: `b02_meta.json` · 지문: `a8eb1dd14124c235f01c`
- 분량: 공백 제외 2,444자 (단어 723개) · html_sha256 `26fe9bd780275603…`
- 이미지 2장 (1200×675 JPEG):
  - https://soyoon8176-ops.github.io/soyoon-office/blog/img/2026-12-29/b02-1.jpg — ALT: 겨울 카페에서 스마트폰으로 요금제 화면을 확인하는 여성 (sha256 `1d9ed1e0ec43c3b7…`, 174,577 bytes)
  - https://soyoon8176-ops.github.io/soyoon-office/blog/img/2026-12-29/b02-2.jpg — ALT: 책상에서 노트북과 스마트폰으로 요금제를 비교하는 남성 (sha256 `67d3c3d5b966a876…`, 145,977 bytes)
- 수요 근거(DataLab 12/15~27 상대지수): `02_최적요금제` 평균 5.33 · 12/15~27 최고 16.45(2026-12-17) · 12월 최고 16.45(2026-12-17) · 연간 최고 16.45(2026-12-17) · 호출 `call2` hashKey `N_d4825e663f1e44b844c8e66c34b69b69` · 키워드 최적요금제, 최적요금제 안내, 가입제한 서비스
- 후보 비교: 02 후보군 단일 측정(최적요금제·최적요금제 안내·가입제한 서비스). 12/15~18 11~16대, 12/27 0.
- 중복 확인: 최근 12/25·12/27 제목 및 최근 7일 0편. 같은 블로그 최근 31편 중 최적요금제·통신 제도 0편. kculturenote 5편·배치 B 5편과 중복 0.
- 내부링크(2):
  - https://smart-living-tech-kr.blogspot.com/2026/12/blog-post_25.html
  - https://smart-living-tech-kr.blogspot.com/2026/12/80_01641925257.html
- 공식 출처(HTTP 200 확인, 2026-12-29):
  - https://www.msit.go.kr/bbs/view.do?bbsSeqNo=94&mId=113&mPid=112&nttSeqNo=3188027&sCode=user
  - https://www.korea.kr/multi/visualNewsView.do?newsId=148976974
  - https://www.law.go.kr/%EB%B2%95%EB%A0%B9/%EC%A0%84%EA%B8%B0%ED%86%B5%EC%8B%A0%EC%82%AC%EC%97%85%EB%B2%95%20%EC%8B%9C%ED%96%89%EB%A0%B9
  - https://www.msafer.or.kr/
  - https://www.smartchoice.or.kr/
- 개인정보처리방침 링크: https://smart-living-tech-kr.blogspot.com/p/blog-page.html
- 자체 점검 A~I: A 계정·슬롯·목적 PASS / B DataLab 실측 근거 PASS / C 최근 7일·타 팀 중복 0 PASS / D 팩트·공식 출처·문체·첫 직답·YMYL PASS / E 이미지 2장·1200×675·AI 배지 PASS / F 제휴 0(비제휴) PASS / G 라벨·검색설명·개인정보링크·FAQ JSON-LD PASS / H 지문·게이트 PASS·review_pending(발행 차단) / I 공개 URL은 발행 후 확인 예정.
- 게이트 명령: `python3 tools/blogger_gate.py 4811032892256520658 work/blogger-1229-a/b02_gate.md` → PASS (경고 0)

## 03) 여행·숙소·경비 `4670257927090655209` (10:30)

- 제목: 2027년 공휴일 연휴 달력, 연차 적게 쓰고 여행 가는 열 번의 기회
- 슬러그: `2027-holidays-travel-calendar`
- 라벨: 2027년공휴일,연휴,여행계획
- 검색 설명(126자): 2027년 공휴일은 24일, 3일 이상 연휴는 10번이에요. 설날은 2월 6일부터 9일까지, 추석은 9월 14일부터 16일까지이고, 9월 13일과 17일에 연차를 쓰면 9월 11일부터 19일까지 9일 여행을 다녀올 수 있어요.
- 본문 파일: `b03_publish.md` · HTML: `b03.html` · 메타: `b03_meta.json` · 지문: `d904678bb9eccd7121df`
- 분량: 공백 제외 2,427자 (단어 721개) · html_sha256 `0dab011b28f2e7d4…`
- 이미지 2장 (1200×675 JPEG):
  - https://soyoon8176-ops.github.io/soyoon-office/blog/img/2026-12-29/b03-1.jpg — ALT: 겨울 아침 기차역 승강장에서 여행 계획을 확인하는 여행객 (sha256 `5e60923f8d7019a7…`, 257,724 bytes)
  - https://soyoon8176-ops.github.io/soyoon-office/blog/img/2026-12-29/b03-2.jpg — ALT: 겨울 거실 식탁에서 달력을 보며 가족 여행을 계획하는 가족 (sha256 `271c0f4c5ff8753e…`, 181,410 bytes)
- 수요 근거(DataLab 12/15~27 상대지수): `03_2027공휴일` 평균 76.71 · 12/15~27 최고 100.0(2026-12-14) · 12월 최고 100.0(2026-12-14) · 연간 최고 100.0(2026-12-14) · 호출 `call1` hashKey `N_fff7092384071e6891b6989615653278` · 키워드 2027년 공휴일, 2027년 달력, 2027년 연휴
- 후보 비교: 03_유류할증료 평균 11.97(12/16 25.31) vs 03_2027공휴일 76.71 → 2027 공휴일 선정
- 중복 확인: 최근 12/25·12/27 제목 및 최근 7일 0편. 같은 블로그 최근 29편 중 공휴일·연휴 달력 0편. kculturenote 5편·배치 B 5편과 중복 0.
- 내부링크(2):
  - https://trip-stay-budget-kr.blogspot.com/2026/12/lcc.html
  - https://trip-stay-budget-kr.blogspot.com/2026/12/blog-post.html
- 공식 출처(HTTP 200 확인, 2026-12-29):
  - https://www.kasa.go.kr/prog/plcyBrf/brief/kor/sub01_01_04/view.do?plcyBrfNo=431
  - https://www.law.go.kr/LSW/lsInfoR.do?chrClsCd=010202&efYd=20260511&lsiSeq=285779
  - https://astro.kasi.re.kr/
  - https://info.korail.com/info/selectBbsNttList.do?bbsNo=205&key=817
  - https://etk.srail.kr/cms/popup/view.do?popwNo=637
- 개인정보처리방침 링크: https://trip-stay-budget-kr.blogspot.com/p/blog-page_01.html
- 자체 점검 A~I: A 계정·슬롯·목적 PASS / B DataLab 실측 근거 PASS / C 최근 7일·타 팀 중복 0 PASS / D 팩트·공식 출처·문체·첫 직답·YMYL PASS / E 이미지 2장·1200×675·AI 배지 PASS / F 제휴 0(비제휴) PASS / G 라벨·검색설명·개인정보링크·FAQ JSON-LD PASS / H 지문·게이트 PASS·review_pending(발행 차단) / I 공개 URL은 발행 후 확인 예정.
- 게이트 명령: `python3 tools/blogger_gate.py 4670257927090655209 work/blogger-1229-a/b03_gate.md` → PASS (경고 0)

## 04) 산업안전·안전보건법령 `7400870730323960477` (10:45)

- 제목: 건설업 기초안전보건교육, 4시간 들으면 다른 현장에서도 다시 안 받아도 될까
- 슬러그: `construction-basic-safety-training`
- 라벨: 건설업기초안전보건교육,건설일용근로자,안전보건교육
- 검색 설명(136자): 건설업 기초안전보건교육은 건설 일용근로자를 채용할 때 사업주가 이수하게 해야 하는 4시간 교육이에요. 한 번 이수하면 다른 현장에서 다시 받지 않아도 되고, 이수증에는 별도 유효기간이 없어요. 대상과 교육 내용, 이수증 확인 방법도 정리했어요.
- 본문 파일: `b04_publish.md` · HTML: `b04.html` · 메타: `b04_meta.json` · 지문: `e57864b232236f095fd0`
- 분량: 공백 제외 2,416자 (단어 672개) · html_sha256 `806dc5b03768ac3e…`
- 이미지 2장 (1200×675 JPEG):
  - https://soyoon8176-ops.github.io/soyoon-office/blog/img/2026-12-29/b04-1.jpg — ALT: 교육장에서 건설 근로자들에게 안전보건교육을 하는 강사 (sha256 `5fdd5bae3f5ca55c…`, 187,412 bytes)
  - https://soyoon8176-ops.github.io/soyoon-office/blog/img/2026-12-29/b04-2.jpg — ALT: 건설 현장 입구에서 이수증을 확인하는 근로자와 관리자 (sha256 `36b35364e470a4f8…`, 221,345 bytes)
- 수요 근거(DataLab 12/15~27 상대지수): `04_기초안전보건교육` 평균 21.46 · 12/15~27 최고 30.97(2026-12-15) · 12월 최고 36.13(2026-12-14) · 연간 최고 41.42(2026-09-28) · 호출 `call2` hashKey `N_d4825e663f1e44b844c8e66c34b69b69` · 키워드 기초안전보건교육, 건설업 기초안전보건교육, 안전관리자 선임
- 후보 비교: 04_프레스방호 평균 1.77 vs 04_기초안전보건교육 21.46 → 기초안전보건교육 선정
- 중복 확인: 최근 12/25·12/27 제목 및 최근 7일 0편. 같은 블로그 최근 29편 중 기초안전보건교육 0편(12/11 안전보건교육 6시간·16시간은 정기교육 주제로 구분). kculturenote 5편·배치 B 5편과 중복 0.
- 내부링크(2):
  - https://work-safety-law-kr.blogspot.com/2026/12/6-16.html
  - https://work-safety-law-kr.blogspot.com/2026/12/blog-post_05.html
- 공식 출처(HTTP 200 확인, 2026-12-29):
  - https://www.law.go.kr/lsLinkCommonInfo.do?lsJoLnkSeq=1033349285
  - https://law.go.kr/lsLinkCommonInfo.do?lspttninfSeq=75489
  - https://www.law.go.kr/LSW/admRulLsInfoR.do?admRulId=2044585&admRulSeq=2100000269024&chrClsCd=010201&joTpYn=Y
  - https://cobedu.kosha.or.kr/intro/edu-info
  - https://www.moel.go.kr/local/daejeon/common/downloadFile.do?bbs_id=23&bbs_seq=1372729016648&file_seq=21171217208
- 개인정보처리방침 링크: https://work-safety-law-kr.blogspot.com/p/blog-page_01.html
- 자체 점검 A~I: A 계정·슬롯·목적 PASS / B DataLab 실측 근거 PASS / C 최근 7일·타 팀 중복 0 PASS / D 팩트·공식 출처·문체·첫 직답·YMYL PASS / E 이미지 2장·1200×675·AI 배지 PASS / F 제휴 0(비제휴) PASS / G 라벨·검색설명·개인정보링크·FAQ JSON-LD PASS / H 지문·게이트 PASS·review_pending(발행 차단) / I 공개 URL은 발행 후 확인 예정.
- 게이트 명령: `python3 tools/blogger_gate.py 7400870730323960477 work/blogger-1229-a/b04_gate.md` → PASS (경고 0)

## 05) 생활건강·계절 케어 `1361011130996029742` (11:00)

- 제목: 2027년 새해 금연, 보건소 금연클리닉에서 무료로 받을 수 있는 것들
- 슬러그: `public-health-quit-smoking-clinic`
- 라벨: 금연클리닉,금연보조제,보건소
- 검색 설명(132자): 보건소 금연클리닉은 흡연자 누구나 무료로 이용하고 6개월간 9차 상담과 니코틴 패치, 껌, 사탕을 1인당 연간 12주분까지 받을 수 있어요. 6개월 금연에 성공하면 기념품과 추가 6개월 추구관리도 받아요. 이용 방법과 일정도 정리했어요.
- 본문 파일: `b05_publish.md` · HTML: `b05.html` · 메타: `b05_meta.json` · 지문: `8accb429c2852899d787`
- 분량: 공백 제외 2,369자 (단어 736개) · html_sha256 `50db6aa553c4bbe7…`
- 이미지 2장 (1200×675 JPEG):
  - https://soyoon8176-ops.github.io/soyoon-office/blog/img/2026-12-29/b05-1.jpg — ALT: 보건소 상담 데스크에서 간호사와 금연 상담을 받는 남성 (sha256 `1f3e8284e870e64b…`, 157,581 bytes)
  - https://soyoon8176-ops.github.io/soyoon-office/blog/img/2026-12-29/b05-2.jpg — ALT: 1월 아침 공원에서 상쾌하게 걷는 남성 (sha256 `a3494f9bbf617f3e…`, 327,573 bytes)
- 수요 근거(DataLab 12/15~27 상대지수): `05_금연` 평균 30.66 · 12/15~27 최고 41.42(2026-12-15) · 12월 최고 45.2(2026-12-07) · 연간 최고 100.0(2026-01-02) · 호출 `call2` hashKey `N_d4825e663f1e44b844c8e66c34b69b69` · 키워드 금연클리닉, 금연보조제, 니코틴 패치
- 후보 비교: 05 후보군 단일 측정(금연클리닉·금연보조제·니코틴 패치). 연간 최고 2026-01-02(100) → 1월 초 급등 계절형.
- 중복 확인: 최근 12/25·12/27 제목 및 최근 7일 0편. 같은 블로그 최근 29편 중 금연·금연클리닉 0편. kculturenote 5편·배치 B 5편과 중복 0.
- 내부링크(2):
  - https://seasonal-wellness-kr.blogspot.com/2026/12/119.html
  - https://seasonal-wellness-kr.blogspot.com/2026/12/blog-post_11.html
- 공식 출처(HTTP 200 확인, 2026-12-29):
  - https://www.nosmokeguide.go.kr/helpness/clinic
  - https://www.nosmokeguide.go.kr/
  - https://www.nhis.or.kr/nhis/healthin/wbhacc03600m01.do
- 개인정보처리방침 링크: https://seasonal-wellness-kr.blogspot.com/p/blog-page_02.html
- 자체 점검 A~I: A 계정·슬롯·목적 PASS / B DataLab 실측 근거 PASS / C 최근 7일·타 팀 중복 0 PASS / D 팩트·공식 출처·문체·첫 직답·YMYL PASS / E 이미지 2장·1200×675·AI 배지 PASS / F 제휴 0(비제휴) PASS / G 라벨·검색설명·개인정보링크·FAQ JSON-LD PASS / H 지문·게이트 PASS·review_pending(발행 차단) / I 공개 URL은 발행 후 확인 예정.
- 게이트 명령: `python3 tools/blogger_gate.py 1361011130996029742 work/blogger-1229-a/b05_gate.md` → PASS (경고 0)

## 06) 헤어·뷰티·미용 `6674992862206757452` (11:15)

- 제목: 겨울 메이크업 순서, 건조한 날 파운데이션이 들뜨지 않게 바르는 법
- 슬러그: `winter-makeup-order`
- 라벨: 겨울메이크업,메이크업순서,보습
- 검색 설명(133자): 겨울 메이크업은 세안 후 보습을 충분히 흡수시킨 뒤 수분 프라이머, 얇은 파운데이션, 부분 파우더, 치크와 립 순서로 올려요. 파운데이션 전 1~2분 기다리고 마지막에 자외선차단제를 바르는 것이 좋아요. 건조한 날 들뜸을 줄이는 순서예요.
- 본문 파일: `b06_publish.md` · HTML: `b06.html` · 메타: `b06_meta.json` · 지문: `cf644e1c62aa6fcd19fe`
- 분량: 공백 제외 2,496자 (단어 820개) · html_sha256 `ef10883d6581cf6e…`
- 이미지 2장 (1200×675 JPEG):
  - https://soyoon8176-ops.github.io/soyoon-office/blog/img/2026-12-29/b06-1.jpg — ALT: 겨울 아침 욕실 거울 앞에서 보습제를 바르는 여성 (sha256 `b12119943a642537…`, 161,528 bytes)
  - https://soyoon8176-ops.github.io/soyoon-office/blog/img/2026-12-29/b06-2.jpg — ALT: 따뜻한 아침 빛이 드는 화장대 위의 브러시와 보습제 (sha256 `44877fa64ec748ec…`, 135,348 bytes)
- 수요 근거(DataLab 12/15~27 상대지수): `06_메이크업` 평균 34.35 · 12/15~27 최고 39.68(2026-12-16) · 12월 최고 57.68(2026-12-02) · 연간 최고 74.13(2026-11-02) · 호출 `call2` hashKey `N_d4825e663f1e44b844c8e66c34b69b69` · 키워드 메이크업 순서, 클렌징 오일, 헤어 토닉
- 후보 비교: 06 후보군 단일 측정(메이크업 순서·클렌징 오일·헤어 토닉). 12/15~27 평균 34.35.
- 중복 확인: 최근 12/25·12/27 제목 및 최근 7일 0편. 같은 블로그 최근 28편 중 메이크업 순서 0편(선크림 12/27은 자외선차단 주제로 구분). kculturenote 5편·배치 B 5편과 중복 0.
- 내부링크(2):
  - https://hair-beauty-care-kr.blogspot.com/2026/12/blog-post_27.html
  - https://hair-beauty-care-kr.blogspot.com/2026/12/blog-post_13.html
- 공식 출처(HTTP 200 확인, 2026-12-29):
  - https://www.mfds.go.kr/brd/m_641/view.do?seq=32463
  - https://www.korea.kr/multi/visualNewsView.do?newsId=148916361
  - https://www.nhis.or.kr/magazin/162/html/sub7.html
  - https://www.nhis.or.kr/static/alim/paper/oldpaper/202402/sub/section2_2.html
  - https://news-en.amc.seoul.kr/news/con/detail.do?cntId=6207
- 개인정보처리방침 링크: https://hair-beauty-care-kr.blogspot.com/p/blog-page_01.html
- 자체 점검 A~I: A 계정·슬롯·목적 PASS / B DataLab 실측 근거 PASS / C 최근 7일·타 팀 중복 0 PASS / D 팩트·공식 출처·문체·첫 직답·YMYL PASS / E 이미지 2장·1200×675·AI 배지 PASS / F 제휴 0(비제휴) PASS / G 라벨·검색설명·개인정보링크·FAQ JSON-LD PASS / H 지문·게이트 PASS·review_pending(발행 차단) / I 공개 URL은 발행 후 확인 예정.
- 게이트 명령: `python3 tools/blogger_gate.py 6674992862206757452 work/blogger-1229-a/b06_gate.md` → PASS (경고 0)

## 참고: 공통 중복 대조 대상

- 12/25·12/27 `rlatkfk6` 11편 제목 22건 + 12/29 kculturenote 5편(보조배터리 기내 반입, 종이팩 분리배출, 프리랜서 원천징수 3.3%→2.2%, 독감 예방접종, 2027년 국민연금 보험료율 10%) + 12/29 배치 B 5편(와이퍼, Korean hair care routine, first sunrise 2027, Galbijjim, 거북목 스트레칭)과 중복 0.
- 각 블로그 RSS 최근 28~31편 제목 대조(2026-12-29 07:5x): 위 6개 주제와 같은 글 0편.

## 정정 이력

- 제출 직후 b03(2027 공휴일 24일 → '일요일을 빼고 24일'로 표현 정밀화), b05(7차~24주 상담 구간 '12주 구간과 24주 구간에 각각 방문 1회 이상·전화 1회 이상'으로 정정) 2편 문장 정밀화. 새 지문 b03 `d904678bb9eccd7121df`, b05 `8accb429c2852899d787`. b01·b02·b04·b06은 무변경.

