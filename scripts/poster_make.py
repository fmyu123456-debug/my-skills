import sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import os, sys
S = os.environ.get('POSTER_WORKDIR') or (sys.argv[1] if len(sys.argv) > 1 else '.')  # 작업 폴더(사진·결과 위치)
FD=S+'/fonts2/package/dist/public/static/'
GF=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','guide','fonts')
def fx(name,s): return ImageFont.truetype(os.path.join(GF,{'BH':'BlackHanSans.ttf','JU':'Jua.ttf'}[name]),s)  # 블랙한산스·주아
def f(w,s): return ImageFont.truetype(FD+f'Pretendard-{w}.otf',s)
OUT=S+'/posters_v2/'
W=1080
def tw(d,t,fo): b=d.textbbox((0,0),t,font=fo); return b[2]-b[0]
def fit(d,t,w,size,maxw):
    while tw(d,t,f(w,size))>maxw: size-=2
    return f(w,size)
def text_c(im,y,t,fo,fill,shadow=True,x=None):
    d=ImageDraw.Draw(im); w=tw(d,t,fo); X=(W-w)//2 if x is None else x
    if shadow:
        sh=Image.new('RGBA',im.size,(0,0,0,0)); sd=ImageDraw.Draw(sh)
        sd.text((X+3,y+5),t,font=fo,fill=(0,0,0,170)); sh=sh.filter(ImageFilter.GaussianBlur(6))
        im.alpha_composite(sh)
    ImageDraw.Draw(im).text((X,y),t,font=fo,fill=fill)
def grad(im,y0,y1,a0,a1):
    g=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(g)
    for y in range(y0,y1):
        a=int(a0+(a1-a0)*(y-y0)/max(1,y1-y0)); d.line([(0,y),(W,y)],fill=(0,0,0,a))
    im.alpha_composite(g)
def pill(im,cx,y,t,fo,bg,fg,padx=28,pady=14,x=None):
    d=ImageDraw.Draw(im); b=d.textbbox((0,0),t,font=fo); w=b[2]-b[0]; h=b[3]-b[1]
    X=cx-(w//2)-padx if x is None else x
    d.rounded_rectangle([X,y,X+w+2*padx,y+h+2*pady],radius=(h+2*pady)//2,fill=bg)
    d.text((X+padx-b[0],y+pady-b[1]),t,font=fo,fill=fg)
    return y+h+2*pady

# ---------- 몬스터파크 ----------
src=Image.open(S+'/src_v2/mp/01_이상해씨화분_과정사진/03_MP_이상해씨화분_두개_세로근접.jpg').convert('RGB')
im=src.crop((0,40,1080,1120)).convert('RGBA')
grad(im,560,1080,0,235)
d=ImageDraw.Draw(im)
pill(im,W//2,60,'부산 원데이클래스',f('ExtraBold',50),(229,57,53),'white')
text_c(im,712,'이상해씨 화분',fit(d,'이상해씨 화분',"Black",132,960),'white')
text_c(im,862,'직접 만들어 가요',fit(d,'직접 만들어 가요',"ExtraBold",76,960),(255,210,63))
text_c(im,972,'양정역 4분 · 약 1시간 · 60,000원',f('Bold',44),'white')
im.convert('RGB').save(OUT+'mp_poster.jpg',quality=92)

# ---------- 파사모 (렙타일 포레스트) ----------
G=(30,59,44); Y=(255,210,63)
im=Image.new('RGBA',(W,W),(248,248,246,255))
p=Image.open(S+'/src_v2/pa/파사모_01_렙타일포레스트_질문5개/04_실사_그루터기구성_아크릴사육장.jpg').convert('RGB')
p=p.crop((60,150,740,800)); sc=740/p.height; p=p.resize((int(p.width*sc),740),Image.LANCZOS)
im.paste(p,((W-p.width)//2,W-740))
d=ImageDraw.Draw(im); d.rectangle([0,0,W,330],fill=G)
text_c(im,40,'렙타일 포레스트',f('Bold',50),Y,shadow=False)
text_c(im,118,'넣기만 하면 비바리움',fit(d,'넣기만 하면 비바리움','Black',118,990),'white',shadow=False)
# price badge
bx,by,r=880,880,170
d=ImageDraw.Draw(im); d.ellipse([bx-r,by-r,bx+r,by+r],fill=Y)
fo=fit(d,'79,000원~','Black',62,2*r-50); t='79,000원~'; w=tw(d,t,fo); d.text((bx-w//2,by-66),t,font=fo,fill=G)
fo=f('ExtraBold',46); t='무료배송'; w=tw(d,t,fo); d.text((bx-w//2,by+18),t,font=fo,fill=G)
im.convert('RGB').save(OUT+'pa_poster.jpg',quality=92)

# ---------- 플랜테 ----------
im=Image.new('RGBA',(W,W),(255,255,255,255))
fs=[('04_IMG_6215.jpg','원목 받침형'),('05_IMG_6235.jpg','참나무 봉형'),('07_IMG_6255.jpg','유목 가지형'),('08_IMG_6260.jpg','대나무형')]
top=330; gap=8; cw=(W-gap)//2; ch=(W-top-gap)//2
for i,(fn,name) in enumerate(fs):
    q=Image.open(S+'/src_v2/pl/plantae_20261210_decor/'+fn).convert('RGB')
    sw=760; sh=int(sw*ch/cw); cx,cy=503,640
    q=q.crop((cx-sw//2,cy-sh//2,cx+sw//2,cy+sh//2)).resize((cw,ch),Image.LANCZOS)
    x=(i%2)*(cw+gap); y=top+(i//2)*(ch+gap)
    im.paste(q,(x,y))
    pill(im,0,y+ch-74,f'{i+1}  {name}',f('ExtraBold',38),G,'white',padx=22,pady=12,x=x+16)
d=ImageDraw.Draw(im); d.rectangle([0,0,W,top],fill=G)
text_c(im,40,'크레스티드게코 사육장 꾸미는 법',f('Bold',50),Y,shadow=False)
text_c(im,118,'백스크린 4가지 비교',fit(d,'백스크린 4가지 비교','Black',118,990),'white',shadow=False)
im.convert('RGB').save(OUT+'pl_poster.jpg',quality=92)
print('ok')
