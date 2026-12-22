# 반려동물 사진 → 십자수 도안 변환기

사진 한 장을 넣으면 판매용 영문 도안 PDF와 완성 예상 이미지를 만듭니다.

```bash
pip install rembg onnxruntime opencv-python-headless scikit-image scipy reportlab pillow
python3 make_pattern.py photo.jpg --name coco --title "Coco" --crop 0.1,0,0.9,0.9
```

- `--crop` 왼쪽,위,오른쪽,아래 (사진 비율 0~1). 얼굴이 크게 나오도록 자릅니다.
- `--width` 가로 땀 수(기본 120), `--colors` 실 색 수(기본 28)
- `--smooth` 높일수록 흩어진 한 땀이 줄고 세부 묘사도 줄어듭니다.
- `--keep-blue` 푸른 눈이나 청회색 털일 때 사용합니다.
- `--no-oval` 전신 사진일 때 사용합니다.

첫 실행 때 배경 제거 모델(약 170MB)을 내려받습니다.

## 출처
- 실 색상값: [craft-color-codes by MakeBead](https://makebead.com/), CC BY 4.0. 실제 실을 측정한 값이 아닙니다.
- 샘플 사진(Unsplash): [Golden Retriever](https://unsplash.com/photos/x5oPmHmY3kQ) Victor G, [Tabby Cat](https://unsplash.com/photos/w12MYIUZ4vo) Lucie Hošová, [French Bulldog](https://unsplash.com/photos/PZgHV8kd3-k) Graham Holtshausen
