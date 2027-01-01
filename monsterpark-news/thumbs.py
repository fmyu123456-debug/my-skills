#!/usr/bin/env python3
"""썸네일이 없는 글에 썸네일을 만들어 붙이는 도구.

쓰는 법: python3 -I thumbs.py --items items.jsonl --out 빈폴더 [--url 글번호=https://그림주소 ...] 결과파일1 결과파일2 ...
  items.jsonl = 페이지 DB의 items를 db_list(as_file)로 받은 파일 (한 줄에 글 하나: id, data, version)
  결과파일 = collect.py에 넣은 것과 같은 파일 + instagram/post 결과
하는 일: 결과파일에서 그림 주소를 찾아 작은 그림으로 줄이고, 글마다 {"img": "data:..."} 파일을 만든다.
출력: db_write_files에 그대로 넣을 files 목록(op, path, file_path, ifVersion)과 못 찾은 글 번호.
"""
import argparse, base64, io, json, os, re, sys, urllib.parse as U, urllib.request as R
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageOps

HOSTS = ('.pstatic.net', '.cdninstagram.com', '.fbcdn.net', '.naver.net')
ID = re.compile(r'^[bcr]_[\w.-]+$')


def walk(o):
    if isinstance(o, dict):
        yield o
        for v in o.values():
            yield from walk(v)
    elif isinstance(o, list):
        for v in o:
            yield from walk(v)


def find(files):
    m = {}
    for f in files:
        try:
            doc = json.load(open(f))
        except ValueError:
            continue
        for o in walk(doc):
            if 'log_no' in o and o.get('thumbnail_url'):
                m.setdefault('b_%s_%s' % (o.get('blog_id'), o['log_no']), []).append(o['thumbnail_url'])
            elif o.get('shortcode') and (o.get('thumbnail_src') or o.get('display_url')):
                m.setdefault('r_' + o['shortcode'], []).append(o.get('thumbnail_src') or o['display_url'])
        for b in re.split(r'\n(?=\[!\[클립 이미지\])', doc.get('markdown') or '' if isinstance(doc, dict) else '')[1:]:
            i, g = re.search(r'seedMediaId=(\w+)', b), re.match(r'\[!\[클립 이미지\]\((https://[^)\s]+)\)', b)
            if i and g:
                m.setdefault('c_' + i[1], []).append(g[1])
    return m


def small(url):
    u = U.urlsplit(url)
    if u.scheme != 'https' or not ('.' + (u.hostname or '')).endswith(HOSTS):
        raise ValueError('허용하지 않은 주소')
    q = R.Request(url, headers={'User-Agent': 'Mozilla/5.0', 'Referer': 'https://m.naver.com/'} if 'pstatic' in u.hostname else {'User-Agent': 'Mozilla/5.0'})
    raw = R.urlopen(q, timeout=12).read(15_000_000)
    im = ImageOps.exif_transpose(Image.open(io.BytesIO(raw))).convert('RGB')
    if min(im.size) < 60:
        raise ValueError('너무 작은 그림')
    im = ImageOps.fit(im, (264, 330), Image.LANCZOS, centering=(.5, .4))
    b = io.BytesIO()
    im.save(b, 'WEBP', quality=72, method=6)
    return 'data:image/webp;base64,' + base64.b64encode(b.getvalue()).decode()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--items', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--url', action='append', default=[])
    ap.add_argument('files', nargs='*')
    a = ap.parse_args()
    rows = []
    for l in open(a.items):
        if l.lstrip().startswith('{'):
            o = json.loads(l)
            if ID.match(str(o.get('id', ''))) and not o['data'].get('img'):
                rows.append(o)
    m = find(a.files)
    for x in a.url:
        i, u = x.split('=', 1)
        m.setdefault(i, []).insert(0, u)
    os.makedirs(a.out, exist_ok=True)

    def one(o):
        why = '그림 주소를 못 찾음'
        urls = list(dict.fromkeys(m.get(o['id'], [])[::-1]))
        # 네이버 블로그 그림은 크기(type)를 붙여야 열리는 것이 있다
        urls += [u + '?type=w800' for u in urls if 'blogthumb' in u and '?' not in u]
        for u in urls:
            try:
                p = os.path.join(os.path.abspath(a.out), o['id'] + '.json')
                json.dump({'img': small(u)}, open(p, 'w'))
                return {'op': 'merge', 'path': 'items/' + o['id'], 'file_path': p, 'ifVersion': o['version']}, None
            except Exception as e:
                why = str(e)[:80]
        return None, (o['id'], why)
    with ThreadPoolExecutor(6) as ex:
        res = list(ex.map(one, rows))
    print(json.dumps({'files': [r for r, _ in res if r], 'missing': [x for _, x in res if x]}, ensure_ascii=False))


if __name__ == '__main__':
    main()
