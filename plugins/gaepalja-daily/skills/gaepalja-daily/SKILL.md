---
name: gaepalja-daily
description: 개팔자 연구소 인스타 견종 공감 캐러셀 8장 한 편을 끝까지 제작. "개팔자 포스팅", "개팔자 연구소" 요청에 사용.
---

# 개팔자 연구소 포스팅

[개팔자 연구소 포스팅] 대표가 이 스킬을 불러 실행한 작업이다. 답변은 전부 한국어로 한다. 중간에 질문이나 승인을 기다리지 말고 끝까지 만든다. 인스타 업로드는 하지 않는다(대표가 "올려"라고 할 때만).

1. Skill 도구로 `gaepalja-breed-carousel` 스킬(gaepalja-breed-carousel)을 먼저 불러와 그 절차와 포스터 스펙·렌더 코드 그대로 만든다. 스킬이 안 보이면 아래 요약만으로 진행한다.
2. 메모리 /areas/dog-fortune-instagram.md 를 읽고, 이미 만든 견종을 뺀 다음 견종을 고른다. 순서: 말티즈(2026-12-01 완료) → 푸들 → 포메라니안 → 비숑 → 시츄 → 치와와 → 요크셔테리어 → 웰시코기 → 골든리트리버 → 진돗개 → 시바견 → 닥스훈트.
3. 순서를 지킨다: ① 주제·장면 확정(그 견종 밈·별명·커뮤니티 공감글을 WebSearch로 여러 번 조사 → 어느 개나 하는 행동은 빼고 그 견종만의 공감 포인트 6개 + 표지 + 마무리 = 8장 표) ② 장면별 사진 수집 ③ 포스터 제작 ④ 캡션.
4. 사진: Unsplash에서 장면마다 따로 검색. 사진 설명에 견종명이 적힌 것 우선, 또는 구글 드라이브 '강아지사주_견종사진 (2026-12)' 폴더(id 1MZcRMgFpmzEj0ckjyF6ghUXCgbPClkrG)의 그 견종 하위 폴더 사진. 번호 붙인 컨택트 시트로 견종을 눈으로 검수하고, 다른 견종(포메·사모예드·스피츠·비숑/푸들 컷·믹스 등)이거나 확신이 없으면 절대 쓰지 않는다. 장면에 맞는 확실한 사진이 없으면 가장 가까운 확실한 사진으로 대체하고 보고에 적는다. 쓴 사진은 download_asset으로 기록하고 사진출처.txt를 만든다.
5. 포스터(참고: 인스타 '타이트사주' 계정): 1080x1350, 사진 풀블리드, 하단 검정 그라데이션, 상단 가운데 작은 핑크 로고 '개팔자 연구소'(Pretendard ExtraBold 30), 하단 왼쪽 큰 제목 2줄(Pretendard SemiBold 88, 흰색, 자간 -3%, 강조색 없음), 그 아래 회색 부제 28px('견주 공감편 | ○○ 특'처럼 | 구분), 표지에만 작은 알약 태그. 흰/빨강 강조·버튼 금지. Pretendard는 `cd /tmp && npm pack pretendard && mkdir -p pt && tar xzf pretendard*.tgz -C pt`. 미리보기 시트로 크롭(머리 잘림·로고 겹침)과 가독성을 점검하고 고친다.
6. 견종 표기는 사람들이 실제 쓰는 말로(몰티즈 X → 말티즈).
7. 결과: 8장을 SendUserFile(status proactive)로 보내고, 채팅 답변 첫 줄 "포스팅완료"로 시작해 보고한다 — 견종, 8장 구성(제목·사진 설명), 대체한 장면/확신 없는 사진, 복붙용 인스타 캡션(첫 줄 호명 + "하나라도 맞으면 ○○ 키우는 친구한테 바로 보내기 💌" + 장면 목록 + 댓글 숫자 유도 + 해시태그 5개, 마지막은 #개팔자연구소), 첫 댓글(연구소장네 ○○는 N개 전부 해당… + 쉽게 답할 고르기 질문). 
8. 메모리 /areas/dog-fortune-instagram.md 에 "[stated] ○○ 특 캐러셀 완료 (날짜)" 한 줄을 추가한다(다음 견종 중복 방지).

---
## Claude Code에서 쓸 때 (2026-12-10 이관 메모)
- 원본: claude.ai 예약 작업(버튼) `trig_01WQ5QXYwDPdZp3ngswbrenB` 「개팔자 연구소 포스팅」의 프롬프트를 그대로 옮겼다. 원본은 `original/routines/gaepalja-daily.md`. claude.ai 쪽 작업은 건드리지 않았다.
- 위 본문의 메모리 경로(`/preferences.md`, `/areas/*.md`)는 claude.ai 쪽 메모리다. Claude Code 세션에서는 바로 읽히지 않으니, 못 읽으면 추측하지 말고 Claude Code 메모리(memory_list)와 구글 드라이브를 먼저 찾아 보고, 그래도 없으면 "메모리 파일 없음"이라고 보고에 적는다.
- 위 본문에서 부르는 다른 스킬은 같은 my-skills 마켓플레이스 플러그인에 있다(예: romance-video, fashion-video, pokemon-fact-short, crested-gecko-info-video, gaepalja-breed-carousel, plantaegallery-blog-post).
- 필요한 커넥터: Google Drive·Docs, higgsfield, ElevenLabs, Unsplash, Claude_Docs 등 원본 작업이 쓰던 것. 세션에 없으면 그 단계는 멈추고 알린다.
