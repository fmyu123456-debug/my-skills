---
name: skill-upgrade
description: "대표가 '업그레이드해', '스킬 업그레이드해', '대시보드 갱신해'라고 하면 my-skills 저장소의 스킬을 고치고(말한 내용이 있으면) → 버전 올리기 → 업그레이드 기록 → 스킬 대시보드(guide/skill-dashboard.html)와 대시보드 Artifact를 자동으로 다시 만들고 → 작업 브랜치에 커밋·푸시까지 한 번에 하는 버튼. 트리거: '업그레이드해', '스킬 업그레이드', '대시보드 갱신', '대시보드 업데이트'. 쓰지 말 것: 블로그·영상 제작 자체."
---

# 스킬 업그레이드 버튼 (대시보드 자동 갱신)

답변은 한국어. 대표가 "업그레이드해"라고 하면 아래를 **끝까지 한 번에** 한다. "업그레이드해"는 대표가 이 저장소의 작업 브랜치에 커밋·푸시하는 것까지 허락한 말이다(2026-12-10 대표 지시: "내가 업그레이드해 라고 하면 자동으로 업데이트 되도록").

## 순서
1. **무엇을 고칠지**
   - 대표가 같은 말이나 바로 앞 대화에서 바꿀 내용을 말했으면 그대로 해당 SKILL.md를 고친다(대표 결정은 날짜를 붙인 절로, 기존 절과 다르면 "이 절이 우선"이라고 적는다).
   - 바꿀 내용 없이 "업그레이드해"만 했으면: 메모리·드라이브 '성과기록'에서 잘된/안 된 구성을 보고 고칠 점을 3개 이내로 고른 뒤 바로 반영한다. 근거가 없으면 스킬은 그대로 두고 대시보드만 갱신한다.
   - 금지 사항(가격 지어내기, 협력사, 출고 사진 등)과 대표가 이미 정한 결정은 바꾸지 않는다.
2. **버전 올리기**: 저장소 루트에서 `python3 scripts/bump_versions.py` (바뀐 플러그인만 가운데 숫자 +1).
3. **기록**: `guide/CHANGELOG.md` 맨 위(제목 바로 아래)에 `## 날짜 (차수) 한 줄 제목` + 바꾼 것 `- ...` 목록을 추가한다.
4. **대시보드 다시 만들기**: `python3 scripts/build_dashboard.py` → `guide/skill-dashboard.html`.
5. **대시보드 Artifact 갱신**: `guide/dashboard-artifact.txt`에 적힌 slug로 claude-artifacts `publish_files`(files: index.html ← guide/skill-dashboard.html, 먼저 get_artifact로 base_version 확인)로 다시 올린다. 파일이 없으면 새로 만들고 slug를 그 파일에 적는다. Artifact 도구가 없으면 이 단계는 건너뛰고 알린다.
6. **커밋·푸시**: 작업 브랜치(세션이 정해 준 브랜치, 없으면 현재 브랜치)에 `git add -A plugins .claude-plugin guide scripts` → 커밋 메시지 "스킬 업그레이드: (한 줄 요약)" → push. 실패하면 숨기지 말고 알린다.
7. **보고**: 바꾼 스킬과 내용 표, 올린 버전, 대시보드 링크, 커밋 결과. 마지막 줄 "대시보드 갱신 완료".

## 대시보드에 새 플러그인 넣기
새 플러그인을 만들면 `scripts/build_dashboard.py`의 `CATS` 목록에 그 플러그인 이름을 맞는 분야에 넣는다(안 넣으면 대시보드에 안 보인다).


## 작업 현황판 (2026-12-10)
대시보드 맨 위 '작업 현황'은 `guide/work-log.json`에서 온다. 업그레이드 때도 이 파일이 바뀌었으면 같이 다시 만든다. 대표가 "현황 갱신"이라고 하면 work-log만 고치고 대시보드를 다시 발행한다.

## 남은 크레딧 표시 (2026-12-11 대표 지시)
- 대시보드를 다시 만들 때마다 `mcp__higgsfield__balance`(credits)와 `mcp__ElevenLabs__account_get_usage`(character_limit − character_count, 초기화 날짜)를 불러 `guide/balances.json`을 고친 뒤 build_dashboard.py를 돌린다. 작업 현황 '합계' 줄 옆에 '남은 크레딧'으로 나온다.
