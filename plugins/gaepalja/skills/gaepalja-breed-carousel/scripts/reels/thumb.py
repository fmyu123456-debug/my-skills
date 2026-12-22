# 릴스 커버 1080x1920 — 제목은 가운데 1080x1440(y 240~1680) 안, 눈 아래에 훅
# 사용: python3 thumb.py [base_dir]   (base_dir 기본 = 이 스크립트의 상위 폴더)
import sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
W,H=1080,1920
B=sys.argv[1] if len(sys.argv)>1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG='cover_8A1Lhx99XTE.jpg'; FOCUS=(.45,.35)      # 영상 0초 프레임과 같은 크롭
F=lambda w,s: ImageFont.truetype(f'{B}/font/Pretendard-{w}.otf',s)
INK=(33,28,23); PINK=(206,48,102); BRAND=(240,140,160)
im=Image.open(f'{B}/img/{IMG}').convert('RGB')
r=max(W/im.width,H/im.height); im=im.resize((int(im.width*r)+1,int(im.height*r)+1),Image.LANCZOS)
x=int((im.width-W)*FOCUS[0]); y=int((im.height-H)*FOCUS[1]); im=im.crop((x,y,x+W,y+H)).convert('RGBA')
# 아래쪽만 살짝 어둡게(눈 위로는 손대지 않음)
g=np.zeros((H,W),np.uint8)
for yy in range(H):
    t=max(0,(yy-H*0.55)/(H*0.45)); g[yy,:]=int(200*min(1,t*1.6)**1.3)
lay=Image.new('RGBA',(W,H),(8,8,12,0)); lay.putalpha(Image.fromarray(g)); im.alpha_composite(lay)
d=ImageDraw.Draw(im)
def tw(s,f,tr=-0.035): return sum(d.textlength(c,font=f) for c in s)+f.size*tr*(len(s)-1)
def tt(dr,x,y,s,f,fill,tr=-0.035):
    for c in s: dr.text((x,y),c,font=f,fill=fill); x+=dr.textlength(c,font=f)+f.size*tr
lf=F('ExtraBold',42); s='개팔자 연구소'; w=tw(s,lf,0.02)
d.rounded_rectangle([(W-w)/2-30,262,(W+w)/2+30,262+lf.size+26],radius=40,fill=BRAND+(245,)); tt(d,(W-w)/2,268,s,lf,(255,255,255),0.02)
tf=F('Black',132); lines=['시츄는','멍청한 게 아님']; y0=1130; LH=150
sh=Image.new('RGBA',(W,H),(0,0,0,0)); sd=ImageDraw.Draw(sh)
for i,l in enumerate(lines): tt(sd,(W-tw(l,tf))/2+4,y0+i*LH+6,l,tf,(0,0,0,220))
im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10))); d=ImageDraw.Draw(im)
for i,l in enumerate(lines): tt(d,(W-tw(l,tf))/2,y0+i*LH,l,tf,(255,255,255))
pf=F('ExtraBold',112); s1,s2='귀찮을',' 뿐임'; w=tw(s1+s2,pf); yp=y0+2*LH+24; xp=(W-w)/2
d.rounded_rectangle([xp-30,yp,xp+w+30,yp+150],radius=70,fill=(255,255,255,250))
tt(d,xp,yp+12,s1,pf,PINK); tt(d,xp+tw(s1,pf)+pf.size*-0.035,yp+12,s2,pf,INK)
print('title bottom y =',yp+150,'(<=1680 필요)')
im.convert('RGB').save(f'{B}/썸네일_v4.jpg',quality=93)
c=im.convert('RGB').copy(); dc=ImageDraw.Draw(c); dc.rectangle([0,240,W-1,1680],outline=(0,255,0),width=6)
c.resize((360,640)).save(f'{B}/thumb_check_v4.jpg')
