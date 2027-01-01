# carryover-ig-trip-jozankei-jpg — 2027-01-01 이월 IG TRIP 조잔케이 당일 온천 4장 1080×1350 JPG 변환 검증 증거

- 지시: 마야 2027-01-01 16:17:35 KST `#인스타-스레드-x` `C0CTM0QQFLN` `thread_ts=1798625872.268579` `ts=1798787855.773439` — TRIP 12/30 이월 조잔케이 4장 규격 변환
- 대상: tripbudgetnote · `IG261230-CO-TRIP-01-jozankei-daytrip` · 삿포로 근교 조잔케이 온천, 숙박 없이 당일치기
- 원본 PNG: `queue/review/2027-01-01-carryover-ig-trip-jozankei-assets` @ `review/2027-01-01-maya-ig-trip-jozankei-carryover` `8712aeb0` (무변경 보존)
- 상태: `review_only` · 예약 0 · 큐 적재 0 · 발행 0
- 변환: Pillow `Image.resize((1080,1350), LANCZOS)` → `save(JPEG, quality=93, subsampling=0, optimize=True, progressive=False)` — 1122×1402 전체 프레임 리샘플(가로세로비 차이 0.036%, 잘라낸 픽셀 0)
- 검증: 전 장 `size==(1080,1350)` · `JpegImagePlugin.get_sampling()==0`(4:4:4) · 리샘플 원본 대비 PSNR 40.71~42.56 dB · contact sheet 육안 확인(문구·숫자·AI 배지·페이지 번호 그대로, 잘림 0)

| 파일 | 해상도 | 바이트 | SHA-256 | 원본 PNG SHA-256 |
|---|---|---|---|---|
| card_01.jpg | 1080×1350 | 609219 | `299e25c2cb1d0d7128db61a993272bfd723e2ca1c63678a97a2f5e3eee82e7a9` | `52466264ac68a5b248d76475ac6779dce7f683a4a2d66808879f6dc993e13b14` |
| card_02.jpg | 1080×1350 | 487841 | `d4f97623850bdf910393f88d59c51dd56a125ddb17fc93a8f034e69f92400552` | `4835f6720779ea8cb290f8bf30e20db5cbcdcb0981968e52bf43bf42171d4fc0` |
| card_03.jpg | 1080×1350 | 540411 | `b0752db6eb706578c785844fb09934487c2eaa79efa26f12b484f3eefa9be2d9` | `15da5b860c09399f5408009248a4eec4dd7663d85bb3f387803a41a5986b4e7f` |
| card_04.jpg | 1080×1350 | 528171 | `c3d6f2989ec207b6185039357cd7390051544530acda845fafa7ab2a62073e2a` | `49ad4cdae45cbacd7b451cd98233f4dee89cb27bc39e0cd8c334290008170e4b` |

## 공개 URL
- 디렉터리: `https://soyoon8176-ops.github.io/soyoon-office/social/img/2027-01-01/carryover-ig-trip-jozankei-jpg/`
- 각 `card_01.jpg`~`card_04.jpg`

## 리뷰 저장소(비공개 큐)
- `hyungwook3/pickle-publish-queue` 브랜치 `review/2027-01-01-ig-carryover-trip-jozankei-jpg` 커밋 `c12b21fc7ce7ee9190606efc384774c0abfd69e3` — `queue/review/2027-01-01-ig-carryover-trip-jozankei-jpg/trip-jozankei/`
- 16장 전체는 `main` `queue/review/2027-01-01-ig-carryover-jpg/`에 별도 복사(별도 커밋)
