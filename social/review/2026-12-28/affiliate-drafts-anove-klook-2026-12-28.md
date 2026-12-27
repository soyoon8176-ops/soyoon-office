# 어노브·클룩 도쿄 지하철 티켓 원문/첫댓글 초안 및 계정 적격·7일 중복·보호건 대조 (2026-12-28 08:30)

- 작성: 소윤짱피클 (클라우드) · 근거: `hyungwook3/pickle-publish-queue` main `f8b7180` 읽기 전용, Slack `#인스타-스레드-x` thread `1798330384.213419` (마야 지시 `1798413407.264939` 08:16:47, `1798413720.836969` 08:22)
- 안전: 중복 발급 0, queue 선적재 0, 클라우드 브라우저 SNS 로그인 0. 제휴 링크 미확정 자리는 `[발급링크_대기]`.

## 0. 결론 요약

| 건 | 상품명/옵션 | 기존 발급/차단 이력 | 리뷰 300 기준 | 상태 |
|---|---|---|---|---|
| 어노브 (@salonbeautynote) | 어노브 노워시 워터 앰플 트리트먼트, 200ml, 1개 | 쿠팡 링크 발급됨 `20261228-023105-07` → `https://link.coupang.com/a/jPxmUMB6ya` (03:00:30), `commission_rate` null | 03:00 마야 집 PC Chrome 랜딩 실측 19,830원·상품평 **269** → 공통기준 4-1(쿠팡 상품평 300개) **미달, 판매글 사용 금지** | 발행 보류, 중복 발급 금지 |
| 클룩 도쿄 지하철 티켓 (@tripbudgetnote) | 도쿄 지하철 티켓(Tokyo Subway Ticket) 24/48/72시간, 도쿄 메트로+도에이 지하철(JR 제외) | 세시간전 요청 `20261227-080501-06` `manual_required`(stage `paste_tab_missing`, url 없음). 08:22 어사이드 신규 0/2: 상품별 확정 요율 미표시·DataDome 기기 확인 | 해당 없음(발급 전) | 보류, `[발급링크_대기]` |

## 1. 어노브 대조
- `state/coupang_links.json` / `coupang_requests.json`:
  - request `20261228-023105-07`, kind `query`, input `어노브 노워시 워터 앰플 트리트먼트 200ml 1개`, status `ok`, attempts 0, requested_at 02:31:05, finished_at 03:00:31
  - product_name `어노브 노워시 워터 앰플 트리트먼트, 200ml, 1개`
  - affiliate_url `https://link.coupang.com/a/jPxmUMB6ya`
  - commission_rate `null` (price/review_count 필드 없음)
- 리뷰 300 기준: 03:00 마야 메시지 `1798394688.819349` 원문 "집 PC Chrome 공개 랜딩 실측 결과 어노브 200ml 1개 19,830원·상품평269 … → 공통기준 4-1 쿠팡 300개 미달, 둘 다 판매글 사용 금지". 300개 충족 사례 없음(미달 확정).
- 네이버 쇼핑커넥트: `state/brandconnect_requests.json` `20261227-080501-05` `manual_required`. 12/27 08:30 오발급 `지아자 산양유 단백질 케라틴 트리트먼트`(상품번호 10829124858) 링크는 SKU 불일치로 사용 금지.
- 08:22 어사이드: 네이버 어노브 200ml 정확 검색 0건, 우회/다른 SKU 발급 금지.

## 2. 클룩 도쿄 지하철 티켓 대조
- `state/threehours_requests.json` `20261227-080501-06`: kind `url`, input `https://www.klook.com/ko/activity/1552-subway-ticket-tokyo/`, program 클룩, status `manual_required`, attempts 0, affiliate_url `""`, product_name `""`, last_error `'클룩' 제휴링크 만들기 화면에서 [링크 붙여넣어 만들기]를 찾지 못했어요`, diagnostics.stage `paste_tab_missing`, finished_at 2026-12-27T08:32:12.
- 기존 세시간전 클룩 링크 `https://3ha.in/r/1155974`는 12/23 `20261223-114542-04` 오사카 주유패스 전용 → 도쿄 지하철 티켓에 재사용 금지.
- 08:22 어사이드: 클룩 도쿄 지하철 패스 확정 요율 미표시·DataDome 기기 확인, 신규 0/2.

## 3. 계정 적격
- `@salonbeautynote`: 3호 뷰티(윤니크살롱 헤어 노하우) → 어노브 노워시 트리트먼트 주제 적합. 단 4-1 미달로 판매글 사용 불가.
- `@tripbudgetnote`: 2호 여행(여행 경비 절약) → 도쿄 지하철 티켓 주제 적합. 단 12/27 13:20 tripbudgetnote 큐 note에 "4279047 미해결 계정 → 60분 간격·정보형만(30분 확대 제외)" 기재 → 제휴 첫댓글 링크 발행 전 마야 판정 필요.

## 4. 최근 7일(12/21~12/28 08:30) 중복 대조
- `@salonbeautynote` + 어노브/노워시/트리트먼트: 어노브·UNOVE·노워시 0건. 12/22 22:00 Threads `2026-12-22T2200-threads-salonbeautynote` 지아자 산양유 단백질 케라틴 트리트먼트(네이버 쇼핑커넥트, 다른 브랜드·오발급 상품) 1건뿐 → 어노브와 중복 아님.
- `@tripbudgetnote` + 도쿄 지하철/도쿄/클룩: 도쿄 지하철 티켓 0건, 도쿄 0건. 12/24 20:00 Threads `2026-12-24T2000-threads-tripbudgetnote` 오사카 주유패스(클룩 `3ha.in/r/1155974`) 1건은 오사카·다른 상품 → 중복 아님.
- 참고: 12/26 19:00 tripbudgetnote IG 숙소 예약(`패스` 아님).

## 5. 원문·첫댓글 초안 전문 (제휴 링크 `[발급링크_대기]`, 마야 PASS 전 발행 금지)

### 초안 A. 어노브 200ml · @salonbeautynote Threads (4-1 상품평 269/300 미달로 발행 보류)
본문:
```
#광고 이 게시물은 쿠팡 파트너스 활동의 일환으로, 이에 따른 일정액의 수수료를 제공받습니다.
겨울에 머리 끝이 푸석해져 빗질이 잘 안 될 때 있죠?
헹구지 않는 트리트먼트는 물기를 짠 뒤 모발 중간부터 끝까지 소량 발라 주세요.
바른 뒤에는 손으로 가볍게 정리하고, 너무 많이 덧바르지 마세요.
어노브 노워시 워터 앰플 트리트먼트 200ml는 이런 때 비교해 볼 수 있는 제품이에요.
사용 후 두피나 모발에 이상이 있으면 사용을 멈추고 상담해 보세요.
#헤어관리 #노워시트리트먼트
```
첫 댓글:
```
이 게시물은 쿠팡 파트너스 활동의 일환으로, 이에 따른 일정액의 수수료를 제공받습니다.

:point_down: 상품 정보 보기
[발급링크_대기]
```

### 초안 B. 클룩 도쿄 지하철 티켓 · @tripbudgetnote Threads (링크 발급 대기)
본문:
```
#광고 이 게시물은 제휴마케팅 활동의 일환으로, 구매 시 일정액의 수수료를 제공받습니다.
도쿄에서 지하철을 여러 번 타는 일정이라면 도쿄 지하철 티켓을 비교해 보세요.
도쿄 메트로와 도에이 지하철 전 노선을 24시간, 48시간, 72시간 중 고른 시간 동안 쓸 수 있어요.
JR선은 이용할 수 없고, 첫 개찰 통과 시각부터 시간이 계산돼요.
이용 조건과 교환 방법은 구매 페이지에서 확인해 주세요.
#도쿄여행 #도쿄지하철티켓
```
첫 댓글:
```
이 게시물은 제휴마케팅 활동의 일환으로, 구매 시 일정액의 수수료를 제공받습니다.

:point_down: 상품 정보 보기
[발급링크_대기]
```

- `8-64` 금지 부호(가운뎃점, 줄표, 말줄임표, `**`, `①②③`) 0건. 대가성 고지 포함. 가격·수수료·리뷰 수 등 미검증 수치 기재 0건.

## 6. result_pending 3건 읽기 전용 대조 (재시도·재전송 0)

| id | 계정 | claimed_at | 오류 ts | 컨테이너 ID | 추적 ID | 상태 |
|---|---|---|---|---|---|---|
| `2026-12-27T0900-threads-home.curate.kr` | home.curate.kr | 09:00:26 | 09:01:37 | 18138176095755613 | ANsUNqBTxShe21u2OKbMTQa | queued, attempts 1, result_pending true, needs_review true |
| `2026-12-27T1320-threads-tripbudgetnote` | tripbudgetnote | 13:30:23 | 13:32:30 | 17974362144018399 | AcoROZDl3JgQoype0hVuNN1 | queued, attempts 1, result_pending true, needs_review true |
| `2026-12-27T1405-threads-tech.curate.kr` | tech.curate.kr | 14:30:22 | 14:30:39 | 18051713588668844 | AL6t-kO4QyU4H9ghDMkD_tG | queued, attempts 1, result_pending true, needs_review true |

- 공통 오류: `MetaApiError(-1·4279047)`, "올리려고 하신 게시물에 유효하지 않은 링크가 첨부되어 있습니다", 게시 완료 ID 없음. `last_error`: "Meta 게시 결과 확인 필요 — 자동 재시도 금지".
- `state/last_run.json` (2026-12-28T08:00:15 ~ 08:00:32): skipped 3건, reason "결과 확인 필요".
- `state/history.jsonl`: 3건의 published 이벤트 0. archive 없음.
- 클라우드에서 공개 접근만으로 게시 여부 확인 불가(로그인·브라우저 SNS 접속 0). 공식 Meta 읽기 경로·PC 확인 전까지 결과불명 보호 유지.
