#!/usr/bin/env python3
"""대량 작업용 글 검사 — 사람 눈·스크린샷 대신 한 번에 돌린다 (2026-12-15 대표 지시: 토큰 낭비 없이).

사용: python3 scripts/check_posts.py 글1.html 글2.md ...
검사: 금지어(브랜드별), 공백 제외 글자 수, 한 글 안·배치 전체에서 같은 사진 반복, 같은 제목 반복.
문제 없으면 'OK' 한 줄만, 있으면 파일별로 짧게 적는다.
"""
import re, sys, html, collections, os

BANNED = {
    '공통': ['두몽이네', '마감 임박', '마감임박'],
    '몬스터파크': ['크리스마스 파티 클래스', '크리스마스 이끼볼', '이끼볼 클래스'],
}
MIN_CHARS = 1500  # 공백 제외 최소 글자 수(블로그 기준)


def text_of(s):
    s = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', s, flags=re.S | re.I)
    s = re.sub(r'<[^>]+>', ' ', s)
    return html.unescape(s)


def imgs_of(s):
    a = re.findall(r'<img[^>]+src=["\']([^"\']+)', s, flags=re.I)
    a += re.findall(r'!\[[^\]]*\]\(([^)\s]+)', s)
    return [u.split('?')[0] for u in a if not u.startswith('data:')]


def main(files):
    if not files:
        print(__doc__); return 1
    allimg = collections.defaultdict(list)
    titles = collections.defaultdict(list)
    bad = 0
    for f in files:
        s = open(f, encoding='utf-8', errors='ignore').read()
        t = text_of(s)
        probs = []
        for grp, words in BANNED.items():
            if grp != '공통' and grp not in t:
                continue
            probs += [f'금지어 "{w}"' for w in words if w in t]
        n = len(re.sub(r'\s', '', t))
        if n < MIN_CHARS:
            probs.append(f'글자 수 {n}자(공백 제외) < {MIN_CHARS}')
        im = imgs_of(s)
        dup = [u for u, c in collections.Counter(im).items() if c > 1]
        if dup:
            probs.append(f'한 글 안 같은 사진 {len(dup)}장: ' + ', '.join(os.path.basename(u) for u in dup[:3]))
        for u in set(im):
            allimg[u].append(f)
        m = re.search(r'<title>(.*?)</title>', s, flags=re.S) or re.search(r'^#\s+(.+)$', s, flags=re.M)
        if f.endswith('.txt'):  # batch_page txt: 첫 줄이 제목
            titles[s.split('\n', 1)[0].strip()].append(f)
        elif m:
            titles[html.unescape(m.group(1)).strip()].append(f)
        if probs:
            bad += 1
            print(f'✗ {f}: ' + ' / '.join(probs))
    cross = {u: fs for u, fs in allimg.items() if len(fs) > 1}
    if cross:  # 경고만: 다른 글끼리는 같은 사진을 써도 된다(한 글 안 반복만 금지)
        print(f'⚠ 배치 전체: 여러 글에 같은 사진 {len(cross)}장 — ' + '; '.join(f'{os.path.basename(u)}({len(fs)}편)' for u, fs in list(cross.items())[:5]))
    tdup = {k: v for k, v in titles.items() if len(v) > 1}
    if tdup:
        bad += 1
        print('✗ 같은 제목: ' + '; '.join(tdup))
    if not bad:
        print(f'OK — {len(files)}편 문제 없음')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
