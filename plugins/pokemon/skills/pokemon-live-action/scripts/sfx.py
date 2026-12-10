"""BGM(뮤직박스 로파이) + 챕터 반짝 소리 + 컷 전환 휙 소리를 numpy로 합성 (크레딧 0).
사용: python3 sfx.py <출력폴더> [길이초=31]"""
import numpy as np, wave, sys, os
OUT=sys.argv[1]; DUR=float(sys.argv[2]) if len(sys.argv)>2 else 31.0
os.makedirs(OUT,exist_ok=True); SR=44100
def save(p,x,ch):
    w=wave.open(p,'wb'); w.setnchannels(ch); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((x*32767).astype(np.int16).tobytes()); w.close()
def note(m): return 440*2**((m-69)/12)
t=np.arange(int(SR*DUR))/SR; out=np.zeros((len(t),2))
def add(sig,start,g=(1,1)):
    i=int(start*SR); n=min(len(sig),len(t)-i)
    if n>0: out[i:i+n,0]+=sig[:n]*g[0]; out[i:i+n,1]+=sig[:n]*g[1]
beat=60/84; bar=4*beat; chords=[[48,55,64,71],[43,50,59,62],[45,52,60,67],[41,48,57,64]]
for k in range(int(DUR/bar)+1):
    ch=chords[k%4]; st=k*bar; L=bar+1.0; tt=np.arange(int(SR*L))/SR
    env=np.minimum(1,tt/1.2)*np.minimum(1,(L-tt)/1.0).clip(0); sig=np.zeros_like(tt)
    for m in ch[1:]:
        f=note(m+12)
        for det in (-0.15,0.15): sig+=np.sin(2*np.pi*f*(1+det/100)*tt)+0.25*np.sin(2*np.pi*2*f*tt)
    add(sig*env*0.035,st,(0.9,1.1)); add(np.sin(2*np.pi*note(ch[0])*tt)*env*0.12,st)
    arp=[ch[1]+24,ch[2]+24,ch[3]+24,ch[2]+24,ch[1]+36,ch[3]+24,ch[2]+24,ch[3]+12]
    for j,m in enumerate(arp):
        tn=np.arange(int(SR*1.6))/SR; f=note(m); e=np.exp(-tn*3.2)*np.minimum(1,tn/0.004)
        sg=(np.sin(2*np.pi*f*tn)+0.3*np.sin(2*np.pi*2*f*tn)+0.1*np.sin(2*np.pi*3.01*f*tn))*e*0.06
        pan=0.5+0.35*np.sin(j); add(sg,st+j*beat/2,(1-pan+0.5,pan+0.5))
g=np.ones(len(t)); g[:SR]=np.linspace(0,1,SR); g[-2*SR:]=np.linspace(1,0,2*SR); out*=g[:,None]
rev=np.zeros_like(out)
for d,a in [(0.031,0.5),(0.047,0.4),(0.089,0.3),(0.137,0.25),(0.21,0.18),(0.33,0.12)]:
    k=int(d*SR); rev[k:]+=out[:-k]*a
out=out+0.6*rev; out/=np.abs(out).max()*1.12; save(f'{OUT}/bgm.wav',out,2)
tn=np.arange(int(SR*0.9))/SR; s=np.zeros_like(tn)
for k,m in enumerate([88,92,95,100]):
    st=int(k*0.05*SR); tt=tn[:len(tn)-st]; s[st:]+=np.sin(2*np.pi*note(m)*tt)*np.exp(-tt*7)
save(f'{OUT}/sparkle.wav',s/(np.abs(s).max()*1.5),1)
n=int(SR*0.6); nz=np.random.default_rng(3).standard_normal(n); tn=np.arange(n)/SR
env=np.sin(np.pi*tn/0.6)**2; y=np.zeros(n); a=0
for i in range(n): a+=(0.02+0.25*i/n)*(nz[i]-a); y[i]=a
y*=env; save(f'{OUT}/whoosh.wav',y/(np.abs(y).max()*2.2),1)
print('bgm/sparkle/whoosh ->',OUT)
