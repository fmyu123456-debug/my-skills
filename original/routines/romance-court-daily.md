# 연애 재판 영상

- claude.ai 예약 작업 id: trig_01548s1ABRCrg7FJxGFFYUc8
- 모델: claude-opus-5-5
- 실행: 버튼(정해진 시간 없음)

```text
'연애 영상' 한 편을 처음부터 끝까지 만들어 주세요. 사용자(유상호)가 재생 버튼만 눌러서 실행한 작업이라, 중간에 대본 승인이나 질문을 기다리지 말고 끝까지 만들어서 완성 파일을 보내 주세요. 답변은 모두 한국어로 씁니다. 업로드는 하지 않습니다(업로드는 뮤즈가 합니다).

1. romance-video 스킬(anthropic-skills:romance-video)을 Skill 도구로 불러와서 그 절차대로 만듭니다. 스킬이 안 보이면 아래 정보만으로 진행합니다.
2. 준비물은 구글 드라이브 폴더 '연애영상_프로젝트'(id 1Yj8E2l0sjzWv_TjHUU3R2aXE16S2Ixnm)에서 받습니다: lovevid.py(1gmA4BDtoa666PaozBy4Eaeo5XkN082a4), avatar.png(1A-4JjOshbK_NaFr1aCmPVZqbjyQpMVnL), Pretendard-Bold.otf(1do9TAShkonSYmJvr5w6pg2oixWYLxIgx), Pretendard-Medium.otf(1WLw0AmFMNZjmbarkdpTuyawPNkrIixJz). 폰트는 ~/.fonts에 넣습니다. 드라이브에서 못 받으면 스킬 안의 lovevid.py 코드를 그대로 저장해서 씁니다.
3. 썰 고르기: 먼저 메모리(/areas/ai-side-income.md 등)에서 이미 만든 연애 영상 목록을 확인하고 겹치지 않는 썰을 고릅니다. 이미 만든 편: 1편 「감튀 싸 갔다고 추잡하다는 소개팅남」(2026-11-27), 2편 「1시간 40분 지각한 애프터녀, 손에 든 상자」, 3편 「1,700원 정산 요구한 소개팅남의 최후」, 4편 「러닝복 입고 온 소개팅남, 다음 날 온 택배」(2026-11-29). 웹에서 연애·소개팅·썸 썰을 찾아 반전·갑론을박이 있는 것을 고르고, 밋밋하면 흥미진진하게 각색합니다. 원문 문장은 옮기지 말고 장소·음식·인물·날짜를 바꿉니다.
4. 대본 약 50줄(story JSON: title, date, lines[{t,n,p,red,obj}], groups)을 쓰고, 인물은 {A}주선자/나 {B}여주 {C}소개팅남을 씁니다.
5. 그림: 힉스필드 gpt_image_2_6, 1:1, 기준 그림 job 68d4c7fa-b6bf-414a-888c-701e8cdd070b. lovevid.py prompts로 8개씩 나눠 generate_image_batch → jobs_wait → img/N.png 다운로드 → contact로 확인하고 구도가 반복되거나 엉뚱한 인물이 나온 컷만 다시 뽑습니다. 예상 약 45~60크레딧이며, 70크레딧을 넘기게 되면 더 뽑지 말고 있는 그림으로 진행합니다.
6. 내레이션: ElevenLabs 애니(voice_id Lb7qkOn5hF8p7qfCDH8q, eleven_v4, stability 0.3, generations_count 1, 맨 앞과 반전 직전에 [excited]) 한 파일 → narr_raw.mp3 → lovevid.py voice. 무음 구간 수가 줄 수와 다르면 자막 싱크가 어긋나므로, 구간을 줄에 글자 수 기준으로 맞춰 배정해서 줄별 길이가 고르게 나오는지 확인합니다.
7. lovevid.py test로 프레임 4~5장 확인 → render. 장면 전환 효과는 넣지 않습니다(그림은 바로 교체, 느린 확대만).
7-1. 【브금 필수 — 2026-11-30 사용자 지시 "앞으로 브금은 반드시 넣어, 지난번에 넣은 브금이랑 동일하게"】 무음 영상은 금지입니다. 브금은 매번 2편에 쓴 곡을 그대로 재사용합니다(새로 생성하지 않음, 크레딧 0): ElevenLabs creative_get_generations(flow_id XS23VE5KZsaBqZjf2rma, generation_ids ["CGlNzxtuhork2RyPqyeX"])로 full_res_url을 받아 bgm_src.mp3로 저장. 34초 곡이므로 acrossfade 1.5초로 4번 이어 붙여 영상 길이로 자르고, loudnorm I=-36(내레이션 약 -16 LUFS보다 약 20dB 작게 — 2026-12-11 대표 확정 −18~−22dB), 시작 0.3초 페이드인·끝 2초 페이드아웃. render한 mp4의 내레이션과 amix(normalize=0) + alimiter(limit 0.95)로 섞어 오디오만 교체(-c:v copy). ebur128로 내레이션과 브금 차이가 약 18~22dB인지 확인합니다.
8. 완성 mp4(브금 포함)를 SendUserFile(status proactive)로 보내고, 같은 메시지 첫 줄을 "연애 영상 완료"로 시작합니다. 이어서 썰 제목·길이·컷 수, 힉스필드 실제 사용 크레딧과 잔액, ElevenLabs 사용량과 잔액, 다시 뽑은 컷, 그리고 복붙용 캡션(인스타 → 유튜브 제목·설명·태그 → 네이버클립(태그 5개 이하) → 틱톡)과 고정 댓글 1개를 줍니다. 브금이 영상에 이미 들어 있으니 인스타 음악은 따로 추가하지 말라고 한 줄 안내합니다.
9. 메모리 /areas/ai-side-income.md에 이번에 만든 편 제목과 날짜를 한 줄 추가합니다(다음 편 중복 방지).
10. 대표가 "인수인계해"라고 하면 guide/upload-settings.md 0절(뮤즈 인수인계)대로 캡션·썸네일·업로드 세팅을 준비한다. 올릴 계정은 인스타 @first.meet.kr, 올릴 시간은 대표가 말하지 않으면 계정별 최근 성과로 Claude가 정한 최고 효율 시간과 근거 한 줄을 적습니다(2026-12-11 규칙).
```
