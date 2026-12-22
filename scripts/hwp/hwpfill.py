import sys,struct,zlib; sys.path.insert(0,'.')
import olefile
from hwprec import read
from cfbwrite import write_cfb
T={
(1,0):'직업 설명회 + 이브이 스노우돔 만들기 (공방 창업가·체험 강사 직업 체험)',
(4,1):'20명',
(1,1):'초등학교 4~6학년',
(4,0):'유상호',
(1,2):'2027. 1. 16.(토), 2027. 1. 23.(토)     시간  　 :　　 ~ 　　:　　 (2차시, 차시당 50분)',
(1,3):'1. 공방 창업가·체험 강사라는 직업이 하는 일과 필요한 능력을 알아본다.\n2. 좋아하는 것(캐릭터·식물·만들기)을 직업으로 연결하는 과정을 듣고 자신의 진로를 생각해 본다.\n3. 강사의 실제 수업(스노우돔 만들기)을 체험하며 직업 현장을 직접 경험한다.\n4. 직접 만든 완성품으로 성취감을 느끼고 자기 생각을 표현한다.',
(1,4):'1차시: 사진·영상 자료를 활용한 강의식 설명 + 질의응답, 활동지 작성\n2차시: 강사 시범 → 단계별 따라 하기 실습 → 순회 개별 지도 → 완성품 소개',
(1,5):'빔프로젝터·스크린(노트북 연결), 마이크(필요 시)\n모둠 책상(4~5인 모둠, 20명 기준 4~5모둠), 의자, 책상 보호용 비닐 또는 신문지, 물티슈, 쓰레기봉투',
(1,6):'재료 일체 강사 준비: 스노우돔 받침·돔, 이브이 피규어, LED 줄 전구, 장식(솔방울·눈사람·눈꽃·초록 가지 등), 리본 / 직업 탐색 활동지\n재료비: 1인 30,000원 × 20명 = 총 600,000원',
(1,8):'■ 직업 설명회\n- 도입 (5분): 강사 소개, 오늘 활동 안내\n- 공방 창업가·체험 강사는 어떤 일을 할까? (15분)\n  · 수업 기획, 재료 준비, 작품 제작, 수업 진행\n  · 온라인 홍보(블로그·SNS 영상), 예약·고객 관리\n- 이 직업이 되려면? (10분)\n  · 필요한 능력: 손재주, 꼼꼼함, 설명하는 힘, 꾸준함\n  · 준비 방법: 관심 분야 꾸준히 만들어 보기, 관련 자격·교육, 작은 판매·체험부터 시작하기\n- 질의응답 (10분)\n- 활동지 작성 (10분): 내가 좋아하는 것과 직업 연결해 보기',
(3,8):'[1차시]\n발표 자료, 활동지(강사 준비)\n필기구(참여자)\n\n[2차시]\n스노우돔 재료 일체(강사 준비)\n완성품 담아 갈 봉투(강사 준비)',
(5,8):'질문 미리 받으면 좋음\n\n완성품은 당일 가져감\n\n전구용 건전지 포함 여부 사전 확인',
(1,9):'■ 이브이 스노우돔 만들기\n- 시범 및 재료 소개 (5분)\n- 받침 위에 이브이 피규어 자리 잡고 고정하기 (10분)\n- 장식 배치하기: 솔방울·눈사람·초록 가지·눈꽃 (10분)\n- LED 줄 전구 감아 넣기 (5분)\n- 돔 씌우고 리본 묶어 마무리 (10분)\n■ 마무리 (10분)\n- 불 켜 보기, 완성품 소개, 기념 촬영\n- 오늘 배운 직업 한 줄 소감, 자리 정리',
}
src,dst=sys.argv[1],sys.argv[2]
o,recs=read(src)
out=[];i=0;done=set()
while i<len(recs):
    t,l,b=recs[i]; out.append(recs[i])
    if t==72 and l==2 and len(b)>=16:
        col,row=struct.unpack('<HH',b[8:12])
        if (col,row) in T:
            ph=recs[i+1]; assert ph[0]==66
            hdr=bytearray(ph[2]); n=struct.unpack('<I',hdr[:4])[0]; assert n&0x7fffffff==1
            txt=T[(col,row)].replace('\n','\x0a')+'\x0d'
            hdr[:4]=struct.pack('<I',(n&0x80000000)|len(txt))
            hdr[16:18]=struct.pack('<H',0)  # line seg 개수 0 → 한글이 열 때 줄 배치 다시 계산
            out.append([66,ph[1],bytes(hdr)]); out.append([67,ph[1]+1,txt.encode('utf-16le')])
            j=i+2
            while j<len(recs) and recs[j][1]>ph[1]:
                if recs[j][0]!=69: out.append(recs[j])
                j+=1
            done.add((col,row)); i=j; continue
    i+=1
assert done==set(T), set(T)-done
# 작성자 서명 칸
for k in range(len(out)):
    t,l,b=out[k]
    if t==67 and '작성자' in b.decode('utf-16le','ignore'):
        nm='작성자 : 유상호'; txt=nm+' '*18+'(서명 또는 인)\x0d'
        out[k]=[67,l,txt.encode('utf-16le')]
        ph=bytearray(out[k-1][2]); n=struct.unpack('<I',ph[:4])[0]
        ph[:4]=struct.pack('<I',(n&0x80000000)|len(txt)); ph[12:14]=struct.pack('<H',2); ph[16:18]=struct.pack('<H',0)
        out[k-1][2]=bytes(ph)
        assert out[k+1][0]==68
        out[k+1]=[68,out[k+1][1],struct.pack('<IIII',0,10,txt.index('('),11)]
        if out[k+2][0]==69: del out[k+2]
        break
else: raise SystemExit('no 작성자')
d=bytearray()
for t,l,b in out:
    if len(b)>=0xfff: d+=struct.pack('<II',t|(l<<10)|(0xfff<<20),len(b))
    else: d+=struct.pack('<I',t|(l<<10)|(len(b)<<20))
    d+=b
c=zlib.compressobj(9,zlib.DEFLATED,-15); body=c.compress(bytes(d))+c.flush()
st={'/'.join(p):o.openstream(p).read() for p in o.listdir()}
st['BodyText/Section0']=body
write_cfb(dst,st); print('ok',len(body))
