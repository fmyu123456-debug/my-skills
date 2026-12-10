# my-skills — 분야별 Claude Code 플러그인 마켓플레이스

claude.ai에 고정해 둔 개인 플러그인 스킬 14개를 분야별 플러그인 8개로 정리하고 업그레이드한 것.
원본은 `original/`, 바뀐 내용은 `UPGRADE_NOTES.md`.

| 플러그인 | 스킬 |
|---|---|
| crested-gecko | crested-gecko-info-video, crested-gecko-new-format |
| pokemon | pokemon-fact-short, pokemon-new-format-short, pokemon-live-action |
| romance | romance-video, romance-new-format-video, first-meet-ssul-reel |
| fashion | fashion-video |
| gaepalja | gaepalja-breed-carousel |
| plantae-blog | plantaegallery-blog-post |
| content-ops | reels-content-pipeline, ffmpeg-video-editor |
| productivity | grill-me, find-skills |
| gaepalja-daily | gaepalja-daily (claude.ai 예약 작업 이관, 원본 `original/routines/gaepalja-daily.md`) |
| monsterpark-blog-daily | monsterpark-blog-daily (claude.ai 예약 작업 이관, 원본 `original/routines/monsterpark-blog-daily.md`) |
| monsterpark-video-daily | monsterpark-video-daily (claude.ai 예약 작업 이관, 원본 `original/routines/monsterpark-video-daily.md`) |
| pasamo-cafe-daily | pasamo-cafe-daily (claude.ai 예약 작업 이관, 원본 `original/routines/pasamo-cafe-daily.md`) |
| plantae-blog-daily | plantae-blog-daily (claude.ai 예약 작업 이관, 원본 `original/routines/plantae-blog-daily.md`) |
| plantae-video-daily | plantae-video-daily (claude.ai 예약 작업 이관, 원본 `original/routines/plantae-video-daily.md`) |
| romance-court-daily | romance-court-daily (claude.ai 예약 작업 이관, 원본 `original/routines/romance-court-daily.md`) |
| yewon-fashion-daily | yewon-fashion-daily (claude.ai 예약 작업 이관, 원본 `original/routines/yewon-fashion-daily.md`) |

## Claude Code에 설치

1. 이 폴더를 GitHub 저장소로 올린다 (`fmyu123456-debug/my-skills`, 업로드 완료).
2. Claude Code에서:
   ```
   /plugin marketplace add fmyu123456-debug/my-skills
   /plugin install crested-gecko@my-skills
   /plugin install pokemon@my-skills
   /plugin install romance@my-skills
   /plugin install fashion@my-skills
   /plugin install gaepalja@my-skills
   /plugin install plantae-blog@my-skills
   /plugin install content-ops@my-skills
   /plugin install productivity@my-skills
   /plugin install gaepalja-daily@my-skills
   /plugin install monsterpark-blog-daily@my-skills
   /plugin install monsterpark-video-daily@my-skills
   /plugin install pasamo-cafe-daily@my-skills
   /plugin install plantae-blog-daily@my-skills
   /plugin install plantae-video-daily@my-skills
   /plugin install romance-court-daily@my-skills
   /plugin install yewon-fashion-daily@my-skills
   ```
   또는 `/plugin` 메뉴에서 골라 설치.

로컬 폴더로 바로 쓰려면: `/plugin marketplace add ./my-skills-marketplace`

## 참고

claude.ai 대화창의 기존 스킬은 건드리지 않는다. 이 마켓플레이스는 Claude Code에 새로 등록하는 용도다.

## 사용 가이드

스킬별 버튼(말할 문장), 진행 순서, 멈추는 지점: https://claude.ai/artifact/1obC3LwpztqqW5xbhkbMaw (원본: guide/skill-remote.html)

## 공용 자료
모든 스킬은 홍보 자료가 필요하면 [shared/DRIVE_ASSETS.md](shared/DRIVE_ASSETS.md)의 구글드라이브 지도부터 본다.
