# carryover-ig-soyoon-ev-jpg — 2027-01-01 이월 IG 4장 1080×1350 JPG 변환 검증 증거

- 지시: 마야 2027-01-01 15:42:40 / 16:07:06 KST `#인스타-스레드-x` `C0CTM0QQFLN` `thread_ts=1798625872.268579` — 12/30 이월 IG 8장 규격 변환만(원문·텍스트·이미지 내용 변경 금지, 크롭 최소, 예약/발행 금지)
- 대상: soyoon8176 · `IG261230-CO-SOYOON-01-ev-subsidy-check` · 2027 전기차 보조금 신청 전 3가지 먼저 확인
- 원본 PNG: `queue/review/2027-01-01-carryover-ig-soyoon-ev-assets` @ `review/2027-01-01-maya-ig-soyoon-ev-carryover` `47109437` (무변경 보존)
- 상태: `review_only` · 예약 0 · 큐 적재 0 · 발행 0
- 변환: Pillow `Image.resize((1080,1350), LANCZOS)` → `save(JPEG, quality=93, subsampling=0, optimize=True, progressive=False)` — 1122×1402 전체 프레임 리샘플(가로세로비 차이 0.036%, 잘라낸 픽셀 0)
- 검증: 전 장 `size==(1080,1350)` · `JpegImagePlugin.get_sampling()==0`(4:4:4) · 리샘플 원본 대비 PSNR 43.9~46.2 dB · contact-sheet 육안 확인(문구·숫자·AI 배지·페이지 번호 그대로, 잘림 0)

| 파일 | 해상도 | 바이트 | SHA-256 | 원본 PNG SHA-256 |
|---|---|---|---|---|
| card_01.jpg | 1080×1350 | 414276 | `2b4bb454bc7a689404f3e95713637528173a5170962087e0ee1013ca01e44225` | `ea13904f93816766513ab2b844d50ce1f5289c22f60eb7af1408dd1d72cc5167` |
| card_02.jpg | 1080×1350 | 317615 | `c6d0b405860a0247b9ca07c6754875d29e09463329586ff525aa0277d5bb3d05` | `82b868b40e246704e1bc9d9b16afc6948842074c89088040bad1b9eca1534bc1` |
| card_03.jpg | 1080×1350 | 323235 | `fa60c32b6f06126ea7513f1c7d48488736ac6932d17f4176a85e10ceccad2afd` | `ae0e4904bb1bc88968cd8ec5f95970b02553f69f526bddbac62091d75213212b` |
| card_04.jpg | 1080×1350 | 308439 | `ea8b70eeda7f38320adaf45a5ec1c0bca3689305850a984054e065d9c0a274b9` | `21f9f1faec3371da07c31ee88d15d465067d48533082e775a5b9b261f521d541` |

## 공개 URL
- 디렉터리: `https://soyoon8176-ops.github.io/soyoon-office/social/img/2027-01-01/carryover-ig-soyoon-ev-jpg/`
- 각 `card_01.jpg`~`card_04.jpg`

## 리뷰 저장소(비공개 큐)
- `hyungwook3/pickle-publish-queue` 브랜치 `review/2027-01-01-ig-carryover-jpg-8` 커밋 `fa7f188d8aafaba66ae16a66cd5149e18cdb987c` — `queue/review/2027-01-01-ig-carryover-jpg-8/soyoon-ev/`
