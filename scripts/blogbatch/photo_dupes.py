#!/usr/bin/env python3
"""DSL(posts*.txt)에 쓰인 실사진을 눈으로 비슷한 것끼리 묶어, 두 번째부터 쓴 자리를 알려 준다.
파일 이름이 달라도 연속 촬영·누끼1/2처럼 같아 보이면 같은 사진으로 본다.
사용: python3 photo_dupes.py [--th 24] [--lib DIR] posts1.txt ...  (--lib 주면 아직 안 쓴 사진도 보여 줌)"""
import os, re, sys, json, warnings
warnings.filterwarnings('ignore')
sys.path.insert(0, os.path.dirname(__file__))
from PIL import Image
import mp_build as mb

def flat(p):
    im = Image.open(p)
    if im.mode in ('RGBA', 'LA', 'P'):
        im = im.convert('RGBA'); bg = Image.new('RGBA', im.size, (255, 255, 255, 255)); bg.alpha_composite(im); im = bg
    return im.convert('L')

_c = {}
def h(p):
    if p not in _c:
        im = flat(p); w, hh = im.size
        # 가운데 80%만: 테두리 여백 차이 무시
        im = im.crop((w * .1, hh * .1, w * .9, hh * .9)).resize((16, 16))
        px = list(im.getdata()); m = sum(px) / 256
        _c[p] = sum(1 << i for i, v in enumerate(px) if v > m)
    return _c[p]

def dist(a, b): return bin(h(a) ^ h(b)).count('1')

def uses(files):
    out = []
    for fn in files:
        for p in mb.parse(fn):
            ps = mb.kv(p['poster'])
            for k in ('photo',):
                if k in ps: out.append((p['id'], 'cover', mb.P(ps[k]), fn, None))
            for x in ps.get('photos', '').split(','):
                if x.strip(): out.append((p['id'], 'cover', mb.P(x), fn, None))
            for ln in p['body'].split('\n'):
                if ln.startswith('@img '):
                    out.append((p['id'], 'img', mb.P(ln[5:].split('|')[0]), fn, ln))
                elif ln.startswith('@pcard '):
                    out.append((p['id'], 'pcard', mb.P(ln.split('|')[1]), fn, ln))
    return out

if __name__ == '__main__':
    a = sys.argv[1:]; th = 24; lib = None
    if '--th' in a: i = a.index('--th'); th = int(a[i + 1]); del a[i:i + 2]
    if '--lib' in a: i = a.index('--lib'); lib = a[i + 1]; del a[i:i + 2]
    U = uses(a); seen = []; dup = []
    for u in U:
        if not os.path.exists(u[2]): print('없음', u); continue
        m = [s for s in seen if s[2] == u[2] or dist(s[2], u[2]) <= th]
        if m and u[1] != 'cover': dup.append((u, m[0]))
        elif not m: seen.append(u)
    for u, s in dup: print(f'{u[0]} {u[1]} {os.path.basename(u[2])}  ≈ {s[0]} {os.path.basename(s[2])} ({dist(u[2], s[2])})')
    print('겹침', len(dup))
    if lib:
        used = [s[2] for s in seen]
        free = []
        for r, _, fs in os.walk(lib):
            for f in sorted(fs):
                p = os.path.join(r, f)
                if f.lower().endswith(('.jpg', '.jpeg', '.png')) and all(dist(p, q) > th for q in used + free):
                    free.append(p)
        json.dump(free, open('/tmp/claude-0/s/841643315385/scratchpad/free_photos.json', 'w'), ensure_ascii=False)
        print('안 쓴 사진', len(free)); [print(' ', x.replace(lib, 'L/')) for x in free]
