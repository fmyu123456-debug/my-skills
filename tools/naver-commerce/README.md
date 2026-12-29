# 네이버 커머스API 도구

스마트스토어 주문 보기, 송장 등록(발송 처리), 문의 보기와 답변 등록을 한다. 쓰는 법은 `python naver.py -h`.

- 준비: 파이썬 3.10 이상, `python -m pip install bcrypt`
- 필요한 API 그룹: 주문, 문의
- 키는 사용자 폴더의 `.naver-commerce.json`에만 저장한다. **키, 송장 파일, 손님 정보는 이 저장소에 올리지 않는다.**
- `ship`과 `answer`는 `--go`를 붙여야 실제로 바뀐다. 성함이 다르거나, 취소·반품 중이거나, 다른 송장이 이미 있으면 건너뛴다.
- 연결이 끊겨 결과를 모르면 같은 파일로 미리보기를 다시 한다. 이미 등록된 것은 "이미 된 것"으로 나온다.
- 시험: `python test_naver.py` (가짜 서버를 쓴다. 실제 스토어로는 아직 시험하지 못했다)
- 공식 문서(v2.92.0, 2026-12-09 기준): https://apicenter.commerce.naver.com/docs/introduction
