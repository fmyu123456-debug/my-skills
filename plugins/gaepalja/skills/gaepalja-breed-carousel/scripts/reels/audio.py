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
def tick(dur=0.22):
    # 체크 소리: 높은 '띡' 두 음(짧은 상행) — 체크 표시가 붙을 때
    n=int(dur*SR); t=np.arange(n)/SR
    a=np.sin(2*np.pi*1568*t)*env(n,0.001,0.035)
    b=np.zeros(n); k=int(0.06*SR); b[k:]=np.sin(2*np.pi*2349*t[:n-k])*env(n-k,0.001,0.06)
    return 0.7*a+0.8*b
def soft(dur=0.28):
    # 부드러운 '통' — 낮은 마림바 톤, 펀치 전환용(boing은 너무 커서 대표가 별로라 함, 2026-12-10)
    n=int(dur*SR); t=np.arange(n)/SR
    return (np.sin(2*np.pi*523.25*t)+0.25*np.sin(2*np.pi*1046.5*t)*np.exp(-t*40))*env(n,0.004,0.07)*0.8
def kick(dur=0.18):
    n=int(dur*SR); t=np.arange(n)/SR; f=140*np.exp(-t*30)+48
    return np.sin(2*np.pi*np.cumsum(f)/SR)*env(n,0.001,0.09)
def clap(dur=0.16,seed=7):
    n=int(dur*SR); x=np.random.default_rng(seed).standard_normal(n)
    x=x-np.convolve(x,np.ones(12)/12,'same'); e=env(n,0.001,0.045)
    for d in (0.008,0.017): k=int(d*SR); e[k:]+=0.6*env(n-k,0.001,0.03)
    return x*e*0.5
def bgm(total,bpm=120,seed=1):
    # 통통 튀는 펜타토닉 플럭 + 8분 베이스 + 킥(1·3) + 박수(2·4) + 하이햇
    beat=60/bpm; n=int(total*SR); out=np.zeros(n)
    prog=[(261.63,[0,4,7]),(220.0,[0,3,7]),(174.61,[0,4,7]),(196.0,[0,4,7])]  # C Am F G
    pent=[0,2,4,7,9,12,14]
    rng=np.random.default_rng(seed)
    step=beat/2; i=0; t0=0
    K,Cl=kick(),clap()
    def add(s,at,v):
        a=int(at*SR); m=min(len(s),n-a)
        if m>0: out[a:a+m]+=s[:m]*v
    motif=None
    while t0<total:
        bar=int(t0/(beat*4))%4; root,ch=prog[bar]
        pos=int(round(t0/step))%8
        add(pluck(root/2,step*0.95,0.12,2),t0,0.32 if pos%2==0 else 0.22)        # 8분 베이스
        if pos in (0,4): add(K,t0,0.55)                                          # 킥
        if pos in (2,6): add(Cl,t0,0.35)                                         # 박수
        if pos==0 and motif is None or (pos==0 and int(t0/(beat*4))%2==0):
            motif=[pent[rng.integers(0,len(pent))] for _ in range(8)]
        if pos in (0,2,3,5,6,7) and motif is not None:
            f=root*2**(motif[pos]/12)*2; add(pluck(f,0.35,0.13,3),t0,0.2)
        if pos in (0,4): add(pluck(root*2*2**(ch[1]/12),0.6,0.3,2)+pluck(root*2*2**(ch[2]/12),0.6,0.3,2),t0,0.07)  # 화음
        hn=int(0.04*SR); h=np.random.default_rng(i).standard_normal(hn)*env(hn,0.001,0.012)*0.06
        h=h-np.convolve(h,np.ones(8)/8,'same'); add(h,t0,1.0); add(h,t0+step/2,0.5)
        t0+=step; i+=1
    f=int(0.15*SR); out[:f]*=np.linspace(0.3,1,f); out[-int(0.6*SR):]*=np.linspace(1,0.2,int(0.6*SR))
    return out
