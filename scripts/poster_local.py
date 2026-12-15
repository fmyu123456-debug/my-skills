"""캔바 없이 만드는 대표 포스터 (2026-12-15 캔바 승인 스타일 그대로, 원본 사진 픽셀 유지).

스타일: 1080 정사각 사진 꽉 + 아래 어두운 그라데이션 + 작은 자간 넓은 키커
        + 굵은 흰 2줄 제목(원티드산스 ExtraBlack) + 얇은 금색 선 + 작은 부제.
세로 사진(3:4)은 focus(0~1, 기본 0.35)로 위아래 위치를 정한다.

사용: python3 scripts/poster_local.py spec.json OUTDIR
spec = [{"id","input"|"photo","kicker","head"(\n 줄바꿈),"sub","focus"?}]
"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

F = os.path.join(os.path.dirname(__file__), '..', 'guide', 'fonts')
TITLE = os.path.join(F, 'WantedSans-ExtraBlack.ttf')
BODY = os.path.join(F, 'WantedSans-Medium.ttf')
GOLD = (214, 178, 108)
W = 1080


def cover(im, focus=0.35):
    w, h = im.size
    s = W / min(w, h)
    im = im.resize((round(w * s), round(h * s)), Image.LANCZOS)
    w, h = im.size
    x = (w - W) // 2
    y = int((h - W) * focus)
    return im.crop((x, y, x + W, y + W))


def gradient(im, start=0.40, alpha=0.93):
    g = Image.new('L', (1, W))
    for y in range(W):
        t = max(0.0, (y / W - start) / (1 - start))
        g.putpixel((0, y), int(255 * alpha * (t ** 0.75 if t < 1 else 1)))
    g = g.resize((W, W))
    dark = Image.new('RGB', (W, W), (12, 10, 9))
    return Image.composite(dark, im, g)


def spaced(d, xy, text, font, fill, track):
    x, y = xy
    for ch in text:
        d.text((x, y), ch, font=font, fill=fill)
        x += d.textlength(ch, font=font) + track


def make(spec, out):
    im = Image.open(spec.get('input') or spec['photo']).convert('RGB')
    im = cover(im, spec.get('focus', 0.35))
    im = gradient(im, spec.get("grad", 0.40))
    d = ImageDraw.Draw(im)
    lines = spec['head'].split('\n')
    size = 104
    while True:
        tf = ImageFont.truetype(TITLE, size)
        if max(d.textlength(l, font=tf) for l in lines) <= W - 160 or size <= 64:
            break
        size -= 4
    lh = int(size * 1.2)
    sub_f = ImageFont.truetype(BODY, 34)
    kick_f = ImageFont.truetype(BODY, 32)
    x = 80
    y_sub = W - 80 - 34
    y_line = y_sub - 30
    y_title = y_line - 34 - lh * len(lines) + int(size * 0.15)
    y_kick = y_title - 62
    spaced(d, (x, y_kick), spec['kicker'], kick_f, (240, 236, 228), 7)
    for i, l in enumerate(lines):
        d.text((x + 2, y_title + i * lh + 3), l, font=tf, fill=(0, 0, 0))
        d.text((x, y_title + i * lh), l, font=tf, fill=(255, 255, 255))
    d.line((x, y_line, x + 210, y_line), fill=GOLD, width=3)
    d.text((x, y_sub), spec.get('sub', ''), font=sub_f, fill=(232, 228, 220))
    im.save(out, quality=92)


if __name__ == '__main__':
    specs = json.load(open(sys.argv[1]))
    os.makedirs(sys.argv[2], exist_ok=True)
    for s in specs:
        make(s, os.path.join(sys.argv[2], s['id'] + '.jpg'))
        print('OK', s['id'])
