# HWP 작성자 칸 옆에 서명 그림 넣기 (그림 구조는 ref_picture.hwp 실제 그림 개체를 본뜸)
# 사용: python3 hwpsign.py 입력.hwp 서명.png 출력.hwp [높이mm]
import sys,struct,zlib,io; sys.path.insert(0,__import__('os').path.dirname(__file__))
import olefile
from PIL import Image
from hwprec import read
from cfbwrite import write_cfb
src,sig,dst=sys.argv[1:4]; hmm=float(sys.argv[4]) if len(sys.argv)>4 else 14
im=Image.open(sig).convert('RGBA'); pw0,ph0=im.size
# 96dpi 기준 크기 = 표시 크기(1px=75 HWPUNIT)로 맞춤: 본보기 그림과 같은 방식, DPI 정보 없음, 흰 배경
ph=round(hmm/25.4*96); pw=round(ph*pw0/ph0)
bg=Image.new('RGB',(pw0,ph0),'white'); bg.paste(im,mask=im.split()[3])
bg=bg.resize((pw,ph),Image.LANCZOS)
W,H=pw*75,ph*75; dpi=96
buf=io.BytesIO(); bg.save(buf,'PNG'); png=buf.getvalue()
def recs_of(d):
    out=[];i=0
    while i<len(d):
        h=struct.unpack('<I',d[i:i+4])[0];t=h&0x3ff;l=(h>>10)&0x3ff;sz=h>>20;i+=4
        if sz==0xfff: sz=struct.unpack('<I',d[i:i+4])[0];i+=4
        out.append([t,l,d[i:i+sz]]);i+=sz
    return out
def pack(rs):
    d=bytearray()
    for t,l,b in rs:
        if len(b)>=0xfff: d+=struct.pack('<II',t|(l<<10)|(0xfff<<20),len(b))
        else: d+=struct.pack('<I',t|(l<<10)|(len(b)<<20))
        d+=b
    return bytes(d)
def z(b): c=zlib.compressobj(9,zlib.DEFLATED,-15); return c.compress(b)+c.flush()
# 본보기 그림 레코드
_,rr=read(__import__('os').path.join(__import__('os').path.dirname(__file__),'ref_picture.hwp')); k=[i for i,r in enumerate(rr) if r[0]==85][0]
ctrl=bytearray(rr[k-2][2]); shp=bytearray(rr[k-1][2]); pic=bytearray(rr[k][2])
assert ctrl[:4]==b' osg' and shp[:8]==b'cip$cip$'
ctrl[16:24]=struct.pack('<II',W,H)
shp[20:36]=struct.pack('<IIII',W,H,W,H); shp[42:50]=struct.pack('<ii',W//2,H//2)
pic[12:44]=struct.pack('<8i',0,0,W,0,W,H,0,H); pic[44:60]=struct.pack('<4i',0,0,W,H)
assert struct.unpack('<H',pic[71:73])[0]==1, pic[60:].hex()
o,recs=read(src)
for k in range(len(recs)):
    t,l,b=recs[k]
    if t==67 and '작성자' in b.decode('utf-16le','ignore'): break
else: raise SystemExit('no 작성자')
gso='\x0b'+b' osg'.decode('utf-16le')+'\0\0\0\0'+'\x0b'
txt='작성자 : 유상호   '+gso+'   (서명 또는 인)\x0d'
recs[k]=[67,recs[k][1],txt.encode('utf-16le')]
hd=bytearray(recs[k-1][2]); L=recs[k-1][1]; n=struct.unpack('<I',hd[:4])[0]
hd[:4]=struct.pack('<I',(n&0x80000000)|len(txt)); hd[4:8]=struct.pack('<I',struct.unpack('<I',hd[4:8])[0]|(1<<11))
hd[12:14]=struct.pack('<H',2); hd[16:18]=struct.pack('<H',0); recs[k-1][2]=bytes(hd)
assert recs[k+1][0]==68; recs[k+1]=[68,recs[k+1][1],struct.pack('<IIII',0,10,txt.index('('),11)]
if k+2<len(recs) and recs[k+2][0]==69: del recs[k+2]
j=k+1
while j<len(recs) and recs[j][1]>L: j+=1
recs[j:j]=[[71,L+1,bytes(ctrl)],[76,L+2,bytes(shp)],[85,L+3,bytes(pic)]]
# DocInfo
di=recs_of(zlib.decompress(o.openstream('DocInfo').read(),-15))
m=[i for i,r in enumerate(di) if r[0]==17][0]; idm=bytearray(di[m][2])
nb=struct.unpack('<I',idm[:4])[0]; assert nb==0,nb
idm[:4]=struct.pack('<I',1); di[m][2]=bytes(idm)
di.insert(m+1,[18,1,struct.pack('<HHH',1,1,3)+'png'.encode('utf-16le')])
st={'/'.join(p):o.openstream(p).read() for p in o.listdir()}
st['BodyText/Section0']=z(pack(recs)); st['DocInfo']=z(pack(di)); st['BinData/BIN0001.png']=z(png)
write_cfb(dst,st); print('ok',W,H,round(dpi))
