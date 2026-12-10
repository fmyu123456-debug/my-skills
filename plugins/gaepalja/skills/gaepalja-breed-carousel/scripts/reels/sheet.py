# 프레임 모음: python3 sheet.py video.mp4 out.jpg [scale]  — 0/0.5/1초 + 각 컷 시작+0.6초 + 끝
import sys, json, subprocess, io
from PIL import Image, ImageDraw, ImageFont
v,out=sys.argv[1],sys.argv[2]; sc=float(sys.argv[3]) if len(sys.argv)>3 else 0.25
tl=json.load(open(v.replace('.mp4','_tl.json')))
ts=[0.0,0.5,1.0]+[c+0.6 for c in tl['cuts'][1:]]+[tl['total']-0.2]
ts=sorted(set(round(t,2) for t in ts))
w,h=int(1080*sc),int(1920*sc); cols=6; rows=(len(ts)+cols-1)//cols
S=Image.new('RGB',(cols*(w+8),rows*(h+30)),(240,240,240)); d=ImageDraw.Draw(S)
f=ImageFont.truetype(sys.path[0]+'/../font/Pretendard-Bold.otf',18)
for i,t in enumerate(ts):
    b=subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i',v,'-frames:v','1','-f','image2pipe','-vcodec','png','-'],capture_output=True).stdout
    im=Image.open(io.BytesIO(b)).convert('RGB').resize((w,h),Image.LANCZOS)
    x=(i%cols)*(w+8); y=(i//cols)*(h+30); S.paste(im,(x,y+26)); d.text((x+4,y+3),f'{t:.1f}s',font=f,fill=(200,0,60))
S.save(out,quality=88); print(out,len(ts))
