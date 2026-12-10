"""나레이션 음높이 확인 (기준: 이상해씨 130Hz, 꼬부기 재녹음 135Hz, 파이리 116Hz → 150Hz 넘으면 너무 높음)
사용: python3 voice_check.py narration_raw.mp3   (pip install librosa)"""
import librosa,numpy as np,sys
y,sr=librosa.load(sys.argv[1],sr=22050)
f0,_,_=librosa.pyin(y,fmin=55,fmax=300,sr=sr,frame_length=2048); f0=f0[~np.isnan(f0)]
m=np.median(f0); print(f'F0 중앙값 {m:.0f}Hz', '→ OK(차분)' if m<150 else '→ 너무 높음: 대본 말투/태그 확인')
