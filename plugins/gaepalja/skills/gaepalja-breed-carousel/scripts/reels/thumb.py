# 릴스 커버 1080x1920, 제목은 가운데 1080x1440(y 240~1680) 안
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
W,H=1080,1920; import os; B=os.environ.get('REEL_DIR', os.getcwd())
F=lambda w,s: ImageFont.truetype(f'{B}/font/Pretendard-{w}.otf',s)
INK=(28,28,32); PINK=(206,48,102); BRAND=(240,140,160)
im=Image.open(f'{B}/img/cover_DYsH7RoPPqc.jpg').convert('RGB')
r=max(W/im.width,H/im.height); im=im.resize((int(im.width*r)+1,int(im.height*r)+1),Image.LANCZOS)
x=(im.width-W)//2; y=int((im.height-H)*0.3); im=im.crop((x,y,x+W,y+H)).convert('RGBA')
g=np.zeros((H,W),np.uint8)
for yy in range(H):
    t=max(0,(yy-H*0.42)/(H*0.58)); g[yy,:]=int(235*min(1,t*1.5)**1.2)
lay=Image.new('RGBA',(W,H),(8,8,12,0)); lay.putalpha(Image.fromarray(g)); im.alpha_composite(lay)
d=ImageDraw.Draw(im)
def tw(s,f,tr=-0.035): return sum(d.textlength(c,font=f) for c in s)+f.size*tr*(len(s)-1)
def tt(dr,x,y,s,f,fill,tr=-0.035):
    for c in s: dr.text((x,y),c,font=f,fill=fill); x+=dr.textlength(c,font=f)+f.size*tr
# 로고 (y 290: 1440 영역 안)
lf=F('ExtraBold',44); s='개팔자 연구소'; w=tw(s,lf,0.02)
d.rounded_rectangle([(W-w)/2-30,282,(W+w)/2+30,282+lf.size+26],radius=40,fill=BRAND+(245,)); tt(d,(W-w)/2,288,s,lf,(255,255,255),0.02)
# 제목
sh=Image.new('RGBA',(W,H),(0,0,0,0)); sd=ImageDraw.Draw(sh)
tf=F('Black',150); y0=1040
for i,l in enumerate(['시츄는','멍청한 게 아님']):
    tt(sd,64+4,y0+i*172+6,l,tf,(0,0,0,210))
im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10))); d=ImageDraw.Draw(im)
for i,l in enumerate(['시츄는','멍청한 게 아님']): tt(d,64,y0+i*172,l,tf,(255,255,255))
pf=F('ExtraBold',112); s1,s2='귀찮을',' 뿐임'; w=tw(s1+s2,pf); yp=y0+2*172+20
d.rounded_rectangle([44,yp,64+w+24,yp+150],radius=70,fill=(255,255,255,250))
tt(d,64,yp+12,s1,pf,PINK); tt(d,64+tw(s1,pf)+pf.size*-0.035,yp+12,s2,pf,INK)
im.convert('RGB').save(f'{B}/썸네일.jpg',quality=93)
# 점검: 1440 영역 표시 + 1/3 크기
c=im.convert('RGB').copy(); dc=ImageDraw.Draw(c); dc.rectangle([0,240,W-1,1680],outline=(0,255,0),width=6)
c.resize((360,640)).save(f'{B}/thumb_check.jpg')
