# my-skills — 분야별 Claude Code 플러그인 마켓플레이스

claude.ai에 고정해 둔 개인 플러그인 스킬 14개를 분야별 플러그인 8개로 정리하고 업그레이드한 것.
원본은 `original/`, 바뀐 내용은 `UPGRADE_NOTES.md`.

| 플러그인 | 스킬 |
|---|---|
| crested-gecko | crested-gecko-info-video, crested-gecko-new-format |
| pokemon | pokemon-fact-short, pokemon-new-format-short |
| romance | romance-video, romance-new-format-video, first-meet-ssul-reel |
| fashion | fashion-video |
| gaepalja | gaepalja-breed-carousel |
| plantae-blog | plantaegallery-blog-post |
| content-ops | reels-content-pipeline, ffmpeg-video-editor |
| productivity | grill-me, find-skills |

## Claude Code에 설치

1. 이 폴더를 GitHub 저장소로 올린다 (예: `내아이디/my-skills`).
2. Claude Code에서:
   ```
   /plugin marketplace add 내아이디/my-skills
   /plugin install crested-gecko@my-skills
   /plugin install pokemon@my-skills
   /plugin install romance@my-skills
   /plugin install fashion@my-skills
   /plugin install gaepalja@my-skills
   /plugin install plantae-blog@my-skills
   /plugin install content-ops@my-skills
   /plugin install productivity@my-skills
   ```
   또는 `/plugin` 메뉴에서 골라 설치.

로컬 폴더로 바로 쓰려면: `/plugin marketplace add ./my-skills-marketplace`

## claude.ai에도 업그레이드본 반영

`dist/` 안의 스킬별 zip을 claude.ai → 설정 → Capabilities → Skills에서 같은 이름 스킬에 업로드해 교체.
