#!/usr/bin/env python3
"""몬스터파크(부산 양정 포켓몬 공방) 소식만 골라내는 도구.

쓰는 법: python3 -I collect.py --known known.json 결과파일1 결과파일2 ...
  결과파일 = Firecrawl alexandria_library_read 결과(json) 또는 네이버 클립 검색을 firecrawl_scrape 한 결과(json)
  known.json = 이미 올린 글 번호(id) 목록 ["b_xxx", ...]  (없으면 생략)
출력: {"new": [...새 글], "update": [...이미 있는 글의 바뀐 숫자], "check": [...제목이 잘려 직접 열어 봐야 하는 클립]}
키즈카페 체인 '몬스터파크'(해운대·신도림·일산 등)와 대표님 계정은 뺀다.
"""
import argparse, base64, json, re, urllib.parse as U
from datetime import datetime, timedelta, timezone

KST = timezone(timedelta(hours=9))
OWN = {'dolmoa_', 'fmyu23', '160malp', 'monster.park_', 'plantae.gallery', '160plus.saju', 'monsterpark__', '3a9l0uxyq1'}
SHOP = re.compile(r'플랜테\s?갤러리|부산.{0,60}포켓몬\s?원데이|포켓몬\s?원데이.{0,60}부산|양정.{0,40}((?<!포켓)몬스터파크|포켓몬)|((?<!포켓)몬스터파크|포켓몬).{0,60}양정|이끼\s?만보|메타몽\s?섬'
                  r'|(?<!포켓)몬스터파크.{0,200}(포켓몬|원데이)|(포켓몬|원데이).{0,200}(?<!포켓)몬스터파크', re.S)
KIDS = re.compile(r'키즈\s?카페|아케이드|신도림|구월점|일산점|놀이기구')
MAYBE = re.compile(r'포켓몬|플랜테|원데이|공방|(?<!포켓)몬스터파크|방학|크리스마스')


def num(s):
    s = (s or '').replace(',', '')
    m = re.match(r'([\d.]+)(천|만)?', s)
    return int(round(float(m[1]) * {'천': 1000, '만': 10000}.get(m[2], 1))) if m else None


def day(iso):
    return datetime.fromisoformat(iso.replace('Z', '+00:00')).astimezone(KST).strftime('%Y-%m-%d')


def ours(text):
    return bool(SHOP.search(text)) and not (KIDS.search(text) and '양정' not in text and '플랜테' not in text)


def from_alexandria(doc, out):
    for call in doc['data'].get('alexandria', []):
        d = call.get('data') or {}
        for p in (d.get('posts') or []) + (d.get('reels') or []):
            if 'log_no' in p:
                text = p['title'] + ' ' + (p.get('snippet') or '')
                if p['blog_id'] in OWN or not ours(text):
                    continue
                i = 'b_%s_%s' % (p['blog_id'], p['log_no'])
                out[i] = dict(id=i, type='blog', title=p['title'], author=p.get('nickname') or p['blog_id'], handle=p['blog_id'],
                              url='https://blog.naver.com/%s/%s' % (p['blog_id'], p['log_no']), date=day(p['published_at']),
                              likes=p.get('sympathy_count'), comments=p.get('comment_count'), text=p.get('snippet'))
            elif p.get('shortcode') or '/reel/' in (p.get('url') or ''):
                text = p.get('caption') or ''
                who = (p.get('owner') or {}).get('username') or ''
                if who in OWN or not ours(text):
                    continue
                code = p.get('shortcode') or p['url'].rstrip('/').split('/')[-1]
                i = 'r_' + code
                out[i] = dict(id=i, type='reel', title=text.strip().split('\n')[0][:80], author=who, handle=who,
                              url='https://www.instagram.com/reel/%s/' % code, date=day(p['taken_at']),
                              likes=p.get('like_count'), comments=p.get('comment_count'),
                              views=p.get('video_play_count') or p.get('video_view_count'), text=text[:400])


def from_clip(md, out, known, check):
    for b in re.split(r'\n(?=\[!\[클립 이미지\])', md)[1:]:
        h = re.search(r'clip\.naver\.com/@([\w.-]+)', b)
        h = h[1] if h else ''
        mid = re.search(r'seedMediaId=(\w+)', b)
        t = [x.strip('\\ \n') for x in re.findall(r'\[([^\[\]]*?)\\?\n새 창 열림\]\(https://m\.naver', b)]
        title = ' '.join(x for x in t if x)
        if h in OWN or not mid:
            continue
        sure = ours(title) or 'c_' + mid[1] in known
        if not sure and (not MAYBE.search(title) or KIDS.search(title)):
            continue
        box = out if sure else check
        kind = re.search(r'mediaType=(\w+)', b)
        src = re.search(r'src=([^&)]+)', b)
        th = U.unquote(src[1]) if src else ''
        d = re.search(r'/(20\d{6})_', th)
        if not d:
            e = re.search(r'pstatic\.net/(MjAy\w{8})', th)
            d = re.search(r'(20\d{6})', base64.b64decode(e[1]).decode('latin1')) if e else None
        a = re.search(r'프로필 이미지\]\([^)]*\)\\\n\\\n(.*?)\\\n', b, re.S)
        v = re.search(r'조회 ([\d.,]+[천만]?)', b)
        i = 'c_' + mid[1]
        if i in box and len(box[i]['text']) >= len(title):
            continue
        box[i] = dict(id=i, type='clip', title=title[:110], author=a[1] if a else h, handle=h,
                      url='https://m.naver.com/shorts?serviceType=MOMENT&mediaType=%s&seedMediaId=%s&recType=CLIP_PC' % (kind[1] if kind else 'VOD', mid[1]),
                      date='%s-%s-%s' % (d[1][:4], d[1][4:6], d[1][6:]) if d else '', views=num(v[1]) if v else None, text=title)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--known')
    ap.add_argument('files', nargs='+')
    a = ap.parse_args()
    known = set(json.load(open(a.known))) if a.known else set()
    out, check = {}, {}
    for f in a.files:
        doc = json.load(open(f))
        from_clip(doc['markdown'], out, known, check) if 'markdown' in doc else from_alexandria(doc, out)
    rows = sorted(out.values(), key=lambda r: r['date'], reverse=True)
    print(json.dumps({'new': [r for r in rows if r['id'] not in known],
                      'update': [{k: r.get(k) for k in ('id', 'likes', 'comments', 'views') if r.get(k) is not None}
                                 for r in rows if r['id'] in known],
                      'check': [r for i, r in check.items() if i not in out and i not in known]}, ensure_ascii=False, indent=1))


if __name__ == '__main__':
    main()
