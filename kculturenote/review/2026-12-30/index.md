# 2026-12-30 kculturenote KC01 교정본 검수 제출 — JSON/TXT/DataLab XLSX 3건/6 PNG 규격 확인

- 작성: 소윤짱피클 (2026-12-30 05:05 KST) · 상태: **review_pending / approval null / queue 미적재**
- 원고 ID: `2026-12-30T1030-naver-kculturenote-01` · 슬롯 `10:30` KST · 목적 검색형 · 카테고리 `생활경제·정책` · 제목 33자
- 제목: **연말정산 1월 15일 개통, 19일 동의와 22일 자료 차이** (제목 후보 2안 중 B 선정)
- 태그 5개: `연말정산간소화`, `2026년귀속연말정산`, `홈택스`, `연말정산일괄제공`, `연말정산일정`
- **fingerprint(variant_fingerprint)**: `9afd7f7aebe32dcf5e9b` = sha256(title + body_html)[:20]
- JSON: `kculturenote/review/2026-12-30/2026-12-30T1030-naver-kculturenote-01.json` — 11,588B — sha256 `5b9fc4308561c054a15caac60e26bcfbe19c354a706b013efb9de4b745924784`
- TXT: `kculturenote/review/2026-12-30/2026-12-30T1030-naver-kculturenote-01.txt` — sha256 `68f332b3aba996a6b9675d3f9812e0bc93cccb7d17c42db07d071bc76d5539ea` (= body_text_sha256)
- body_html sha256: `6bd8ef252fdc0bc9fe1044c3908eb915cad5b76e001032a9b10fc76c3f6a3906` · body_plain_chars `1441` · backslash 0 · 가운뎃점 0 · 앵커 2개(국세청 공식)

## 원문 (마야 직접 교정본 · blob `8dc1780…`)
- `queue/review/maya-2026-12-30/2026-12-30-kculturenote-01-yeonmal-corrected.md` (6,522B, sha256 `4f57524bc752370e…`)의 본문 37줄을 **문구 변경 0**으로 그대로 반영.
- 소제목 `[1. …]`~`[질문 세 가지]`는 `<h3><strong>…</strong></h3>` 마크업으로만 변환. 해시태그 줄과 `이 글의 사진은 AI로 만든 설명 이미지예요.`는 기존 kculturenote 관례(12/29)대로 하단에 배치.
- `참고:` 문장의 두 국세청 안내 문구를 앵커 텍스트로 실제 링크 연결(둘 다 HTTP 200 확인, 04:56 KST):
  - https://www.nts.go.kr/nts/na/ntt/selectNttInfo.do?nttSn=1356780
  - https://sc.nts.go.kr/nts/na/ntt/selectNttInfo.do?mi=2201&nttSn=1356941

## DataLab 원자료 XLSX 3건 (12/01~28 일간, 전체, 배치 내 최대 100 상대지수)
| 파일 | hashKey | 키워드 열 | 12/28 | 12/21~27 평균 | 12/15~27 평균 | sha256 |
|---|---|---|---|---|---|---|
| `datalab-1230-batch1.xlsx` | `N_c5da845f9608b175225d1d9c9d8a5d26` | 연말정산 간소화 | 10.00 | 4.79 | 4.91 | `cf7a35e468e2457d020ab1c1983d701c3a68b17d234ff6ea1f97b76cfab7ff33` |
| `datalab-1230-batch2.xlsx` | `N_3a9f871c32bfefbe75d9de395463d804` | 연말정산 간소화 서비스 | 53.03 | 23.89 | 21.24 | `765208601b1df104ec4679cba6a99532fc9a170dbf69a84f49e29b76e38b463f` |
| `datalab-1230-batch3.xlsx` | `N_f25193a5618b400045fa42ad9cca939a` | 연말정산 간소화 서비스 | 23.55 | 10.61 | 9.43 | `5d04ec9a327b5a06f72e9e7803b3b1817b115a97f445d9ecd5559eb9557c3184` |

- 원자료 열 그대로의 소수: batch1 12/28 9.99715 · 12/21~27 4.79237 · 12/15~27 4.91161 / batch2 53.0321 · 23.8944 · 21.2445 / batch3 23.54804 · 10.6099 · 9.4333 (배치 내 상대값, 배치 간 비교 금지).

## 6 PNG 규격·육안 확인 (재생성 0 · 원본 그대로)
- 출처: `hyungwook3/pickle-publish-queue` 브랜치 `review/2026-12-30-kc01-maya-thumb` `3a06b81` `queue/review/maya-2026-12-30/kc01-assets/` — 이 폴더 `kc01-assets/`에 바이트 동일 복사(+`manifest.json`).
- **1080 규격 여부: 아님.** 대표 2안 `01-thumb.png`·`01-thumb-alt.png`는 **1254×1254 PNG(1:1)**, 본문 `02-calendar`·`03-documents`·`04-laptop`·`05-summary`는 **1122×1402 PNG(4:5)**. 1080×1080 JPEG가 아니므로 **큐 적재 전 1080 JPG 리사이즈/변환 필요(재생성 아님)**.
- 선택 대표안: `01-thumb.png` — 문구 `연말정산 / 1월 일정 / 19일 동의 22일 자료`(제목 B와 일치). 대안 `01-thumb-alt.png` — `연말정산 / 1월 15일 개통 / 19일 동의 마감`.
- 본문 4장: 달력(02) · 책상 서류(03) · 노트북·파일(04, 빈 화면이라 홈택스 UI 재현 없음) · 단일 체크 카드(05, `14일 회사 명단 등록 / 15일 간소화 서비스 개통 / 19일 근로자 동의 마감 / 20일 회사 자료 내려받기 / 22일 추가 반영 최종자료`).
- 공통: 전 6장 우하단 `AI 활용` 배지, 텍스트 겹침/잘림 0, 가운뎃점 0, 로고·개인정보 0, 육안 가독성 OK.
- JSON `images`는 12/29 관례대로 최종 큐 경로 5장(`queue/images/2026-12-30/naver-2026-12-30-1030-01-thumb.jpg`, `…-02-calendar.jpg`, `…-03-documents.jpg`, `…-04-laptop.jpg`, `…-05-summary.jpg`)으로 기재, `review_images`는 원본 PNG 5장(대표 1 + 본문 4) URL을 `kc01-assets/`로 기재.

## 중복·재게시 확인
- 7일(12/23~29) kculturenote 게시: `연말정산 간소화 개통·일괄제공 일정` 0건.
- 12/29 라이브 KC 3편(`224534812573` 보조배터리 / `224535384929` 프리랜서 원천징수 / `224535459136` 독감)과 주제 중복 아님 → **12/29 KC 재게시 0**.
- 05:01 주인님 직접 확정: 별도 플랫폼 직접 예약은 없음(이전 것은 PC 스튜디오 직접 실행) → 직접 예약 탭 대기 없이 정상 경로 진행.

## 남은 것
1. 마야 최종 PASS(원문·지문) → 검수 경로 → 정상 `queue/naver/` 적재·PC/API 예약 수신 ID 확인.
2. 큐 적재 전 6 PNG → 1080 JPG 변환(재생성 금지) 및 모바일 축소 가독성 확인.
3. 발행 직전 국세청 최신 공지 재확인.
