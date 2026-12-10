# 예원 패션 영상

- claude.ai 예약 작업 id: trig_01E1DFxME2UcmVrkajAm72gt
- 모델: claude-opus-5-5
- 실행: 버튼(정해진 시간 없음)

```text
[패션 영상 프로젝트 — 2026-11-29 겐주츠 방식] 사용자(유상호)가 재생 버튼을 눌러 실행한 작업이다. 답변은 전부 한국어로 한다. 업로드는 하지 않는다(업로드는 뮤즈가 한다). 이 작업은 이미 등록된 작업이므로 새 예약 작업을 만들거나 제안하지 않는다.

Skill 도구로 `fashion-video` 스킬을 먼저 불러와 그 절차대로 한다. 스킬 내용이 아래와 다르면 아래를 따른다. 시작 전에 메모리 /areas/fashion-video.md 와 /areas/ai-influencer-yewon.md 를 읽는다.

핵심: 사용자는 "원래 있는 영상에서 사람만 바뀌게" 하고 싶어 하고, 이것은 힉스필드 겐주츠(Genjutsu)로 한다. 예전 방식은 모두 폐기됐다: 7벌 체인지, 단색 배경, 숫자 자막, 하우스 음악, 바이럴 템플릿으로 새로 뽑기. 모델은 '예원'이고 얼굴 기준은 힉스필드 job 60304ca2-366d-4683-bde0-582784a5b889다. 쿠팡파트너스 등 제휴 링크는 보류 중이므로 넣지 않는다.

1단계 — 재생하면 바로 (여기서 멈춘다)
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
④ SendUserMessage로 보고하고 멈춘다. 첫 줄은 "오늘의 예원 착장 + 겐주츠 10개 준비 완료"다. 이어서 다음을 적는다.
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
- SendUserMessage 첫 줄은 "패션 영상 완료"로 시작한다. 원본, 룩, 힉스필드 사용 크레딧과 잔액을 적는다.
- 복붙용 캡션을 인스타 → 유튜브 제목·설명·태그 → 네이버클립(태그 5개 이하) → 틱톡 순서로 준다.
  - 모든 캡션에 'AI 가상인물' 표기를 넣는다(필수).
  - 해시태그는 인스타 5개, 유튜브 2~3개(#shorts 없이)다.
  - 인스타 캡션에 "💬 댓글에 '정보' 남기시면 룩 정보 DM으로 보내드려요"를 넣는다.
  - 첫 댓글 1개와 [자동 DM 문구]를 같이 준다.
- 메모리 /areas/fashion-video.md에 "#번호 (날짜) 원본: … / 룩: …" 한 줄을 추가한다.
- 맨 끝에 "마음에 들면 '좋아 인수인계해'라고 답해 주세요. 고칠 점이 있으면 말씀해 주세요."를 적고 멈춘다.

【인수인계】 대표가 "인수인계해"라고 하면 guide/upload-settings.md 0절(뮤즈 인수인계)대로 캡션·썸네일·업로드 세팅을 준비한다. 올릴 곳은 인스타 패션 계정, 올릴 시간은 대표가 말하지 않으면 계정별 최근 성과로 Claude가 정한 최고 효율 시간(2026-12-11 규칙, 근거 한 줄 기록).
```
