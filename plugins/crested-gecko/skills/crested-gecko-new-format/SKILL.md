---
name: crested-gecko-new-format
description: "크레 영상 '새 방식' 1편을 체크표 순서(C013 고르기부터 C039까지)대로 바로 만드는 버튼 스킬. 트리거: '크레 새 방식 ㄱ', '크레 새방식 영상', '크레 새 포맷', 또는 'C013 만들어'처럼 크레 새 방식 번호를 말할 때. 제작 방법 자체는 crested-gecko-info-video를 불러와 따른다. 쓰지 않을 때: 기존 방식(질문형 정보 다큐) 크레 영상('크레 영상 ㄱ', '다음 크레 영상', '크레 다큐 만들어' → crested-gecko-info-video), 포켓몬 새 방식(pokemon-new-format-short), 크레 블로그 글 쓰기."
---

# 크레 새 방식 영상 (버튼)

누르면 크레 '새 방식' 영상 1편을 만든다. 답변은 항상 한국어.


## 0-1. 2026-12-10 업그레이드 공통 규칙 (다른 절과 다르면 이 절이 우선)
- **국룰 (2026-12-10 대표): 자료가 없으면 Claude가 직접 모아서 끝까지 만든다.** 자료 점검 때문에 멈추지 않는다. 직접 모은 자료와 손본 자료, 끝내 못 구한 것은 완성 보고에 적는다.
- **AI 표시**: 캡션 블록 맨 끝에 `[업로드 체크] 인스타 'AI 정보' 켜기 · 유튜브 '변경되거나 합성된 콘텐츠' 예`를 넣는다. 실사처럼 보이는 AI 인물·동물이면 필수, 그림체면 권장.
- **실사 섞기**: 대표가 준 사진·영상이나 드라이브 실사 자료가 있으면 1~2컷은 실사로 넣는다(없으면 생략, 지어내지 않음).
- **틀 돌리기**: 그림체·목소리 같은 브랜드는 고정하고, 훅 방식·자막 카드·전환·구성 중 2가지 이상을 직전 편과 다르게 한다. 답장에 뭘 바꿨는지 한 줄. 같은 대본 문장·같은 캡션 문구를 복사하지 않는다(유튜브 '반복·대량생산 콘텐츠' 방지).
- **성과 기록**: 만든 편은 메모리(없으면 드라이브 '성과기록' 문서)에 날짜·제목·훅 방식·구성 한 줄. 주 1회 vidIQ·Windsor(연결돼 있으면) 또는 대표 캡처로 조회수·저장·끝까지 본 비율을 적고, 잘된 훅을 늘린다.
- **'시험 중' 규칙**: 해시태그 개수·올리는 간격처럼 실측이 적은 규칙은 시험 중이다. 성과 기록으로 확정될 때까지 조금씩 바꿔 봐도 된다.
- **업로드 단계**: 대표가 새로 짜는 중이다. 업로드·인수인계 절은 대표가 따로 말할 때만 따른다.
- **실사 자료**: 드라이브 `영상_크레_유리사육장_세로영상_17초.mp4`(id 1GpN0EvMK1i6FrsneFliK-ZH-gaFvchm2)와 사육장 실사 사진을 1~2컷 쓸 수 있다.
- **제작 메모 (2026-12-10 테스트 편 '탈피 허물 실종 사건'에서 나온 것)**:
  - **그림체 = 예전에 계속 뽑던 방식 그대로 (2026-12-10 대표: 시험작 반실사·컷마다 시점 바뀜은 '별로고 뒤죽박죽' → 폐기)**: gpt_image_2_6, 9:16, quality low, 1k. medias 순서 ① 사육장 실사 media_input `59212e57-4d16-4246-9393-798d419900d7` ② 그림체 기준 image_job `9c76b5a6-3946-415e-afa4-4af7d4543eb0`(2026-11-29 낙서체 주황 크레). 구도는 '사육장 전체 정면' 고정, 크레 위치·행동·소품만 바꾼다(클로즈업은 꼭 필요할 때 1컷만, 같은 낙서체). 프롬프트 틀: "Full front view of the whole enclosure exactly like the first reference image: the single crested gecko (the exact same individual as the second reference image) [장면]. STYLE: cute-but-pathetic hand-drawn meme doodle — wobbly uneven thick dark-brown hand-drawn outlines, flat single-color fills with no gradients, minimal shading, chubby round crested gecko with tiny dot eyes and a :3 mouth, slightly floppy derpy proportions, the enclosure drawn in the same flat doodle style. SETTING: transparent acrylic box with right-side hinged front door, dark brown cork backscreen, three driftwood branches at the top, round coconut hideout with two orange dishes below it, two slate stone shelves, green-and-white variegated leaf plants on both sides, plain white surroundings. Enclosure fills the upper 75% of the frame, bottom 25% plain white and uncluttered. No logo, no text, no watermark, no letters." 같은 방식으로 뽑은 예: job bf7598a2-2970-480f-851e-9c6c424dd728, bf3f8ed2-4811-421b-bb2a-0bd92a220776. 시험용 job 9705179a(반실사)는 쓰지 않는다. 움직임은 kling_4_0_flash 5초 720p image-to-video(params에 mode "image-to-video" 필수, 빼면 422), 프롬프트 "Cute flat doodle animation, same drawing style throughout … Enclosure stays exactly the same. No text, no logo." 1편 약 7.5크레딧. 사육장 바깥이 어둡게 번지면 그 컷만 다시 뽑는다. 다시 만든 기준 편: 2026-12-10 '탈피 허물 실종 사건 v2'. 이 절이 아래 본문의 그림체·참고 이미지·'같은 정면 구도에서 크레 행동만 다르게' 지시보다 우선한다.
  - 폰트: Pretendard는 시스템에 없다. 작업 폴더에서 `npm pack pretendard` → `tar xzf pretendard-*.tgz` 후 `package/dist/public/static/Pretendard-{ExtraBold,Black,SemiBold}.otf`를 쓴다.
  - 대본 길이: 30초 영상은 마지막 카드 포함 **150음절 이하**(애니 목소리 텐션 높게 = 초당 약 4.9음절). 넘으면 문장을 줄이고, 영상 속도를 바꿔 맞추지 않는다.
  - 실사 컷을 넣는 편은 시작 이미지를 6장이 아니라 **5장**만 만든다(마지막 1컷은 실사).
  - 직전 편 틀: 메모리의 크레 영상 완료 기록 줄(날짜·제목·훅 방식·자막 카드·전환·구성)을 보고 2가지 이상 바꾼다. 기록이 없으면 이 스킬의 기본형과 비교하고, 만든 편의 틀을 보고 끝에 '기록할 줄'로 적는다.
  - 브금: 쓸 수 있는 곡이 없으면 ElevenLabs 음악 생성으로 15~30초 잔잔한 곡을 1번만 만들고, 그것도 안 되면 브금 없이 내고 보고에 적는다(남의 곡 넣지 않기).
- **작업 현황판 (2026-12-10 대표)**: 완성·업로드 신청·예약·업로드(또는 실패) 때마다 my-skills 저장소의 `guide/work-log.json`에 한 줄을 더하거나 고친다(시간은 한국 시간, status: 제작중·완성·업로드신청·예약·업로드됨·확인필요·폐기, open = 영상 드라이브 링크나 복붙 페이지 주소, 플랫폼별 결과는 platforms). 그다음 `python3 scripts/build_dashboard.py`로 다시 만들고 대시보드 artifact(guide/dashboard-artifact.txt의 slug)를 다시 발행한다. 영상은 완성 때 드라이브에 올려 링크를 open에 넣는다.

관련 스킬: 제작 방법·주제 목록·포맷별 구성은 모두 같은 플러그인의 `crested-gecko-info-video`에 있다(이 스킬은 순서만 정하는 버튼). 업계 벤치마크는 그 스킬의 [references/benchmark.md](../crested-gecko-info-video/references/benchmark.md).

## 우선순위 (2026-12-02 사용자 지시)
1. **알고리즘에 잘 뜨는 것(추천 노출)이 1순위**: 첫 1~2초 질문·결론 카드, 보낼 이유, 고르기형 마무리와 고정댓글 정답, 22~30초, 루프, 캡션 첫 줄 공유 트리거.
2. **홍보 대상이 확실히 전달되는 것이 2순위**: 플랜테 백스크린 303045(사육장 배경)·두몽이네 풀세트 링크·플랜테갤러리 계정. 영상 마지막 한 줄 + 캡션·고정댓글로만, 완주율을 해치지 않게.

## 한눈에 보기
- 입력: '크레 새 방식 ㄱ' (번호를 말하면 그 번호).
- 하는 일: info-video 스킬 로드 → 메모리로 다음 번호·직전 스타일 확인 → benchmark 훅 비교 → 시작 이미지 6장 보여주고 허락("크레 영상 1차완") → 영상 완성("크레 영상 2차완") → "올려" 할 때만 업로드 → 보고·메모리 기록.
- 우선 적용 절: info-video의 '10. 알고리즘 기준'과 '11. 새 방식 영상'(그리고 11-1 훅, 12 근거 규칙).

## 자주 틀리는 것 / 금지
- info-video 스킬을 불러오지 않고 기억으로 만들지 않는다(크레딧·모델·ID 규칙이 그 스킬에 있다).
- 그림체는 '귀여운데 하찮게'로 고정한다(2026-12-10 대표 결정). 직전 새 방식 편과 같은 자막 카드·전환을 연속으로 쓰지 않는다. 한 편 안에서는 그림체 통일.
- 후순위(자료 필요) 주제를 자료 없이 만들지 않는다 → 건너뛰고 무엇이 필요한지 알린다.
- 사용자 허락 전에 영상(유료 생성)으로 넘어가지 않는다. "올려" 전에는 업로드하지 않는다.
- 사실(숫자·행동 해석)을 확인 없이 쓰지 않는다.

## Claude Code에서 쓸 때
- 1단계의 "Skill 도구로 불러온다"는 Claude Code에서도 Skill 도구로 한다. 플러그인으로 설치된 경우 이름이 `crested-gecko:crested-gecko-info-video`처럼 보일 수 있다. 목록에 없으면 같은 플러그인 폴더의 `../crested-gecko-info-video/SKILL.md`를 Read로 읽는다.
- '폰 알림'을 보낼 도구가 없으면 해당 메시지 첫 줄에 "크레 영상 1차완"/"크레 영상 2차완"을 그대로 쓴다. 메모리는 memory 도구로 읽고, 쓸 수 없으면 기록할 내용을 보고에 적는다.

## 순서
1. Skill 도구로 `crested-gecko-info-video`를 먼저 불러온다. 제작 방법은 그 스킬을 따르고, 그 스킬의 '10. 알고리즘 기준'과 '11. 새 방식 영상' 절이 우선이다.
2. 메모리에서 이미 만든 새 방식 주제와 직전 새 방식 편에 쓴 자막 카드·전환을 확인한다. 11절 '만드는 순서'에서 아직 안 만든 다음 번호를 고른다. 사용자가 번호(예: C013)를 말하면 그 주제로.
3. 후순위(자료 필요) 주제는 자료가 들어오기 전까지 건너뛴다. 차례가 와도 자료가 없으면 다음 번호를 만들고, 무엇이 필요한지 알린다.
4. 그림체는 '귀여운데 하찮게' 고정. 자막 카드·전환 방식만 직전 새 방식 편과 다르게 고른다. 한 편 안에서는 그림체를 통일한다.
5. 만들기 전 benchmark.md 훅 패턴과 비교한다: 훅 후보 3개(info-video 11-1절)를 benchmark의 '공통 훅 패턴'과 대조하고, 화면 자막만으로도 통하는지 본다. 비교 결과를 보고에 한 줄 적는다.
6. 알고리즘 기준을 적용한다: 첫 1~2초 질문·결론 카드, 보낼 이유, 고르기형 마무리와 고정댓글 정답, 22~30초, 루프. (홍보는 그다음: 마지막 한 줄 + 캡션 링크·고정댓글.)
7. 사실(숫자·행동 해석)은 웹 검색으로 확인한다(info-video 12절 근거 규칙).
8. 시작 이미지 6장을 먼저 만들어 보여주고 "크레 영상 1차완"으로 폰 알림을 보낸 뒤, 사용자가 허락하면 영상을 만든다. 영상이 끝나면 "크레 영상 2차완"으로 알린다.
9. 업로드는 사용자가 "올려"라고 할 때만 한다.
10. 마무리: 만든 번호·주제, 포맷, 쓴 스타일, 쓴 크레딧(힙스필드·ElevenLabs)과 잔액, 고정댓글 정답 문구, 직접 확인할 점(자막 타이밍·그림체 통일). 만든 번호와 쓴 스타일을 메모리에 기록한다.

## 완료 체크리스트
- [ ] info-video 스킬을 불러왔고 10·11·11-1·12절을 적용했다
- [ ] 다음 번호(또는 사용자가 말한 번호)이고, 후순위는 자료가 있을 때만
- [ ] 스타일이 직전 새 방식 편과 다르고, 한 편 안에서는 통일
- [ ] benchmark.md 훅 패턴과 비교했다
- [ ] (1순위) 첫 1~2초 카드, 보낼 이유, 고르기형 + 고정댓글 정답, 22~30초, 루프
- [ ] (2순위) 플랜테 백스크린 303045 한 줄·풀세트 링크가 끝/캡션/고정댓글에 있고 초반·중간 홍보 없음
- [ ] "크레 영상 1차완" → 허락 → "크레 영상 2차완", 업로드는 "올려" 이후에만
- [ ] 보고(번호·주제·포맷·스타일·크레딧·잔액·고정댓글 정답·확인할 점) + 메모리 기록
