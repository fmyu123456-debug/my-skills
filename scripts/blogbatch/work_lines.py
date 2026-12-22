"""대시보드 data/work.js 끝에 새 작업 줄을 붙인다: work_lines.py work.js OUTDIR 접두어 계정 링크 '요청시각' '제작시각' """
import json,sys,re,glob,os
wj,out,pre,acc,url,req,made=sys.argv[1:8]
P=[]
for f in sys.argv[8:]: 
    for b in re.split(r'^=== ',open(f).read(),flags=re.M)[1:]:
        P.append((b.split('\n')[0].strip(),re.search(r'^title: (.+)$',b,re.M)[1],re.search(r'^when: (\d{4}-\d\d-\d\d)\((.)\) (\S+)',b,re.M)))
L=[]
for i,(id_,t,w) in enumerate(P,1):
    n=len(re.findall(r'\[사진',open(f'{out}/txt/{id_}.txt').read()))
    m,d=w[1][5:].split('-')
    L.append(json.dumps(dict(id=f'{pre}-{i:02d}',kind='블로그',account=acc,title=t,status='완성',made=made,requested=req,scheduled=f'추천 {w[1]} {w[3]}',open=url,open_label='복붙 페이지',platforms=[dict(name='네이버 블로그',status='대기',note=f'추천 {w[1]}({w[2]}) {w[3]}')],note=f'복붙 페이지 위쪽 {i}번 버튼 · 사진 {n}장 · 태그는 마지막 조각'),ensure_ascii=False))
s=open(wj).read().rstrip(); assert s.endswith('];') and pre not in s
s=s[:-2].rstrip()+',\n'+',\n'.join(L)+'\n];\n'; open(wj,'w').write(s); print(len(L))
