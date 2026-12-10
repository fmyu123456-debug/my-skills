#!/bin/bash
# 사용: frames.sh video.mp4 out.jpg  → 1초 간격 10컷 한 장(장면 확인용)
set -e; T=$(mktemp -d)
for t in 0.5 1.5 2.5 3.5 4.5 5.5 6.5 7.5 8.5 9.5; do ffmpeg -v error -ss $t -i "$1" -frames:v 1 -vf scale=240:-1 $T/$t.jpg || true; done
python3 -c "
from PIL import Image;import glob,sys
fs=sorted(glob.glob('$T/*.jpg'),key=lambda s:float(s.split('/')[-1][:-4]));ims=[Image.open(f) for f in fs]
w,h=ims[0].size;c=Image.new('RGB',(w*5,h*2))
[c.paste(im,((i%5)*w,(i//5)*h)) for i,im in enumerate(ims)];c.save('$2')"
rm -rf $T
