# 2026-12-29 IG 12/28 HOLD 3세트 안전컷 회수 제출 (ig-1228-recover-safe)

**결론**: 12/28 12:24 캐러셀 3세트(커밋 `6cb9d6c`, `queue/video_incoming/carousel-2026-12-28-1224`)에서 마야가 12/28 12:41 검수로 지적하고 16:52 HOLD(5컷)한 컷을 모두 제외하고, 안전한 원본 슬라이드만 **바이트 그대로(재생성 0회)** 회수해 캡션만 최소 안전 수정한 **검수 제출본**(status `review_pending`, approval `null`, queue_written `false`, published `false`). 라이브 발행·큐 적재 0건.

## 보존 안전컷 / 제외(HOLD)컷

| 세트 | 계정 | 보존 안전컷 | 제외(HOLD)컷 |
|---|---|---|---|
| `trip/` | tripbudgetnote | 3장: `tripbudgetnote-1.jpg`(01/04), `-2.jpg`(02/04), `-4.jpg`(04/04) | 03/04 `tripbudgetnote-3.jpg` — 수하물 저울(캐리어 바퀴가 측정판 밖, 부정확 실측) |
| `salon/` | salonbeautynote | 3장: `salonbeautynote-1.jpg`(01/04), `-2.jpg`(02/04), `-4.jpg`(04/04) | 03/04 `salonbeautynote-3.jpg` — 드라이기 노즐 두피·모발 밀착 |
| `home/` | home.curate.kr | 1장: `home.curate.kr-3.jpg`(03/04) | 01/04 `home.curate.kr-1.jpg`(온도차 줄이기 문구 지적), 02/04 `-2.jpg`(욕실문 개방 일괄 권고 문구), 04/04 `-4.jpg`(젖은 세면대 옆 코드 드라이어) |

## 정직 표기 (미해결·한계)

- **번호 불일치**: 이미지 우상단에 `01/04`·`02/04`·`04/04`(home은 `03/04`)가 박혀 있음. 제외컷이 빠져 3장(또는 1장) 시퀀스와 번호·총장수(`/04`)가 불일치. 재생성 0회·파일 바이트 보존 원칙상 고칠 수 없음 → **마야 판정 필요**.
- **home 부족**: 안전컷이 03/04 1장뿐이라 4장 캐러셀 구성 불가 → 1·2·4 대체컷 확보 필요.
- **환경 한계**: 클라우드 환경에서 ChatGPT 일반 Chat 직접 접속 불가 → 안전 대체 장면·문구 생성(프롬프트 투척) 불가. 기존 안전컷 회수만 수행.
- **중복·우회 금지**: 마야가 12/28 저장 대기 중인 수정 5컷은 중복 생성·저장 제한 우회 없음.
- **지문**: 각 `manifest.json`의 `candidate_variant_fingerprint`는 제안 슬롯 `publish_at` 기준 후보값(Studio `variant_fingerprint`, queue 스키마). 슬롯 확정 시 재계산 필요.

## 파일

- `trip/`, `salon/`, `home/`: 보존 JPG 원본(6cb9d6c와 SHA-256 동일), 수정 `caption.txt`, `manifest.json`(제외 위험컷·사유·SHA-256·캡션 변경 내역·번호 확인·제안 슬롯·후보 지문).
- `manifest.json`: 3세트 요약.
