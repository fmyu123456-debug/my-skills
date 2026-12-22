import json,sys
sys.path.insert(0,'/home/user/my-skills/scripts'); import poster_local as pl
from PIL import Image,ImageDraw,ImageFilter
S='/tmp/claude-0/s/240744173653/scratchpad'
im=Image.open(S+'/lib/아이_이상해씨_피카츄_얼굴.jpg').convert('RGB')
m=Image.new('L',im.size,0); ImageDraw.Draw(m).ellipse((610,790,970,1200),fill=255); m=m.filter(ImageFilter.GaussianBlur(10))
im=Image.composite(im.filter(ImageFilter.GaussianBlur(60)),im,m); im.save(S+'/posters/kid.jpg',quality=93)
sp={x['id']:x for x in json.load(open(S+'/pspec.json'))}
sp['mp-07']['input']=S+'/posters/kid.jpg'
F={'mp-01':.45,'mp-02':.25,'mp-03':.75,'mp-06':.27,'mp-07':.52,'mp-10':.5,'mp-11':0,'mp-14':.3}
for i,f in F.items():
    s=sp[i]; s['focus']=f
    if i=='mp-11':
        a=Image.open(s['input']).convert('RGB'); a.crop((130,0,1810,1447)).save(S+'/posters/c11.jpg',quality=94); s['input']=S+'/posters/c11.jpg'
    pl.make_band(s,f'{S}/cv/out/{i}.jpg')
