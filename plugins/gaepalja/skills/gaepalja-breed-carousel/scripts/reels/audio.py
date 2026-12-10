# 저작권 없는 소리: 전부 numpy로 직접 합성 (외부 음원 0)
import numpy as np, wave, sys
SR=44100
def save(path,x):
    x=np.clip(x,-1,1); y=(x*32767).astype(np.int16)
    st=np.stack([y,y],1) if y.ndim==1 else y
    with wave.open(path,'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes())
def env(n,a=0.005,r=0.2):
    t=np.arange(n)/SR; e=np.minimum(1,t/a)*np.exp(-t/r); return e
def pluck(f,dur,r=0.25,bright=3):
    n=int(dur*SR); t=np.arange(n)/SR
    s=sum((0.6**k)*np.sin(2*np.pi*f*(k+1)*t) for k in range(bright))
    return s*env(n,0.004,r)
def pop(dur=0.12):
    n=int(dur*SR); t=np.arange(n)/SR; f=900*np.exp(-t*18)+300
    return np.sin(2*np.pi*np.cumsum(f)/SR)*env(n,0.002,0.04)
def whoosh(dur=0.32):
    n=int(dur*SR); rng=np.random.default_rng(3); x=rng.standard_normal(n)
    # 밴드패스 근사: 이동평균 차이
    k1,k2=6,40; a=np.convolve(x,np.ones(k1)/k1,'same'); b=np.convolve(x,np.ones(k2)/k2,'same'); y=a-b
    t=np.linspace(0,1,n); e=np.sin(np.pi*t)**2
    return y*e*0.9
def ding(dur=0.9):
    return 0.5*pluck(1318.5,dur,0.35,2)+0.35*pluck(1975.5,dur,0.3,1)
def boing(dur=0.35):
    n=int(dur*SR); t=np.arange(n)/SR; f=220+180*np.sin(2*np.pi*9*t)*np.exp(-t*6)
    return np.sin(2*np.pi*np.cumsum(f)/SR)*env(n,0.003,0.15)
def bgm(total,bpm=104,seed=1):
    # 통통 튀는 펜타토닉 플럭 + 부드러운 베이스 + 가벼운 하이햇
    beat=60/bpm; n=int(total*SR); out=np.zeros(n)
    prog=[(261.63,[0,4,7]),(220.0,[0,3,7]),(174.61,[0,4,7]),(196.0,[0,4,7])]  # C Am F G
    pent=[0,2,4,7,9,12,14]
    rng=np.random.default_rng(seed)
    step=beat/2; i=0; t0=0
    while t0<total:
        bar=int(t0/(beat*4))%4; root,ch=prog[bar]
        pos=int(round(t0/step))%8
        # 베이스: 매 박 첫음
        if pos%2==0:
            s=pluck(root/2,beat*0.9,0.18,2)*0.35; a=int(t0*SR); out[a:a+len(s)]+=s[:max(0,n-a)]
        # 멜로디 플럭: 리듬 패턴
        if pos in (0,3,4,6,7) and rng.random()<0.85:
            semi=pent[rng.integers(0,len(pent))]; f=root*2**(semi/12)*2
            s=pluck(f,0.4,0.16,3)*0.22; a=int(t0*SR); out[a:a+len(s)]+=s[:max(0,n-a)]
        # 하이햇
        hn=int(0.04*SR); h=np.random.default_rng(i).standard_normal(hn)*env(hn,0.001,0.012)*0.05
        h=h-np.convolve(h,np.ones(8)/8,'same'); a=int(t0*SR); out[a:a+hn]+=h[:max(0,n-a)]
        t0+=step; i+=1
    # 페이드 인/아웃
    f=int(0.3*SR); out[:f]*=np.linspace(0,1,f); out[-int(0.8*SR):]*=np.linspace(1,0,int(0.8*SR))
    return out
