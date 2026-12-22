#!/usr/bin/env python3
"""분야별 토큰 사용량 집계 → guide/token-usage.json (대시보드 분야 탭 옆에 표시).
Claude Code 대화 기록(~/.claude/projects/*/*.jsonl, 서브에이전트 포함)의 응답마다 usage를 읽고,
그 응답이 다룬 내용(도구 입력·글)에 나온 낱말로 분야를 정한다. 낱말이 없으면 바로 앞 응답의 분야를 이어받는다.
추정치다(정확한 분야별 과금 내역이 아님). 이미 집계한 응답 id는 다시 세지 않아 여러 번 돌려도 된다.
사용법: python3 scripts/token_usage.py   (저장소 루트에서, build_dashboard.py 전에)"""
import json, os, glob, re
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT=os.path.join(ROOT,'guide','token-usage.json')
KEYS=[  # (분야, 낱말들) — 위에서부터 먼저 맞는 것
 ('사주냥이',['saju','사주','160plus','냥이']),
 ('개팔자 연구소',['gaepalja','개팔자','시츄','견종','shihtzu']),
 ('몬스터파크·포켓몬',['pokemon','포켓몬','피카츄','pikachu','이브이','eevee','monsterpark','몬스터파크','파이리','꼬부기','이상해씨']),
 ('연애 (첫 만남 리허설)',['romance','연애','소개팅썰','첫 만남','greenlight','first-meet']),
 ('패션 (예원)',['fashion','패션','예원','yewon']),
 ('플랜테 블로그·카페',['blog','블로그','pasamo','파사모','카페 글','포스팅']),
 ('크레·플랜테 영상',['gecko','크레','plantae','플랜테','허물','탈피']),
 ('도구',['dashboard','대시보드','work-log','upload-settings','CHANGELOG','bump_versions','memory','muse']),
]
def cat_of(txt):
    t=txt.lower()
    for c,ks in KEYS:
        if any(k.lower() in t for k in ks): return c
    return None
def files():
    home=os.path.expanduser('~/.claude/projects')
    return sorted(glob.glob(os.path.join(home,'*','*.jsonl'))+glob.glob(os.path.join(home,'*','*','subagents','*.jsonl')))
data=json.load(open(OUT,encoding='utf-8')) if os.path.exists(OUT) else {}
seen=set(data.get('_seen',[])); cats=data.get('cats',{})
for f in files():
    last='도구'; ids={}
    for line in open(f,encoding='utf-8',errors='ignore'):
        try: o=json.loads(line)
        except Exception: continue
        m=o.get('message')
        if not isinstance(m,dict) or m.get('role')!='assistant': continue
        mid=m.get('id') or o.get('uuid')
        txt=''
        for b in m.get('content') or []:
            if isinstance(b,dict): txt+=json.dumps(b.get('input',''),ensure_ascii=False)+(b.get('text') or '')
        c=cat_of(txt)
        if c: last=c
        e=ids.setdefault(mid,{'cat':last,'u':None})
        if c: e['cat']=c
        if m.get('usage'): e['u']=m['usage']
    for mid,e in ids.items():
        if mid in seen or not e['u']: continue
        seen.add(mid); u=e['u']
        tot=sum(v for k,v in u.items() if isinstance(v,int) and k.endswith('tokens'))
        d=cats.setdefault(e['cat'],{'total':0,'output':0,'turns':0})
        d['total']+=tot; d['output']+=u.get('output_tokens',0); d['turns']+=1
data={'_설명':'분야별 Claude 토큰 사용량(추정). total=입력+캐시 읽기·쓰기+출력, output=출력만. scripts/token_usage.py가 대화 기록에서 집계.','cats':cats,'_seen':sorted(seen)}
json.dump(data,open(OUT,'w',encoding='utf-8'),ensure_ascii=False)
for c,d in sorted(cats.items(),key=lambda x:-x[1]['total']): print(f"{c:20s} {d['total']/1e6:8.1f}M  출력 {d['output']/1e3:7.0f}K  {d['turns']}회")
