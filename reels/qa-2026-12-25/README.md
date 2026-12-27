# 2026-12-25 YouTube 3편 기존 MP4 QA 증빙 (마야 2026-12-28 04:24 지시)

- 대상: 누적 YouTube `12/25` 3편 — 채원 세탁망 · 유나 패딩 · 다인 무료취소
- 원칙: **새 영상 생성 0**, 기존 정확 SHA-256 MP4만 사용. `queue/` 수정·승인·예약·발행 없음(3건 모두 `status: held` 그대로).
- 원격 출처: `hyungwook3/pickle-publish-queue` `main`, `queue/images/2026-12-24/` = `queue/video_incoming/` (바이트 동일)

## 파일
- `qa-2026-12-25-chaewon.jpg` — 채원 세탁망 콘택트시트 17타일(훅 1.0/1.5/2.0s + 자막카드 13 + END 35.5s)
- `qa-2026-12-25-yuna.jpg` — 유나 패딩 콘택트시트 16타일(훅 3 + 자막카드 12 + END)
- `qa-2026-12-25-dain.jpg` — 다인 무료취소 콘택트시트 16타일(훅 3 + 자막카드 12 + END)
- `meta.json` — ffprobe·volumedetect·ebur128·silencedetect·RMS 엔벨로프·자막카드별 음량·육안 소견·미확인 항목 전체

## SHA-256 (원격 3파일 `sha256sum` 일치)
| 편 | 파일 | SHA-256 | 크기 |
|---|---|---|---|
| 채원 | `queue/images/2026-12-24/2026-12-24-chaewon-laundry-direct-final.mp4` | `984ea434b5a839295453a2e8564655a3c042f73170a7b2833ef07cd43fad09eb` | 29,238,867 B |
| 유나 | `queue/images/2026-12-24/2026-12-24-yuna-padding-direct-final.mp4` | `8d113a0eaa9b5a2be11cd2df018e8d26165f6748bc6b7c3e4a9ae9e8e3ac3b71` | 24,066,028 B |
| 다인 | `queue/images/2026-12-24/2026-12-24-dain-freecancel-direct-final.mp4` | `c533a391b475d1e3ad17da738e92fbdd14e4cf95942a298b5bf0b7497d1d252f` | 26,702,001 B |

## 공통 실측 (ffprobe/ffmpeg n9.0.2, 로컬 비용 0)
- 컨테이너 36.100s · 영상 1080×1920 30fps H.264 High yuv420p 1082프레임(36.0667s) · 오디오 AAC LC 48kHz stereo 36.100s
- `-45dB:d=1.0` 묵음: 3편 모두 0건

## 편별 음량
| 편 | volumedetect mean/max | LUFS (I) | LRA | True Peak | `-35dB:d=0.30` 묵음 |
|---|---|---|---|---|---|
| 채원 | -18.9 / -1.4 dB | -15.5 | 3.8 | -1.3 dBFS | 10.62–11.75s (1.13s) 1건 |
| 유나 | -18.3 / -1.4 dB | -14.6 | 4.3 | -1.4 dBFS | 0건 |
| 다인 | -17.3 / -1.3 dB | -14.5 | 2.8 | -1.3 dBFS | 0건 (아래 저역 플로어) |

- 자막 카드별(13/12/12) 실측 구간 RMS: 채원 -20.2~-30.7 dB · 유나 -20.4~-24.9 dB · 다인 -17.1~-20.8 dB → 모든 카드 구간에 발화 에너지 존재.
- **다인 특이사항**: 전 구간 저역 플로어(~-25 dB RMS, 50~70Hz+배음, 비주기)가 깔려 `-35dB` 묵음이 0건. 원본 나레이션 mp3(`work/reel-safearea-1225/prod/audio/dain-final-audio.mp3`)에도 동일(10th pct -26.3 dB) — 렌더 문제 아닌 원본 특성. 채원 10th pct -42.5 dB, 유나 -37.7 dB로 해당 없음. 배경음/험 여부는 청취 미확인.

## 공개 상태 대조 (익명)
- YouTube 공개 RSS(`UCnoS0I9yCj320dVj8J0dt3w`) 15건 최신 = `2026-12-24T09:03:08Z`(18:03 KST) `dR9Gr2UgfUI`. 12/25 3편 제목 미노출 → 공개 게시 0건.
- 비공개·예약 목록은 로그인 필요(클라우드 로그인 금지) → 미확인, PC 발행 전 유튜브 스튜디오 대조 필요.

## 미확인 (정직)
- 로컬 STT 미설치(whisper/faster_whisper/vosk 없음) · 청취 불가 → 실제 발음·자막 완전 일치·립싱크 최종 확인 미수행.
- 콘택트시트는 정지 프레임이므로 입 모양 열림/닫힘 변화만 확인.
