# 프레임 모음: python3 sheet.py video.mp4 out.jpg [scale] [step]  — 0.5초 간격(기본) + 끝 프레임
import sys, subprocess, io, json
from PIL import Image, ImageDraw, ImageFont
v,out=sys.argv[1],sys.argv[2]; sc=float(sys.argv[3]) if len(sys.argv)>3 else 0.2; step=float(sys.argv[4]) if len(sys.argv)>4 else 0.5
dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',v],capture_output=True,text=True).stdout)
ts=[round(i*step,2) for i in range(int(dur/step)+1)]+[round(dur-0.05,2)]
w,h=int(1080*sc),int(1920*sc); cols=10; rows=(len(ts)+cols-1)//cols
S=Image.new('RGB',(cols*(w+6),rows*(h+26)),(240,240,240)); d=ImageDraw.Draw(S)
f=ImageFont.truetype(sys.path[0]+'/../font/Pretendard-Bold.otf',18)
for i,t in enumerate(ts):
    b=subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i',v,'-frames:v','1','-f','image2pipe','-vcodec','png','-'],capture_output=True).stdout
    im=Image.open(io.BytesIO(b)).convert('RGB').resize((w,h),Image.LANCZOS)
    x=(i%cols)*(w+6); y=(i//cols)*(h+26); S.paste(im,(x,y+22)); d.text((x+4,y+2),f'{t:.1f}s',font=f,fill=(200,0,60))
S.save(out,quality=86); print(out,len(ts))
