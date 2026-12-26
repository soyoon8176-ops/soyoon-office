# 12/27 12시간 스레드 복구 스프린트 — 다음 슬롯 4편 원문 (정보형 · review_pending · 큐 미적재)

- 작성: 2026-12-27 08:36 KST · 소윤짱피클
- 지시: 마야 08:09:36(ts 1798326576.593409) · 08:11:13(ts 1798326673.606749), thread 1798323585.965909
- 공통: **정보형(제휴 0 · 링크 댓글 0 · 프로필 링크 0) · images=[] · hashtags=[] · 본문 출처 URL 1개(HTTP 200 확인)**
- 상태: **`review_pending` · pickle-publish-queue 큐 미적재(마야 PASS 전)**. 아래 지문은 후보 슬롯 `publish_at` 실값 기준 전체 큐 스키마 지문(`variant_fingerprint`, studio/soyoon_studio.py 원본 로직 검증: 기존 큐 5건 재계산 일치).
- 미리보기 JSON: `threads-recovery-0820-previews.json`

## 1. 요약표

| 계정 | 후보 슬롯 | id | 글자수 | 본문 SHA-256 | 지문(20) | 직전 실제 게시 | 간격 |
|---|---|---|---|---|---|---|---|
| @home.curate.kr | 11:00 | 2026-12-27T1100-threads-home.curate.kr | 279 | `7f52bb224f297da07142448dfd4609a08ee775496ade76f2692858fe94743af1` | `022b038d3ff01dce779a` | 12/27 07:30:47 `DhbbfctkzFb` | 209분 |
| @soyoon8176 | 11:10 | 2026-12-27T1110-threads-soyoon8176 | 323 | `8e60b5fef250c500ebf5252ecd010548dd7cfba9ce21df7656bf988008f86a2a` | `58f2c14970196ed788ab` | 12/27 08:00:37 `Dhbe7OsAQrm` (10:00 예약 대비 70분) | 189분 |
| @salonbeautynote | 11:40 | 2026-12-27T1140-threads-salonbeautynote | 266 | `0a78bdc51857b7a1ef7006308d39c7d6b3f0db577ad76bebe3c38586714c9912` | `d80576d9fce41f20cf38` | 12/27 08:33:51 `DhbitnZgan2` (10:40 예약 대비 명목 60분) | 186분 |
| @tripbudgetnote | 11:50 | 2026-12-27T1150-threads-tripbudgetnote | 257 | `f6abb487458ed7404effd3b1bcfc72ca5ddb0536406b41ce622e9408cf0615b0` | `e28018e27415e7302cd3` | 12/27 08:32:37 `Dhbikf0AS-l` (10:20 예약 대비 90분) | 197분 |

간격 주의: salonbeautynote 11:40은 10:40 예약 대비 명목 60분 경계. PC 회차가 30분 틱이므로 10:40 항목은 11:00 회차, 11:40 항목은 12:00 회차에 실행되어 실제 간격 ≈60분. PC `threads_publishing_limit` 확인으로 30분 허용이 확인되면 여유 있고, 60분 기준 고정 시 필요하면 12:10(12:30 회차)으로 조정 가능.

## 2. 원문 4편

### ① @home.curate.kr · 11:00 · 겨울철 누전차단기 월 1회 점검 (한국전기안전공사)
> 겨울철 난방기기를 켜기 전에, 집 안 누전차단기 위치부터 확인해 두세요. 한국전기안전공사는 한 달에 한 번 이상 누전차단기의 시험버튼을 눌러 딸깍 소리와 함께 차단기가 내려가는지 확인하고, 작동하지 않으면 즉시 교체하라고 안내해요. 정상이라면 손잡이를 올려 두면 돼요. 우리 집 누전차단기, 이번 달에 눌러 보셨나요? 출처 한국전기안전공사 https://www.kes.go.kr/web/lay1/program/S1T170C176/ES/elctySafeVirtlExprn/elctySafeKhow.do

- 출처: 한국전기안전공사 전기안전종합정보시스템 「전기안전요령」 https://www.kes.go.kr/web/lay1/program/S1T170C176/ES/elctySafeVirtlExprn/elctySafeKhow.do (HTTP 200, 08:30 KST 확인)
- 원문 대조: "매월 4일은 전기안전점검의 날 — 한달에 한번 이상 누전차단기 시험버튼을 눌러 딸깍하는 소리와 함께 차단기가 작동하는지 꼭 확인해 봅니다. 작동하지 않는 차단기는 즉시 교체하고, 정상인 경우는 손잡이를 잡고 올려주시면 됩니다."
- 중복 대조(최근 7일 archive·queue 169건): 누전차단기 0 · 차단기 0 · 시험버튼 0 · 두꺼비집 0

### ② @soyoon8176 · 11:10 · 겨울철 난방비 절약 (한국에너지공단)
> 겨울 난방비, 작은 습관으로 줄일 수 있어요. 한국에너지공단은 실내 적정온도 20℃에 가깝게 낮추면 한 달 도시가스 사용량의 5.5%를 줄여 5,227원을 아낄 수 있다고 안내해요. 샤워시간을 5분 줄이면 7.2%·6,826원, 사용하지 않는 방의 분배기 밸브를 잠그면 4.4%·4,160원이에요. 여섯 가지 절약 행동을 모두 실천하면 한 달 약 36,101원을 아낄 수 있어요. 우리 집 난방비, 어디서부터 줄여 볼까요? 출처 한국에너지공단 https://www.energy.or.kr/front/board/View3.do?boardMngNo=3&boardNo=10024875

- 출처: 한국에너지공단 보도자료 「일상 속 작은 실천이 난방비 절약의 핵심」(2025-02-28) https://www.energy.or.kr/front/board/View3.do?boardMngNo=3&boardNo=10024875 (HTTP 200, 08:30 KST 확인)
- 원문 대조: "적정 실내 온도인 20℃에 가깝게 온도를 낮추면, 한달 도시가스 사용량의 5.5%를 절감할 수 있어 5,227원의 절감효과" / "샤워시간을 5분 줄이는 습관… 한달 도시가스 사용량의 7.2%를 줄여 6,826원을 절약" / "사용하지 않는 방의 분배기 밸브를 잠그면 한달 도시가스 사용량 4.4% 절감으로 4,160원" / "여섯 가지 행동요령을 실천하는 것만으로도, 한달 도시가스 사용량의 38%를 줄일 수 있으며, 약 36,101원의 경제적 효과"
- 중복 대조: 난방비 0 · 에너지공단 0 · 적정온도 0 · 분배기 0 · 샤워시간 0 (20℃ 표기 1건 = 12/22 go.vista.1 IG 결로 글, 타계정·타주제)

### ③ @salonbeautynote · 11:40 · 겨울철 갈라진 발뒤꿈치 보습 (AAD)
> 겨울만 되면 발뒤꿈치가 갈라지고 따가우시죠? 미국피부과학회는 목욕·샤워를 5~10분으로 줄이고 향 없는 순한 클렌저를 쓰라고 안내해요. 목욕 후 5분 안에 우레아 10~25% 같은 보습 크림을 발뒤꿈치에 바르고, 자기 전에는 바세린을 얇게 발라 양말을 신어 보세요. 뒤가 트인 신발은 피하는 게 좋고요. 발뒤꿈치 보습, 언제 바르세요? 출처 AAD https://www.aad.org/public/everyday-care/skin-care-basics/dry/dry-heels

- 출처: American Academy of Dermatology 「How to care for dry, cracked heels」 https://www.aad.org/public/everyday-care/skin-care-basics/dry/dry-heels (HTTP 200, 08:30 KST 확인 · Last updated 1/31/22)
- 원문 대조: "Limit baths and showers to 5-10 minutes." / "Use a gentle, fragrance-free cleanser." / "Moisturize within 5 minutes of bathing. Look for a moisturizing cream that contains 10-25% urea, alpha hydroxy acid, or salicylic acid…" / "Before bed, apply plain petroleum jelly. Consider wearing socks at night…" / "avoid open-heeled shoes, such as flip flops or slingbacks…"
- 중복 대조: 발뒤꿈치 0 · 뒤꿈치 0 · 우레아 0 · 클렌저 0 (바세린 1건 = 12/24 home 립테라피 광고, 타계정·타부위)

### ④ @tripbudgetnote · 11:50 · 겨울 산행 전 안전수칙 4가지 (산림청)
> 겨울 산행은 출발 전 4가지만 챙기세요. 산림청은 ① 기상정보·체감온도·일몰시간·입산통제 여부 확인 ② 방한장비·아이젠·간식·비상배터리 준비 ③ 체력과 당일 컨디션을 보고 무리한 산행 피하기 ④ 체력에 맞는 코스로 2시간 정도 일찍 하산하기를 안내해요. 해가 짧은 겨울 산은 일몰 시간부터 확인해 주세요. 겨울 산행, 무엇부터 챙기세요? 출처 산림청 https://www.korea.kr/multi/visualNewsView.do?newsId=148976647

- 출처: 대한민국 정책브리핑 카드/한컷 「겨울철 등산객 산행 안전수칙」(산림청, 2026-11-27) https://www.korea.kr/multi/visualNewsView.do?newsId=148976647 (HTTP 200, 08:30 KST 확인)
- 원문 대조: "① Notice 확인하고 - 날씨확인: 기상정보, 체감온도, 일몰시간 및 입산통제 여부 확인하기 ② Equip 준비하고 - 장비준비: 방한장비, 아이젠, 간식과 비상배터리 준비하기 ③ Escape 피하고 - 무리한 산행 피하기: 개인의 체력과 당일의 컨디션 체크하기 ④ Descent 일찍 하산 - 일찍 하산: 자신의 체력에 맞는 코스 선택하고 2시간 정도 일찍 하산하기"
- 중복 대조: 산행 0 · 등산 0 · 아이젠 0 · 일몰 0 · 입산통제 0
- 주의: tripbudgetnote는 4279047(링크 댓글 오류) 미해결 계정 → 정보형(링크 댓글 없음)·60분 간격만 유지, 30분 확대 제외.

## 3. 지문 계산

`studio/soyoon_studio.py`의 `variant_fingerprint` 원본 로직(team/platform/account/blog_id/queue_content_text/media/links_in_html/tags/publish_at/privacy/disclosure/category/media_kind/instagram_mode/is_ai → SHA-1 20자)으로 전체 큐 스키마(후보 `publish_at` 실값 포함) 계산.
검증: 오늘 기존 queued 5건에 같은 함수를 실행해 기록 지문과 5/5 일치(1000 soyoon `b221095ea19faa317e96` · 1020 trip `b51733d9c076f4a0d589` · 1040 salon `f92a27fe0de803e9628e` · 0810 trip `a9e8ce1906f81e64c934` · 0830 salon `73cac5d25258ba0d4917`).
