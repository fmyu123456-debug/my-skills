# 신나는 코믹 탐정풍 BGM (128BPM, C장조, 마림바+피치카토 베이스+박수/하이햇/킥) 30초
import numpy as np, wave, sys
SR=44100; BPM=128; B=60/BPM; DUR=30.0
N=int(SR*DUR); L=np.zeros(N); R=np.zeros(N)
def f(m): return 440*2**((m-69)/12)
def add(sig,t,pan=0.0,g=1.0):
    i=int(t*SR); j=min(N,i+len(sig))
    if i>=N: return
    s=sig[:j-i]*g; L[i:j]+=s*(1-pan)/1.0 if pan>0 else s; R[i:j]+=s*(1+pan) if pan<0 else s
def marimba(m,d=0.35):
    t=np.arange(int(SR*d))/SR; fr=f(m)
    return (np.sin(2*np.pi*fr*t)+0.35*np.sin(2*np.pi*fr*4*t)*np.exp(-t*30)+0.15*np.sin(2*np.pi*fr*10*t)*np.exp(-t*60))*np.exp(-t*9)
def pluck(m,d=0.22):  # 피치카토 베이스
    t=np.arange(int(SR*d))/SR; fr=f(m)
    s=np.sin(2*np.pi*fr*t)+0.5*np.sin(2*np.pi*2*fr*t)+0.2*np.sin(2*np.pi*3*fr*t)
    return s*np.exp(-t*14)*np.minimum(1,t*400)
def kick():
    t=np.arange(int(SR*0.25))/SR; ph=2*np.pi*np.cumsum(50+90*np.exp(-t*35))/SR
    return np.sin(ph)*np.exp(-t*12)
rng=np.random.default_rng(3)
def noise(d,dec,hp=True):
    n=rng.standard_normal(int(SR*d))
    if hp: n=np.diff(n,prepend=0)
    return n*np.exp(-np.arange(len(n))/SR*dec)
def clap():
    s=noise(0.18,22)
    for k in (0.008,0.016): s[:-int(k*SR)]+=noise(0.18,22)[int(k*SR):]*0.7
    return s*0.5
def bell(m,d=0.8):
    t=np.arange(int(SR*d))/SR; fr=f(m)
    return (np.sin(2*np.pi*fr*t)+0.4*np.sin(2*np.pi*fr*2.76*t))*np.exp(-t*5)
# 코드 진행: C - Am - F - G (마디당 4박)
prog=[(48,[60,64,67]),(45,[57,60,64]),(41,[57,60,65]),(43,[59,62,67])]
# 깡충 멜로디 (8분음표 단위, None=쉼표) 2마디씩
mel=[[72,None,76,79,None,76,74,None],[72,74,None,72,69,None,None,None],
     [69,None,72,77,None,76,74,None],[71,72,74,None,79,None,None,None],
     [76,None,79,84,None,79,76,None],[74,76,None,74,72,None,None,None],
     [77,76,74,72,None,74,None,None],[71,None,74,79,None,None,None,None]]
bar=4*B; nbars=int(DUR/bar)+1
for b in range(nbars):
    t0=b*bar; root,ch=prog[b%4]
    # 베이스: 뛰는 패턴 (1, &2, 3, 4&)
    for off,iv in ((0,0),(1.5,12),(2,7),(3,0),(3.5,7)):
        add(pluck(root+iv),t0+off*B,g=0.55)
    # 마림바 코드 엇박
    for off in (0.5,1.5,2.5,3.5):
        for n in ch: add(marimba(n,0.2),t0+off*B,pan=0.3,g=0.12)
    # 멜로디 (도입 1마디 빼고)
    if b>=1:
        ph=mel[(b-1)%8]
        for k,n in enumerate(ph):
            if n: add(marimba(n),t0+k*B/2,pan=-0.2,g=0.33)
    # 드럼
    for k in range(4): add(kick(),t0+k*B,g=0.6 if k in (0,2) else 0.35)
    for k in (1,3): add(clap(),t0+k*B,g=0.35)
    for k in range(8): add(noise(0.05,90),t0+k*B/2,pan=0.4,g=0.10 if k%2 else 0.06)
    # 4마디마다 종 장식
    if b%4==3: add(bell(84),t0+3.5*B,g=0.15)
mx=np.stack([L,R],1); mx/=np.abs(mx).max()+1e-9; mx*=0.9
fade=int(SR*0.8); mx[-fade:]*=np.linspace(1,0,fade)[:,None]
w=wave.open(sys.argv[1],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((mx*32767).astype('<i2').tobytes()); w.close()
