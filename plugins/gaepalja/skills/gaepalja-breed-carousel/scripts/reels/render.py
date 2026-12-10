# 개팔자 연구소 견종 릴스 렌더러 v4 (1080x1920, 30fps)
# 사용: python3 render.py <config.py> <out.mp4> [--stills out.jpg] [--draft]
#  - 모든 컷 풀블리드(가로 사진도 개 중심으로 세로 크롭, focus=(fx,fy)로 개 위치 지정)
#  - 글씨 위치: 장면별 pos='mid'(세로 52% 부근) / 'top'(로고 아래) / 숫자(y 중심)
#  - 체크리스트: 장면 번호 '01/06' + 오른쪽 위 체크 6칸, 펀치 컷(check=True)마다 ✓ 추가 + 틱 효과음
#  - 펀치 컷은 사진이 바뀌며 휙 줌인(whip) + 흰 번쩍임, shake=True면 흔들림
#  - 소리: audio.py 합성 BGM/효과음 → ffmpeg loudnorm 2-pass(-14 LUFS, TP -1.5)
#  - 영상: 고화질 중간본 → 2-pass 9Mbps H.264 High, AAC 192k 48kHz, +faststart
import sys, os, math, subprocess, importlib.util, json, re
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import audio as A
W,H,FPS=1080,1920,30
BASE=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT=lambda w,s: ImageFont.truetype(f'{BASE}/font/Pretendard-{w}.otf',s)
spec=importlib.util.spec_from_file_location('cfg',sys.argv[1]); C=importlib.util.module_from_spec(spec); spec.loader.exec_module(C)
OUT=sys.argv[2]; ARGS=sys.argv[3:]
S=C.STYLE; SCENES=C.SCENES
INK=(33,28,23); BRAND=(240,140,160); DEEP=S.get('emph_dark',(206,48,102))
NCHK=S.get('n_checks',6)

def ease(p): return 0.5-0.5*math.cos(math.pi*min(1,max(0,p)))
def eout(p): p=min(1,max(0,p)); return 1-(1-p)**3

# ---------- 사진 (풀블리드) ----------
_cache={}
def base_img(path,focus,over=1.06):
    key=(path,focus,over)
    if key in _cache: return _cache[key]
    im=Image.open(f'{BASE}/img/{path}').convert('RGB')
    w0,h0=int(W*over),int(H*over)
    r=max(w0/im.width,h0/im.height); im=im.resize((int(im.width*r)+1,int(im.height*r)+1),Image.LANCZOS)
    x=int((im.width-w0)*focus[0]); y=int((im.height-h0)*focus[1])
    im=im.crop((x,y,x+w0,y+h0)); _cache[key]=im; return im
def shot_frame(shot,p,dt):
    over=shot.get('over',S.get('over',1.06))
    im=base_img(shot['img'],shot.get('focus',(.5,.4)),over)
    z=shot.get('z0',1.0)+(shot.get('z1',1.05)-shot.get('z0',1.0))*ease(p)
    wh=shot.get('whip',0)               # 펀치: 크게 시작해서 0.25초 안에 제자리로
    if wh: z*=1+wh*(1-eout(dt/0.25))
    bw,bh=im.size; cw=bw/(over*z); ch=bh/(over*z)
    px,py=shot.get('pan',(0,0))
    cx=bw/2+px*(bw-cw)/2*ease(p); cy=bh/2+py*(bh-ch)/2*ease(p)
    if shot.get('shake') and dt<0.45:
        a=(1-dt/0.45)*14; cx+=a*math.sin(dt*90); cy+=a*0.6*math.cos(dt*77)
    cx=min(max(cx,cw/2),bw-cw/2); cy=min(max(cy,ch/2),bh-ch/2)
    return im.resize((W,H),Image.BILINEAR,box=(cx-cw/2,cy-ch/2,cx+cw/2,cy+ch/2))

# ---------- 글씨 ----------
def tw(d,s,f,tr): return sum(d.textlength(c,font=f) for c in s)+f.size*tr*(len(s)-1)
def draw_track(d,x,y,s,f,fill,tr):
    for c in s:
        d.text((x,y),c,font=f,fill=fill); x+=d.textlength(c,font=f)+f.size*tr
def rich_line(d,x,y,line,f,fill,emph,efill,tr):
    segs=[(line,False)]
    for e in emph:
        if e in line:
            i=line.index(e); segs=[(line[:i],False),(e,True),(line[i+len(e):],False)]; break
    for s,isE in segs:
        if not s: continue
        draw_track(d,x,y,s,f,efill if isE else fill,tr); x+=tw(d,s,f,tr)+f.size*tr
_dd=ImageDraw.Draw(Image.new('RGB',(10,10)))
def specs_of(sc):
    base=sc.get('title_size',S['title_size']); out=[]; tr=S.get('tr',-0.03)
    for l in sc['title']:
        txt,sz,kind=(l,base,'t') if isinstance(l,str) else (l[0],l[1],l[2] if len(l)>2 else 't')
        maxw=S.get('text_maxw',900)-(48 if kind=='pill' else 0)
        wgt=S['title_w'] if kind!='big' else 'Black'
        while tw(_dd,txt,FONT(wgt,sz),tr)>maxw and sz>40: sz-=2
        out.append((txt,sz,kind))
    return out
def block_geom(sc):
    specs=specs_of(sc)
    lhs=[int(sz*1.24)+(34 if k=='pill' else 0) for _,sz,k in specs]
    bh=sum(lhs); pos=sc.get('pos','mid')
    yc=S['mid_y'] if pos=='mid' else (S['top_y'] if pos=='top' else pos)
    return specs,lhs,int(yc-bh/2),bh
def band_layer(y0,bh,strength):
    # 글씨 뒤 부드러운 어둠 띠 (화면 전체를 어둡게 하지 않음)
    g=np.zeros((H,1),np.float32); ys=np.arange(H); c=y0+bh/2; half=bh/2+170
    g[:,0]=strength*np.clip(1-np.abs(ys-c)/half,0,1)**0.8
    a=(np.repeat(g,W,1)*255).astype(np.uint8)
    lay=Image.new('RGBA',(W,H),(10,8,8,0)); lay.putalpha(Image.fromarray(a)); return lay
def text_layer(sc,lo,hi):
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay)
    sh=Image.new('RGBA',(W,H),(0,0,0,0)); sd=ImageDraw.Draw(sh)
    tr=S.get('tr',-0.03); specs,lhs,y0,bh=block_geom(sc)
    y=y0
    for i,(l,sz,kind) in enumerate(specs):
        f=FONT(S['title_w'] if kind!='big' else 'Black',sz)
        if lo<=i<hi:
            w=tw(d,l,f,tr); x=(W-w)/2
            if kind=='pill':
                d.rounded_rectangle([x-26,y+2,x+w+26,y+sz*1.24+22],radius=int(sz*0.55),fill=(255,255,255,250))
                sd.rounded_rectangle([x-26+4,y+10,x+w+26+4,y+sz*1.24+30],radius=int(sz*0.55),fill=(0,0,0,120))
                rich_line(d,x,y+8,l,f,INK,sc.get('emph',[]),DEEP,tr)
            else:
                rich_line(sd,x+3,y+5,l,f,(0,0,0,230),[],None,tr)
                rich_line(d,x,y,l,f,(255,255,255),sc.get('emph',[]),S['emph_color'],tr)
        y+=lhs[i]
    out=Image.new('RGBA',(W,H),(0,0,0,0))
    out.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10))); out.alpha_composite(sh.filter(ImageFilter.GaussianBlur(3))); out.alpha_composite(lay)
    return out

# ---------- 머리 영역: 로고 + 장면 번호 + 체크 줄 ----------
HY=S.get('header_y',200)
def logo_layer():
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay)
    f=FONT('ExtraBold',S.get('logo_size',38)); s='개팔자 연구소'; w=tw(d,s,f,0.02)
    d.rounded_rectangle([(W-w)/2-26,HY-8,(W+w)/2+26,HY+f.size+16],radius=32,fill=BRAND+(245,))
    draw_track(d,(W-w)/2,HY-1,s,f,(255,255,255),0.02); return lay
LOGO=logo_layer()
def num_layer(n,total):
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay)
    f=FONT('Black',50); s=f'{n:02d}'; s2=f'/{total:02d}'; f2=FONT('Bold',32)
    w=d.textlength(s,font=f)+d.textlength(s2,font=f2)
    x0=S.get('num_x',44); y0=HY+64+26
    d.rounded_rectangle([x0,y0,x0+w+36,y0+70],radius=35,fill=(255,255,255,245))
    d.text((x0+18,y0+35),s,font=f,fill=DEEP,anchor='lm'); d.text((x0+18+d.textlength(s,font=f),y0+41),s2,font=f2,fill=INK,anchor='lm')
    return lay
_numc={}
CR=29; CG=13
def check_row_xy(i,big=False):
    if big:
        r=52; g=22; tot=NCHK*2*r+(NCHK-1)*g; x0=(W-tot)/2+r; return x0+i*(2*r+g), S.get('bigrow_y',760), r
    tot=NCHK*2*CR+(NCHK-1)*CG; x0=W-S.get('num_x',44)-tot+CR; return x0+i*(2*CR+CG), HY+64+26+35, CR
def draw_check(d,cx,cy,r,state,scale=1.0):
    # state: 0 빈 칸, 1 체크
    if state==0:
        d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=(255,255,255,120),outline=(255,255,255,235),width=max(3,r//7)); return
    rr=r*scale
    d.ellipse([cx-rr,cy-rr,cx+rr,cy+rr],fill=DEEP+(255,),outline=(255,255,255,255),width=max(3,int(rr/7)))
    pts=[(cx-rr*0.45,cy+rr*0.02),(cx-rr*0.1,cy+rr*0.36),(cx+rr*0.5,cy-rr*0.34)]
    d.line(pts,fill=(255,255,255,255),width=max(4,int(rr*0.22)),joint='curve')
def checks_layer(t,big=False):
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay)
    for i in range(NCHK):
        cx,cy,r=check_row_xy(i,big)
        if i<len(CHECK_T) and t>=CHECK_T[i]:
            dt=t-CHECK_T[i]; sc=1.0 if dt>0.25 else (0.3+0.95*eout(dt/0.18) if dt<0.18 else 1.25-0.25*(dt-0.18)/0.07)
            draw_check(d,cx,cy,r,1,sc)
        else: draw_check(d,cx,cy,r,0)
    return lay

# ---------- 타임라인 ----------
timeline=[]; t=0
for si,sc in enumerate(SCENES):
    st=t
    for sh_ in sc['shots']:
        timeline.append(dict(scene=si,shot=sh_,t0=t,t1=t+sh_['dur'])); t+=sh_['dur']
    sc['_t0']=st; sc['_t1']=t
TOTAL=t
CHECK_T=[e['t0']+S.get('check_delay',0.35) for e in timeline if e['shot'].get('check')]
for si,sc in enumerate(SCENES):
    prev=0
    for e in timeline:
        if e['scene']!=si: continue
        r=e['shot'].get('reveal',len(sc['title']))
        e['static']=text_layer(sc,0,prev) if prev>0 else None
        e['anim']=text_layer(sc,prev,r) if r>prev else None
        e['pop_start']=e['t0']+e['shot'].get('text_delay',S.get('text_delay',0.0))
        e['new_text']=r>prev; prev=r
    specs,lhs,y0,bh=block_geom(sc); sc['_band']=band_layer(y0,bh,sc.get('band',S.get('band',0.5)))
    sc['_anchor']=y0+bh/2
    if sc.get('num'): sc['_num']=num_layer(sc['num'],NCHK)
print('TOTAL',round(TOTAL,2),'checks',[round(x,2) for x in CHECK_T])

def apply_pop(layer,dt,anchor_y,dur=0.2):
    if dt>=dur: return layer
    p=dt/dur; s=0.82+0.18*eout(p)+0.06*math.sin(math.pi*p); a=min(1,p*2.5)
    nw,nh=int(W*s),int(H*s); l=layer.resize((nw,nh),Image.BILINEAR)
    out=Image.new('RGBA',(W,H),(0,0,0,0)); out.alpha_composite(l,(int((W-nw)/2),int(anchor_y-anchor_y*s)))
    if a<1: out.putalpha(out.getchannel('A').point(lambda v:int(v*a)))
    return out

def frame(t):
    k=next(i for i,e in enumerate(timeline) if t<e['t1'] or i==len(timeline)-1)
    e=timeline[k]; sc=SCENES[e['scene']]
    dt0=t-e['t0']; p=dt0/(e['t1']-e['t0'])
    im=shot_frame(e['shot'],p,dt0).convert('RGBA')
    im.alpha_composite(TOPSHADE)
    im.alpha_composite(sc['_band'])
    if e['static'] is not None: im.alpha_composite(e['static'])
    if e['anim'] is not None:
        dt=t-e['pop_start']
        if sc.get('no_pop') and e['t0']==0: dt=99
        if dt>=0: im.alpha_composite(apply_pop(e['anim'],dt,sc['_anchor']))
    im.alpha_composite(LOGO)
    if sc.get('num'): im.alpha_composite(sc['_num'])
    if sc.get('checks',True): im.alpha_composite(checks_layer(t))
    if sc.get('bigchecks'): im.alpha_composite(checks_layer(t,True))
    fl=e['shot'].get('flash',S.get('flash',0.0) if e['shot'].get('whip') else 0.0)
    if fl and dt0<fl and e['t0']>0:
        a=int(255*(1-dt0/fl)*0.55); im.alpha_composite(Image.new('RGBA',(W,H),(255,255,255,a)))
    return im.convert('RGB')
def topshade():
    g=np.zeros((H,1),np.float32); ys=np.arange(H); top=int(H*0.2); g[:top,0]=0.45*(1-ys[:top]/top)**1.3
    a=(np.repeat(g,W,1)*255).astype(np.uint8); lay=Image.new('RGBA',(W,H),(8,8,12,0)); lay.putalpha(Image.fromarray(a)); return lay
TOPSHADE=topshade()

if '--stills' in ARGS:   # 컷마다 한 장(펀치 뒤 0.6초) 빠른 점검
    out=ARGS[ARGS.index('--stills')+1]; ts=[0.0]+[min(e['t1']-0.05,e['t0']+0.6) for e in timeline]
    sc_=0.25; w,h=int(W*sc_),int(H*sc_); cols=8; rows=(len(ts)+cols-1)//cols
    Sh=Image.new('RGB',(cols*(w+6),rows*(h+6)),(240,240,240))
    for i,tt in enumerate(ts): Sh.paste(frame(tt).resize((w,h),Image.LANCZOS),((i%cols)*(w+6),(i//cols)*(h+6)))
    Sh.save(out,quality=85); print('stills',out); sys.exit()

# ---------- 소리 ----------
def build_audio(path):
    n=int((TOTAL+0.05)*A.SR); mix=np.zeros(n)
    b=A.bgm(TOTAL,bpm=S.get('bpm',120))*S.get('bgm_vol',0.5); mix[:len(b)]+=b[:n]
    def put(x,at,vol):
        a=int(max(0,at)*A.SR); m=min(len(x),n-a)
        if m>0: mix[a:a+m]+=x[:m]*vol
    sfx={'pop':A.pop(),'whoosh':A.whoosh(),'ding':A.ding(),'boing':A.boing(),'tick':A.tick(),'bark':A.boing(0.28),'soft':A.soft()}
    for e in timeline:
        sc=SCENES[e['scene']]
        # 장면 넘어갈 때마다 휙 소리는 기본으로 끔(2026-12-10 대표: "넘어갈 때마다 나오는 효과음 별로"). 꼭 필요하면 cut_whoosh=True
        if S.get('cut_whoosh') and e['t0']>0 and e['t0']==sc['_t0']: put(sfx['whoosh'],e['t0']-0.12,S.get('sfx_cut_vol',0.35))
        if S.get('cut_whoosh') and e['shot'].get('whip'): put(sfx['whoosh'],e['t0']-0.06,0.3)
        if e['new_text'] and not (sc.get('no_pop') and e['t0']==0):
            put(sfx[e['shot'].get('sfx','soft')],e['pop_start'],S.get('sfx_text_vol',0.5))
    for ct in CHECK_T: put(sfx['tick'],ct,S.get('tick_vol',0.55))
    for at,name,vol in getattr(C,'EXTRA_SFX',[]): put(sfx[name],at,vol)
    peak=np.max(np.abs(mix))+1e-9; mix=mix/peak*0.8
    A.save(path,mix)
def loudnorm(src,dst,I=-14,TP=-3.2,LRA=11):   # TP -3.2: AAC 인코딩 뒤 +1.1dB 오버슈트 실측(v4: -2.5→-1.4) → 최종 -1.5 이하 확보
    r=subprocess.run(['ffmpeg','-hide_banner','-i',src,'-af',f'loudnorm=I={I}:TP={TP}:LRA={LRA}:print_format=json','-f','null','-'],capture_output=True,text=True).stderr
    m=json.loads(re.findall(r'\{[^{}]*\}',r)[-1])
    af=(f"loudnorm=I={I}:TP={TP}:LRA={LRA}:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
        f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,aresample=48000")
    subprocess.run(['ffmpeg','-y','-v','error','-i',src,'-af',af,'-ar','48000',dst],check=True)

wav=OUT.replace('.mp4','_raw.wav'); wav2=OUT.replace('.mp4','_norm.wav'); build_audio(wav); loudnorm(wav,wav2)
nf=int(round(TOTAL*FPS)); mid=OUT.replace('.mp4','_mid.mkv')
p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
  '-c:v','libx264','-preset','fast','-crf','8','-pix_fmt','yuv420p',mid],stdin=subprocess.PIPE)
for i in range(nf): p.stdin.write(frame(i/FPS).tobytes())
p.stdin.close(); p.wait()
vb=S.get('vbitrate','9M'); plog=OUT.replace('.mp4','_2pass')
common=['-c:v','libx264','-profile:v','high','-preset','slow','-b:v',vb,'-maxrate','12M','-bufsize','24M','-pix_fmt','yuv420p','-r','30','-g','60','-passlogfile',plog]
subprocess.run(['ffmpeg','-y','-v','error','-i',mid]+common+['-pass','1','-an','-f','mp4','/dev/null'],check=True)
subprocess.run(['ffmpeg','-y','-v','error','-i',mid,'-i',wav2]+common+['-pass','2','-c:a','aac','-b:a','192k','-ar','48000','-shortest','-movflags','+faststart',OUT],check=True)
for f in [wav,wav2,mid]+[x for x in os.listdir(os.path.dirname(os.path.abspath(OUT))) if x.startswith(os.path.basename(plog))]:
    f=f if os.path.isabs(f) else os.path.join(os.path.dirname(os.path.abspath(OUT)),f)
    if os.path.exists(f): os.remove(f)
json.dump({'total':TOTAL,'cuts':[round(e['t0'],2) for e in timeline],'checks':CHECK_T},open(OUT.replace('.mp4','_tl.json'),'w'))
print('done',OUT)
