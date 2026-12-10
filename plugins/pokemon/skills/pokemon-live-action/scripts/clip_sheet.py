"""클립 12개를 0·1·2·3·4·4.9초 프레임으로 시트 2장(1-6, 7-12) 만들기 → 이빨·무서운 표정 구간 고르기용
사용: python3 clip_sheet.py <clips폴더> <출력폴더>"""
import subprocess,sys,os
from PIL import Image,ImageDraw
C,O=sys.argv[1],sys.argv[2]; F=f'{O}/fr'; os.makedirs(F,exist_ok=True); ts=['0','1','2','3','4','4.9']
for i in range(1,13):
    for t in ts: subprocess.run(f'ffmpeg -v error -y -ss {t} -i {C}/c{i:02d}.mp4 -frames:v 1 -vf scale=180:-1 {F}/c{i:02d}_{t}.jpg',shell=True)
def sheet(rows,out):
    W,H=180,323; im=Image.new('RGB',(W*6,H*len(rows))); d=ImageDraw.Draw(im)
    for r,i in enumerate(rows):
        for c,t in enumerate(ts):
            im.paste(Image.open(f'{F}/c{i:02d}_{t}.jpg'),(c*W,r*H)); d.rectangle([c*W,r*H,c*W+70,r*H+18],fill='black'); d.text((c*W+3,r*H+3),f'c{i:02d} {t}s',fill='yellow')
    im.save(out,quality=85)
sheet(range(1,7),f'{O}/클립시트_1-6.jpg'); sheet(range(7,13),f'{O}/클립시트_7-12.jpg'); print('ok')
