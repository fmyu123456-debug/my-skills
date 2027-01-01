"""매주 스타일이 바뀌는 대표 포스터 (2027-01-01 대표 지시: "매주 글 작성할 때마다 포스터 스타일을 계속 바꾸자").

- 스타일 6가지가 포스터를 만들 때마다(요청 한 번 = 한 묶음) 자동으로 다음 것으로 넘어간다.
- 사진은 힉스필드로 만든 1:1 그림을 쓴다. 작품이 잘리지 않게 전체가 보이는 그림만 넣는다.

사용: python3 scripts/poster_weekly.py spec.json OUTDIR [--date 2027-01-04 | --style 3]
spec = [{"id","photo","kicker","head"(줄바꿈 \\n, 2줄),"key"(강조할 말),"brand","color"(0~7)?,"cx"?,"zoom"?}]
   cx   = 사진에서 주인공의 가로 위치(0~1, 기본 0.5)
   zoom = 사진을 얼마나 줄일지(액자 스타일의 사진 폭, 기본 880)
기본은 "지난번에 쓴 것 다음 스타일"이다(2027-01-01 대표 지시: 포스터를 요청할 때마다 스타일을 바꾼다).
   마지막으로 쓴 번호는 guide/poster-last-style.txt에 적힌다. 만든 뒤 이 파일도 같이 커밋한다.
   같은 묶음을 다시 뽑을 때만 --style 번호로 고정한다. 다음 차례 확인: --which
"""
import datetime
import json
import os
import sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont

F = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'guide', 'fonts')
BLACK, ROUND, DOH = ('BlackHanSans.ttf', 'Jua.ttf', 'DoHyeon-400.ttf')
BOLD, MID = ('WantedSans-ExtraBlack.ttf', 'WantedSans-Medium.ttf')
W = 1080
INK = (33, 28, 23)
LAST = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'guide', 'poster-last-style.txt')
START = datetime.date(2026, 12, 28)  # 0번 스타일이 시작된 월요일
NAMES = ['사진 액자', '꽉 찬 사진과 형광펜', '동그라미 사진', '아래 흰 카드', '비스듬한 색 띠', '폴라로이드']
# (바탕, 글씨, 강조)
COLORS = [((255, 214, 92), INK, (196, 48, 32)), ((30, 74, 62), (255, 250, 235), (255, 214, 92)),
          ((255, 205, 196), INK, (176, 36, 44)), ((38, 58, 110), (255, 250, 240), (255, 205, 80)),
          ((205, 228, 184), INK, (24, 98, 52)), ((120, 42, 48), (255, 246, 232), (255, 205, 110)),
          ((196, 220, 244), INK, (26, 66, 150)), ((247, 238, 220), INK, (196, 72, 32))]


def font(name, size):
    return ImageFont.truetype(os.path.join(F, name), size)


def style_of(day):
    return ((day - START).days // 7) % len(NAMES)


def fit(d, lines, name, limit, top, low=84):
    size = top
    while size > low and max(d.textlength(x, font=font(name, size)) for x in lines) > limit:
        size -= 2
    return font(name, size), size


def line(d, xy, text, f, fill, key, accent, anchor='l', marker=None):
    """한 줄을 쓰고 key 부분만 강조색(또는 형광펜)으로."""
    x, y = xy
    if anchor == 'm':
        x -= d.textlength(text, font=f) / 2
    i = text.find(key) if key else -1
    parts = [(text, False)] if i < 0 else [(text[:i], False), (key, True), (text[i + len(key):], False)]
    for t, hot in parts:
        if not t:
            continue
        w = d.textlength(t, font=f)
        if hot and marker:
            b = d.textbbox((x, y), t, font=f)
            d.rounded_rectangle((b[0] - 14, b[1] - 12, b[2] + 14, b[3] + 14), 14, fill=marker)
        d.text((x, y), t, font=f, fill=accent if hot else fill)
        x += w


def square(path, size):
    im = Image.open(path).convert('RGB')
    s = min(im.size)
    im = im.crop(((im.width - s) // 2, (im.height - s) // 2, (im.width + s) // 2, (im.height + s) // 2))
    return im.resize((size, size), Image.LANCZOS)


def rounded(size, r):
    m = Image.new('L', (size[0] * 2, size[1] * 2), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, size[0] * 2 - 1, size[1] * 2 - 1), r * 2, fill=255)
    return m.resize(size, Image.LANCZOS)


def s0(s, c):  # 사진 액자: 색 바탕 + 큰 제목 + 둥근 사진
    bg, ink, acc = c
    im = Image.new('RGB', (W, W), bg)
    d = ImageDraw.Draw(im)
    lines = s['head'].split('\n')
    f, size = fit(d, lines, BLACK, W - 120, 124)
    d.text((62, 34), s['kicker'], font=font(BOLD, 38), fill=ink)
    y = 104
    for t in lines:
        line(d, (58, y), t, f, ink, s.get('key'), acc)
        y += int(size * 1.1)
    top = y + 30
    h = W - top - 44
    w = W - 120
    z = s.get('zoom', 880)
    ph = square(s['photo'], max(z, 200))
    if z < w:  # 그림 양옆이 모자라면 같은 그림을 흐리게 깔아 채운다
        back = square(s['photo'], w).filter(ImageFilter.GaussianBlur(40)).crop((0, 0, w, h))
        off = int((z - h) * s.get('focus', 1.0)) if z > h else 0
        fg = ph.crop((0, off, z, off + min(h, z)))
        edge = Image.new('L', fg.size, 255)
        ed = ImageDraw.Draw(edge)
        for k in range(50):
            ed.line((k, 0, k, fg.height), fill=int(255 * k / 50))
            ed.line((fg.width - 1 - k, 0, fg.width - 1 - k, fg.height), fill=int(255 * k / 50))
        back.paste(fg, ((w - z) // 2, h - fg.height), edge)
        card = back
    else:
        ph = square(s['photo'], w)
        off = int((w - h) * s.get('focus', 1.0))
        card = ph.crop((0, off, w, off + h))
    im.paste(card, (60, top), rounded((w, h), 44))
    return im


def s1(s, c):  # 꽉 찬 사진 + 위쪽 큰 글씨 + 형광펜
    im = square(s['photo'], W)
    g = Image.new('L', (1, W), 0)
    for y in range(W):
        g.putpixel((0, y), int(215 * max(0, 1 - y / 520) ** 0.8))
    im = Image.composite(Image.new('RGB', (W, W), (14, 16, 18)), im, g.resize((W, W)))
    d = ImageDraw.Draw(im)
    lines = s['head'].split('\n')
    f, size = fit(d, lines, BLACK, W - 130, 128)
    d.text((66, 50), s['kicker'], font=font(BOLD, 38), fill=(255, 255, 255))
    for i, t in enumerate(lines):
        line(d, (64, 112 + i * int(size * 1.24)), t, f, (255, 255, 255), s.get('key'), INK, marker=(255, 221, 64))
    return im


def s2(s, c):  # 동그라미 사진 + 가운데 글씨
    bg, ink, acc = c
    im = Image.new('RGB', (W, W), bg)
    d = ImageDraw.Draw(im)
    r = 690
    d.ellipse(((W - r) // 2 - 14, 26, (W + r) // 2 + 14, 54 + r), fill=(255, 255, 255))
    im.paste(square(s['photo'], r), ((W - r) // 2, 40), rounded((r, r), r // 2))
    lines = s['head'].split('\n')
    f, size = fit(d, lines, ROUND, W - 120, 124)
    y = W - 34 - int(size * 1.14) * len(lines)
    for t in lines:
        line(d, (W / 2, y), t, f, ink, s.get('key'), acc, 'm')
        y += int(size * 1.14)
    return im


def s3(s, c):  # 사진 위에 흰 카드
    sq = square(s['photo'], W)
    lines = s['head'].split('\n')
    f, size = fit(ImageDraw.Draw(sq), lines, BOLD, W - 200, 112)
    h = int(size * 1.16) * len(lines) + 120
    k = max(W - h + 60, 760)
    canvas = sq.filter(ImageFilter.GaussianBlur(36))
    canvas.paste(sq.resize((k, k), Image.LANCZOS), ((W - k) // 2, 0))
    d = ImageDraw.Draw(canvas)
    d.rounded_rectangle((34, W - h - 20, W - 34, W - 30), 40, fill=(255, 255, 255))
    d.text((84, W - h + 6), s['kicker'], font=font(BOLD, 38), fill=c[2] if sum(c[2]) < 420 else (176, 36, 44))
    y = W - h + 62
    for t in lines:
        line(d, (80, y), t, f, INK, s.get('key'), (196, 48, 32))
        y += int(size * 1.16)
    return canvas


def s4(s, c):  # 아래 비스듬한 색 띠
    bg, ink, acc = c
    im = square(s['photo'], W)
    back = im.filter(ImageFilter.GaussianBlur(36))
    fg = im.resize((800, 800), Image.LANCZOS)
    back.paste(fg, (140, 0))
    d = ImageDraw.Draw(back)
    d.polygon([(0, 800), (W, 700), (W, W), (0, W)], fill=bg)
    lines = s['head'].split('\n')
    f, size = fit(d, lines, DOH, W - 130, 128)
    y = W - 34 - int(size * 1.08) * len(lines)
    for i, t in enumerate(lines):
        line(d, (64, y), t, f, ink, s.get('key'), acc)
        y += int(size * 1.08)
    return back


def s5(s, c):  # 폴라로이드
    bg, ink, acc = c
    im = Image.new('RGB', (W, W), bg)
    d = ImageDraw.Draw(im)
    for x in range(20, W, 44):
        for y in range(20, W, 44):
            d.ellipse((x, y, x + 5, y + 5), fill=tuple(int(v * 0.9) for v in bg))
    card = Image.new('RGBA', (740, 790), (255, 255, 255, 255))
    card.paste(square(s['photo'], 690), (25, 25))
    card = card.rotate(-4, expand=True, resample=Image.BICUBIC)
    im.paste(card, ((W - card.width) // 2, W - card.height + 20), card)
    lines = s['head'].split('\n')
    f, size = fit(d, lines, ROUND, W - 110, 116)
    for i, t in enumerate(lines):
        line(d, (W / 2, 24 + i * int(size * 1.08)), t, f, ink, s.get('key'), acc, 'm')
    return im


DRAW = [s0, s1, s2, s3, s4, s5]


def make(s, out, style):
    c = COLORS[s.get('color', 0) % len(COLORS)]
    DRAW[style](s, c).save(out, quality=91)


if __name__ == '__main__':
    a = sys.argv[1:]
    if '--style' in a:
        st = int(a[a.index('--style') + 1])
    elif '--date' in a:
        st = style_of(datetime.date.fromisoformat(a[a.index('--date') + 1]))
    else:
        st = (int(open(LAST).read().split()[0]) + 1) % len(NAMES) if os.path.exists(LAST) else 0
    print('스타일', st, NAMES[st])
    if '--which' not in a:
        os.makedirs(a[1], exist_ok=True)
        for i, s in enumerate(json.load(open(a[0]))):
            s.setdefault('color', i)
            make(s, os.path.join(a[1], s['id'] + '.jpg'), st)
        if '--style' not in a and '--date' not in a:
            open(LAST, 'w').write(f'{st} {NAMES[st]}\n')
