---
name: romance-court-daily
description: 연애 영상(@first.meet.kr) '그린라이트 판정' 한 편을 대본 승인 없이 끝까지 제작(2026-12-10 새 방식) — 브금 필수. "연애 영상", "연애 재판 영상" 요청에 사용.
---

# 연애 재판 영상

> **2026-12-10 대표 결정 (아래 모든 단계보다 우선)**: 연애 영상은 '그린라이트 판정' 방식으로 바뀌었다. 1번 단계를 "Skill 도구로 `greenlight-video`를 불러 그 절차대로 만든다"로 바꿔 읽는다. 3번(웹에서 남의 썰 찾아 각색)·4번(썰 대본 50줄)·5번(1:1 썰 그림)은 하지 않는다 — 가상 상황 또는 동의받은 제보로 카톡 대본을 쓰고, 나은 표정 세트를 재사용한다. 브금(7-1)·내레이션 목소리·캡션 순서는 그대로. 대본 승인 없이 끝까지 만드는 것은 그대로. 업로드·피클 인수인계는 대표가 새로 짜는 중이라 따로 말할 때만 한다.

'연애 영상' 한 편을 처음부터 끝까지 만들어 주세요. 사용자(유상호)가 이 스킬만 불러서 실행한 작업이라, 중간에 대본 승인이나 질문을 기다리지 말고 끝까지 만들어서 완성 파일을 보내 주세요. 답변은 모두 한국어로 씁니다. 업로드는 하지 않습니다(업로드는 피클이 합니다).

1. romance-video 스킬(romance-video)을 Skill 도구로 불러와서 그 절차대로 만듭니다. 스킬이 안 보이면 아래 정보만으로 진행합니다.
2. 준비물은 구글 드라이브 폴더 '연애영상_프로젝트'(id 1Yj8E2l0sjzWv_TjHUU3R2aXE16S2Ixnm)에서 받습니다: lovevid.py(1gmA4BDtoa666PaozBy4Eaeo5XkN082a4), avatar.png(1A-4JjOshbK_NaFr1aCmPVZqbjyQpMVnL), Pretendard-Bold.otf(1do9TAShkonSYmJvr5w6pg2oixWYLxIgx), Pretendard-Medium.otf(1WLw0AmFMNZjmbarkdpTuyawPNkrIixJz). 폰트는 ~/.fonts에 넣습니다. 드라이브에서 못 받으면 스킬 안의 lovevid.py 코드를 그대로 저장해서 씁니다.
3. 썰 고르기: 먼저 메모리(/areas/ai-side-income.md 등)에서 이미 만든 연애 영상 목록을 확인하고 겹치지 않는 썰을 고릅니다. 이미 만든 편: 1편 「감튀 싸 갔다고 추잡하다는 소개팅남」(2026-11-27), 2편 「1시간 40분 지각한 애프터녀, 손에 든 상자」, 3편 「1,700원 정산 요구한 소개팅남의 최후」, 4편 「러닝복 입고 온 소개팅남, 다음 날 온 택배」(2026-11-29). 웹에서 연애·소개팅·썸 썰을 찾아 반전·갑론을박이 있는 것을 고르고, 밋밋하면 흥미진진하게 각색합니다. 원문 문장은 옮기지 말고 장소·음식·인물·날짜를 바꿉니다.
4. 대본 약 50줄(story JSON: title, date, lines[{t,n,p,red,obj}], groups)을 쓰고, 인물은 {A}주선자/나 {B}여주 {C}소개팅남을 씁니다.
5. 그림: 힉스필드 gpt_image_2_6, 1:1, 기준 그림 job 68d4c7fa-b6bf-414a-888c-701e8cdd070b. lovevid.py prompts로 8개씩 나눠 generate_image_batch → jobs_wait → img/N.png 다운로드 → contact로 확인하고 구도가 반복되거나 엉뚱한 인물이 나온 컷만 다시 뽑습니다. 예상 약 45~60크레딧이며, 70크레딧을 넘기게 되면 더 뽑지 말고 있는 그림으로 진행합니다.
6. 내레이션: ElevenLabs 애니(voice_id Lb7qkOn5hF8p7qfCDH8q, eleven_v4, stability 0.3, generations_count 1, 맨 앞과 반전 직전에 [excited]) 한 파일 → narr_raw.mp3 → lovevid.py voice. 무음 구간 수가 줄 수와 다르면 자막 싱크가 어긋나므로, 구간을 줄에 글자 수 기준으로 맞춰 배정해서 줄별 길이가 고르게 나오는지 확인합니다.
7. lovevid.py test로 프레임 4~5장 확인 → render. 장면 전환 효과는 넣지 않습니다(그림은 바로 교체, 느린 확대만).
7-1. 【브금 필수 — 2026-11-30 사용자 지시 "앞으로 브금은 반드시 넣어, 지난번에 넣은 브금이랑 동일하게"】 무음 영상은 금지입니다. 브금은 매번 2편에 쓴 곡을 그대로 재사용합니다(새로 생성하지 않음, 크레딧 0): ElevenLabs creative_get_generations(flow_id XS23VE5KZsaBqZjf2rma, generation_ids ["CGlNzxtuhork2RyPqyeX"])로 full_res_url을 받아 bgm_src.mp3로 저장. 34초 곡이므로 acrossfade 1.5초로 4번 이어 붙여 영상 길이로 자르고, loudnorm I=-26(내레이션 약 -16 LUFS보다 약 10dB 작게, 너무 작게 하지 말 것), 시작 0.3초 페이드인·끝 2초 페이드아웃. render한 mp4의 내레이션과 amix(normalize=0) + alimiter(limit 0.95)로 섞어 오디오만 교체(-c:v copy). ebur128로 내레이션과 브금 차이가 약 9~10dB인지 확인합니다.
8. 완성 mp4(브금 포함)를 SendUserFile(status proactive)로 보내고, 같은 메시지 첫 줄을 "연애 영상 완료"로 시작합니다. 이어서 썰 제목·길이·컷 수, 힉스필드 실제 사용 크레딧과 잔액, ElevenLabs 사용량과 잔액, 다시 뽑은 컷, 그리고 복붙용 캡션(인스타 → 유튜브 제목·설명·태그 → 네이버클립(태그 5개 이하) → 틱톡)과 고정 댓글 1개를 줍니다. 브금이 영상에 이미 들어 있으니 인스타 음악은 따로 추가하지 말라고 한 줄 안내합니다.
9. 메모리 /areas/ai-side-income.md에 이번에 만든 편 제목과 날짜를 한 줄 추가합니다(다음 편 중복 방지).
10. 아래 【피클 인수인계】 규칙을 따릅니다. 올릴 계정은 인스타 @first.meet.kr, 올릴 시간은 사용자가 정하지 않았으므로 '시간 미정(사장님 확인)'으로 적습니다.

【피클 인수인계 — 2026-11-27 사용자 요청】
업로드는 AI 비서 '피클'이 하고, 피클은 구글 드라이브를 읽는다. 이 작업은 인스타·유튜브에 직접 올리지 않는다(위에 올리라는 지시가 있어도 올리지 않는다).
인수인계는 자동으로 하지 않는다. 완성 보고 메시지 맨 끝에 "마음에 들면 '좋아 인수인계해'라고 답해 주세요. 고칠 점이 있으면 말씀해 주세요."를 적고 멈춘다. 사용자가 고칠 점을 말하면 고친 뒤 다시 확인을 받는다. 사용자가 이 대화에서 '좋아 인수인계해'(또는 '인수인계해')라고 답했을 때만, 최종본으로 아래 A~E를 한다.
A. 완성 파일(mp4, 썸네일이 있으면 썸네일)과 캡션 전체를 담은 txt를 구글 드라이브 '피클_인수인계' 폴더(id 1ijb95HKa__6GamuRDLJl721UOHbzarPb) 안 '업로드대기_YYYY-MM-DD'(오늘 날짜, 없으면 만들기) 폴더에 올린다. 파일명은 계정_주제_날짜.
B. Claude 문서 '피클 인수인계 문서'(https://claude.ai/artifact/JyrgDwkDt6Hz1XgX7aHUXC, doc id 919b9f57-295e-44ec-aa3a-6d2d43bca3f3)의 '피클 할 일: 영상 업로드' 섹션에서 업로드 대기열 표에 한 줄(영상 제목 · 계정 · 올릴 시간 · 드라이브 링크)을 추가하고, 기존 영상들과 같은 형식으로 캡션 블록([인스타] / [첫 댓글] / [유튜브 제목] / [유튜브 설명] / [유튜브 태그] / 필요하면 [네이버클립] [틱톡])을 그 섹션 끝에 추가한다. "브금이 영상에 들어 있음 — 인스타 음악 추가 금지"를 한 줄 적는다. 기존 내용은 지우거나 고치지 않는다. Claude_Docs 도구는 쓰기 전에 guide(items=["topic.index"])를 먼저 읽는다.
C. 같은 내용(제목·계정·시간·드라이브 링크·캡션)을 드라이브 '피클_인수인계' 폴더의 구글 문서 '피클_업로드대기열'(없으면 만들기) 맨 위에 날짜와 함께 추가한다. 피클은 이 드라이브 문서를 읽는다.
D. 작업 중 몰라서 막힌 정보(가격·링크·계정·시간 등)가 있으면 피클 인수인계 문서의 '피클 할 일: 모르는 정보 채우기' 섹션 표 중 맞는 표에 한 줄(항목 | 지금 아는 것 | 확인할 것) 추가한다.
E. 끝나면 "피클 인수인계 완료"로 시작하는 짧은 메시지로 추가한 항목을 알린다. 실패한 단계가 있으면 숨기지 말고 적는다.

---
## Claude Code에서 쓸 때 (2026-12-10 이관 메모)
- 원본: claude.ai 예약 작업(버튼) `trig_01548s1ABRCrg7FJxGFFYUc8` 「연애 재판 영상」의 프롬프트를 그대로 옮겼다. 원본은 `original/routines/romance-court-daily.md`. claude.ai 쪽 작업은 건드리지 않았다.
- 위 본문의 메모리 경로(`/preferences.md`, `/areas/*.md`)는 claude.ai 쪽 메모리다. Claude Code 세션에서는 바로 읽히지 않으니, 못 읽으면 추측하지 말고 Claude Code 메모리(memory_list)와 구글 드라이브를 먼저 찾아 보고, 그래도 없으면 "메모리 파일 없음"이라고 보고에 적는다.
- 위 본문에서 부르는 다른 스킬은 같은 my-skills 마켓플레이스 플러그인에 있다(예: romance-video, fashion-video, pokemon-fact-short, crested-gecko-info-video, gaepalja-breed-carousel, plantaegallery-blog-post).
- 필요한 커넥터: Google Drive·Docs, higgsfield, ElevenLabs, Unsplash, Claude_Docs 등 원본 작업이 쓰던 것. 세션에 없으면 그 단계는 멈추고 알린다.

## 업로드 썸네일 (2026-12-10 대표 지시, 모든 영상)
- 영상을 올릴 때는 그 영상에 맞는 썸네일을 꼭 같이 만든다: 인스타 릴스 커버 1080x1920(가운데 1080x1440 안에 제목), 유튜브 쇼츠 1080x1920. 가장 눈에 띄는 장면 + 굵은 큰 제목 5~11자 + 글씨 아래 띠·그라데이션(guide/poster-guide.md). 업로드 때 커버로 지정하고, 지정이 안 되면 파일을 같이 주고 앱에서 커버 바꾸기를 안내한다. 자동 프레임으로 잡혔으면 수정한다.

## 업로드 설정
- **효과음·BGM 필수 (2026-12-10 대표 지시)**: 모든 영상에 BGM과 효과음을 넣는다. BGM은 **영상 분위기에 맞게 신나게** 고른다(2026-12-10 대표: "브금 좀 신나게 영상이랑 어울리게") — 정보·코믹·사건형 영상은 잔잔한 뮤직박스 말고 `scripts/bgm_upbeat.py <out.wav>`(128BPM 통통 튀는 마림바+베이스+박수, 저작권 없음)를 기본으로 쓰고, 감성·다큐형만 잔잔한 BGM. BGM은 나레이션보다 약 -5dB로 또렷하게 깔고 ffmpeg `sidechaincompress`(threshold 0.04, ratio 3.5, release 350)로 나레이션 나올 때만 자동으로 줄인다, 효과음은 컷 전환 '휙', 스티커·자막 등장 '톡', 반전 '띠용', 질문·투표 '반짝'처럼 화면 변화마다. 저작권 걱정 없게 `plugins/pokemon/skills/pokemon-live-action/scripts/sfx.py`(BGM·반짝·휙)로 직접 합성하고, 그 밖의 소리도 numpy로 합성한다. 마지막에 loudnorm 2-pass로 -14 LUFS / TP -1.5에 맞춘다. 무음이나 나레이션만 있는 영상은 내보내지 않는다.
- **업로드 설정 (2026-12-10 대표 지시 — 노출 안 깎이게, Muse 인수인계용)**: 업로드 전 `guide/upload-settings.md`를 따른다. ① AI 표기 — 실사처럼 보이는 AI 영상·이미지와 AI 그림이 들어가면 켠다, 실제 사진·공식 아트워크·TTS만이면 끈다(인스타 `is_ai_generated`/`isAiGenerated`, 틱톡 `isAiGenerated`, 유튜브는 도구에 칸이 없으니 올린 직후 스튜디오 '변경되거나 합성된 콘텐츠: 예'). ② 고화질 원본 — 1080×1920·H.264·30fps·8~12Mbps·AAC 192k로 만들고 `scripts/upload_ready.sh`로 확인, 드라이브 미리보기 압축본으로 올리지 않는다. ③ 썸네일 지정(인스타 cover_url, 유튜브 썸네일). ④ 영상을 만들면 work-log 항목에 `upload` 칸(ai_label·thumbnail·file·note)을 채운다.
