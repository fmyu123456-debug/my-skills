# 개팔자 연구소 견종 릴스 렌더러 (1080x1920, 30fps). 사용: python3 render.py <config.py> <out.mp4>
import sys, os, math, subprocess, importlib.util, json
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import audio as A
W,H,FPS=1080,1920,30
BASE=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT=lambda w,s: ImageFont.truetype(f'{BASE}/font/Pretendard-{w}.otf',s)
spec=importlib.util.spec_from_file_location('cfg',sys.argv[1]); C=importlib.util.module_from_spec(spec); spec.loader.exec_module(C)
OUT=sys.argv[2]
S=C.STYLE; SCENES=C.SCENES
INK=(28,28,32); BRAND=(240,140,160)

# ---------- 사진 ----------
_cache={}
def base_img(path,focus,over=1.14):
    key=(path,focus,over)
    if key in _cache: return _cache[key]
    im=Image.open(f'{BASE}/img/{path}').convert('RGB')
    w0,h0=int(W*over),int(H*over)
    r=max(w0/im.width,h0/im.height); im=im.resize((int(im.width*r)+1,int(im.height*r)+1),Image.LANCZOS)
    x=int((im.width-w0)*focus[0]); y=int((im.height-h0)*focus[1])
    im=im.crop((x,y,x+w0,y+h0)); _cache[key]=im; return im
def shot_frame(shot,p):
    if shot.get('layout')=='fit': return fit_frame(shot,p)
    # p: 0..1 진행. zoom z0->z1 (1.0=꽉 찬 화면), pan은 base 안에서 가운데 기준
    im=base_img(shot['img'],shot.get('focus',(.5,.4)),shot.get('over',1.14))
    z=shot.get('z0',1.0)+(shot.get('z1',1.06)-shot.get('z0',1.0))*ease(p)
    if shot.get('punch'): z*=1+shot['punch']*max(0,1-p*shot['dur']/0.18)
    bw,bh=im.size; over=shot.get('over',1.14)
    cw=bw/(over*z); ch=bh/(over*z)
    px,py=shot.get('pan',(0,0))
    cx=bw/2+px*(bw-cw)/2*ease(p); cy=bh/2+py*(bh-ch)/2*ease(p)
    box=(cx-cw/2,cy-ch/2,cx+cw/2,cy+ch/2)
    return im.resize((W,H),Image.BILINEAR,box=box)
_fit={}
def fit_parts(path):
    if path in _fit: return _fit[path]
    im=Image.open(f'{BASE}/img/{path}').convert('RGB')
    r=max(W/im.width,H/im.height); bg=im.resize((int(im.width*r)+1,int(im.height*r)+1),Image.BILINEAR)
    x=(bg.width-W)//2; y=(bg.height-H)//2; bg=bg.crop((x,y,x+W,y+H)).filter(ImageFilter.GaussianBlur(40))
    bg=Image.blend(bg,Image.new('RGB',(W,H),(12,12,16)),0.45)
    fw=W-2*S.get('fit_margin',44); fh=int(im.height*fw/im.width)
    fg=im.resize((fw*2,fh*2),Image.LANCZOS)
    _fit[path]=(bg,fg,fw,fh); return _fit[path]
def fit_frame(shot,p):
    bg,fg,fw,fh=fit_parts(shot['img'])
    z=shot.get('z0',1.0)+(shot.get('z1',1.05)-shot.get('z0',1.0))*ease(p)
    if shot.get('punch'): z*=1+shot['punch']*max(0,1-p*shot['dur']/0.18)
    # 앞 사진 안에서 줌(틀 크기는 고정)
    cw,ch=fg.width/z,fg.height/z; fx,fy=shot.get('focus',(.5,.5))
    cx=fg.width/2+(fx-.5)*(fg.width-cw); cy=fg.height/2+(fy-.5)*(fg.height-ch)
    part=fg.resize((fw,fh),Image.BILINEAR,box=(cx-cw/2,cy-ch/2,cx+cw/2,cy+ch/2))
    out=bg.copy(); m=Image.new('L',(fw,fh),0); ImageDraw.Draw(m).rounded_rectangle([0,0,fw-1,fh-1],radius=36,fill=255)
    y=int(shot.get('fit_cy',S.get('fit_cy',760))-fh/2); x=(W-fw)//2
    shadow=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(shadow).rounded_rectangle([x+6,y+14,x+fw+6,y+fh+14],radius=36,fill=(0,0,0,150))
    out=out.convert('RGBA'); out.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(18)))
    out.paste(part,(x,y),m); return out.convert('RGB')
def ease(p): return 0.5-0.5*math.cos(math.pi*min(1,max(0,p)))

# ---------- 그라데이션 ----------
def grad_layer(top_a,bot_start,bot_a):
    g=np.zeros((H,1),np.float32); ys=np.arange(H)
    top=int(H*0.16)
    g[:top,0]=top_a*(1-ys[:top]/top)
    s=int(H*bot_start); t=(ys[s:]-s)/(H-s); g[s:,0]=np.maximum(g[s:,0],bot_a*np.clip(t*1.6,0,1)**1.2)
    a=(np.repeat(g,W,1)*255).astype(np.uint8)
    lay=Image.new('RGBA',(W,H),(8,8,12,0)); lay.putalpha(Image.fromarray(a)); return lay
_grad={}
def get_grad(k):
    if k not in _grad: _grad[k]=grad_layer(*k)
    return _grad[k]

# ---------- 글씨 ----------
def tw(d,s,f,tr): return sum(d.textlength(c,font=f) for c in s)+f.size*tr*(len(s)-1)
def draw_track(d,x,y,s,f,fill,tr):
    for c in s:
        d.text((x,y),c,font=f,fill=fill); x+=d.textlength(c,font=f)+f.size*tr
def rich_line(d,x,y,line,f,fill,emph,efill,tr,shadow=None):
    # emph: 강조할 부분 문자열 리스트 (한 줄에 하나만)
    segs=[(line,False)]
    for e in emph:
        if e in line:
            i=line.index(e); segs=[(line[:i],False),(e,True),(line[i+len(e):],False)]; break
    for s,isE in segs:
        if not s: continue
        draw_track(d,x,y,s,f,efill if isE else fill,tr); x+=tw(d,s,f,tr)+(f.size*tr if s else 0)
def line_specs(sc):
    base=sc.get('title_size',S['title_size']); out=[]
    d=ImageDraw.Draw(Image.new('RGB',(10,10))); tr=S.get('tr',-0.03)
    for l in sc['title']:
        txt,sz,kind=(l,base,'t') if isinstance(l,str) else (l[0],l[1],l[2] if len(l)>2 else 't')
        maxw=W-2*S['margin']-(40 if kind=='pill' else 0)
        while tw(d,txt,FONT(S['title_w'],sz),tr)>maxw and sz>40: sz-=2
        out.append((txt,sz,kind))
    return out
def text_layer(sc,lo=0,hi=None,with_sub=True,with_tags=True):
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay)
    sh=Image.new('RGBA',(W,H),(0,0,0,0)); sd=ImageDraw.Draw(sh)
    tr=S.get('tr',-0.03); specs=line_specs(sc); n=len(specs); hi=n if hi is None else hi
    sf=FONT(S['sub_w'],S['sub_size'])
    lhs=[int(sz*1.22)+(24 if k=='pill' else 0) for _,sz,k in specs]
    block_h=sum(lhs)+(S['sub_size']+26 if sc.get('sub') else 0)
    align=sc.get('align',S.get('align','left'))
    y0=sc.get('title_y',S['title_y'])-block_h//2
    if sc.get('tags') and with_tags:
        x=S['margin']; pf=FONT('Bold',34)
        for t in sc['tags']:
            w=d.textlength(t,font=pf); d.rounded_rectangle([x,y0-74,x+w+40,y0-20],radius=27,fill=(255,255,255,235)); d.text((x+20,y0-47),t,font=pf,fill=(214,84,120),anchor='lm'); x+=w+56
    y=y0
    for i,(l,sz,kind) in enumerate(specs):
        f=FONT(S['title_w'],sz)
        if lo<=i<hi:
            w=tw(d,l,f,tr); x=S['margin'] if align=='left' else (W-w)/2
            if kind=='pill':
                # 흰 알약 + 먹색 글씨 (강조 한 단어는 진한 핑크)
                d.rounded_rectangle([x-20,y+4,x+w+20,y+sz*1.22+16],radius=int(sz*0.5),fill=(255,255,255,245))
                rich_line(d,x,y+8,l,f,INK,sc.get('emph',[]),S.get('emph_dark',(205,55,105)),tr)
            else:
                rich_line(sd,x+3,y+5,l,f,(0,0,0,200),[],None,tr)
                rich_line(d,x,y,l,f,(255,255,255),sc.get('emph',[]),S['emph_color'],tr)
        y+=lhs[i]
    if sc.get('sub') and with_sub and hi==n:
        s_=sc['sub']; w=tw(d,s_,sf,-0.01); x=S['margin']+4 if align=='left' else (W-w)/2
        yy=y+26-int(specs[-1][1]*0.22)
        draw_track(sd,x+2,yy+3,s_,sf,(0,0,0,200),-0.01); draw_track(d,x,yy,s_,sf,S['sub_color'],-0.01)
    out=Image.new('RGBA',(W,H),(0,0,0,0))
    out.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8))); out.alpha_composite(sh.filter(ImageFilter.GaussianBlur(2))); out.alpha_composite(lay)
    return out
def logo_layer():
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay)
    f=FONT('ExtraBold',S.get('logo_size',34)); s='개팔자 연구소'; w=tw(d,s,f,0.02)
    y=S.get('logo_y',150)
    if S.get('logo_pill',True):
        d.rounded_rectangle([(W-w)/2-26,y-8,(W+w)/2+26,y+f.size+14],radius=30,fill=BRAND+(240,))
        draw_track(d,(W-w)/2,y-2,s,f,(255,255,255),0.02)
    else:
        draw_track(d,(W-w)/2,y,s,f,BRAND,0.02)
    return lay
LOGO=logo_layer()

# ---------- 타임라인 ----------
timeline=[]; t=0
for si,sc in enumerate(SCENES):
    st=t
    for sh_ in sc['shots']:
        timeline.append(dict(scene=si,shot=sh_,t0=t,t1=t+sh_['dur'])); t+=sh_['dur']
    sc['_t0']=st; sc['_t1']=t
TOTAL=t
# 글씨 레이어: shot마다 reveal(보여 줄 줄 수). 이전 줄은 고정, 새 줄만 톡 등장
for si,sc in enumerate(SCENES):
    prev=0
    for k,e in enumerate(timeline):
        if e['scene']!=si: continue
        r=e['shot'].get('reveal',len(sc['title']))
        e['static']=text_layer(sc,0,prev,False,True) if prev>0 else None
        e['anim']=text_layer(sc,prev,r,True,prev==0) if r>prev else None
        e['pop_start']=e['t0']+(sc.get('text_delay',S.get('text_delay',0.0)) if prev==0 else S.get('beat_delay',0.0))
        e['new_text']=r>prev
        prev=r
print('TOTAL',round(TOTAL,2))

def pop_scale(dt):
    d=S.get('pop',0.22)
    if d<=0 or dt>=d: return 1.0,1.0
    p=dt/d; s=0.86+0.14*(1-(1-p)**3)+0.05*math.sin(math.pi*p); return s,min(1,p*2.2)
def apply_pop(layer,dt,anchor_y):
    s,a=pop_scale(dt)
    if s==1.0 and a==1.0: return layer
    nw,nh=int(W*s),int(H*s); l=layer.resize((nw,nh),Image.BILINEAR)
    out=Image.new('RGBA',(W,H),(0,0,0,0)); out.alpha_composite(l,(int((W-nw)/2),int(anchor_y-anchor_y*s)))
    if a<1: out.putalpha(out.getchannel('A').point(lambda v:int(v*a)))
    return out

def frame(t):
    k=next(i for i,e in enumerate(timeline) if t<e['t1'] or i==len(timeline)-1)
    e=timeline[k]; sc=SCENES[e['scene']]
    p=(t-e['t0'])/(e['t1']-e['t0'])
    im=shot_frame(e['shot'],p).convert('RGBA')
    gk=tuple(sc.get('grad',S['grad'])); im.alpha_composite(get_grad(gk))
    if e['static'] is not None: im.alpha_composite(e['static'])
    if e['anim'] is not None:
        dt=t-e['pop_start']
        if sc.get('no_pop') and e['t0']==0: dt=99
        if dt>=0: im.alpha_composite(apply_pop(e['anim'],dt,sc.get('title_y',S['title_y'])))
    if S.get('logo',True): im.alpha_composite(LOGO)
    # 진행 막대 (옵션)
    if S.get('progress'):
        d=ImageDraw.Draw(im); y=S.get('progress_y',H-14); d.rectangle([0,y,W,y+8],fill=(255,255,255,70)); d.rectangle([0,y,int(W*t/TOTAL),y+8],fill=BRAND+(255,))
    # 전환 섬광
    fl=S.get('flash',0)
    if fl and e['t0']>0 and t-e['t0']<fl and e['t0']==sc['_t0']:
        a=int(255*(1-(t-e['t0'])/fl)*0.7); im.alpha_composite(Image.new('RGBA',(W,H),(255,255,255,a)))
    return im.convert('RGB')

# ---------- 소리 ----------
def build_audio(path):
    n=int((TOTAL+0.05)*A.SR); mix=np.zeros(n)
    if S.get('bgm',True):
        b=A.bgm(TOTAL,bpm=S.get('bpm',104))*S.get('bgm_vol',0.55); mix[:len(b)]+=b[:n]
    def put(x,at,vol):
        a=int(at*A.SR); m=min(len(x),n-a)
        if m>0: mix[a:a+m]+=x[:m]*vol
    sfx={'pop':A.pop(),'whoosh':A.whoosh(),'ding':A.ding(),'boing':A.boing()}
    for i,e in enumerate(timeline):
        sc=SCENES[e['scene']]
        if e['t0']>0 and e['t0']==sc['_t0'] and S.get('sfx_cut'): put(sfx[S['sfx_cut']],e['t0']-0.12,S.get('sfx_cut_vol',0.5))
        if e['new_text'] and S.get('sfx_text') and not (sc.get('no_pop') and e['t0']==0):
            put(sfx[e['shot'].get('sfx',S['sfx_text'])],e['pop_start'],S.get('sfx_text_vol',0.45))
    for at,name,vol in getattr(C,'EXTRA_SFX',[]): put(sfx[name],at,vol)
    peak=np.max(np.abs(mix))+1e-9; mix=mix/peak*0.89
    A.save(path,mix)

wav=OUT.replace('.mp4','.wav'); build_audio(wav)
nf=int(round(TOTAL*FPS))
p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',wav,
  '-c:v','libx264','-preset','medium','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
for i in range(nf):
    p.stdin.write(frame(i/FPS).tobytes())
p.stdin.close(); p.wait(); os.remove(wav)
json.dump({'total':TOTAL,'cuts':[round(e['t0'],2) for e in timeline]},open(OUT.replace('.mp4','_tl.json'),'w'))
print('done',OUT)
