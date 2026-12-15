#!/usr/bin/env python3
"""플랜테갤러리 posts*.txt (DSL) → spec.json → batch_page. 사용: python3 pt_build.py out posts1.txt ...
mp_build.py와 같은 DSL + @g NN | 설명 (Unsplash 크레 사진, 출처 자동) + @end 상품링크 | 다음 글 예고."""
import json, os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
import kit
from PIL import Image, ImageDraw
from mp_build import parse, kv

PT = kit.S + '/pt/'
AL = {'L/': kit.S + '/lib/', 'P/': PT + 'ph/', 'K/': PT + 'gk/', 'G/': kit.OUT + '/'}
kit.TH['플랜테'] = ((207, 227, 184), (46, 125, 50), kit.INK)
FIX = '#크레스티드게코사육장 #도마뱀사육장 #플랜테사육장 #크레사육장 #게코사육장 #아크릴사육장 #플랜테갤러리 #크레스티드게코'
CRED = {l.split('\t')[0]: l.split('\t')[2].strip() for l in open(PT + 'gk/credit.tsv', encoding='utf-8') if l.strip()}
AI = '이 글은 AI 도움을 받아 정리했습니다.'


def P(x):
    x = x.strip()
    for k, v in AL.items():
        if x.startswith(k): return v + x[len(k):]
    return x


def banner():
    p = f'{kit.OUT}/banner_플랜테.png'
    if os.path.exists(p): return p
    bg, acc, _ = kit.TH['플랜테']
    im = Image.new('RGB', (1080, 300), bg); d = ImageDraw.Draw(im)
    kit.card_box(d, (40, 40, 1030, 250), (255, 253, 248))
    d.text((535, 128), '크레 사육장 이야기', font=kit.F('BlackHanSans.ttf', 92), fill=acc, anchor='mm')
    d.text((535, 212), 'PLANTAE GALLERY / 플랜테갤러리', font=kit.F('Jua.ttf', 34), fill=(110, 110, 100), anchor='mm')
    im.save(p); return p


def classcard():
    return kit.photo_card('pt_class', kit.S + '/lib/크리스마스특집/포켓몬리스_완성_테이블2.jpg', '12월 한정 크리스마스 원데이클래스', '플랜테', '부산 양정 공방 / 수강료는 예약 페이지에서 확인')


def ending(prod, nxt, mode=''):
    xm = '' if mode else '\n🎁 크리스마스 선물이라면 크리스마스 전에 받아 보실 수 있게 조금 서둘러 주문해 주세요. (택배사 사정으로 도착일은 달라질 수 있어요.)'
    out = [f'''🛒 이 글에 나온 상품
{prod}

🏠 플랜테갤러리 스마트스토어: https://smartstore.naver.com/plantaegallery
🌿 홈페이지: https://plantaegallery.netlify.app
🦎 크레 사육장 안내: https://crestedgeckocagecage.netlify.app

🚚 평일 오후 2시 전 주문 시 당일 출고돼요.{xm}

👉 다음 글 예고: {nxt}''',
            {'img': classcard(), 'cap': '🎄 12월 한정 크리스마스 원데이클래스'},
            '''🎄 12월 한정 크리스마스 원데이클래스
연말에 사육장 꾸미듯 손으로 만드는 시간, 부산 양정 공방에서 열려요. 수강료는 예약 페이지에서 확인해 주세요.
📅 예약: https://naver.me/G4wvUDGW''', AI]
    if mode == 'jan': out = [out[0], AI]
    return out


def make(p):
    sid = p['id']
    pcs = []
    ps = kv(p['poster']); ps['title'] = ps['title'].replace('\\n', '\n')
    ps.setdefault('theme', 'green'); ps.setdefault('foot', 'PLANTAE GALLERY / 플랜테갤러리')
    if 'chips' in ps: ps['chips'] = [c.strip() for c in ps['chips'].split(',') if c.strip()]
    if 'photos' in ps: ps['photos'] = [P(x) for x in ps['photos'].split(',')]
    if 'photo' in ps: ps['photo'] = P(ps['photo'])
    pcs.append({'img': kit.poster(sid, **ps)})
    pcs.append({'img': banner()})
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
            elif cmd == 'g':
                g = 'g' + a[0].zfill(2)
                pcs.append({'img': PT + 'gk/' + g + '.jpg', 'cap': (a[1] + ' ' if len(a) > 1 and a[1] else '') + f'(사진: {CRED[g]} / Unsplash)'})
            elif cmd == 'info':
                rows = [tuple(x.split('=', 1)) for x in a[2].split(';') if '=' in x]
                pcs.append({'img': kit.info(f'{sid}_{a[0]}', a[1], rows, '플랜테', a[3] if len(a) > 3 else '')})
            elif cmd == 'pcard':
                pcs.append({'img': kit.photo_card(f'{sid}_{a[0]}', P(a[1]), a[2], '플랜테', a[3] if len(a) > 3 else '')})
            elif cmd == 'todo':
                pcs.append({'todo': rest.strip()})
            elif cmd == 'end':
                pcs.extend(ending(a[0], a[1], a[2] if len(a) > 2 else ''))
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
    spec = {'brand': '플랜테갤러리 블로그', 'theme': '#2e7d32', 'posts': posts}
    json.dump(spec, open(out + '.spec.json', 'w'), ensure_ascii=False, indent=0)
    subprocess.run(['python3', kit.R + '/scripts/batch_page.py', out + '.spec.json', out], check=True)
