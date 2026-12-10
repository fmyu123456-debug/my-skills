# 영상 업로드 설정 가이드 (Muse 인수인계용)

작업물을 올릴 때 **노출이 깎이거나 화질이 깨지지 않게** 지켜야 할 설정을 정리했다.
업로드할 영상마다 `guide/work-log.json`의 `upload` 칸(AI 표기 · 썸네일 · 고화질 원본)을 먼저 보고 이 가이드대로 올린다.
(2026-12-10 조사. 앱 메뉴 이름은 버전마다 조금 다를 수 있다.)

## 0. "인수인계해" = 뮤즈 인수인계 (2026-12-11 대표 정의)

대표가 영상에 대해 **"인수인계해"**라고 하면 그 뜻은 아래 전부다. 받는 쪽은 비서 **뮤즈(Muse)** 하나뿐이다(예전 '피클' 인수인계는 폐지 — 쓰지 않는다).

1. **썸네일은 기본으로 준비**한다(묻지 않음). 1080×1920 표지(인스타 커버·유튜브 쇼츠 썸네일 겸용), 제목 2줄은 가운데 1080×1440 안.
2. **캡션 세트**를 만든다: 인스타 캡션 · 고정 댓글 · 유튜브 제목 · 유튜브 설명 · 유튜브 태그 (필요하면 틱톡·네이버 클립). 파일 하나 `_캡션.txt`로.
3. **업로드 세팅**을 적는다: 올릴 시간(대표가 말한 시간, KST), 계정, AI 표기 켜기/끄기(아래 1번 표), 공개 상태, 커버 지정.
4. 고화질 원본은 `scripts/upload_ready.sh`로 확인한다.
5. 캡션 txt·썸네일을 드라이브 '업로드용원본_YYYY-MM-DD' 폴더에 올리고, `guide/work-log.json` 그 작업 항목을 고친다 — `status: 업로드대기`, `scheduled`(시간), `platforms`(계정별 대기), `upload`(ai_label · thumbnail · file/file_note · caption 링크 · note).
6. `build_dashboard.py` → 대시보드 다시 발행 → 커밋·푸시. 채팅에는 캡션과 썸네일을 바로 보여 준다.
7. **실제 업로드는 하지 않는다.** 뮤즈가 대시보드 '업로드대기'를 보고 올린다(대표가 "올려"라고 할 때만 Claude가 직접 올림).

---

## 1. AI 표기 — 켤지 말지 정하는 기준

| 영상에 들어간 것 | AI 표기 | 예 |
|---|---|---|
| 실사처럼 보이는 AI 영상·이미지 (힉스필드 실사화, AI로 만든 실제 같은 동물·사람·장소) | **반드시 켜기** | 포켓몬 실사화 1·2편 |
| AI로 그린 그림·일러스트·만화체 | **켜기** (우리 규칙 — 플랫폼 필수는 아니지만 자동 감지돼 붙는 것보다 먼저 켜는 게 안전) | 크레 탈피 낙서체 영상 |
| 실제 사진·영상 + 공식 아트워크 + TTS 목소리만 | 끄기 | 이브이 TMI 도감 |
| 실제 사람 얼굴·목소리를 AI로 바꾼 것 | 만들지 않는다 | — |

- 플랫폼 공통: **실사로 착각할 만한 AI 콘텐츠를 표기하지 않으면** 라벨이 강제로 붙거나, 추천·수익화에서 빠질 수 있다. 표기한다고 노출이 깎인다는 공식 근거는 없다.
- 힉스필드·캔바 등으로 만든 파일에는 C2PA(콘텐츠 자격 증명) 정보가 들어 있어서, 우리가 안 켜도 플랫폼이 자동으로 라벨을 붙일 수 있다. 자동 라벨은 끄지 못하는 경우가 많다.
- **인스타 라벨은 게시할 때만 붙일 수 있고, 올린 뒤에는 API로 못 바꾼다.** 올리기 전에 꼭 확인한다.

## 2. 플랫폼별 설정 위치

### 인스타그램 (릴스)
- **앱으로 올릴 때**: 마지막 공유 화면 → `AI 라벨 추가`(AI 정보) 토글 켜기. 안 보이면 `고급 설정` 안에 있다.
- **고화질**: 앱 `설정 → 데이터 사용 및 미디어 품질 → 최고 화질로 업로드` 켜기 (기본은 꺼져 있음. 휴대폰으로 올릴 때만 해당).
- **도구로 올릴 때**
  - Windsor `instagram` → `create_video_post`: `is_ai_generated: true`, 썸네일은 `cover_url`(공개 JPEG 주소) 또는 `thumb_offset`(ms), `share_to_feed: true`.
  - vidIQ `vidiq_instagram_publish_reel`: `isAiGenerated: true`. (vidIQ `social_post_draft`는 인스타 AI 라벨을 못 붙인다 → 라벨이 필요하면 publish_reel을 쓴다.)
  - Meta 공식 API 이름: `is_ai_generated` (2026-06 추가, 게시 시점에만 적용).

### 유튜브 (쇼츠)
- **스튜디오에서**: 업로드 → `세부정보` → `변경되거나 합성된 콘텐츠`(Altered content) 질문에 `예`. 쇼츠는 영상 위에 라벨이 뜬다.
- **도구로 올릴 때 주의**: Windsor `youtube.upload_video`와 vidIQ 초안에는 **AI 표기 칸이 없다.** (유튜브 공식 API에는 `status.containsSyntheticMedia`가 있지만 이 도구들이 안 넘긴다.)
  → AI 표기를 켜야 하는 영상은 **도구로 올린 직후 유튜브 스튜디오에서 `변경되거나 합성된 콘텐츠: 예`로 고친다.** 이게 안 되면 처음부터 스튜디오에서 직접 올린다.
- **썸네일**: Windsor `update_video_thumbnail`(JPEG/PNG 2MB 이하, 인증된 채널만). 쇼츠는 앱에서 영상 프레임 중 하나를 고르는 방식도 있다.
- `made_for_kids: false`(아동용 아님), 카테고리 22(인물/블로그) 또는 15(동물)·20(게임) 중 맞는 것.
- Windsor 무료 플랜은 유튜브 업로드 **하루 1회**, 파일 **100MB 이하**.

### 틱톡
- **앱으로 올릴 때**: 게시 화면 → `더 많은 옵션` → `AI 생성 콘텐츠` 토글 켜기.
- **도구로 올릴 때**: vidIQ 초안의 TikTok 칸 `isAiGenerated: true`. 공개 범위·댓글 허용·음악 사용 동의는 **대표가 직접 고른다** (대신 채우지 않는다).

## 3. 고화질 원본 규격 (모든 플랫폼 공통)

- 1080×1920 (9:16) · H.264 High · 30fps · 영상 8~12Mbps · AAC 48kHz 192kbps · MP4 + faststart
- 만들 때부터 이 규격으로 뽑는다 (최종 렌더 crf 18 이하 권장). 확인·변환은 `scripts/upload_ready.sh 입력.mp4 출력.mp4` — 규격이 맞으면 다시 압축하지 않고 그대로 둔다.
- **드라이브 `영상 보기` 링크는 미리보기용 압축본(약 1~1.5Mbps, 일부 720p)이라 업로드에 쓰면 안 된다.** 구글 드라이브 커넥터는 파일 하나에 약 7.5MB까지만 올릴 수 있어서 그렇게 줄였다.
- 업로드는 반드시 `work-log.json`의 `upload.file`(고화질 원본)로 한다. 비어 있으면 원본부터 받는다.
- 인스타·유튜브 모두 올리면 다시 압축하므로, 원본 화질이 낮으면 더 뭉개진다. 원본은 최소 1080p·4Mbps 이상.

## 4. 노출 안 깎이게 하는 체크리스트 (업로드 직전)

1. AI 표기: 위 1번 표대로 켜기/끄기 — `upload.ai_label` 확인
2. 고화질 원본 파일인지 (드라이브 미리보기 아님) — 1080×1920, 4Mbps 이상
3. 썸네일 지정 — `upload.thumbnail` (인스타 `cover_url`, 유튜브 썸네일)
4. 캡션·해시태그는 작업 폴더의 `_캡션.txt` 그대로
5. 포켓몬 공식 이미지가 들어간 영상은 광고로 돌리지 않는다
6. 같은 영상을 같은 계정에 두 번 올리지 않는다 (중복 콘텐츠로 노출 감소) — 올리기 전 work-log `uploaded` 확인
7. 올린 뒤 work-log에 `uploaded` 시간·플랫폼별 링크를 적고, 유튜브는 스튜디오에서 AI 표기가 제대로 들어갔는지 확인

## 5. 출처
- Instagram Help: Reels 해상도·최고 화질로 업로드 — https://help.instagram.com/1038071743007909
- Meta Instagram Platform 변경 기록(`is_ai_generated`) — https://developers.facebook.com/docs/instagram-platform/changelog
- YouTube Data API `videos.insert` (`status.containsSyntheticMedia`) — https://developers.google.com/youtube/v3/docs/videos/insert
- YouTube 권장 업로드 인코딩 설정 — https://support.google.com/youtube/answer/1722171
- TikTok Content Posting API (`is_aigc`) — https://developers.tiktok.com/doc/content-posting-api-reference-direct-post
- TikTok AI 생성 콘텐츠 안내(판매자 센터) — https://seller-us.tiktok.com/university/essay?knowledge_id=491489038501663&lang=en
