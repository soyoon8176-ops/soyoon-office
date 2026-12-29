# 2026-12-29 IG 12/28 HOLD 3세트 안전컷 회수 제출 v2 — 번호 후편집·가운뎃점 제거 (ig-1228-recover-safe)

**결론**: 12/28 12:24 캐러셀 3세트(커밋 `6cb9d6c`, `queue/video_incoming/carousel-2026-12-28-1224`)에서 마야가 12/28 12:41 검수로 지적하고 16:52 HOLD(5컷)한 컷을 모두 제외한 안전컷 7장을 회수한 제출본(rev1 `0c87719e`, 11:30)에, 마야 11:31:31 지시대로 **로컬 Pillow 텍스트 후편집만** 적용한 rev2입니다. AI 이미지/영상 생성 0회, 기존 사진 재생성 0회. 상태 `review_pending`, approval `null`, `queue_written: false`, `published: false` — 마야 검수 전 큐 적재·예약·발행 0건.

## rev2 변경분 (마야 `11:31:31` `ts=1798511491.978589`)

| 세트 | 번호 pill 후편집 | 이미지 본문 가운뎃점 | 캡션 |
|---|---|---|---|
| `trip/` | `01/04→01/03`, `02/04→02/03`, `04/04→03/03` | 02/03 `위탁·기내`→`위탁 기내`, 03/03 `무게·개수`→`무게 개수` | 3항목 `무거운 물건은 나눠 담고 여유 두기` → `무거운 물건은 나눠 담되, 항공사 개수, 크기, 반입 제한 조건을 우선 확인하기` / 가운뎃점 `허용 무게·개수·크기`→`허용 무게, 개수, 크기`, `항공사·항공편·운임`→`항공사, 항공편, 운임` |
| `salon/` | `01/04→01/03`, `02/04→02/03`, `04/04→03/03` | 없음(0건) | 변경 0(가운뎃점 0건) |
| `home/` | **변경 0** — 안전한 `03/04` 1장 그대로 유지 | 변경 0 | 가운뎃점 2곳만 쉼표 교체(`창·환풍기`→`창, 환풍기`, `결로·곰팡이`→`결로, 곰팡이`) — 마야 11:43:10 지시, Croydon 출처·조건 유지 |

- 번호 pill은 기존 디자인(위치·크기·알약 모양·흰 글씨)을 유지하고 숫자만 후편집(우상단 안전영역).
- AI 고지(우하단 `AI 이미지`) 유지.
- `AI 이미지 생성 0회 / 영상 0회 / 기존 사진 재생성 0회` — 로컬 Pillow 글자 지우기·다시쓰기만.

## 보존 안전컷 / 제외(HOLD)컷

| 세트 | 계정 | 보존 안전컷(rev2 번호) | 제외(HOLD)컷 |
|---|---|---|---|
| `trip/` | tripbudgetnote | `tripbudgetnote-1.jpg`(01/03), `-2.jpg`(02/03), `-4.jpg`(03/03) | `tripbudgetnote-3.jpg` — 수하물 저울(캐리어 바퀴가 측정판 밖) |
| `salon/` | salonbeautynote | `salonbeautynote-1.jpg`(01/03), `-2.jpg`(02/03), `-4.jpg`(03/03) | `salonbeautynote-3.jpg` — 드라이기 노즐 두피·모발 밀착 |
| `home/` | home.curate.kr | `home.curate.kr-3.jpg`(03/04, 원본 그대로) | `home.curate.kr-1.jpg`(문구), `-2.jpg`(욕실문 일괄 권고), `-4.jpg`(젖은 세면대 옆 코드 드라이어) |

## home 상태 (정직 기록 — 임의 생성·우회 0)

- 현재 안전컷은 `03/04` **1장뿐** → 캐러셀 완료 아님(`sufficient_for_carousel: false`).
- **일반 Chat 텍스트 요약 카드 2장 필요(미생성)**: ① 김서림과 샤워 환기 / ② 환풍기 확인 및 외부 환기.
- 클라우드 환경에서 ChatGPT 일반 Chat 접근 불가 → 클라우드 `images`로 임의 생성하지 않음. 일반 Chat 접근 불가 자체를 플랜B 한도 소진으로 간주하지 않음. 위험 욕실 장면·기존 반려 카드 재사용 금지.
- 일반 Chat 경로에서 카드 2장을 받으면 03/04 1장과 함께 최소 3장 구성·번호 일치 필요.

## 파일 지문 (rev2, SHA-256)

- trip: `tripbudgetnote-1.jpg` `115a50e30356b68e6338928225424919a579e244baf6e8ea955d8fabeaab01a5` (313,255B) / `-2.jpg` `4d3c664cee150de5bebb03786256d61bf697429feb4fb5024988483d6f8857df` (302,530B) / `-4.jpg` `1ce8a08336e7d4d668943bd9fb7924e93208fa0f7ffd6936d3ec1cae0329e26e` (352,380B)
- salon: `salonbeautynote-1.jpg` `fbd357a783c24bc86ab4cadf54e76f873f680d6acee4e3fa0202adbe82914458` (339,940B) / `-2.jpg` `355bb9bbdccc51cc2aa13ee1086cc57d2c80b76644a43820160dfd9260c87142` (352,183B) / `-4.jpg` `317742cce7d060e232b4d93c745b435abe26fefcc3ec5e51f9ece8f3824624e0` (316,436B)
- home: `home.curate.kr-3.jpg` `b5032a4854f551b37c78d0343d07d415cebd230dab5eefd0f10eff3ff8ba7883` (270,550B, 원본과 동일)
- 캡션: trip `000e84452b9ff408084565ad7a143c7d9ab450b6f1f739c71210365a82cc7bc5` (943B) / salon `918efbba7d17007d6db794df89c02316503337f10742f7f72761c72ff9f32615` (1,113B) / home `59f2bc415800f603b5f50187d61a7b2bc2e350e222acb3f8466e4d6ec304c042` (952B, rev1 `079e00dcae024de7…`에서 가운뎃점 2곳만 제거)
- 후보 지문(`candidate_variant_fingerprint`, 제안 슬롯 기준): trip `5193e772c6d5d6fdf9a8` (rev1 `e932fc2c2c24ab32ea9d`에서 갱신) / salon `02b2098b6a64a664c28d` (캡션 무변경) / home `a4a98ea56ea3d2e432ad` (캡션 가운뎃점 제거로 갱신, rev1 `3964a4949dcc292f4eab`)

## 파일

- `trip/`, `salon/`: rev2 JPG 3장씩 + 수정 캡션 + `manifest.json`(새 SHA-256·번호 후편집·가운뎃점 교체·후보 지문)
- `home/`: 원본 JPG 1장 그대로(바이트 동일) + 캡션 가운뎃점 2곳만 제거 + `manifest.json`(`needed_general_chat_cards` 기록)
- `manifest.json`: 3세트 요약
