import json,os,sys
sys.path.insert(0,'/home/user/my-skills/scripts/blogbatch'); sys.path.insert(0,'/home/user/my-skills/scripts')
import kit,batch_page
from PIL import Image,ImageDraw,ImageFilter
S=kit.S; L=S+'/lib/'; Q=S+'/posters'; os.makedirs(Q,exist_ok=True)
def bg(i,c1,c2,o,ex=None):
    im=Image.new('RGB',(1080,1080)); d=ImageDraw.Draw(im)
    for y in range(1080): d.line((0,y,1080,y),fill=tuple(int(a+(b-a)*y/1080) for a,b in zip(c1,c2)))
    g=Image.new('L',(1080,1080)); ImageDraw.Draw(g).ellipse((190,-20,890,680),fill=150); im.paste(Image.new('RGB',im.size,(255,255,255)),(0,0),g.filter(ImageFilter.GaussianBlur(90)))
    for k,j in enumerate([i]+(ex or [])):
        a=Image.open(kit.art(j)).convert('RGBA'); a=a.crop(a.getchannel('A').getbbox()); n=1+len(ex or []); lim=620 if n==1 else 430
        a.thumbnail((lim,lim)); x=540-a.width//2 if n==1 else 60+k*(960//n)+(960//n-a.width)//2; y=30+(620-a.height)//2; im.paste(a,(x,y),a)
    im.save(Q+'/'+o+'.jpg',quality=95); return Q+'/'+o+'.jpg'
def bl(n):
    o=Q+'/'+n.replace('/','_'); batch_page.prep_img(L+n,o,autoblur=True); return o
sp=[('mp-01',L+'x/스노우돔_849cdbf3.jpg','부산 크리스마스 당일','25일에도\n만들 수 있어요','특집 4종 · 30,000원부터 · 40분~1시간',.15),
('mp-02',L+'트리_테이블.jpg','부산 연말 데이트','이상해씨\n트리 만들기','60,000원 · 1시간 · 양정 몬스터파크',.0),
('mp-03',L+'x/팽도리스노우돔_3f747d68.jpg','부산 연말 가볼만한곳','크리스마스\n지나도 괜찮아요','특집 클래스 1월 15일까지',.6),
('mp-04',bg(23,(196,170,226),(92,60,130),'d4'),'포켓몬 도감 TMI','아보\nTMI 7가지','No.0023 · 도감 설명 버전별로 읽기',0),
('mp-05',bg(831,(255,226,150),(190,110,50),'d5',[179]),'포켓몬 이모저모','2027 양띠\n포켓몬 모음','메리프 · 우르까지 몇 마리나 알까?',0),
('mp-06',L+'z/z064.jpg','부산 새해 데이트','이끼만보\n만들기','45,000원 · 1시간 · 성인·청소년 전용',.12),
('mp-07',bl('아이_이상해씨_피카츄_얼굴.jpg'),'부산 겨울방학 체험','아이 나이별\n포켓몬 클래스','30,000원부터 · 30분부터',.3),
('mp-08',bg(24,(170,150,215),(60,35,95),'d8'),'포켓몬 도감 TMI','아보크\n배 무늬의 비밀','No.0024 · TMI 7가지',0),
('mp-09',bg(94,(90,70,140),(14,10,28),'d9'),'포켓몬 괴담','갑자기 추워지면\n팬텀을 의심하라','도감 괴담 7가지',0),
('mp-10',L+'z/z036.jpg','양정 데이트','메타몽 섬\n만들기','서면에서 두 정거장 · 50,000원',.3),
('mp-11',L+'커플_가로.jpg','부산 커플 원데이클래스','이상해씨 화분\n둘이 만들면?','60,000원 · 1시간 · 재료비 포함',.3),
('mp-12',bg(459,(190,228,250),(40,100,160),'d12',[361]),'포켓몬 이모저모','겨울방학\n포켓몬 퀴즈','얼음 타입 편 · 10문제',0),
('mp-13',bg(25,(255,232,120),(214,140,20),'d13'),'포켓몬 도감 TMI','피카츄\nTMI 7가지','No.0025 · 꼬리와 볼 주머니 이야기',0),
('mp-14',L+'테라2개_손브이.jpg','부산 방학 아이랑','포켓몬\n테라리움','40,000원 · 1시간 30분 과정 사진',.2)]
json.dump([dict(id=a,input=b,kicker=c,head=d,sub=e,focus=f) for a,b,c,d,e,f in sp],open(S+'/pspec.json','w'),ensure_ascii=False)
for i in (23,24,25,94,831,459): kit.artjpg(i)
import poster_local as pl
o=L+'아이_이상해씨_피카츄_얼굴.jpg'; im=Image.open(o).convert('RGB'); print('faces',batch_page.faces(im))
im.crop((450,0,1250,1100)).save(Q+'/face_check.jpg')
