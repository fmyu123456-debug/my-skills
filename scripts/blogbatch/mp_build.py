#!/usr/bin/env python3
"""posts*.txt (DSL) → spec.json → batch_page. 사용: python3 build.py out_dir posts1.txt [posts2.txt ...]"""
import json, os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
import kit

AL = {'L/': kit.S + '/lib/', 'D/': kit.S + '/drive/', 'G/': kit.OUT + '/'}
FIX = '#포켓몬 #부산원데이클래스 #원데이클래스 #서면원데이클래스 #양정원데이클래스 #몬스터파크'
AD_IMG = kit.adcard()
LINKS = '''📅 예약: https://naver.me/G4wvUDGW
🏠 홈페이지: monsterparkplantae.netlify.app
📍 오시는 길: https://naver.me/5Fm1f8d6
🚇 양정역 9번 출구 도보 4분 / 🚗 맞은편 하동주차장(유료)
📷 인스타그램: monster.park_'''
AI = '이 글은 AI 도움을 받아 정리했습니다.'
MAP = "여기에서 네이버 에디터의 장소 버튼을 눌러 '포켓몬 원데이클래스 플랜테갤러리'를 검색해 지도를 넣어 주세요"


def P(x):
    x = x.strip()
    for k, v in AL.items():
        if x.startswith(k): return v + x[len(k):]
    return x


def parse(fn):
    posts = []
    for blk in re.split(r'^=== ', open(fn, encoding='utf-8').read(), flags=re.M)[1:]:
        head, body = blk.split('\n---\n', 1)
        hl = head.split('\n')
        p = {'id': hl[0].strip()}
        for ln in hl[1:]:
            if ':' in ln:
                k, v = ln.split(':', 1); p[k.strip()] = v.strip()
        p['body'] = body
        posts.append(p)
    return posts


ARTUSED = {}  # 포켓몬 번호 → [(그림체, 해시)]
STYLES = ['', 'home', 'bw', 'xy', 'pt', 'dp', 'hg', 'us', 'em', 'hs', 'os', 'bws']


def _ah(p):
    from PIL import Image
    a = Image.open(p).convert('RGBA'); a = a.crop(a.getchannel('A').getbbox() or (0, 0) + a.size)
    bg = Image.new('RGBA', a.size, (255, 255, 255, 255)); bg.alpha_composite(a)
    px = list(bg.convert('L').resize((16, 16)).getdata()); m = sum(px) / 256
    return sum(1 << i for i, v in enumerate(px) if v > m)


def artpick(x):
    """같은 포켓몬 그림이 글 20편 전체에서 두 번 나오지 않게, 쓸 때마다 다른 그림체로 넘긴다.
    색만 바뀐 그림(이로치)처럼 모양이 거의 같은 그림체는 건너뛴다."""
    i = int(x); used = ARTUSED.setdefault(i, [])
    for st in STYLES:
        if st in [u[0] for u in used]: continue
        p = kit.art(i) if not st else f'{kit.S}/artv/{i}_{st}.png'
        if not os.path.exists(p): continue
        h = _ah(p)
        if any(bin(h ^ u[1]).count('1') < 30 for u in used): continue
        used.append((st, h))
        return i if not st else f'{i}_{st}'
    return None


def kv(s):
    d = {}
    for part in s.split(';'):
        if '=' in part:
            k, v = part.split('=', 1); d[k.strip()] = v.strip()
    return d


def make(p):
    sid = p['id']; series = p.get('series', '클래스')
    pcs = []
    ps = kv(p['poster']); ps['title'] = ps['title'].replace('\\n', '\n')
    if 'chips' in ps: ps['chips'] = [c.strip() for c in ps['chips'].split(',') if c.strip()]
    if 'photos' in ps: ps['photos'] = [P(x) for x in ps['photos'].split(',')]
    if 'photo' in ps: ps['photo'] = P(ps['photo'])
    pcs.append({'img': kit.poster(sid, **ps)})
    pcs.append({'img': kit.banner(series, series)})
    buf = []

    def flush():
        if buf:
            t = '\n'.join(buf).strip('\n')
            if t.strip(): pcs.append(t)
            buf.clear()
    for ln in p['body'].split('\n'):
        if ln.startswith('@'):
            flush()
            cmd, _, rest = ln[1:].partition(' ')
            a = [x.strip() for x in rest.split('|')]
            if cmd == 'img':
                pcs.append({'img': P(a[0]), **({'cap': a[1]} if len(a) > 1 and a[1] else {})})
            elif cmd == 'scene':
                pid = [artpick(x) for x in a[1].split('+')]
                if None in pid:  # 그림체가 다 떨어지면 카드 없이 글로만 둔다
                    pcs.append(f'{a[2]}\n{a[3]}'); continue
                pcs.append({'img': kit.scene(f'{sid}_{a[0]}', pid[0], a[2], a[3], a[4] if len(a) > 4 else series, pid[1] if len(pid) > 1 else None),
                            **({'cap': a[5]} if len(a) > 5 else {})})
            elif cmd == 'info':
                rows = [tuple(x.split('=', 1)) for x in a[2].split(';') if '=' in x]
                pcs.append({'img': kit.info(f'{sid}_{a[0]}', a[1], rows, a[4] if len(a) > 4 else ('클래스' if series in ('클래스', '겨울') else series), a[3] if len(a) > 3 else '')})
            elif cmd == 'pcard':
                pcs.append({'img': kit.photo_card(f'{sid}_{a[0]}', P(a[1]), a[2], a[4] if len(a) > 4 else ('클래스' if series in ('클래스', '겨울') else series), a[3] if len(a) > 3 else '')})
            elif cmd == 'todo':
                pcs.append({'todo': rest.strip()})
            elif cmd == 'map':
                pcs.append({'todo': MAP})
            elif cmd == 'ad7':
                pcs.append({'img': kit.adcard7(), 'cap': '몬스터파크 정규 수업 7종 한눈에'})
                pcs.append(LINKS); pcs.append({'todo': MAP}); pcs.append(AI)
            elif cmd == 'ad':
                pcs.append({'img': AD_IMG, 'cap': '몬스터파크 수업 11종 한눈에 (크리스마스 특집은 1월 15일까지)'})
                pcs.append(LINKS)
                pcs.append({'todo': MAP})
                pcs.append(AI)
        else:
            buf.append(ln)
    flush()
    return {'id': sid, 'title': p['title'], 'when': p['when'], 'cat': p['cat'],
            'tags': FIX + ' ' + p['tags'], 'pieces': pcs}


if __name__ == '__main__':
    out = sys.argv[1]
    posts = []
    for fn in sys.argv[2:]:
        for p in parse(fn):
            print('…', p['id'], flush=True)
            posts.append(make(p))
    spec = {'brand': '몬스터파크 블로그', 'page_title': os.environ.get('PAGE_TITLE', ''), 'theme': '#e53935', 'posts': posts}
    json.dump(spec, open(out + '.spec.json', 'w'), ensure_ascii=False, indent=0)
    subprocess.run(['python3', kit.R + '/scripts/batch_page.py', out + '.spec.json', out], check=True)
