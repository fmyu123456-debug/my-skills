# 숏폼 벤치마크 프레임워크 (2025–2026)

`reels-content-pipeline` 2단계(포맷 분석)와 4단계(훅 비교)에서 레퍼런스를 잴 때 쓰는 기준표. 2026-12-02 조사.
**규칙:** 아래 숫자·문장은 출처에 실제로 있던 것만 적었다. 플랫폼 공식 발표(★)와 제3자 분석(☆)을 구분해서 쓴다. 제3자 숫자는 '참고치'로만 쓰고 대표에게 단정하지 않는다.

목차: 1. 알고리즘 신호 · 2. 훅 유형 분류 · 3. 구조 템플릿 · 4. CTA 패턴 · 5. 체크리스트 · 출처 목록

---

## 1. 알고리즘 신호

### 인스타그램 릴스
| 신호 | 내용 | 출처 |
|---|---|---|
| 상위 3신호 | 모세리(2025-01): 랭킹에 가장 중요한 세 가지는 **시청 시간·좋아요·보내기(sends)** | ☆ Buffer, ZoomSphere (모세리 영상 인용) |
| 볼 숫자 3개 | **보내기÷도달**(비팔로워 도달에 특히 중요), **좋아요÷도달**, **평균 시청 시간** | ☆ ZoomSphere, Buffer |
| 보내기 측정 | 인사이트에 DM 보내기가 따로 없음 → '공유÷도달'로 대신 본다 | ☆ ZoomSphere |
| 길이 | 추천(비팔로워 노출)되려면 **3분 이하**. 2025-01 전에는 90초 이하만 추천 대상 | ★ Instagram for Creators |
| 화면 | **고해상도 9:16 세로, 테두리 없이, 글자가 화면 대부분을 덮지 않게** | ★ Instagram for Creators (추천 자격) |
| 금지 | **워터마크·흐릿함·저화질** 릴스는 올리지 말 것 | ★ Instagram for Creators (추천 자격) |
| 독창성 | 남의 영상을 테두리·워터마크·자막·캡션 크레딧만 붙여 재업로드 = 독창적이지 않음. 재업로드 위주 계정은 추천 제외, 30일간 독창 게시물 비중이 크게 늘면 복귀 | ★ Instagram for Creators (원본 크리에이터 우대) |
| 계정 크기 | 추천 개편 후 "크기와 상관없이 새 사람에게 닿을 기회가 같다", 꾸준한 **오리지널** 게시가 가장 효과적인 성장법 | ★ Instagram for Creators (2025) |
| 테스트 | **체험(Trial) 릴스**: 비팔로워에게 먼저 보여 주고 성과를 본 뒤 팔로워에게 공개할지 결정 | ★ Instagram for Creators (Trial reels) |
| 길이 데이터 | 270만 릴스 분석: 90초~3분 릴스가 계정 평균보다 도달 4~7% 높음 | ☆ Buffer |

### 유튜브 쇼츠
| 신호 | 내용 | 출처 |
|---|---|---|
| 조회 수 정의 변경 | 2025-03-31부터 공개 조회 수 = 재생·**재시청 시작 횟수**(최소 시청 시간 없음). 예전 기준은 **'참여 조회(engaged views)'**로 고급 분석에 남고, 수익·YPP 자격은 참여 조회 기준 | ★ YouTube 공식 커뮤니티 공지 |
| 첫 관문 | **'시청함 vs 넘김(Viewed vs swiped away)'** = 피드에서 멈춘 비율. 커뮤니티 관찰치 70~79% '작동', 80%+ '강함' | ☆ 1of10 (관찰치, 공식 기준 아님) |
| 루프 | 재시청도 조회로 세므로 **끝→처음이 자연스럽게 이어지는 루프 컷**이 조회 수에 직접 유리 | ★ 위 공지에서 추론 |

### 틱톡
| 신호 | 내용 | 출처 |
|---|---|---|
| 3요소 | **사용자 상호작용**(좋아요·공유·팔로우·댓글·제작), **영상 정보**(캡션·사운드·해시태그), 기기·계정 설정(가중치 낮음) | ★ TikTok Newsroom |
| 강한 신호 | **긴 영상을 처음부터 끝까지 보는 것(완주)**이 강한 관심 신호 → 큰 가중치 | ★ TikTok Newsroom |
| 팔로워 수 | 팔로워 수·과거 인기 영상 여부는 직접 요인이 아님 | ☆ TechCrunch (틱톡 설명 보도) |
| 검색 | 검색은 무엇을 보고 싶은지에 대한 강한 신호(사용자 쪽) → 캡션 첫 줄 **검색 키워드**가 중요 | ★ TikTok Safety Center |

### 공통 결론 (우리 기준으로 번역)
1. **첫 1~3초 멈춤** (넘김 비율·스킵률) → 훅이 1번 관문.
2. **끝까지 + 다시 보기** (완주·루프) → 길이는 내용이 버티는 만큼만.
3. **보내기(공유)** → 비팔로워 도달의 핵심. "친구한테 보내고 싶은 이유"가 기획에 있어야 한다.
4. **저장·댓글** → 저장할 정보·댓글 키워드 CTA.
5. **영상 정보** → 캡션 첫 줄 키워드, 해시태그, (틱톡·릴스) 트렌드 사운드.
6. **자격 조건** → 9:16·고화질·워터마크 없음·오리지널(구조만 빌리고 장면·문장은 새로).

---

## 2. 훅 유형 분류

기본 분류는 내부 문서 **'터지는 후킹 100개'의 10유형**을 쓴다(https://claude.ai/artifact/V1KuAZo2ioP4SGkVAe9Nju). 아래는 외부 분류로 교차 확인용.

| 외부 분류 | 설명 | 출처 |
|---|---|---|
| 호기심(지식 공백) | "아무도 말 안 하는 건데…", 답을 뒤에 둠 | ☆ Go Viral (5분류) |
| 논쟁·센 주장 | 반박하고 싶게 만드는 단정 | ☆ Go Viral |
| 공감·관계 | 보는 사람의 경험을 그대로 비춤 | ☆ Go Viral |
| 가치·결과 약속 | 구체적 결과·숫자·짧은 기간 | ☆ Go Viral |
| 시각 패턴 깨기 | 예상 못 한 화면(첫 0.5초 줌인·클로즈업 등) | ☆ Go Viral |
| 과장 / 바로 본론 / 부정 훅 | 인니 틱톡 크리에이터 사례 연구의 3유형 | ☆ Anggraeni & Rofiah 2024 (JEFMS) |
| 3중 훅 정렬 | 화면 글자·말·화면 그림이 같은 약속을 동시에 | ☆ 크리에이터 커뮤니티 프레임(참고) |

훅 실수(☆ Go Viral): 로고·인트로 애니, "요즘 생각해 봤는데…" 같은 빌드업, 좋은 내용을 10초 뒤에 숨기기.
주의(☆ Douyin 연구, ResearchGate 2025): 글자 훅 특징만으로는 참여를 잘 설명 못 함 → **글자+화면+소리**를 같이 본다.

---

## 3. 구조 템플릿

출처 원칙(첫 3초·완주·공유·CTA 끝)을 우리 컷 규칙(컷 1.5~4초, 마지막 2~3초 CTA 하나)에 맞춘 조합. 숫자는 우리 규칙이다.

| 템플릿 | 흐름 | 맞는 채널 |
|---|---|---|
| A. 반전 정보 | 0–2초 결과/숫자 먼저 → 이유 3단 → 반전 → 2~3초 CTA | 크레 정보, 포켓몬 숫자 반전 TOP |
| B. 번호 리스트 | 0–2초 "N개 중 마지막이 제일…" → 01/0N 카운트 → 마지막이 최고 → 루프 연결 | 포켓몬 TOP, 패션 Look1~ |
| C. 썰(사연) | 0–2초 가장 센 장면/대사 → 상황 → 갈등 고조 → 결말 → 댓글 질문 | 연애·썰 |
| D. 비포/애프터 | 0–1초 애프터 살짝 → 비포 → 과정 압축 → 애프터 풀공개 | 패션, 사육장 세팅 |
| E. 공감 캐러셀 | 1장 "○○ 특" → 장마다 공감 한 줄 → 마지막 "이거 우리 애" 공유 유도 | 개팔자 |

루프: 마지막 컷의 말·화면이 첫 컷으로 자연스럽게 이어지면 재시청이 조회에 잡힌다(쇼츠 공지 근거).

---

## 4. CTA 패턴

| 목표 신호 | CTA 예 | 위치 | 근거 |
|---|---|---|---|
| 보내기(공유) | "이거 ○○한 친구한테 보내" / 공감 마무리 | 끝 2~3초 또는 캡션 | ★/☆ 모세리: 보내기÷도달이 비팔로워 도달에 중요 |
| 저장 | "나중에 볼 사람 저장" + 정보 밀도 높은 장면 | 끝 | 우리 원래 진단(저장÷좋아요) |
| 댓글 | 질문형 고정 첫 댓글 / 정답 공개 | 고정 댓글 | 우리 원래 규칙 |
| 댓글 키워드 → 자료 | "댓글에 ○○ 남기면 자료 보내드려요" | 끝·캡션 | **DM 담당이 정해졌을 때만** (원래 규칙) |
| 홍보(제품·링크) | 내용 속 자연 노출 → 끝에 한 번 명확히 | 중간 노출 + 끝 1회 | ☆ JEFMS 사례: CTA는 영상 끝에 말·글자·몸짓으로 |

**원칙:** CTA는 하나. 첫 3초에 홍보를 넣지 않는다(이탈 = 도달 손실). 홍보는 '보고 싶은 내용' 안에 녹이고, 명확한 요청은 끝에 한 번.

---

## 5. 체크리스트 (레퍼런스·우리 기획 공통 채점)

알고리즘(1순위)
- [ ] 1~3초 안에 무슨 영상인지 이해된다 (글자·말·그림이 같은 약속)
- [ ] 첫 프레임이 피드에서 튄다 (로고·인트로 없음)
- [ ] 끝까지 볼 이유(보상 약속)가 있고, 길이가 내용만큼만이다
- [ ] 루프 가능 (끝→처음 연결)
- [ ] 보내고 싶은 이유 / 저장할 이유 / 댓글 쓸 이유 중 하나 이상이 분명
- [ ] 캡션 첫 줄 검색 키워드, 해시태그 3~5개, (가능하면) 트렌드 사운드
- [ ] 9:16·고화질·워터마크 없음·테두리 없음·글자가 화면 대부분을 덮지 않음
- [ ] 오리지널: 구조만 빌림, 장면·문장은 새로

홍보 전달(2순위)
- [ ] 보는 사람이 끝나고 "무엇을 홍보했는지" 한 문장으로 말할 수 있다
- [ ] 홍보가 첫 3초를 침범하지 않는다
- [ ] CTA가 하나이고 끝 2~3초 또는 캡션/고정 댓글에 있다

---

## 출처 목록
★ 플랫폼 공식
- Instagram for Creators — Recommendations eligibility: https://creators.instagram.com/blog/instagram-recommendations-eligibility-tips-creators
- Instagram for Creators — Rewarding original creators: https://creators.instagram.com/blog/rewarding-original-creators-on-instagram
- Instagram for Creators — Finding success on reels in 2025: https://creators.instagram.com/blog/the-latest-with-instagram
- Instagram for Creators — Trial reels: https://creators.instagram.com/blog/instagram-trial-reels
- YouTube 커뮤니티 공지 — A Change to How We Count Views on Shorts: https://support.google.com/youtube/thread/333869549/a-change-to-how-we-count-views-on-shorts?hl=en
- TikTok Newsroom — How TikTok recommends videos #ForYou: https://newsroom.tiktok.com/en-us/how-tiktok-recommends-videos-for-you
- TikTok Safety Center — Making your feed: https://www.tiktok.com/safety/en/tools-and-guides/making-your-feed-for-you

☆ 제3자 분석
- Buffer — Instagram algorithm 2026 guide: https://buffer.com/resources/instagram-algorithms/
- ZoomSphere — Instagram Algorithm 2026 (Mosseri): https://www.zoomsphere.com/blog/instagram-algorithm-2026-what-actually-gets-reach
- 1of10 — YouTube Shorts Analytics 2026: https://1of10.com/blog/youtube-shorts-analytics/
- TechCrunch (2020) — TikTok explains For You: https://techcrunch.com/2020/06/18/tiktok-explains-how-the-recommendation-system-behind-its-for-you-feed-works/
- Go Viral — 15 Best Hook Formulas: https://www.go-viral.app/blog/best-hooks-for-short-form-video/
- Anggraeni & Rofiah (2024), First "3 Second" Impression of TikTok Marketing Strategy, JEFMS: https://www.researchgate.net/publication/381101465_First_3_Second_Impression_of_Tiktok_Marketing_Strategy
- Douyin 텍스트 훅 연구(주의 결과): https://www.researchgate.net/publication/413839983_Do_text-based_hooks_predict_engagement_A_measurement_framework_and_a_cautionary_null_result_for_ICH_short_videos_on_Douyin

이 파일은 분기마다 다시 확인한다(플랫폼 규칙이 자주 바뀜). 새 출처를 넣을 때도 실제로 확인한 것만 적는다.
