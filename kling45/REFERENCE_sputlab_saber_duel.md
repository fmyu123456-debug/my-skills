# 레퍼런스 분석 — sputlab "AI Anime Saber Duel ⚔️ 45 Seconds, No Editing | Kling 4.5"

- 링크: https://www.youtube.com/shorts/6TJ-9bqVIZI
- 채널: sputlab – AI Films & Ads (연출·프롬프트: 김찬)
- 올린 시각: 2026-12-15 16:48 (미국 서부 시간) / 확인 시점 2026-12-16
- 확인 시점 숫자: 조회수 6,421 · 좋아요 174 (좋아요 비율 약 2.7%) · 댓글 12
- ※ 화면을 직접 본 분석이 아니다. 제작자가 설명란에 공개한 제작 방식을 정리한 것이다.

## 이 영상이 한 것 (제작자 공개 내용)
| 항목 | 내용 |
|---|---|
| 모델 | Kling 4.5 Preview |
| 길이 | 45초, **한 번 생성, 편집·후반 작업 없음** |
| 스타일 | 일본 2D 액션 애니 (사쿠가) |
| 구성 | 45초를 **22컷**으로 나눔 (컷당 평균 2초) |
| 컷마다 설계한 것 | 동작 · 이동 거리 · 카메라 워킹 · 이펙트 · 사운드를 타임라인에 맞춤 |
| 제목 훅 | "45 Seconds, No Editing" — 원본 그대로라는 점 자체가 볼거리 |

## 핵심 키워드 7개 (일본 애니 작화 문법)
| 키워드 | 뜻 | 프롬프트에서 하는 일 |
|---|---|---|
| Anticipation | 예비동작 | 치기 전에 몸을 뒤로 당기는 0.3초 |
| Explosive Acceleration | 폭발적 가속 | 멈춤 다음에 바로 최고 속도 |
| Smear Frames | 잔상 작화 | 칼·팔이 늘어나 보이는 모션 블러 |
| Impact Frames | 충격 작화 | 부딪히는 순간 흑백 반전·하얀 섬광 |
| Extreme Foreshortening | 극단적 원근 | 칼끝·주먹이 카메라 쪽으로 커짐 |
| Dynamic Camera Movement | 역동적 카메라 | 카메라가 같이 돌고 같이 날아감 |
| Follow Through | 후속 동작 | 휘두른 뒤 옷자락·머리카락이 늦게 따라옴 |

**리듬 공식:** 예비동작 → 순간 정지 → 폭발 가속 → 충돌(임팩트 프레임) → 후속 동작. 이걸 22번 반복하되 빠르기와 크기를 계속 바꾼다.

## 따라 만들 때 쓰는 프롬프트 틀 (9:16 세로, 45초)

```
Overall: 45-second Japanese 2D action anime (sakuga style), one generation, 9:16 vertical.
Exactly two characters: [A: 이름, 머리·옷·무기 디테일] and [B: 이름, 머리·옷·무기 디테일].
A stays on screen left, B on screen right at the start.
Location: [작고 구체적인 장소, 바닥 재질, 소품 2~3개, 시간대·빛].
Animation principles in every cut: anticipation before each strike, a held freeze,
explosive acceleration, smear frames on fast swings, white/black impact frames on
every clash, extreme foreshortening toward the camera, follow-through on hair and cloth.

Cut 1 (0–2s): [동작] / camera: [카메라] / FX: [이펙트] / sound: [소리]
Cut 2 (2–4s): ...
... (22컷까지, 컷당 큰 동작 1개)
Cut 22 (43–45s): [결말 포즈 — 칼 집어넣기 / 한 명 무릎 꿇기]

Sound: no music until Cut 3, then driving taiko-and-strings score; sword clangs,
whooshes, footstep scrapes; total silence for 1 second right before the final clash.
No dialogue (or one line at the end: "...").
No text, no subtitles, no logos on screen. Weapons never disappear or change hands
unless written.
```

## 빠른 버전 (돈 아끼는 순서)
1. 22컷 대본을 먼저 쓰고, 첫 컷 시작 프레임 이미지를 가장 낮은 화질로 뽑아 확인한다
2. 480p 드래프트 2개 (45초 × 초당 1크레딧 = 각 45크레딧, 힉스필드 기준)
3. 타격 선명도 / 얼굴·무기 유지 / 좌우 위치 / 결말 4가지를 보고 고른다
4. 고른 것만 1080p 업스케일 (45초 = 112.5크레딧)
