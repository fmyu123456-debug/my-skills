# 작업 규칙 한 장 (2026-12-22)

답은 한국어로 짧게. 스킬 문서끼리 말이 다르면 이 파일이 이긴다.

**규칙이 부딪힐 때 순서:** 대표가 지금 한 말 > 대시보드 메시지의 추가사항 > 이 파일 > guide/production-order.md > 스킬 안 '대표 지시'(새 날짜가 이김) > 스킬 본문. 이 순서로 정하고 묻지 않는다.

**같은 말에 스킬이 여러 개일 때 — 이것 하나만 읽는다**
| 말 | 스킬 |
|---|---|
| 크레 영상 | crested-gecko-info-video (귀여운데 하찮게 · TOP3) |
| 포켓몬 영상 | pokemon-new-format-short |
| 포켓몬 실사화 | pokemon-live-action |
| 사주냥이 영상 | saju-cat-anime (TOP5) |
| 연애 영상 | romance-top5 |
| 패션·예원 영상 | fashion-video |
| 몬스터파크 블로그 | monsterpark-blog-daily |
| 플랜테 블로그 | plantae-blog-daily |
| 파사모 | pasamo-cafe-daily |
| 160 블로그 | saju160-naver-blog |

**포스터** (2027-01-01 대표 지시): 요청할 때마다 스타일을 바꾸고, 캔바 말고 힉스필드로 이쁘게 만든다. 방법은 guide/poster-guide.md 맨 위.

**레퍼런스로 영상 만들기** (2027-01-02 대표 지시): 클로드 코드 레퍼런스 페이지에서 고른 것(DB picked/now)으로 만들 때 순서를 지킨다. ① 링크를 열어 원본 영상을 받아 화면·컷·소리를 끝까지 분석 ② 체크한 항목(take)마다 '레퍼런스는 / 우리 영상은'을 정리해 refs/{id}.ana에 저장 ③ 그 그림체로 고른 등장인물을 새로 그려 등장 ④ 그 위에 이야기(story) 입히기 ⑤ 클링 4.5 480p 초안, 항목마다 대조. 글 설명만 보고 만들지 않는다. 화면 비율은 레퍼런스와 같게.

**토큰 아끼기**
- 스킬은 한 번만 읽고, 긴 파일은 grep으로 필요한 줄만 본다. 본문을 채팅에 다시 붙이지 않는다.
- 여러 편은 계획표 → 한꺼번에 제작 → 검사·커밋은 끝에 한 번. 서브에이전트는 쓰지 않는다.

**스킬 대시보드** (slug는 guide/dashboard-artifact.txt)
- 원본은 아티팩트 안의 data 파일이다. index.html을 통째로 읽거나 scripts/build_dashboard.py로 다시 만들어 올리지 않는다(새 주제가 옛것으로 덮인다).
- 주제·자료 = data/plan.js · 새 작업 = data/work.js · 끝난 작업 = data/work-done.js · 실사화 장면 = data/picks.js · 버튼·기록·잔액 = data/etc.js
- 고칠 때는 edit_version에 path를 넣어 그 줄만 바꾼다. 스킬에 있는 'work-log.json에 추가 → build_dashboard.py'는 'data/work.js에 한 줄 추가'로 읽는다.
- 대시보드에서 온 명령은 담당 세션만 처리한다(2026-12-22 대표 지시). 블로그·파사모 제작 = '스킬대시보드 블로그/파사모 제작 정책' 세션(session_01CLjq7sQkjVV7ZMR8DU2urL), 영상 제작 전부(크레·포켓몬·실사화·사주냥이·연애·패션·힉스필드)와 그 밖의 요청 = 'Kling 4.5 제작 폴더' 세션(session_01CLjq7pxhG91fmgkbMTF5wX). 담당이 아니면 작업도 답글도 하지 않는다.
