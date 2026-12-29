# 액토 스튜디오 1단계 (체험단 오픈) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 체험단 모집용 액토 스튜디오 홈페이지와 결제 없는 주문 화면을 만들고, 오리지널 몬스터·공주 캐릭터와 레퍼런스 영상 30개를 제작하고, 체험단 주문을 손으로 처리하는 절차를 갖춘다.

**Architecture:** 서버 없는 정적 사이트(HTML/CSS/바닐라 JS, 빌드 도구 없음). 대표가 나중에 Cloudflare Pages에 손으로 올린다. 주문은 구글 Apps Script 웹앱 한 곳으로 POST되어 구글시트 한 줄 + 드라이브 주문 폴더(사진)로 쌓인다. 판단 로직(검증·주문번호·IP 금지어)은 순수 JS 모듈로 분리해 Node 내장 테스트로 검사하고, 화면은 Playwright로 검사한다.

**Tech Stack:** HTML5, CSS(custom properties), ES modules, Node 20 `node:test`, Playwright(사전 설치된 chromium), Google Apps Script, Higgsfield MCP(Nano Banana 이미지, `kling_4_5_preview` 영상).

**Spec:** `docs/superpowers/specs/2026-12-19-kids-hero-video-design.md` (1단계 범위 = 13절 마지막 문단)

## Global Constraints

- 브랜드 표기: 한글 "액토 스튜디오", 영문 "Acto Studio". 아이 라인 이름은 "Acto Kids". 몬스터파크 이름·캐릭터·링크는 어디에도 넣지 않는다.
- 남의 IP 금지: 포켓몬·디즈니 등 캐릭터 이름, 모습, 의상을 사이트·프롬프트·영상 어디에도 쓰지 않는다(금지어 목록은 Task 2).
- 힉스필드는 분위기만 참고한다: 어두운 배경, 자동재생 영상 갤러리, 영화 같은 첫 화면. 힉스필드의 로고·문구·레이아웃은 베끼지 않는다.
- 한/영 전환 구조: 모든 화면 문구는 `i18n/ko.json`, `i18n/en.json` 키로만 넣는다. HTML에 한글을 직접 적지 않는다.
- 1단계에는 결제·카카오 알림톡·자동 예약 작업이 없다. 가격은 "오픈 예정 가격"으로만 보여 준다: 베이직 39,000 / 스탠다드 59,000 / 프리미엄 129,000 / 오픈 기념가 29,000(선착순 30명) / 형제·자매 +20,000.
- 주문 입력: 아이 이름, 사진 3~5장(정면 1장 포함 안내), 레퍼런스 1개 선택, 스토리, 동의 체크 2개(필수: 제작 목적 사용·해외 AI 서비스(힉스필드) 전송·완성 30일 뒤 삭제 / 선택: 체험단 홍보 활용).
- 영상 원가 규칙: 초안은 무조건 480p, 손님 OK 후에만 1080p. 1주문 최대 300크레딧.
- 인스타·유튜브·네이버 업로드는 대표가 말하기 전에는 하지 않는다.
- 파일 위치: 모든 1단계 산출물은 `acto-studio/` 아래.

## Review Focus

1. 아이폰 사진(HEIC, 4~12MB)을 올림 → JPEG로 줄여 올라가거나, 못 읽으면 "JPG/PNG로 다시 골라 주세요"가 뜬다. 조용히 빠지면 안 된다. (Task 4 테스트)
2. 카카오톡·인스타 앱 안 브라우저와 iOS 사파리에서 첫 화면 영상이 자동재생 안 됨 → `muted playsinline autoplay` + 포스터 이미지로 빈 화면이 안 보인다. (Task 3 테스트)
3. 느린 모바일에서 "신청하기"를 두 번 누름 → 주문이 두 줄 생기지 않는다(버튼 잠금 + 같은 주문번호 재전송은 Apps Script가 무시). (Task 4, Task 5 테스트)
4. 아이 이름에 띄어쓰기·영문·이모지, 스토리 2,000자 초과 → 이름은 앞뒤 공백 제거 후 1~20자, 스토리는 1,000자에서 막고 글자 수를 보여 준다. (Task 2 테스트)
5. 업로드 중 연결 끊김 → 입력한 내용이 남아 있고 "다시 보내기"로 재시도된다(sessionStorage 보관, 사진 제외). (Task 4 테스트)

---

### Task 1: 사이트 뼈대, 브랜드 토큰, 한/영 전환

**Files:**
- Create: `acto-studio/site/index.html`, `acto-studio/site/order.html` (빈 레이아웃만)
- Create: `acto-studio/site/css/tokens.css`, `acto-studio/site/css/base.css`
- Create: `acto-studio/site/js/i18n.js`, `acto-studio/site/i18n/ko.json`, `acto-studio/site/i18n/en.json`
- Create: `acto-studio/package.json` (`"type":"module"`, scripts: `test` = `node --test tests/unit`, `e2e` = `node --test tests/e2e`, `serve` = `python3 -m http.server 8080 -d site`)
- Test: `acto-studio/tests/unit/i18n.test.js`

**Interfaces:**
- Produces: `t(dict: object, key: string, vars?: object) -> string` (없는 키는 키 문자열 그대로 반환, `{name}` 치환), `pickLang(navigatorLang: string, saved: string|null) -> "ko"|"en"` (저장값 우선, 없으면 `ko`로 시작하는 언어면 ko, 아니면 en), `applyI18n(root: Element, dict: object) -> void` (`data-i18n` 속성 요소의 textContent, `data-i18n-attr="placeholder:key"` 처리). 언어 저장 키: `localStorage["acto.lang"]`.
- 토큰(tokens.css): `--bg:#0a0a0c`, `--surface:#141418`, `--text:#f4f2ee`, `--muted:#9a978f`, `--accent:#ff5a1f`(히어로), `--accent-2:#c79bff`(공주), 제목 폰트 `Pretendard`(CDN), 반경 `--r:14px`.

- [ ] **Step 1: 실패 테스트 작성** — `i18n.test.js`: `t({a:"안녕 {name}"},"a",{name:"하준"}) === "안녕 하준"`; `t({}, "x.y") === "x.y"`; `pickLang("ko-KR", null) === "ko"`; `pickLang("en-US", null) === "en"`; `pickLang("en-US","ko") === "ko"`; 두 json의 키 집합이 같다(`Object.keys` 평탄화 비교).
- [ ] **Step 2: 실행해 실패 확인** — `cd acto-studio && npm test` → FAIL (모듈 없음)
- [ ] **Step 3: `js/i18n.js`, 두 json(공통 키: `brand.name`, `nav.order`, `nav.lang`), CSS 토큰, 두 HTML 뼈대 작성.** 헤더에 로고 글자 "Acto Studio"와 KO/EN 버튼.
- [ ] **Step 4: 실행해 통과 확인** — `npm test` → PASS
- [ ] **Step 5: 커밋** — `git add acto-studio && git commit -m "acto: 사이트 뼈대와 한/영 전환"`

### Task 2: 주문 판단 로직 (검증·주문번호·금지어)

**Files:**
- Create: `acto-studio/site/js/order-logic.js`
- Test: `acto-studio/tests/unit/order-logic.test.js`

**Interfaces:**
- Produces:
  - `validateOrder(o: {childName:string, photos:{name:string,type:string,size:number}[], referenceId:string, story:string, consentRequired:boolean}) -> {ok:boolean, errors:string[]}` — errors는 i18n 키(`err.name`, `err.photosMin`, `err.photosMax`, `err.photoType`, `err.reference`, `err.storyLong`, `err.consent`).
  - `normalizeName(s: string) -> string` (trim, 연속 공백 1개로)
  - `makeOrderId(now: Date, rand: () => number) -> string` 형식 `AK-YYMMDD-XXXX` (X는 혼동 없는 대문자·숫자 `23456789ABCDEFGHJKMNPQRSTUVWXYZ`)
  - `findBannedTerms(text: string) -> string[]` — 대소문자·띄어쓰기 무시. 금지어 상수 `BANNED_TERMS` (최소: 포켓몬, pokemon, 피카츄, pikachu, 루카리오, lucario, 개굴닌자, greninja, 디즈니, disney, 엘사, elsa, 안나, 겨울왕국, frozen, 마블, marvel, 스파이더맨, spiderman, 아이언맨, 몬스터파크)
- 규칙 값: 이름 1~20자(정규화 후), 사진 3~5장, 허용 타입 `image/jpeg|image/png|image/webp|image/heic|image/heif`, 스토리 0~1000자(빈칸 허용), 필수 동의 true.

- [ ] **Step 1: 실패 테스트 작성** — 정상 주문 `ok:true`; 이름 `"  "` → `err.name`; 이름 21자 → `err.name`; `"하준 🦖"` 통과; 사진 2장 → `err.photosMin`, 6장 → `err.photosMax`; `application/pdf` → `err.photoType`; referenceId `""` → `err.reference`; 스토리 1001자 → `err.storyLong`; 동의 false → `err.consent`; `makeOrderId(new Date("2026-12-19T10:00:00+09:00"), ()=>0)` 이 `/^AK-261219-[2-9A-Z]{4}$/`에 맞음; `findBannedTerms("우리 애는 Lucario 좋아해요")` → `["lucario"]`; `findBannedTerms("공룡 좋아함")` → `[]`.
- [ ] **Step 2: 실행해 실패 확인** — `npm test` → FAIL
- [ ] **Step 3: `order-logic.js` 구현** (날짜는 Asia/Seoul 기준으로 계산)
- [ ] **Step 4: 실행해 통과 확인** — `npm test` → PASS
- [ ] **Step 5: 커밋** — `git commit -m "acto: 주문 검증과 금지어 검사"`

### Task 3: 홈페이지 (힉스필드급 첫인상)

**Files:**
- Modify: `acto-studio/site/index.html`, `acto-studio/site/i18n/ko.json`, `en.json`
- Create: `acto-studio/site/css/home.css`, `acto-studio/site/js/home.js`
- Create: `acto-studio/site/data/references.json` (Task 6 전에는 견본 4개: 히어로 2, 공주 2, 영상 자리에 포스터 이미지)
- Test: `acto-studio/tests/e2e/home.test.js`

**Interfaces:**
- Consumes: `applyI18n`, `pickLang` (Task 1)
- Produces: `references.json` 형식 `[{id:"H01", line:"hero"|"princess", title:{ko,en}, video:"media/H01.mp4", poster:"media/H01.jpg", prompt:string, settings:{model:string, aspect:"9:16"|"16:9", seconds:number}}]` — Task 4, 6이 그대로 쓴다.

섹션 순서(문구는 만드는 사람이 쓰되 아래 메시지를 담는다):
1. 첫 화면: 화면 꽉 찬 자동재생 영상(`muted loop playsinline autoplay` + poster), 큰 제목 "우리 아이가 주인공이 되는 순간", 버튼 "체험단 신청하기" → `order.html`
2. 레퍼런스 갤러리: 히어로/공주 탭, 세로 카드 그리드, 화면에 보이는 카드만 재생(IntersectionObserver)
3. 만드는 과정 3단계: 사진·이야기 → 초안 확인 → 완성본
4. 오픈 예정 가격표(Global Constraints 값, "체험단 기간 무료" 배지)
5. 안심 안내: 사진 30일 뒤 삭제, 남의 캐릭터 없는 오리지널 세계관
6. 푸터: 상호·사업자 정보 자리(빈 값, 대표가 채움)

- [ ] **Step 1: 실패 테스트 작성** — Playwright(`chromium.launch()`, 로컬 `python3 -m http.server`로 띄움): 첫 화면 `video`에 `muted`,`playsinline`,`autoplay`,`poster` 속성이 있다; 공주 탭 클릭 시 `[data-line=hero]` 카드가 숨겨진다; EN 버튼 클릭 시 `<h1>` 문구가 바뀌고 새로고침 뒤에도 영문이다; 390×844 화면에서 가로 스크롤이 없다(`scrollWidth <= innerWidth`); "체험단 신청하기" 클릭 시 `order.html`로 간다; 페이지 전체 텍스트에 `findBannedTerms` 결과가 비어 있다.
- [ ] **Step 2: 실행해 실패 확인** — `npm run e2e` → FAIL
- [ ] **Step 3: 구현** — 디자인 품질은 frontend-design 스킬 기준으로, 아이폰 화면 우선.
- [ ] **Step 4: 실행해 통과 확인** — `npm run e2e` → PASS, 그리고 390px·1440px 스크린샷을 `acto-studio/screens/`에 저장해 대표에게 보여 준다.
- [ ] **Step 5: 커밋** — `git commit -m "acto: 홈페이지"`

### Task 4: 주문(체험단 신청) 화면

**Files:**
- Modify: `acto-studio/site/order.html`, i18n json 두 개
- Create: `acto-studio/site/js/order.js`, `acto-studio/site/js/photo.js`, `acto-studio/site/js/config.js`
- Test: `acto-studio/tests/e2e/order.test.js`, `acto-studio/tests/unit/photo.test.js`

**Interfaces:**
- Consumes: `validateOrder`, `normalizeName`, `makeOrderId` (Task 2), `references.json` (Task 3)
- Produces:
  - `config.js`: `export const ORDER_ENDPOINT = ""` (Task 5에서 대표가 받은 Apps Script URL로 채움. 비어 있으면 제출 시 `err.notReady` 표시)
  - `photo.js`: `fitSize(w:number, h:number, max=1600) -> {w,h}` (긴 변 1600px, 비율 유지, 확대 안 함); `toJpegDataUrl(file: File) -> Promise<string>` (canvas, 품질 0.85; 디코딩 실패 시 `Error("decode")`)
  - 서버로 보내는 본문(JSON, `text/plain`으로 보내 CORS 사전요청 회피): `{orderId, lang, line, childName, referenceId, story, consentRequired:true, consentPromo:boolean, contact:{name, phone, instagram}, photos:[{name, dataUrl}]}`

화면 흐름(한 페이지, 4단계 표시): ① 라인·레퍼런스 선택(`?ref=H01`로 들어오면 미리 선택) ② 아이 이름·사진 3~5장(미리보기, 삭제) ③ 스토리(안내 예시: 좋아하는 캐릭터·동물·색, 갖고 싶은 초능력, 같이 나올 가족·반려동물, 말버릇 / 글자 수 표시) ④ 신청자 연락처(이름, 휴대폰, 인스타 아이디) + 동의 2개 → "신청하기". 성공 시 주문번호와 "초안은 카카오톡으로 보내 드려요" 안내.

- [ ] **Step 1: 실패 테스트 작성** — unit: `fitSize(4032,3024)` → `{w:1600,h:1200}`, `fitSize(800,600)` → `{w:800,h:600}`. e2e(`page.route`로 엔드포인트 가로채기): 사진 2장만 넣고 신청 → 오류 문구 `err.photosMin`이 보이고 요청 0건; 정상 입력 후 "신청하기"를 빠르게 두 번 클릭 → 요청 1건, 본문 `photos.length===3`, 각 `dataUrl`이 `data:image/jpeg`로 시작; 깨진 이미지 파일 → `err.photoDecode` 문구; 엔드포인트가 500 → "다시 보내기" 버튼이 나오고 이름·스토리가 남아 있음; 스토리 칸에 "루카리오처럼" 입력 → 제출은 되지만 "다른 회사 캐릭터는 영상에 넣을 수 없어요" 안내가 보인다.
- [ ] **Step 2: 실행해 실패 확인** — `npm test && npm run e2e` → FAIL
- [ ] **Step 3: 구현** — 제출 중 버튼 잠금, 이름·스토리·연락처·선택값만 `sessionStorage["acto.draft"]`에 보관(사진 제외).
- [ ] **Step 4: 실행해 통과 확인** — `npm test && npm run e2e` → PASS
- [ ] **Step 5: 커밋** — `git commit -m "acto: 체험단 신청 화면"`

### Task 5: 주문 받는 곳 (구글 Apps Script → 시트·드라이브)

**Files:**
- Create: `acto-studio/backend/Code.gs`, `acto-studio/backend/rows.js` (Code.gs와 같은 순수 함수, Node 테스트용), `acto-studio/backend/SETUP.md`
- Test: `acto-studio/tests/unit/rows.test.js`

**Interfaces:**
- Consumes: Task 4의 본문 형식
- Produces: 시트 이름 `주문`, 열 순서(고정): `접수시각 | 주문번호 | 상태 | 라인 | 레퍼런스 | 아이이름 | 스토리 | 신청자 | 휴대폰 | 인스타 | 홍보동의 | 사진폴더 | 초안링크 | 검수 OK | 완성링크 | 사용크레딧 | 메모`. 상태 값: `접수` → `초안제작` → `검수대기` → `초안전달` → `완성` / `보류`. 드라이브: `Acto Studio 주문/{주문번호}/photo-1.jpg…`
- `buildRow(body: object, receivedAt: Date, folderUrl: string) -> any[]` (위 열 순서, 상태 `접수`, 검수 OK `false`); `isDuplicate(existingOrderIds: string[], orderId: string) -> boolean`

- [ ] **Step 1: 실패 테스트 작성** — `buildRow(...)` 길이 17, `[2]==="접수"`, `[13]===false`, 스토리의 `=`로 시작하는 값은 `'=`로 바꿔 수식 주입을 막는다; `isDuplicate(["AK-261219-ABCD"],"AK-261219-ABCD") === true`.
- [ ] **Step 2: 실행해 실패 확인** — `npm test` → FAIL
- [ ] **Step 3: `rows.js`와 `Code.gs`(doPost: JSON 파싱 → 중복이면 기존 결과 반환 → 폴더 생성·사진 저장 → appendRow → `{ok:true, orderId}`) 작성. `SETUP.md`에 대표가 할 일을 순서대로 적는다:** 시트 만들기 → 확장 프로그램 > Apps Script에 Code.gs 붙여넣기 → 배포 > 웹 앱(실행: 나, 액세스: 모든 사용자) → 받은 URL을 Claude에게 전달(키가 아니라 공개 주소라 채팅에 붙여도 됨).
- [ ] **Step 4: 실행해 통과 확인** — `npm test` → PASS. 대표가 URL을 주면 `config.js`에 넣고 테스트 주문 1건을 실제로 보내 시트 한 줄·폴더 사진 3장을 확인한다.
- [ ] **Step 5: 커밋** — `git commit -m "acto: 주문 접수 Apps Script"`

### Task 6: 오리지널 캐릭터 디자인 (몬스터 6 + 공주 세계관)

**Files:**
- Create: `acto-studio/characters/bible.md` (캐릭터별 이름·성격·색·실루엣·금지 요소·고정 프롬프트 문장), `acto-studio/characters/sheets.json` (`[{id:"M01", kind:"monster"|"princess"|"friend", name:{ko,en}, prompt:string, imageUrl:string, approved:boolean}]`)
- Test: `acto-studio/tests/unit/characters.test.js`

구성(대표 승인 전 초안, Claude 결정): 히어로 상대 몬스터 6종(불·물·번개·바위·그림자·얼음 계열, 각각 원소 하나·명확한 실루엣·귀여움 60/무서움 40), 공주 세계관 = 드레스 3종(얼음·꽃·별빛) + 마법 동물 친구 3종(각 드레스 짝) + 배경 성 1곳. 히어로 아이 의상 3종(갑옷형·망토형·슈트형).

- [ ] **Step 1: 실패 테스트 작성** — `sheets.json`의 모든 `prompt`·`name`에 `findBannedTerms` 결과가 비어 있다; 몬스터 6, 공주 드레스 3, 친구 3, 히어로 의상 3개가 있다; `id`가 중복되지 않는다.
- [ ] **Step 2: 실행해 실패 확인** — `npm test` → FAIL
- [ ] **Step 3: 제작** — 힉스필드 `get_preset_instructions("/character-sheet")`와 `/monsters` 절차를 따르고, 시작 전에 `estimate_image_cost`로 총액을 대표에게 알린다. 1캐릭터당 정면·측면·액션 포즈 시트 1장. 결과 URL을 `sheets.json`에 기록.
- [ ] **Step 4: 확인** — `npm test` → PASS, 시트 이미지를 대표에게 보여 주고 `approved:true`는 대표가 고른 것만 표시.
- [ ] **Step 5: 커밋** — `git commit -m "acto: 오리지널 캐릭터 시트"`

### Task 7: 레퍼런스 영상 30개 (히어로 15 / 공주 15)

**Files:**
- Modify: `acto-studio/site/data/references.json` (30개로 교체), `acto-studio/site/media/` (mp4·jpg)
- Create: `acto-studio/references/hooks.md` (영상별 첫 1초 훅·자막 문구·업로드용 캡션)
- Test: `acto-studio/tests/unit/references.test.js`

**비용 경고(대표 결정 필요):** 30초 1080p 1편 75크레딧, 재제작 포함 현실 150크레딧 × 30편 ≈ 4,500크레딧(약 $220). 현재 잔액 약 580크레딧이라 1차 묶음 3편(히어로 2·공주 1)만 가능. 나머지는 충전 후 진행.

규칙: 모델 아이는 실존 아이 사진을 쓰지 않고 가상의 아이 캐릭터(또는 대표가 동의받은 체험단 아이)로 만든다. 각 영상 = 세로 9:16, 15~30초, 첫 1초 안에 변신 또는 충돌 장면. 먼저 480p로 확인 → 좋으면 1080p.

- [ ] **Step 1: 실패 테스트 작성** — `references.json` 길이 30, `line` 히어로 15·공주 15; 모든 항목에 `prompt`, `settings.model==="kling_4_5_preview"`, `poster` 파일이 실제로 있다; 모든 `prompt`에 금지어 없음.
- [ ] **Step 2: 실행해 실패 확인** — `npm test` → FAIL
- [ ] **Step 3: 제작** — 묶음마다 `estimate_video_cost`로 견적 → 대표 승인 → 480p → 대표 확인 → 1080p. 프롬프트·설정은 그대로 `references.json`에 저장(주문 제작 때 재사용).
- [ ] **Step 4: 확인** — `npm test && npm run e2e` → PASS (홈 갤러리에 30개 표시)
- [ ] **Step 5: 커밋** — 묶음마다 `git commit -m "acto: 레퍼런스 영상 N차"` (mp4가 50MB를 넘으면 저장소 대신 드라이브에 두고 `video`에 공개 링크)

### Task 8: 체험단 주문 처리 절차 (초안은 수동 전달)

**Files:**
- Create: `acto-studio/ops/reviewer-order-runbook.md`
- Create: `acto-studio/ops/prompt-template.md` (레퍼런스 프롬프트 + 캐릭터 시트 + 스토리를 합치는 틀, 빈칸 표시 `{{childLook}}`, `{{story}}`, `{{opponent}}`)
- Create: `acto-studio/ops/kakao-messages.md` (초안 전달·재제작 안내·완성본 전달 문구, 대표가 카톡으로 복사해 보냄)

절차(runbook에 이 순서 그대로): ① 대표가 "새 체험단 주문 처리해" → 시트에서 상태 `접수` 행 읽기 ② 스토리 금지어 확인, 있으면 대체 오리지널 요소로 바꾸고 메모 열에 기록 ③ 드라이브 사진으로 아이 캐릭터 시트(Nano Banana) → 대표 확인 ④ 템플릿으로 프롬프트 작성 → 480p 초안 → 시트 `초안링크`, 상태 `검수대기` ⑤ 대표가 `검수 OK` 체크 → 대표가 카톡으로 초안 전달, 상태 `초안전달` ⑥ OK면 1080p, 다시면 사유 반영(수정 한도: 스탠다드 기준 2회) ⑦ `사용크레딧` 기록, 300 넘으면 멈추고 대표에게 묻기 ⑧ 완성 30일 뒤 사진 폴더 삭제 날짜를 메모에 기록.

- [ ] **Step 1: 리허설** — 대표(또는 가상 아이 캐릭터)로 테스트 주문 1건을 처음부터 끝까지 이 문서만 보고 처리한다.
- [ ] **Step 2: 확인** — 시트 한 줄이 `완성`까지 가고 모든 열이 채워졌는지, 사용 크레딧이 300 이하인지 확인. 막힌 곳은 문서에 바로 고친다.
- [ ] **Step 3: 커밋** — `git commit -m "acto: 체험단 주문 처리 절차"`

### Task 9: 올릴 묶음 만들기

**Files:**
- Create: `acto-studio/scripts/pack.sh` (site 폴더를 `acto-studio/dist/acto-site.zip`으로 묶음, 테스트 통과 시에만)
- Modify: `acto-studio/backend/SETUP.md` (Cloudflare Pages에 zip 올리는 방법 추가)

- [ ] **Step 1: 실행** — `bash acto-studio/scripts/pack.sh` → `npm test && npm run e2e` 통과 후 zip 생성, 크기 출력
- [ ] **Step 2: 확인** — zip을 풀어 `python3 -m http.server`로 열고 홈·신청 화면이 동작
- [ ] **Step 3: 커밋** — `git commit -m "acto: 배포 묶음 스크립트"` (zip 자체는 커밋하지 않고 `.gitignore`)

---

## 이 계획 밖 (판매 시작 전 다음 계획)

토스페이먼츠 결제, 카카오 알림톡, Claude 예약 작업 자동 처리, 도메인(actostudio.com 등), 41류 상표 확인, 인스타 계정 세팅.
