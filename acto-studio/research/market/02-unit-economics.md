# 02. 원가·가격·마진

## 2-1. 영상 생성 원가 (Higgsfield)

공개 요금제 (출처마다 숫자가 조금씩 다름, 2026년 중 여러 번 바뀜):
| 플랜 | 월 요금 | 월 크레딧 | 크레딧당 단가 (추정) |
|---|---|---|---|
| Starter | $15~19 | 200~270 | 약 $0.07 |
| Plus | $49~59 (연결제 $39~47) | 1,000~1,200 | 약 $0.04~0.05 |
| Ultra | $99~129 | 3,000 | 약 $0.033~0.043 |
출처: https://higgsfield.ai/blog/higgsfield-pricing-explained , https://www.heygen.com/blog/higgsfield-pricing , https://creatify.ai/de/blog/higgsfield-pricing-(2026)-plans-and-what-you-ll-actually-pay
- 구독 크레딧은 이월 안 됨, 크레딧 팩은 90일 만료(HeyGen 리뷰).

이 세션에서 실제로 쓴 단가(직접 확인):
- Kling 4.5 초안 480p: 5초 5크레딧, 6초 6크레딧
- 6초 1080p 업스케일: 15크레딧
- 즉 **완성 1080p 컷 1개(6초) ≈ 21크레딧**

### 베이직 1편(약 30초) 원가 계산 (추정)
- 30초 = 6초 컷 5개
- 재촬영(마음에 안 드는 컷 다시 뽑기) 평균 2배로 가정 → 초안 10개(60크레딧) + 업스케일 5개(75크레딧) + 시작 이미지 5~10장(10~20크레딧)
- **합계 약 145~155크레딧 → 크레딧당 $0.04~0.07 × 환율 1,400원(추정) = 약 8,000~15,000원**
- 판매가 39,000원(오픈 기념가 29,000원) 대비 영상 생성 원가만 **20~50%**. 여기에 결제 수수료·인건비·광고비가 더해진다.

판단: 지금 가격표는 "재촬영이 적을 때"만 남는다. → 할 일:
1. Ultra 플랜(단가 최저)으로 운영, 크레딧 소모를 주문 단위로 기록.
2. 초안은 480p로만 고객 확인 → 통과한 컷만 1080p (지금 방식 유지).
3. 베이직은 컷 수를 고정(예: 4컷), 추가 컷은 옵션 판매.
4. 오픈 기념가 29,000원은 30명 한정 유지가 맞음(이익보다 후기 확보용).

## 2-2. 결제 수수료 (토스페이먼츠)
- 카드 우대수수료(오프라인 기준, 2026 하반기): 연매출 3억 이하 영세 신용 0.40% / 3억~5억 1.00%. 출처: https://www.tosspayments.com/blog/articles/semo-135
- **신규 사업자는 첫 세금 신고 전까지 일반 등급** → 처음엔 우대 안 됨, 6개월 뒤 판단·환급 1회. 출처: 같은 글, https://www.tosspayments.com/blog/articles/54491
- 온라인 PG 수수료는 별도: 경쟁사(포트원) 비교 글 기준 토스페이먼츠 카드 3.4%, 연 관리비 11만 원(일반 가맹점 기준으로 보임, 계약 전 확인). 출처: https://blog.portone.io/opi_pg-comparison2026/
- 계산: 39,000원 × 3.4% ≈ 1,300원/건. 연 관리비 11만 원은 월 10건 미만이면 건당 부담이 큼.

## 2-3. 비교: 아이 주인공 맞춤 동화책 (Wonderbly, 영국)
- 매출 추정이 출처마다 크게 다름: 2018 회계연도 1,880만 파운드(순손실 370만 파운드, Craft), 2021년 인수 당시 "3년간 연 20% 이상 성장, 3,000만 파운드 이상"(The Bookseller). 출처: https://craft.co/wonderbly , https://thebookseller.com/news/wonderbly-acquired-graphite-capital-1273518
- 2025년 6월 펭귄랜덤하우스가 인수, 140개국 1,100만 권 판매. 출처: https://global.penguinrandomhouse.com/announcements/prh-acquires-wonderbly-one-of-the-uks-fastest-growing-independent-publishers-and-leader-in-personalized-gift-books/
- 읽는 법: "우리 아이가 주인공"이라는 상품은 해외에서 수백억 원 규모로 검증됐다. 다만 이름만 바꾸는 템플릿형(원가 낮음)이라 액토(매번 생성)보다 마진 구조가 좋다. → 액토도 장면 템플릿화(같은 장면에 얼굴만 바꾸기)로 원가를 낮춰야 한다.

## 2-4. 혼자 처리 가능한 월 주문량 (16라운드, 이 세션 작업 경험 기반 추정)
- 이 세션에서 관찰: 480p 초안 4개 병렬 생성 약 3~5분, 1080p 업스케일 약 2~3분. 기계 시간은 병목이 아님.
- 사람 시간(추정, 본편 1건): 사진 확인·콘티 15분 + 시작 이미지 생성·선별 20분 + 초안 확인·재생성 20분 + 고객 초안 공유·수정 대응 15분 + 편집·자막·음악·납품 20분 + 삭제·기록 5분 = **약 1.5시간**.
- 하루 6시간 제작 × 22일 = 132시간 → **월 약 80~90건이 1인 최대(추정)**. 홍보·상담 시간을 빼면 현실적으로 월 40~60건.
- 매출 환산(평균 9만 원, 추정): 월 50건 = 450만 원. 그 이상은 ①템플릿화(콘티·시작 이미지 재사용으로 1시간 이하로) ②편집 외주(크몽 편집 5분당 수만 원 수준) ③가격 인상 중 하나 필요.

## 2-5. 엔진 대안: Kling 공식 API (17라운드)
- Kling 공식 개발자 요금: 1 unit = $0.14, Kling 3.0 Turbo 0.6 unit/초 = **초당 $0.084**, 4K는 초당 $0.42. 추적 사이트 기준 초당 $0.06~0.42. 선불 패키지 $500~8,000, 180일 유효·이월 없음. 대량이면 협상 가능. 출처: https://costbench.com/software/ai-media-apis/kling-api/ , https://costbench.com/changelog/kling-api-plan-added-2026-08/ , https://www.developersdigest.tech/models/video-generation/kling
- 비교(추정): 현재 Higgsfield 경유 1080p 6초 컷 = 21크레딧 × $0.04~0.07 = $0.84~1.47 → **초당 $0.14~0.25**. Kling API 직접은 초당 약 $0.08~0.17 → **약 30~60% 절감 가능(추정)**.
- 단점: 선불 최소 $500(약 70만 원, 추정), 개발 작업(API 연동) 필요, 시작 이미지 생성 등 Higgsfield가 묶어주는 기능은 따로 해결. API 데이터 학습 제외 여부는 확인 못 함(06-8 문제와 연결 → 영업팀 서면 확인 필요).
- 판단: **월 30건 넘기 전엔 Higgsfield 유지**(선불 부담·개발비 대비 절감액 작음). 월 30건+ 되면 Kling API 견적 + 학습 제외 서면 확인 요청. 엔진 하나에 묶이지 않는 것 자체가 리스크 대응(08).

## 2-6. 가격표 설계 심리 (19라운드)
- 미끼 효과(decoy): 1982년 Huber·Payne·Puto가 처음 실험으로 보임. 이코노미스트 구독 사례(애리얼리): 웹만 $59 / 인쇄만 $125(미끼) / 웹+인쇄 $125 → 16% / 0% / 84%. 출처: https://en.wikipedia.com/wiki/Decoy_effect , https://www.qut.edu.au/insights/business/the-decoy-effect-how-you-are-influenced-to-choose-without-really-knowing-it
- 극단을 피하고 가운데를 고르는 "타협 효과"(2차 자료, 수치 근거 약함). 출처: https://dealhub.io/glossary/decoy-pricing/ , https://www.shopify.com/enterprise/blog/108418950-decoy-pricing-the-strategies-your-competitors-use-to-get-customers-to-buy-more
- 모든 옵션이 실제 판매되고 정직하게 설명되면 문제 없음(같은 Shopify 글).
- 액토 적용(판단): 가격표 3칸 = **맛보기 39,000 / 본편 99,000(강조, "가장 많이 선택") / 본편+가족 버전 149,000**. 맨 오른쪽이 본편을 "합리적"으로 보이게 함. 이전 플랜(베이직 39,000·스탠다드 59,000·프리미엄 129,000)은 가운데가 너무 싸서 원가 구조에 불리(02-1, 01 9라운드).

## 2-7. 영상 엔진 단가 하락 추세 (33라운드)
- 2026년 API 단가 범위: 초당 $0.02~0.70(공식가 정규화), 12월 기준 대략 $0.04~0.60. 출처: https://invideo.io/blog/ai-video-model-pricing , https://devtk.ai/en/blog/ai-video-generation-pricing-2026/
- Veo: 2025-09 Veo 3 초당 $0.75→$0.40, 2026-03 Veo 3.1 Lite 720p 초당 $0.05(일부 자료 $0.03), Fast $0.15→$0.10. 출처: https://dev.to/skilaai/google-just-made-ai-video-50-cheaper-openai-killed-sora-heres-the-new-pricing-math-1ag4 , https://json2video.com/video-models/
- Kling 3.0: 재판매처(fal.ai)에서 초당 약 $0.029라는 자료와 $0.15라는 자료가 엇갈림. 출처: https://modelslab.com/blog/veo-3-1-vs-kling-3-0-vs-sora-2-ai-video-api-pricing-2026/ , https://apiframe.ai/blog/ai-video-api-pricing-2026
- Sora 2 API는 2026-09-24 종료(1개 자료). 출처: dev.to 위 글
- 주의: 초당 정가보다 **다시 뽑기·불량 컷 때문에 실제 '쓸 수 있는 1초' 비용이 더 큼**. 출처: https://www.digitalapplied.com/blog/ai-video-cost-per-finished-second-reference
- 판단:
  - 02-5의 "Kling API $0.084/s" 가정은 지금 가격대 안에 있음(유지). 1년 안에 같은 품질 단가가 절반 이하로 떨어질 가능성 높음(추정, Veo 1년 사이 $0.75→$0.40→Lite $0.05 흐름 근거).
  - 의미 ①: 원가는 계속 내려감 → 마진은 좋아지지만 **경쟁자 진입 비용도 내려감**(01-10 공급 과잉 위험과 같은 방향). 가격을 원가에 맞추지 말고 연출·완성도·신뢰에 맞춘다.
  - 의미 ②: 엔진 하나에 묶이지 말 것. Sora API 종료처럼 엔진이 사라질 수 있음 → 작업 흐름(콘티·스타일 지침)을 엔진과 분리해 둔다.
  - 원가 계산은 "정가 × 1.5~2배(다시 뽑기)"로 잡는 게 안전(추정).
