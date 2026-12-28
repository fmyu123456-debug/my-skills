import json,os,sys
sys.path.insert(0,'/home/user/my-skills/scripts/blogbatch'); sys.path.insert(0,'/home/user/my-skills/scripts')
import kit,batch_page
from PIL import Image,ImageDraw,ImageFilter
S=kit.S; L=S+'/lib/'; Q=S+'/posters'; os.makedirs(Q,exist_ok=True)
def bg(i,c1,c2,o,ex=None):
    im=Image.new('RGB',(1080,1080)); d=ImageDraw.Draw(im)
    for y in range(1080): d.line((0,y,1080,y),fill=tuple(int(a+(b-a)*y/1080) for a,b in zip(c1,c2)))
    g=Image.new('L',(1080,1080)); ImageDraw.Draw(g).ellipse((140,20,940,820),fill=150); im.paste(Image.new('RGB',im.size,(255,255,255)),(0,0),g.filter(ImageFilter.GaussianBlur(90)))
    for k,j in enumerate([i]+(ex or [])):
        a=Image.open(kit.art(j)).convert('RGBA'); a=a.crop(a.getchannel('A').getbbox()); n=1+len(ex or []); lim=700 if n==1 else 430
        r=min(lim/a.width,lim/a.height); a=a.resize((round(a.width*r),round(a.height*r)),Image.LANCZOS); x=540-a.width//2 if n==1 else 60+k*(960//n)+(960//n-a.width)//2; y=60+(700-a.height)//2; im.paste(a,(x,y),a)
    im.save(Q+'/'+o+'.jpg',quality=95); return Q+'/'+o+'.jpg'
def bl(n):
    o=Q+'/'+n.replace('/','_'); batch_page.prep_img(L+n,o,autoblur=True); return o
sp=[('mp-15',L+'z/z033.jpg','부산 짧은 체험','30분 만에\n나만의 카드','30,000원 · 내 사진이 카드로',.15),
('mp-16',bg(96,(120,90,60),(20,14,34),'e16'),'포켓몬 괴담','꿈을 먹는\n슬리프','도감 문구가 무서운 이유 7가지',0),
('mp-17',bg(26,(255,214,130),(205,100,20),'e17'),'포켓몬 도감 TMI','라이츄\nTMI 7가지','No.0026 · 피카츄와 달라지는 점',0),
('mp-18',L+'무드등/이끼.jpg','부산 성인 취미','피카츄 무드등\n퇴근 뒤에도?','50,000원 · 1시간~1시간 30분',.6),
('mp-19',L+'z/z001.jpg','포켓몬카드 액자','아끼는 카드\n압화로 남기기','70,000원 · 1시간 30분',.3),
('mp-20',bg(1,(200,235,215),(70,130,150),'e20',[4,7]),'포켓몬 이모저모','새해 첫\n파트너 고르기','스타팅 3마리 성격 비교',0),
('mp-21',bg(27,(250,235,180),(190,140,60),'e21'),'포켓몬 도감 TMI','모래두지\nTMI 7가지','No.0027 · 불면 화산으로 간다?',0),
('mp-22',bg(28,(240,215,160),(130,80,35),'e22'),'포켓몬 도감 TMI','고지\nTMI 7가지','No.0028 · 다음 날 돋는 발톱',0),
('mp-23',bg(361,(215,238,252),(70,120,180),'e23',[582,471]),'포켓몬 이모저모','눈 오는 날\n포켓몬 TOP7','도감이 말한 눈의 신호',0),
('mp-24',bg(131,(190,225,250),(30,80,150),'e24'),'포켓몬 이모저모','얼음 타입\n상성 정리','약점 4개 · 반감은 딱 1개',0),
('mp-25',bg(179,(255,240,190),(90,130,200),'e25'),'포켓몬 도감 TMI','메리프\nTMI 7가지','No.0179 · 털 속 전기 이야기',0),
('mp-26',L+'z/z018.jpg','부산 비오는날 데이트','실내 체험 7종\n가격 총정리','30,000원부터 · 30분부터',.4),
('mp-27',bg(93,(100,75,150),(14,10,28),'e27'),'포켓몬 괴담','벽 속에서\n지켜본다','고우스트 도감 괴담 7가지',0),
('mp-28',bg(92,(95,75,130),(12,8,24),'e28'),'포켓몬 괴담','고오스의\n5퍼센트 정체','도감 문구 7가지',0)]
json.dump([dict(id=a,input=b,kicker=c,head=d,sub=e,focus=f) for a,b,c,d,e,f in sp],open(S+'/pspec.json','w'),ensure_ascii=False)
for i in (96,26,1,27,28,361,131,179,93,92): kit.artjpg(i)
import poster_local as pl
for a,b,c,d,e,f in sp: pl.make_band(dict(input=b,kicker=c,head=d,sub=e,focus=f),f'{S}/cv/out/{a}.jpg')
