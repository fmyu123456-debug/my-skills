"""자막·제목·01~05 챕터 카드·워터마크 PNG를 만들고 base.mp4 위에 합성 + 나레이션·BGM·효과음 믹스 → _pre.mp4
사용: python3 render.py config.json  (cuts는 base.py 출력값)"""
import subprocess, os, re
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import json,sys
cfg=json.load(open(sys.argv[1]))
E=cfg['edit_dir']; A=cfg['audio_dir']; P=f'{E}/png'; os.makedirs(P,exist_ok=True)
W,H=1080,1920; RED=(245,212,138); END=cfg['end']; SP=cfg.get('speed',1.2)
FBd=cfg['font']; FMd=FBd
from PIL import ImageFont as _IF
def _tt(path,size,w=None):
    f=_IF.FreeTypeFont(path,size)
    f.set_variation_by_axes([w or (700 if path==FBd else 500)]); return f
PH=[tuple(x) for x in cfg['phrases']]
_C=cfg['cuts'][:-1]
def snap(t,tol=0.15): c=min(_C,key=lambda x:abs(x-t)); return c if abs(c-t)<tol else round(t,3)
ST=[snap(t/SP) for t,_ in PH]
SUBS=[(ST[i],ST[i+1] if i+1<len(PH) else END,s) for i,(t,s) in enumerate(PH)]
CH=[tuple(x) for x in cfg['chapters']]
CA=CH[0][2]  # 제목은 01번 시작까지
def segs(text): return [(p.strip('{}'),p.startswith('{')) for p in re.split(r'(\{[^}]*\})',text) if p]
def tw(d,text,f): return sum(d.textlength(s,font=f) for s,_ in segs(text))
def draw_line(base,x,y,text,f,col=(255,255,255)):
    sh=Image.new('RGBA',(W,H),(0,0,0,0)); sd=ImageDraw.Draw(sh); d=ImageDraw.Draw(base); xx=x
    for s,em in segs(text):
        sd.text((xx,y+4),s,font=f,fill=(0,0,0,200)); xx+=d.textlength(s,font=f)
    soft=sh.filter(ImageFilter.GaussianBlur(12)); hard=sh.filter(ImageFilter.GaussianBlur(2))
    base.alpha_composite(soft); base.alpha_composite(soft); base.alpha_composite(hard); d=ImageDraw.Draw(base); xx=x
    for s,em in segs(text):
        d.text((xx,y),s,font=f,fill=RED if em else col); xx+=d.textlength(s,font=f)
def sub(i,text,cy=1400,size=70,maxw=840):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im); f=_tt(FBd,size,700)
    while tw(d,text,f)>maxw: size-=2; f=_tt(FBd,size,700)
    draw_line(im,(W-tw(d,text,f))/2-15,cy-size*0.6,text,f); im.save(f'{P}/sub{i:02d}.png')
def chapter(n,label):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    fn=_tt(FBd,104,700); fs=_tt(FMd,40,500); fl=_tt(FMd,42,500)
    wn=d.textlength(n,font=fn); ws=d.textlength(' / 05',font=fs); x=(W-wn-ws)/2-15; y=230
    draw_line(im,x,y,n,fn); draw_line(im,x+wn,y+52,' / 05',fs,(255,255,255,190))
    d=ImageDraw.Draw(im); lx=(W-90)/2-15; d.rectangle((lx,y+138,lx+90,y+141),fill=(255,255,255,230))
    lab=' '.join(label)  # 자간 넓게
    lab=label; wl=d.textlength(lab,font=fl); draw_line(im,(W-wl)/2-15,y+162,lab,fl)
    im.save(f'{P}/ch{n}.png')
def title():
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im); f=_tt(FBd,64,700)
    for k,l in enumerate(cfg['title']):
        draw_line(im,(W-tw(d,l,f))/2-15,250+k*86,l,f)
    im.save(f'{P}/title.png')
def grad():
    im=Image.new('RGBA',(W,H),(0,0,0,0)); px=im.load()
    for y in range(H):
        a=0
        if y>1080: a=int(150*((y-1080)/(H-1080))**1.3)
        if y<560: a=max(a,int(110*(1-y/560)**1.5))
        for x in range(W): px[x,y]=(0,0,0,a)
    im.save(f'{P}/grad.png')
print(SUBS);print(CH)
SUBY=cfg.get('sub_y',1400)
for i,(a,b,t) in enumerate(SUBS): sub(i,t,cy=SUBY)
for n,l,a,b in CH: chapter(n,l)
title(); grad()
def wm():
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im); f=_tt(FBd,42,700); fs=_tt(FMd,27,500)
    t='MONSTER PARK'; x=W-60-d.textlength(t,font=f)
    draw_line(im,x,150,t,f,(255,255,255,215))
    t2='@monster.park_'; draw_line(im,W-60-d.textlength(t2,font=fs),204,t2,fs,(255,255,255,200))
    im.save(f'{P}/wm.png')
wm()
# 마지막 2초 몬스터파크 안내 (2026-12-11)
PROMO=cfg.get('promo')
if PROMO:
    im=Image.new('RGBA',(W,H),(0,0,0,0)); f=_tt(FBd,44,700); d=ImageDraw.Draw(im)
    draw_line(im,(W-d.textlength(PROMO,font=f))/2-15,1500,PROMO,f); im.save(f'{P}/promo.png')
# 합성: 오버레이(페이드 인/아웃) + 오디오
OV=[('grad.png',0,END,0),('wm.png',0,END,0)]+[('title.png',0,CA,0.2)]+[(f'ch{n}.png',a,b,0.2) for n,l,a,b in CH]+[(f'sub{i:02d}.png',a,b,0.12) for i,(a,b,t) in enumerate(SUBS)]+([('promo.png',END-2,END,0.2)] if PROMO else [])
ins=f'-i {E}/base.mp4 '+' '.join(f'-loop 1 -framerate 30 -t {END} -i {P}/{o[0]}' for o in OV)
fc=''; last='0:v'
for k,(fn,a,b,fd) in enumerate(OV):
    src=f'[{k+1}:v]format=rgba'
    if fd: src+=f',fade=t=in:st={a}:d={fd}:alpha=1,fade=t=out:st={max(a,b-0.1)}:d=0.1:alpha=1'
    fc+=f"{src}[o{k}];[{last}][o{k}]overlay=0:0:enable='between(t,{a},{b})'[v{k}];"; last=f'v{k}'
n=len(OV)+1; 
NAR=cfg.get('narration','narration_1.2x.mp3')
ins+=f' -i {A}/{NAR} -i {A}/bgm.wav -i {A}/sparkle.wav -i {A}/whoosh.wav'
na,nb,ns,nw=n,n+1,n+2,n+3
sp=[a for _,_,a,_ in CH]
CUTS=_C
fc+=f'[{nb}:a]volume=-18dB,atrim=0:{END},afade=t=out:st={END-1.5}:d=1.5[bg];'
fc+=f'[{ns}:a]asplit={len(sp)}'+''.join(f'[s{i}]' for i in range(len(sp)))+';'
for i,t in enumerate(sp): fc+=f'[s{i}]volume=-16dB,adelay={int(t*1000)}|{int(t*1000)}[sp{i}];'
fc+=f'[{nw}:a]asplit={len(CUTS)}'+''.join(f'[w{i}]' for i in range(len(CUTS)))+';'
for i,t in enumerate(CUTS): fc+=f'[w{i}]volume=-18dB,adelay={int((t-0.25)*1000)}|{int((t-0.25)*1000)}[wh{i}];'
fc+=f'[{na}:a][bg]'+''.join(f'[sp{i}]' for i in range(len(sp)))+''.join(f'[wh{i}]' for i in range(len(CUTS)))
fc+=f'amix=inputs={2+len(sp)+len(CUTS)}:normalize=0,alimiter=limit=0.95[aout]'
open(f'{E}/fc.txt','w').write(fc)
subprocess.run(f'ffmpeg -y -v error {ins} -filter_complex_script {E}/fc.txt -map "[{last}]" -map "[aout]" -t {END} -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart "{E}/_pre.mp4"',shell=True,check=True)
print('done')
