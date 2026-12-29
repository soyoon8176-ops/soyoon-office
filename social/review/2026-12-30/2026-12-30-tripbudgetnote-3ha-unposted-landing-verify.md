# 2026-12-30 07:40 KST — 미게시 3ha 여행 링크 랜딩 검증 · tripbudgetnote 수익형 후보 초안 · G마켓/클리오 적격 확인

작성: 소윤짱피클(07:33 시작) · 근거: `state/threehours_links.json` (updated_at 2026-12-29T22:31:20+09:00), `state/threehours_requests.json`, `queue/archive/threads/2026-12/`, `queue/threads/`, `queue/review/affiliate-2026-12-30/2026-12-30-0006-nontravel-3ha.md`
검증 방법: `curl -sIL`/`curl -sL` 리다이렉트 추적 + HTML `<title>`/JSON-LD 확인. **SNS 로그인 0, 재발급 0, `state/threehours_links.json`·`queue/threads/`·`queue/naver/` 수정 0.**

## 1. 미게시 3ha 여행 링크 랜딩 검증 (2026-12-30 07:34~07:38 KST)

| 3ha 링크 | 발급 요청(요청 ID) | 발급시각 | 1차 302 | 최종 랜딩(HTTP) | 페이지 제목 / 식별 | 판정 |
|---|---|---|---|---|---|---|
| https://3ha.in/r/1204535 | 트립닷컴 부산 영무파라드호텔 해운대 비치 (20261229-214600-01) | 12-29 22:00:41 | `kr.trip.com/hotels/detail?...hotelId=64962715` | 200 | 부산 영무파라드호텔 해운대 비치 / 부산 해운대구 해운대해변로298번길 25 / 8.7 · 리뷰 1,507 | **PASS** (상품명·ID 일치) |
| https://3ha.in/r/1204538 | 트립닷컴 라발스호텔 (20261229-213200-01) | 12-29 22:00:56 | `kr.trip.com/hotels/busan-hotel-detail-31099521/lavalse-hotel?...` | 200 | 라발스호텔 / 부산 영도구 봉래나루로 82 / 8.9 · 리뷰 1,440 | **PASS** |
| https://3ha.in/r/1204544 | 트립닷컴 아스티호텔 부산역 (20261229-213200-02) | 12-29 22:02:53 | `kr.trip.com/hotels/busan-hotel-detail-19636528/asti-hotel-busan?...` | 200 | 아스티호텔 부산(Asti Hotel Busan Station) / 부산 동구 중앙대로214번길 7-8 / 부산역광장 직선 170m / 9.1 · 리뷰 1,343 | **PASS** (요청 '부산역' = 같은 호텔, 부산역광장 170m 표시) |
| https://3ha.in/r/1192876 | 클룩 게이세이 스카이라이너 (20261228-123800-10) | 12-28 13:00:44 | `affiliate.klook.com/redirect?...k_site=...shoppingcart` → `klook.com/ko/shoppingcart` → `/ko/signin` | 200(로그인 리다이렉트) | **상품 페이지 아님. 장바구니→로그인으로 이동** | **FAIL / 사용 금지** (이미 `threehours_requests.json`에 "정확 랜딩 확인 실패, 발행 금지" 기록. go.vista.1 12/29 도쿄 지하철 초안도 1192876 제외 명시) |

추가 확인(참고, 다른 요청 링크):
- `1204746` 래디언트 남포 호텔 → `hotelId=122074399` 제목 "라비앙즈 더베이먼트 남포" — **요청 상품명과 불일치(주의·사용 보류)**. 공식 사이트 표기는 radiantnampo.com. 별도 확인 필요.
- `1204748` 선셋 호텔 → `hotelId=689030` "선셋 호텔" 부산 해운대구 구남로 46, 8.7·536 — PASS(요청 일치). 단 go.vista.1 후보(반려견)로 초안 존재.
- `1203257` 신라스테이 부산 해운대 → `hotelId=7074941` 일치, PASS.
- `1204745` 클룩 일본 eSIM → `klook.com/ko/activity/39586-4g-esim-japan` 로 302, 상품 URL slug 일치하나 GET 403(Klook 봇 차단) — **제목 미확인(HOLD)**.

## 2. 7일 중복 대조 (@tripbudgetnote)

- 대조 범위: 2026-12-22 ~ 2026-12-30 `queue/threads/` + `queue/archive/threads/` tripbudgetnote Threads/IG JSON 33건 (실물 본문 대조).
- `영무파라드/파라드`, `라발스`, `아스티`, `게이세이/스카이라이너` → **0건 (중복 0)**. GitHub 코드 검색에서도 두 호텔 링크는 `state/` 파일에만 존재(게시 0).
- **인접 소재(마야 판단 필요)**: `2026-12-23T1900-threads-tripbudgetnote` — "연말 부산 호캉스, 숙소는 해운대부터 보세요 / 파라다이스 호텔 부산" (제휴형, 12/23 19:00 게시). 다른 호텔이지만 "부산/해운대 숙소" 상위 소재가 7일 창 안(12/30 09:30 기준 7일 14.5시간 전 → 7일 창 안)에 있음. 동일 상품은 아님.
- 그 외 7일 내 숙소 게시: 12/24 13:00 후쿠오카 하카타(호텔 할로토), 12/28 13:00 그레이서리 삿포로, 12/28 16:30 라마다 평창, 12/28 18:30 벳푸 스기노이 — 모두 다른 지역·호텔.

## 3. @tripbudgetnote 수익형 초안 3건 (review_pending, queue 미적재)

| 슬롯(KST) | ID / 파일 | 상품 | 링크 | 상태 |
|---|---|---|---|---|
| 09:30 | `2026-12-30T0930-threads-tripbudgetnote` · `2026-12-30T0930-threads-tripbudgetnote.json` | 부산 영무파라드호텔 해운대 비치 | https://3ha.in/r/1204535 | review_pending · approval null |
| 10:40 | `2026-12-30T1040-threads-tripbudgetnote` · `2026-12-30T1040-threads-tripbudgetnote.json` | 라발스호텔 | https://3ha.in/r/1204538 | review_pending · approval null |
| 12:00 | `2026-12-30T1200-threads-tripbudgetnote` · `2026-12-30T1200-threads-tripbudgetnote.json` | 아스티호텔 부산 | https://3ha.in/r/1204544 | review_pending · approval null |

- 형식: 원글 첫 줄 `#광고 세시간전 제휴 링크를 통해 예약하시면 수수료를 받을 수 있습니다.` + 원글 내 URL 0, `thread[1]`(직속 첫댓글)에 같은 고지 + 정확 3ha 링크. 가격 단정 없음(날짜·인원별 변동 명시), 실경험·후기 주장 없음. 가운뎃점 `·` 미사용.
- 간격: @tripbudgetnote 12/30 08:10 여수 해상케이블카(정보형, queued) → 09:30 = **80분**(≥60분). 10:40(70분), 12:00(80분) 모두 같은 계정 간격 충족. 09:00 tech.curate.kr-info · 09:20 home.curate.kr-info는 타 계정.
- **수요 DataLab 미실측**: 이 세 호텔의 DataLab 검색량은 이번 회차에 측정하지 않음. 기존 발급 링크(12/29 21:32~21:46 발급)를 재발급 없이 확인만 한 것. 수요 근거는 마야가 판단.
- **중복 사용 방지**: 같은 링크로 go.vista.1(형욱팀) 후보 초안이 `queue/review/affiliate-2026-12-29/2026-12-29-go-yeongmu-draft.md`(1204535) 및 `2026-12-29-go-radiant-sunset-drafts.md`(1204746/1204748)에 HOLD로 있음. **한 링크는 한 계정에서만 사용**(둘 다 발행 금지).
- `studio_variant_fingerprint`는 이번 회차에 계산하지 않음(승인 지문은 마야 검수 단계 산출).

## 4. G마켓 / 클리오 3ha 적격 확인

**결론: 현재 저장소 근거만으로는 우리 계정(affiliate_hub)의 G마켓·클럽클리오 프로그램 실제 적격/요율/채널 조건이 확인되지 않음 → 발급 0, 추측 발급 금지.**
- 공개 공식 도움말 기준(3hoursahead help): G마켓·클리오 모두 "제휴 링크 만들기" 안내 대상에 포함(12/30 00:06 `2026-12-30-0006-nontravel-3ha.md`에 인용). G마켓은 상품 URL 붙여넣기 방식, 제외 카테고리: 주얼리/시계, 명품, 꽃/이벤트, 모바일/태블릿, 중고, 렌탈/이쿠폰, 여행, 도서/음반, 사업자클럽. 클리오는 상품 상세 딥링크 가능(안내문에 여기어때 오기 있으므로 실제 클리오 프로그램 카드 확인 필요).
- 저장소 코드 `studio/studio_core/threehours_links.py` `PROGRAM_HOSTS`: `gmarket.co.kr → "Gmarket"`, `clio → "클럽클리오"` 매핑은 존재. 그러나 `_open_program`은 필터 후 첫 버튼 클릭이며 선택 프로그램명 readback 미확인(문서 기록).
- `state/threehours_requests.json` 17건 전체에 G마켓/클리오/클래파/풀라스/휴스톰/3432519442/4234587922/4709889560/0000004289 요청 이력 **0건** (이전 발급 시도 없음).
- 매뉴얼 `docs/operations/05-affiliates/threehours-ahead.md`: "새 링크는 PC Studio 기존 로그인 '지금 실행/제휴 링크' 전용 탭에서 세시간전 제휴 프로그램→제휴 링크 만들기로 확정 상품만 검색·발급… 확인되지 않은 API/비공개 호출·새 확장 설치·권한 부여·로그인 우회 금지".

### 필요한 정확한 다음 행동 (집 PC Studio 세션 — 클라우드 불가)
1. Studio [제휴 링크] 탭 → 세시간전 프로그램 목록에서 **"Gmarket"** / **"클럽클리오"** 카드가 우리 계정에 노출되는지, 카드 상세의 수수료율·수익 대상·트래킹/채널 제한 문구 확인(스크린샷 근거). 없으면 해당 프로그램 HOLD.
2. 노출 시 아래 정확 상품 URL로 1회씩 발급 요청:
   - home.curate.kr 풀라스 보풀제거기 FL-LR3000: `https://item.gmarket.co.kr/Item?goodsCode=3432519442` (화이트 옵션, 12/30 05:00 스냅샷 38,890원·구매2,112·후기553)
   - home.curate.kr 클래파 2단 7구 전기찜기 화이트: `https://item.gmarket.co.kr/Item?goodsCode=4234587922` (상품01 26년형 화이트 7구만, 상품02 아이보리·상품03 전기포트와 구분)
   - salonbeautynote 휴스톰 헤어제트 BLDC-2NB: `https://item.gmarket.co.kr/Item?goodsCode=4709889560` (상품01 기본 구성, 상품02 거치대 세트 42,050원과 구분)
   - salonbeautynote 클럽클리오 힐링버드 리바이브 데미지리페어 노워시 200ml + 헹굼형 단백질 100ml: `https://clubclio.co.kr/shop/goodsView/0000004289` (18,900원/정가 27,000원, 평점 4.9·후기 966)
3. 발급 후 링크 랜딩(정확 상품·옵션) HTTP/제목 확인 → 원고·첫댓글 검수 → 정상 Q.

## 5. 오전 슬롯 현황 (12/30 중앙 `queue/threads/` 기준)

| 계정 | 12/30 기존 큐 | 다음 오전 슬롯(≥60분) | 비고 |
|---|---|---|---|
| tripbudgetnote | 08:10 정보형(queued·승인) | **≥09:10 (제안 09:30)** | 초안 3건 09:30/10:40/12:00 제출 |
| soyoon8176 | 08:30 정보형(queued·승인, 소화기) | **≥09:30** | `soyoon-office` 0830 초안(62da…, review_pending)은 08:30 승인본(b3bf…)으로 대체됨 — 추가 대기 수익형 초안 없음 |
| salonbeautynote | 07:20 정보형(queued·승인, 시스루펌) | **≥08:20** | `soyoon-office` 0830 salon 초안은 07:20과 동일 소재로 held(재예약 금지). 12/30 수익형 초안은 아직 없음(휴스톰·클리오 HOLD) |
| home.curate.kr | 07:40 정보형 · 09:20 정보형(마야 승인) | **≥10:20** | 10:20 이후 슬롯 비어 있음. G마켓 후보 3건(클래파·풀라스·휴스톰 중 home 2건) 발급 전 HOLD |
| (타팀) tech.curate.kr | 07:00 · 09:00 · 11:00 | — | 형욱팀 |

- `soyoon-office` `social/review/2026-12-30/` 기존 파일: `2026-12-30T0830-threads-salonbeautynote.json`(held), `2026-12-30T0830-threads-soyoon8176.json`(review_pending, 08:30 승인본으로 대체), `manifest-2026-12-30.json`, `index*.md`. **대기 중인 미승인 수익형 Threads 초안은 없음.**
