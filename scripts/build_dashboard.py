#!/usr/bin/env python3
"""스킬 대시보드 생성기. 저장소의 모든 SKILL.md와 marketplace.json, guide/CHANGELOG.md를 읽어
guide/skill-dashboard.html 한 파일을 만든다. '업그레이드해' 할 때마다 다시 돌린다.
사용법: python3 scripts/build_dashboard.py   (저장소 루트에서)"""
import json, re, os, html, datetime, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CATS = [  # (이름, 색, 플러그인들)
    ('크레·플랜테 영상', '#5c8a3a', ['crested-gecko', 'plantae-video-daily']),
    ('플랜테 블로그·카페', '#2f7d8c', ['plantae-blog', 'plantae-blog-daily', 'pasamo-cafe-daily']),
    ('몬스터파크·포켓몬', '#d4a017', ['pokemon', 'monsterpark-video-daily', 'monsterpark-blog-daily']),
    ('연애 (첫 만남 리허설)', '#d0567a', ['romance', 'romance-court-daily']),
    ('패션 (예원)', '#7a5fb0', ['fashion', 'yewon-fashion-daily']),
    ('개팔자 연구소', '#c7743a', ['gaepalja', 'gaepalja-daily']),
    ('사주냥이', '#b4441f', ['saju160-blog', 'saju-cat-anime']),
    ('도구', '#4b5563', ['content-ops', 'productivity']),
]

# 메인 버튼(노란색, 2026-12-11 대표 지시: 자주 쓰는 것) — (누르면 보낼 말, 설명, 카드에서 같이 노랗게 할 말, 샘플 결과물 주소, 샘플 이름)
# 샘플은 그 버튼으로 실제 만든 결과물. 새로 더 좋은 게 나오면 바꾼다.
FAVS = [
    ('인수인계해', '뮤즈 인수인계(드라이브·작업현황판)', ['인수인계'], 'https://drive.google.com/drive/folders/1tE-G3ECH3skYw_iIENzJQw0DpKKTOYge', '업로드용원본 12-12 폴더'),
    ('크레 새 방식', '크레 낙서체 새 방식 영상', ['크레 새 방식 ㄱ', '크레 새방식'], 'https://drive.google.com/file/d/1hs3PO4SRLYN1kPg5z0OYOM-Y7jwWLihY/view', 'C013 크레 입 쩍 영상'),
    ('포켓몬 새 방식', '포켓몬 새 방식 숏폼', ['포켓몬 새방식'], 'https://drive.google.com/file/d/1lY8qzB7VDCiBql5IoW4cM7w8Wllwx6ce/view', '이브이 TMI 도감 영상'),
    ('○○가 현실에 있다면 생기는 일 5가지', '포켓몬 실사화 영상(도현 목소리·파이리 스타일)', [], 'https://drive.google.com/file/d/1lJt344tr0I9ZDqsjKk8Jgm6BIiNM9RD-/view', '리자몽 실사화 영상'),
    ('블로그포스팅 1 2 3', '플랜테·몬스터파크·파사모 포스팅', ['1 2 3', '블로그포스팅'], 'https://claude.ai/artifact/Y4VaSoqT3UCH6up9be7DiW', '플랜테 12-12 복붙 페이지'),
    ('160 블로그 4개', '사주냥이 네이버 블로그', ['160 블로그', '블로그 4개'], 'https://claude.ai/artifact/EeJgpJqKBBKqYPDnQDrSaQ', 'p001 2027 신년운세 복붙 페이지'),
    ('업그레이드해', '스킬 고치고 대시보드 갱신', [], '#log', '업그레이드 기록'),
]

# 카드 안에서 흰 버튼으로 둘 말 (2026-12-11 대표 지시)
WHITES = ['포켓몬 실사화']

def front(path):
    s = open(path, encoding='utf-8').read()
    m = re.match(r'---\n(.*?)\n---\n', s, re.S)
    meta = {}
    if m:
        for line in m.group(1).splitlines():
            k, _, v = line.partition(':')
            meta[k.strip()] = v.strip().strip('"')
    body = s[m.end():] if m else s
    return meta, body

def triggers(desc):
    qs = re.findall(r"[‘'\"“]([^‘'\"“”’]{2,24})[’'\"”]", desc)
    out = []
    for q in qs:
        q = q.strip()
        if q and q not in out and not q.startswith('http') and len(out) < 4: out.append(q)
    return out

def summary(desc):
    d = re.sub(r"\(예전 방식\)\s*", '', desc)
    d = re.split(r'트리거[:：]|쓰지 말 것', d)[0]
    return d[:150] + ('…' if len(d) > 150 else '')

def main():
    mk = json.load(open(os.path.join(ROOT, '.claude-plugin/marketplace.json'), encoding='utf-8'))
    ver = {p['name']: p.get('version', '') for p in mk['plugins']}
    cards = []
    for cname, color, plugs in CATS:
        for p in plugs:
            for f in sorted(glob.glob(os.path.join(ROOT, 'plugins', p, 'skills', '*', 'SKILL.md'))):
                meta, body = front(f)
                desc = meta.get('description', '')
                upd = sorted(set(re.findall(r'2026-\d\d-\d\d', body + desc)))
                cards.append({
                    'cat': cname, 'color': color, 'plugin': p, 'ver': ver.get(p, ''),
                    'name': meta.get('name', os.path.basename(os.path.dirname(f))),
                    'sum': summary(desc), 'trig': triggers(desc),
                    'old': desc.startswith('(예전 방식)'),
                    'up': '2026-12-10 업그레이드' in body or 'greenlight' in f,
                    'last': upd[-1] if upd else '',
                    'path': os.path.relpath(f, ROOT),
                })
    log = ''
    cl = os.path.join(ROOT, 'guide', 'CHANGELOG.md')
    if os.path.exists(cl): log = open(cl, encoding='utf-8').read()
    now = datetime.datetime.now().strftime('%Y-%m-%d %H:%M')
    wl = os.path.join(ROOT, 'guide', 'work-log.json')
    work = json.load(open(wl, encoding='utf-8')).get('items', []) if os.path.exists(wl) else []
    tp = os.path.join(ROOT, 'guide', 'token-usage.json')
    tok = {k: v for k, v in json.load(open(tp, encoding='utf-8')).get('cats', {}).items()} if os.path.exists(tp) else {}
    bp = os.path.join(ROOT, 'guide', 'balances.json')
    bal = json.load(open(bp, encoding='utf-8')) if os.path.exists(bp) else {}
    data = json.dumps({'bal': bal, 'whites': WHITES, 'favs': FAVS, 'tok': tok, 'work': work, 'cards': cards, 'cats': [[c[0], c[1]] for c in CATS], 'log': log, 'built': now}, ensure_ascii=False)
    tpl = open(os.path.join(ROOT, 'scripts', 'dashboard_template.html'), encoding='utf-8').read()
    out = tpl.replace('/*__DATA__*/null', data.replace('</', '<\\/'))
    open(os.path.join(ROOT, 'guide', 'skill-dashboard.html'), 'w', encoding='utf-8').write(out)
    print(f'guide/skill-dashboard.html  스킬 {len(cards)}개  ({now})')

if __name__ == '__main__':
    main()
