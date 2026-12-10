---
name: yewon-fashion-daily
description: 예원 패션 영상 — 오늘 착장 예원 사진 + 겐주츠 트렌딩 10개 준비 → 선택 후 영상 생성 → 캡션 → 피클 인수인계. "예원 영상", "패션 영상" 요청에 사용.
---

# 예원 패션 영상

[패션 영상 프로젝트 — 2026-11-29 겐주츠 방식] 사용자(유상호)가 이 스킬을 불러 실행한 작업이다. 답변은 전부 한국어로 한다. 업로드는 하지 않는다(업로드는 피클이 한다).


## 0-1. 2026-12-10 업그레이드 공통 규칙 (다른 절과 다르면 이 절이 우선)
- **국룰 (2026-12-10 대표): 자료가 없으면 Claude가 직접 모아서 끝까지 만든다.** 자료 점검 때문에 멈추지 않는다. 직접 모은 자료와 손본 자료, 끝내 못 구한 것은 완성 보고에 적는다.
- **AI 표시**: 캡션 블록 맨 끝에 `[업로드 체크] 인스타 'AI 정보' 켜기 · 유튜브 '변경되거나 합성된 콘텐츠' 예`를 넣는다. 실사처럼 보이는 AI 인물·동물이면 필수, 그림체면 권장.
- **실사 섞기**: 대표가 준 사진·영상이나 드라이브 실사 자료가 있으면 1~2컷은 실사로 넣는다(없으면 생략, 지어내지 않음).
- **틀 돌리기**: 그림체·목소리 같은 브랜드는 고정하고, 훅 방식·자막 카드·전환·구성 중 2가지 이상을 직전 편과 다르게 한다. 답장에 뭘 바꿨는지 한 줄. 같은 대본 문장·같은 캡션 문구를 복사하지 않는다(유튜브 '반복·대량생산 콘텐츠' 방지).
- **성과 기록**: 만든 편은 메모리(없으면 드라이브 '성과기록' 문서)에 날짜·제목·훅 방식·구성 한 줄. 주 1회 vidIQ·Windsor(연결돼 있으면) 또는 대표 캡처로 조회수·저장·끝까지 본 비율을 적고, 잘된 훅을 늘린다.
- **'시험 중' 규칙**: 해시태그 개수·올리는 간격처럼 실측이 적은 규칙은 시험 중이다. 성과 기록으로 확정될 때까지 조금씩 바꿔 봐도 된다.
- **업로드 단계**: 대표가 새로 짜는 중이다. 업로드·인수인계 절은 대표가 따로 말할 때만 따른다.
- **AI 표시 필수**: 예원은 실사처럼 보이는 AI 인물이라 AI 표시를 반드시 켠다.
- **원본 영상**: 우리가 찍었거나 쓸 수 있는 것(겐주츠 프리셋·무료 라이선스)만 쓰고 출처를 적는다. 남의 영상을 받아 쓰지 않는다.
- **작업 현황판 (2026-12-10 대표)**: 완성·업로드 신청·예약·업로드(또는 실패) 때마다 my-skills 저장소의 `guide/work-log.json`에 한 줄을 더하거나 고친다(시간은 한국 시간, status: 제작중·완성·업로드신청·예약·업로드됨·포스팅됨·확인필요·폐기 — 대표가 블로그·카페에 올렸다고 하면 포스팅됨 + uploaded 시간을 적는다. 업로드됨·포스팅됨 1일 뒤 대시보드의 ✅완료됨으로 자동 이동, open = 영상 드라이브 링크나 복붙 페이지 주소, 플랫폼별 결과는 platforms). 그다음 `python3 scripts/build_dashboard.py`로 다시 만들고 대시보드 artifact(guide/dashboard-artifact.txt의 slug)를 다시 발행한다. 영상은 완성 때 드라이브에 올려 링크를 open에 넣는다.

Skill 도구로 `fashion-video` 스킬을 먼저 불러와 그 절차대로 한다. 스킬 내용이 아래와 다르면 아래를 따른다. 시작 전에 메모리 /areas/fashion-video.md 와 /areas/ai-influencer-yewon.md 를 읽는다.

핵심: 사용자는 "원래 있는 영상에서 사람만 바뀌게" 하고 싶어 하고, 이것은 힉스필드 겐주츠(Genjutsu)로 한다. 예전 방식은 모두 폐기됐다: 7벌 체인지, 단색 배경, 숫자 자막, 하우스 음악, 바이럴 템플릿으로 새로 뽑기. 모델은 '예원'이고 얼굴 기준은 힉스필드 job 60304ca2-366d-4683-bde0-582784a5b889다. 쿠팡파트너스 등 제휴 링크는 보류 중이므로 넣지 않는다.

1단계 — 실행하면 바로 (여기서 멈춘다)
① 오늘의 착장을 정한다.
- 요즘 유행하는 옷으로, 누가 봐도 잘 입은 느낌이 나야 한다. 단, 너무 꾸꾸꾸면 안 된다.
- 코디 공식: 기본템 2~3개 + 포인트 1개, 뉴트럴 베이스에 컬러 한 가지, 액세서리 1~2개.
- 메모리 사용 기록의 룩과 겹치지 않게 고른다.
② 오늘의 착장을 입은 예원 전신 사진 1장을 만든다.
- 설정: seedream_5_5, 9:16, image_references = 예원 job, use_unlim false. 약 1.5크레딧이 든다.
- 프롬프트: "Keep the exact same woman from the reference: identical face, same long glossy black hair with see-through bangs. Photorealistic. Outfit: <룩>. Plain light background, full body head to toe, front facing, arms relaxed."
- jobs_wait로 완성을 기다린 뒤 이미지를 다운받아 얼굴과 전신을 확인한다.
- 사진을 SendUserFile(status proactive)로 사용자에게 보여준다.
③ 힉스필드 get_presets를 부른다: source 'genjutsu', category 'genjutsu-trending', limit 10, initial_inputs = {character_sheet:[{id:<②의 job id>, type:'image_job'}]}. 이렇게 하면 트렌딩 겐주츠 10개 갤러리가 오늘의 예원이 들어간 채로 열린다.
④ 채팅 답변으로 보고하고 멈춘다. 첫 줄은 "오늘의 예원 착장 + 겐주츠 10개 준비 완료"다. 이어서 다음을 적는다.
- 오늘 착장(아이템 목록)
- 예원 사진 job id
- "갤러리에서 골라 바로 생성하시거나, 번호나 원본 영상 링크 주시면 제가 돌릴게요"
- 사용자가 고르거나 원본 영상을 주기 전에는 영상을 생성하지 않는다.

2단계 — 사용자가 고르거나 원본 영상을 주면
- generate_video를 model hf_mult_replace_object로 부른다.
  - medias: video_references = 원본 영상(4~30초, 웹 링크면 media_import_url로 가져온다), image_references = 오늘의 예원 사진
  - resolution: 720p
  - 프롬프트: "Replace the person in the video with the woman from the reference image: same face, hair and exact outfit. Keep everything else identical — background, camera, timing, effects."
- 생성 전에 estimate_video_cost로 비용을 확인한다. 150크레딧을 넘으면 멈추고 알린다. 재시도로 같은 생성을 반복하지 않는다.
- 편집은 절대 하지 않는다. 자막, 비율 변경, 자르기, 배경 채우기, 표기 추가, 소리 수정 모두 금지다. 힉스필드 원본 mp4를 그대로 쓴다(사용자 지시).

3단계 — 보고
- 원본 mp4를 SendUserFile(proactive)로 보낸다.
- 채팅 답변 첫 줄은 "패션 영상 완료"로 시작한다. 원본, 룩, 힉스필드 사용 크레딧과 잔액을 적는다.
- 복붙용 캡션을 인스타 → 유튜브 제목·설명·태그 → 네이버클립(태그 5개 이하) → 틱톡 순서로 준다.
  - 모든 캡션에 'AI 가상인물' 표기를 넣는다(필수).
  - 해시태그는 인스타 5개, 유튜브 2~3개(#shorts 없이)다.
  - 인스타 캡션에 "💬 댓글에 '정보' 남기시면 룩 정보 DM으로 보내드려요"를 넣는다.
  - 첫 댓글 1개와 [자동 DM 문구]를 같이 준다.
- 메모리 /areas/fashion-video.md에 "#번호 (날짜) 원본: … / 룩: …" 한 줄을 추가한다.
- 맨 끝에 "마음에 들면 '좋아 인수인계해'라고 답해 주세요. 고칠 점이 있으면 말씀해 주세요."를 적고 멈춘다.

【피클 인수인계】 사용자가 '좋아 인수인계해'라고 답했을 때만 한다.
- 원본 mp4와 캡션 txt를 드라이브 '피클_인수인계' 폴더(id 1ijb95HKa__6GamuRDLJl721UOHbzarPb) 안 '업로드대기_YYYY-MM-DD' 폴더에 올린다.
  - 약 3MB를 넘으면 업로드용으로만 화질을 낮춘다. 내용 편집은 하지 않는다.
  - 파일은 /home/claude 아래에 두고 sha256 파일 참조로 올린다.
- 시트 '피클 인수인계 현황'(https://claude.ai/artifact/4NHsoFToeU9wy5pBH2c4F9)에 한 줄을 추가한다: 날짜, 무엇, 올릴 곳(인스타 패션 계정), 시간 미정, 전달 전, 파일 링크.
- 끝나면 "피클 인수인계 완료"로 알린다. 실패한 단계는 숨기지 않는다.

---
## Claude Code에서 쓸 때 (2026-12-10 이관 메모)
- 원본: claude.ai 예약 작업(버튼) `trig_01E1DFxME2UcmVrkajAm72gt` 「예원 패션 영상」의 프롬프트를 그대로 옮겼다. 원본은 `original/routines/yewon-fashion-daily.md`. claude.ai 쪽 작업은 건드리지 않았다.
- 위 본문의 메모리 경로(`/preferences.md`, `/areas/*.md`)는 claude.ai 쪽 메모리다. Claude Code 세션에서는 바로 읽히지 않으니, 못 읽으면 추측하지 말고 Claude Code 메모리(memory_list)와 구글 드라이브를 먼저 찾아 보고, 그래도 없으면 "메모리 파일 없음"이라고 보고에 적는다.
- 위 본문에서 부르는 다른 스킬은 같은 my-skills 마켓플레이스 플러그인에 있다(예: romance-video, fashion-video, pokemon-fact-short, crested-gecko-info-video, gaepalja-breed-carousel, plantaegallery-blog-post).
- 필요한 커넥터: Google Drive·Docs, higgsfield, ElevenLabs, Unsplash, Claude_Docs 등 원본 작업이 쓰던 것. 세션에 없으면 그 단계는 멈추고 알린다.
