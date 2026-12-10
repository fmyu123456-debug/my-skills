# 사용: python3 top5_audio.py spec.json outdir  → outdir/bgm.wav, outdir/sfx.wav ('딱'은 rank 장면 시작마다)
import numpy as np, wave, json, sys, os
spec=json.load(open(sys.argv[1])); OUT=sys.argv[2]; os.makedirs(OUT,exist_ok=True)
SR=48000; TOT=spec['segments'][-1]['end']; SEED=int(spec.get('bgm_seed',0))
def save(fn,x):
    x=np.clip(x,-1,1); y=(x*32767).astype(np.int16)
    if y.ndim==1: y=np.stack([y,y],1)
    with wave.open(fn,'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(y.tobytes())
n=int(TOT*SR); t=np.arange(n)/SR
bpm=124; beat=60/bpm; bar=beat*4
L=np.zeros(n); R=np.zeros(n)
def add(sig,start,pan=0.0,g=1.0):
    i=int(start*SR); j=min(n,i+len(sig))
    if i>=n: return
    L[i:j]+=sig[:j-i]*g*(1-pan)/1; R[i:j]+=sig[:j-i]*g*(1+pan)/1
def env(len_s,a=0.005,d=0.2):
    m=int(len_s*SR); tt=np.arange(m)/SR; return np.minimum(1,tt/a)*np.exp(-tt/d)
def kick():
    m=int(0.35*SR); tt=np.arange(m)/SR; f=50+90*np.exp(-tt*30)
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*9)
def clap():
    m=int(0.2*SR); tt=np.arange(m)/SR; nz=np.random.default_rng(1).standard_normal(m)
    e=np.exp(-tt*25)+0.6*np.exp(-np.maximum(0,tt-0.012)*30)*(tt>0.012)
    return nz*e*0.5
def hat(): m=int(0.05*SR); tt=np.arange(m)/SR; nz=np.random.default_rng(2).standard_normal(m); nz=np.diff(np.r_[0,nz]); return nz*np.exp(-tt*80)*0.25
def pluck(f,dur=0.28):
    m=int(dur*SR); tt=np.arange(m)/SR
    s=np.sin(2*np.pi*f*tt)+0.5*np.sin(2*np.pi*2*f*tt)*np.exp(-tt*12)+0.25*np.sin(2*np.pi*3*f*tt)*np.exp(-tt*18)
    return s*np.minimum(1,tt/0.003)*np.exp(-tt*9)
def bass(f,dur):
    m=int(dur*SR); tt=np.arange(m)/SR
    s=np.sign(np.sin(2*np.pi*f*tt))*0.3+np.sin(2*np.pi*f*tt)
    return s*np.minimum(1,tt/0.005)*np.exp(-tt*3)*0.5
# C - G - Am - F  (I V vi IV)
prog=[[261.63,329.63,392.0],[246.94,293.66,392.0],[220.0,261.63,329.63],[220.0,261.63,349.23]]
roots=[65.41,49.0,55.0,43.65]
mel=[523.25,659.25,783.99,659.25, 587.33,783.99,587.33,493.88, 523.25,659.25,880.0,659.25, 698.46,523.25,587.33,523.25]
b=0; tm=0.0
while tm<TOT:
    ch=prog[b%4]; r=roots[b%4]
    for k in range(4):
        st=tm+k*beat
        add(kick(),st,g=0.9)
        if k in (1,3): add(clap(),st,g=0.55)
        add(hat(),st+beat/2,pan=0.3,g=0.8); add(hat(),st+beat*0.75,pan=-0.3,g=0.5)
        add(bass(r*2 if k%2 else r,beat*0.9),st,g=0.55)
        for q,f in enumerate(ch): add(pluck(f,0.25),st+beat/2,pan=(q-1)*0.4,g=0.18)
    for k in range(8):
        f=mel[(b%4)*4+k%4] if k%2==0 else mel[(b%4)*4+(k+1)%4]
        add(pluck(f,0.22),tm+k*beat/2,pan=0.15,g=0.16 if (b//4)%2==0 else 0.2)
    tm+=bar; b+=1
fade=np.ones(n); fo=int(0.6*SR); fade[-fo:]=np.linspace(1,0.2,fo)  # loop-friendly soft end
mx=np.stack([L,R],1)*fade[:,None]; mx/=np.abs(mx).max()*1.05
save(os.path.join(OUT,'bgm.wav'),mx)
# '딱' wood-block hit for each rank change
def ddak():
    m=int(0.12*SR); tt=np.arange(m)/SR
    s=np.sin(2*np.pi*1150*tt)*np.exp(-tt*55)+0.6*np.sin(2*np.pi*1900*tt)*np.exp(-tt*70)
    nz=np.random.default_rng(3).standard_normal(m)*np.exp(-tt*300)*0.4
    return (s+nz)*0.9
sfx=np.zeros(n)
for st in [s['start'] for s in spec['segments'] if s['kind']=='rank']:
    i=int(st*SR); d=ddak(); sfx[i:i+len(d)]+=d
save(os.path.join(OUT,'sfx.wav'),sfx*0.8)
