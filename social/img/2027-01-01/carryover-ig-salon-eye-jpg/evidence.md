# carryover-ig-salon-eye-jpg — 2027-01-01 이월 IG 4장 1080×1350 JPG 변환 검증 증거

- 지시: 마야 2027-01-01 15:42:40 / 16:07:06 KST `#인스타-스레드-x` `C0CTM0QQFLN` `thread_ts=1798625872.268579` — 12/30 이월 IG 8장 규격 변환만(원문·텍스트·이미지 내용 변경 금지, 크롭 최소, 예약/발행 금지)
- 대상: salonbeautynote · `IG261230-CO-SALON-01-eye-fine-lines` · 눈가 잔주름, 크림보다 먼저 챙길 3가지
- 원본 PNG: `queue/review/2027-01-01-carryover-ig-salon-eye-assets` @ `review/2027-01-01-maya-ig-salon-eye-carryover` `b7326caf` (무변경 보존)
- 상태: `review_only` · 예약 0 · 큐 적재 0 · 발행 0
- 변환: Pillow `Image.resize((1080,1350), LANCZOS)` → `save(JPEG, quality=93, subsampling=0, optimize=True, progressive=False)` — 1122×1402 전체 프레임 리샘플(가로세로비 차이 0.036%, 잘라낸 픽셀 0)
- 검증: 전 장 `size==(1080,1350)` · `JpegImagePlugin.get_sampling()==0`(4:4:4) · 리샘플 원본 대비 PSNR 43.9~46.2 dB · contact-sheet 육안 확인(문구·숫자·AI 배지·페이지 번호 그대로, 잘림 0)

| 파일 | 해상도 | 바이트 | SHA-256 | 원본 PNG SHA-256 |
|---|---|---|---|---|
| card_01.jpg | 1080×1350 | 352748 | `49912aad1b388bb12540e6e87cad3dfd2f11811decee55d74640ee51643ed247` | `31469bc4a5adcf45a582e60458116c53a8a8b31f64c53b920b7fbec7e8f798ad` |
| card_02.jpg | 1080×1350 | 278785 | `d6da30572cb5903ae9d7bd5d9dbcdaf6e257b2ae847ef16bc52e2a262bea1676` | `56509907fdaca4a72b47b1f40d4cc99ffe49d2a58735579bf2ef37f2c3ab7300` |
| card_03.jpg | 1080×1350 | 297044 | `c62bdaf3eda0eddd9ec4c4d2962a2cc0036ff564cb2957615b3ab63220dab81f` | `f3ff52301672c77eaddb385c6a8f540c74f20d3a97223c726316d26603430cd4` |
| card_04.jpg | 1080×1350 | 262718 | `cea68c0913159c87c1361c910c35c53374852c366cb9b9cf7ce8302e8d457ec4` | `68d59343c96d656b27727e61005ab3926cfec374ae7aa1e6a27f4748072ceaa1` |

## 공개 URL
- 디렉터리: `https://soyoon8176-ops.github.io/soyoon-office/social/img/2027-01-01/carryover-ig-salon-eye-jpg/`
- 각 `card_01.jpg`~`card_04.jpg`

## 리뷰 저장소(비공개 큐)
- `hyungwook3/pickle-publish-queue` 브랜치 `review/2027-01-01-ig-carryover-jpg-8` 커밋 `fa7f188d8aafaba66ae16a66cd5149e18cdb987c` — `queue/review/2027-01-01-ig-carryover-jpg-8/salon-eye/`
