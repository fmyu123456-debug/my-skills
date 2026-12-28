#!/usr/bin/env python3
"""160+ 사주냥이 블로그 posts*.txt (DSL) → spec.json → batch_page. 사용: python3 sj_build.py out posts1.txt ...
mp_build DSL + @ph KEY_N | 설명 (위키미디어 공용 인물 사진, 출처·라이선스 자동) + @info 카드(보라) + @end 끝 링크.
포스터(썸네일)는 인물 사진 1장(photo=H/KEY_N) — 0-00절: 인물 사진이 항상 맨 앞."""
import json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
import kit
from mp_build import parse, kv

SJ = kit.S + '/sj/'
AL = {'H/': SJ + 'ph/', 'G/': kit.OUT + '/'}
kit.TH['사주'] = ((233, 221, 243), (106, 27, 154), kit.INK)
CRED = {}
for l in open(SJ + 'ph/credit.tsv', encoding='utf-8'):
    if l.strip():
        f, art, lic, src = l.rstrip('\n').split('\t')
        # 네 번째 칸이 'YouTube:영상번호 | File:…'면 그 CC BY 영상의 장면(라이선스는 위키미디어 공용 파일에서 확인)
        CRED[f.rsplit('.', 1)[0]] = (art, lic, '유튜브 영상 장면' if src.startswith('YouTube:') else '위키미디어 공용')
POSTER = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../plugins/saju160-blog/skills/saju160-naver-blog/assets/test-poster.jpg')  # 0-0절 ⑧: 모든 글 끝
AI = '이 글은 AI 도움을 받아 정리했습니다.'


def P(x):
    x = x.strip()
    for k, v in AL.items():
        if x.startswith(k): return v + x[len(k):] + ('' if x.endswith('.jpg') else '.jpg')
    return x


def credit(k):
    art, lic, where = CRED[k]
    return f'사진: {art} / {where} / {lic}'


GAN = {'갑': 0, '을': 1, '병': 2, '정': 3, '무': 4, '기': 5, '경': 6, '신': 7, '임': 8, '계': 9}


def char_img(tag):
    """'임수 ENTJ' → 160plus.kr/chars/8ENTJ.webp (사주냥이 원본 캐릭터)."""
    g, m = tag.split()
    fn = f'{GAN[g[0]]}{m.upper()}.webp'
    d = SJ + 'chars/'; os.makedirs(d, exist_ok=True)
    if not os.path.exists(d + fn):
        subprocess.run(['curl', '-s', '-f', '-m', '30', '-o', d + fn, 'https://160plus.kr/chars/' + fn], check=True)
    return d + fn


def thumb(sid, ps):
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
    import saju_thumb
    out = f'{kit.OUT}/sjthumb_{sid}.jpg'
    saju_thumb.make({'photo': ps['photo'], 'char': char_img(ps['tag']), 'focus': float(ps.get('focus', 0.22)),
                     'name': ps['name'], 'tag': ps['tag'], 'type': ps.get('type', ''), 'head': ps['title'] if 'head' not in ps else ps['head'].replace('\\n', '\n')}, out)
    return out


def link(pid):
    return f'https://160plus.kr/?utm_source=naverblog&utm_medium=post&utm_campaign={pid}'


def make(p):
    sid = p['id']
    pcs = []
    ps = kv(p['poster']); ps['title'] = ps.get('title', ps.get('head', '')).replace('\\n', '\n')
    ps.setdefault('theme', 'purple'); ps.setdefault('foot', '160+ 사주냥이 연구소')
    if 'chips' in ps: ps['chips'] = [c.strip() for c in ps['chips'].split(',') if c.strip()]
    pk = ps['photo'].strip().split('/', 1)[1]
    ps['photo'] = P(ps['photo'])
    if 'name' in ps:  # 2026-12-15 대표 지시: 연예인 사진 + 그 사람 사주냥이 원본 캐릭터 나란히
        pcs.append({'img': thumb(sid, ps), 'cap': credit(pk)})
    else:
        pcs.append({'img': kit.poster(sid, **ps), 'cap': credit(pk)})
    buf = []

    def flush():
        if buf:
            t = '\n'.join(buf).strip('\n').replace('{LINK}', link(sid))
            if t.strip(): pcs.append(t)
            buf.clear()
    for ln in p['body'].split('\n'):
        if ln.startswith('@'):
            flush()
            cmd, _, rest = ln[1:].partition(' ')
            a = [x.strip() for x in rest.split('|')]
            if cmd == 'ph':
                k = a[0].split('/', 1)[1]
                pcs.append({'img': P(a[0]), 'cap': ((a[1] + '\n') if len(a) > 1 and a[1] else '') + credit(k)})
            elif cmd == 'info':
                rows = [tuple(x.split('=', 1)) for x in a[2].split(';') if '=' in x]
                pcs.append({'img': kit.info(f'{sid}_{a[0]}', a[1], rows, '사주', a[3] if len(a) > 3 else '')})
            elif cmd == 'todo':
                pcs.append({'todo': rest.strip()})
            elif cmd == 'end':
                pcs.append(f'''🐾 내 일간·MBTI 조합도 궁금하다면
생년월일만 넣으면 내 일간과 MBTI를 합친 160가지 조합 중 내 자리를 바로 볼 수 있어요.
👉 {link(sid)}

💬 {a[0]}

※ 사주 풀이는 재미와 참고용이에요.''')
                pcs.append({'img': POSTER, 'cap': 'MBTI×사주 검사 포스터'})
                pcs.append(AI)
        else:
            buf.append(ln)
    flush()
    return {'id': sid, 'title': p['title'], 'when': p['when'], 'cat': p['cat'], 'tags': p['tags'], 'pieces': pcs}


if __name__ == '__main__':
    out = sys.argv[1]
    posts = []
    for fn in sys.argv[2:]:
        for p in parse(fn):
            print('…', p['id'], flush=True)
            posts.append(make(p))
    spec = {'brand': '160+ 사주냥이 블로그', 'theme': '#6a1b9a', 'page_title': os.environ.get('PAGE_TITLE', ''), 'posts': posts}
    json.dump(spec, open(out + '.spec.json', 'w'), ensure_ascii=False, indent=0)
    subprocess.run(['python3', kit.R + '/scripts/batch_page.py', out + '.spec.json', out], check=True)
