# 괴담용 무서운 BGM (저음 드론 + 어긋난 오르골 + 심장박동 + 바람) 30초. 사용: python3 bgm_spooky.py out.wav [초]
import numpy as np, wave, sys
SR=44100; DUR=float(sys.argv[2]) if len(sys.argv)>2 else 30.0; N=int(SR*DUR); t=np.arange(N)/SR
rng=np.random.default_rng(7)
def f(m): return 440*2**((m-69)/12)
drone=sum(np.sin(2*np.pi*f(m)*t+np.sin(2*np.pi*0.07*t*(k+1))*2) for k,m in enumerate((33,34,40)))*0.18  # A1·A#1 반음 충돌
wind=np.convolve(rng.standard_normal(N),np.ones(400)/400,'same')*(0.6+0.4*np.sin(2*np.pi*0.11*t))*1.2
x=drone+wind
def add(sig,s):
    i=int(s*SR); j=min(N,i+len(sig))
    if i<N: x[i:j]+=sig[:j-i]
def box(m,d=1.6):  # 살짝 음이 어긋난 오르골
    tt=np.arange(int(SR*d))/SR; fr=f(m)*(1+0.012*np.sin(2*np.pi*5*tt))
    return (np.sin(2*np.pi*fr*tt)+0.3*np.sin(2*np.pi*fr*3.01*tt))*np.exp(-tt*3)*0.28
mel=[76,75,72,71,72,None,69,None,76,75,72,68,69,None,None,None]
for k in range(int(DUR/0.75)):
    n=mel[k%len(mel)]
    if n and k>=4: add(box(n),k*0.75)
def beat():
    tt=np.arange(int(SR*0.3))/SR; return np.sin(2*np.pi*48*tt)*np.exp(-tt*18)*0.9
for s in np.arange(2.0,DUR,1.6): add(beat(),s); add(beat()*0.6,s+0.28)
x/=np.abs(x).max()+1e-9; x*=0.9; fd=int(SR*1.0); x[:fd]*=np.linspace(0,1,fd); x[-fd:]*=np.linspace(1,0,fd)
w=wave.open(sys.argv[1],'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype('<i2').tobytes()); w.close()
