# 사용: python3 envelope.py raw.mp4  → 0.1초마다 소리 크기. 큰 숫자 = 냥이 목소리 → 자막 시작 시각 맞추기
import subprocess,sys,numpy as np
a=subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-ac','1','-ar','8000','-f','s16le','-'],capture_output=True).stdout
x=np.frombuffer(a,np.int16).astype(float)
for i in range(0,len(x),800): print(f"{i/8000:4.1f}", '#'*int(np.sqrt((x[i:i+800]**2).mean())/300))
