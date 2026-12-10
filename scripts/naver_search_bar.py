#!/usr/bin/env python3
"""플랜테갤러리 고정 엔딩: 네이버 검색창 느낌 오버레이 PNG(투명 배경).
사용: python3 naver_search_bar.py out.png [폭 1080] [높이 1920] [검색창 중심 y 1600] [굵은폰트.ttf]
사육장이 나오는 장면에 '촬영 배경' 문구 대신 이것을 얹는다(2026-12-10 대표 고정)."""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
out=sys.argv[1]; W=int(sys.argv[2]) if len(sys.argv)>2 else 1080; H=int(sys.argv[3]) if len(sys.argv)>3 else 1920
cy=int(sys.argv[4]) if len(sys.argv)>4 else 1600
FONT=sys.argv[5] if len(sys.argv)>5 else '/usr/share/fonts/truetype/nanum/NanumSquareB.ttf'
G=(3,199,90,255)
def F(s): return ImageFont.truetype(FONT,s)
im=Image.new('RGBA',(W,H),(0,0,0,0))
bw,bh=int(W*0.86),132; x0=(W-bw)//2; y0=cy-bh//2; x1,y1=x0+bw,y0+bh
sh=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((x0+4,y0+10,x1+4,y1+10),radius=bh//2,fill=(0,0,0,120))
im=Image.alpha_composite(im,sh.filter(ImageFilter.GaussianBlur(12)))
d=ImageDraw.Draw(im)
d.rounded_rectangle((x0,y0,x1,y1),radius=bh//2,fill=(255,255,255,255),outline=G,width=7)
# 왼쪽 초록 N 로고
s=84; lx=x0+28; ly=cy-s//2
d.rounded_rectangle((lx,ly,lx+s,ly+s),radius=18,fill=G)
d.text((lx+s/2,ly+s/2+2),'N',font=F(62),fill=(255,255,255,255),anchor='mm')
# 검색어 + 커서
d.text((lx+s+30,cy),'플랜테갤러리',font=F(58),fill=(25,25,25,255),anchor='lm')
tw=d.textlength('플랜테갤러리',font=F(58)); cx=lx+s+30+tw+8
d.rectangle((cx,cy-32,cx+4,cy+32),fill=G)
# 오른쪽 돋보기 버튼
r=50; bx=x1-28-r
d.ellipse((bx-r,cy-r,bx+r,cy+r),fill=G)
d.ellipse((bx-20,cy-22,bx+12,cy+10),outline=(255,255,255,255),width=7)
d.line((bx+8,cy+6,bx+24,cy+22),fill=(255,255,255,255),width=9)
# 위 안내 문구(그림자 있는 흰 글씨)
msg='플랜테갤러리를 검색하세요'; ty=y0-62
t=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(t).text((W/2+3,ty+4),msg,font=F(56),fill=(0,0,0,190),anchor='mm')
im=Image.alpha_composite(im,t.filter(ImageFilter.GaussianBlur(5)))
ImageDraw.Draw(im).text((W/2,ty),msg,font=F(56),fill=(255,255,255,255),anchor='mm')
im.save(out)
