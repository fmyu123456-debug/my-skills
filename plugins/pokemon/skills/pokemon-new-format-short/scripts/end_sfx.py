# 엔딩 효과음: 밝은 화음 한 번 + 방울 (사주 엔딩과 같은 방식, BGM 없음)
# 사용: python3 end_sfx.py out.wav [길이=2.5]
import numpy as np, wave, sys
SR=48000; out=sys.argv[1]; DUR=float(sys.argv[2]) if len(sys.argv)>2 else 2.5
N=int(SR*DUR); L=np.zeros(N); R=np.zeros(N)
def f(m): return 440*2**((m-69)/12)
def add(s,t,pan=0.0,g=1.0):
    i=int(t*SR); j=min(N,i+len(s)); s=s[:j-i]*g; L[i:j]+=s*(1-max(pan,0)); R[i:j]+=s*(1+min(pan,0))
def mbox(m,d=2.4):
    t=np.arange(int(SR*d))/SR; fr=f(m)
    s=np.sin(2*np.pi*fr*t)+0.5*np.sin(2*np.pi*fr*3.01*t)*np.exp(-t*8)+0.25*np.sin(2*np.pi*fr*5.4*t)*np.exp(-t*20)
    return s*np.exp(-t*2.6)*np.minimum(1,t*800)
rng=np.random.default_rng(7)
def bell(d=0.12):
    n=rng.standard_normal(int(SR*d)); n=np.diff(np.diff(n,prepend=0),prepend=0); t=np.arange(len(n))/SR
    return n*np.exp(-t*30)*0.25
for i,m in enumerate([72,76,79,84]): add(mbox(m),0.12+i*0.12,pan=(i-1.5)*0.15,g=0.35)
for k in range(6): add(bell(),0.12+k*0.25,pan=0.3,g=0.5)
st=np.stack([L,R],1); st=st/(np.max(np.abs(st))+1e-9)*0.8
fo=int(0.4*SR); st[-fo:]*=np.linspace(1,0,fo)[:,None]
w=wave.open(out,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((st*32767).astype(np.int16).tobytes()); w.close()
