#!/usr/bin/env python3
"""160+ 사주냥이 블로그 썸네일: 연예인 사진 + 그 사람 일간·MBTI 사주냥이 원본 캐릭터를 나란히 (2026-12-15 대표 지시).
캐릭터 원본 = https://160plus.kr/chars/{일간번호}{MBTI}.webp (갑0 을1 병2 정3 무4 기5 경6 신7 임8 계9).
사용: python3 saju_thumb.py spec.json OUTDIR
spec: [{id, photo, char, focus(0~1 세로), name, tag('정화 ESTP'), type('불꽃 같은 ○○'), head('제목\\n둘째줄'), bg(옵션 '#hex,#hex')}]"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont

R = os.path.dirname(os.path.abspath(__file__)) + '/..'
FB = R + '/guide/fonts/WantedSans-ExtraBlack.ttf'
FM = R + '/guide/fonts/WantedSans-Medium.ttf'
W = H = 1080
INK = (34, 24, 48)


def F(p, s): return ImageFont.truetype(p, s)


def hexc(h): h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def cutout(path):
    """흰 배경 캐릭터 → 투명 (가장자리에서 흰색 flood fill)."""
    im = Image.open(path).convert('RGB')
    w, h = im.size
    mask = Image.new('L', (w + 2, h + 2), 0)
    pad = Image.new('RGB', (w + 2, h + 2), (255, 255, 255)); pad.paste(im, (1, 1))
    ImageDraw.floodfill(pad, (0, 0), (255, 0, 255), thresh=40)
    px = pad.load(); mp = mask.load()
    for y in range(h + 2):
        for x in range(w + 2):
            if px[x, y] != (255, 0, 255): mp[x, y] = 255
    mask = mask.crop((1, 1, w + 1, h + 1)).filter(ImageFilter.GaussianBlur(0.8))
    out = im.convert('RGBA'); out.putalpha(mask)
    return out.crop(out.getbbox())


def cover(im, w, h, focus=0.25):
    s = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x = (im.width - w) // 2; y = round((im.height - h) * focus)
    return im.crop((x, y, x + w, y + h))


def rr_mask(w, h, r):
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), r, fill=255); return m


def shadow(canvas, box, r, off=(0, 18), blur=28, alpha=90):
    x0, y0, x1, y1 = box
    sh = Image.new("RGBA", canvas.size, (60, 20, 90, 0))
    ImageDraw.Draw(sh).rounded_rectangle((x0 + off[0], y0 + off[1], x1 + off[0], y1 + off[1]), r, fill=(60, 20, 90, alpha))
    canvas.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur)))


def fit(d, text, font_path, size, maxw, minsize=40):
    while size > minsize:
        f = F(font_path, size)
        if max(d.textlength(t, font=f) for t in text.split('\n')) <= maxw: return f
        size -= 2
    return F(font_path, minsize)


def make(s, out):
    c1, c2 = [hexc(x) for x in s.get('bg', '#F6E9FF,#FFF4E6').split(',')]
    bg = Image.new('RGBA', (W, H))
    g = ImageDraw.Draw(bg)
    for y in range(H):
        t = y / H; g.line([(0, y), (W, y)], fill=tuple(round(c1[i] * (1 - t) + c2[i] * t) for i in range(3)) + (255,))
    # 은은한 점무늬
    dots = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dd = ImageDraw.Draw(dots)
    for yy in range(0, H, 54):
        for xx in range((yy // 54) % 2 * 27, W, 54): dd.ellipse((xx - 3, yy - 3, xx + 3, yy + 3), fill=(255, 255, 255, 150))
    bg.alpha_composite(dots)
    d = ImageDraw.Draw(bg)

    # 사진 카드 (왼쪽)
    px0, py0, pw, ph = 70, 92, 560, 640
    shadow(bg, (px0 - 12, py0 - 12, px0 + pw + 12, py0 + ph + 12), 44)
    d.rounded_rectangle((px0 - 12, py0 - 12, px0 + pw + 12, py0 + ph + 12), 44, fill=(255, 255, 255, 255))
    photo = cover(Image.open(s['photo']).convert('RGB'), pw, ph, s.get('focus', 0.22))
    bg.paste(photo, (px0, py0), rr_mask(pw, ph, 34))
    # 이름표
    fn = F(FB, 40)
    nw = d.textlength(s['name'], font=fn) + 56
    d.rounded_rectangle((px0 + 24, py0 + ph - 84, px0 + 24 + nw, py0 + ph - 24), 30, fill=(255, 255, 255, 240))
    d.text((px0 + 52, py0 + ph - 54), s['name'], font=fn, fill=INK, anchor='lm')

    # 캐릭터 (오른쪽, 카드에 살짝 겹침)
    ch = cutout(s['char'])
    k = 470 / max(ch.width, ch.height)
    ch = ch.resize((round(ch.width * k), round(ch.height * k)), Image.LANCZOS)
    cx = 1080 - 50 - ch.width; cy = 270
    # 캐릭터 뒤 동그란 받침
    halo = Image.new("RGBA", (W, H), (255, 255, 255, 0))
    mx, my, rr = cx + ch.width / 2, cy + ch.height / 2 + 20, max(ch.width, ch.height) * 0.52
    ImageDraw.Draw(halo).ellipse((mx - rr, my - rr, mx + rr, my + rr), fill=(255, 255, 255, 190))
    bg.alpha_composite(halo.filter(ImageFilter.GaussianBlur(24)))
    sh = Image.new("RGBA", (W, H), (70, 30, 100, 0)); sh.paste((70, 30, 100, 70), (cx + 10, cy + 20), ch.split()[-1])
    bg.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
    bg.alpha_composite(ch, (cx, cy))
    # 말풍선 태그 (캐릭터 위)
    ft = F(FB, 34); tg = s['tag'] + ' 냥이'
    tw = d.textlength(tg, font=ft) + 50
    tx1 = 1080 - 48; tx0 = tx1 - tw; ty0 = 150
    d.rounded_rectangle((tx0, ty0, tx1, ty0 + 66), 33, fill=(106, 27, 154, 255))
    d.polygon([(tx0 + tw * 0.55, ty0 + 64), (tx0 + tw * 0.55 + 26, ty0 + 64), (tx0 + tw * 0.55 + 6, ty0 + 92)], fill=(106, 27, 154, 255))
    d.text(((tx0 + tx1) / 2, ty0 + 33), tg, font=ft, fill=(255, 255, 255), anchor='mm')
    if s.get('type'):
        fy = F(FM, 28)
        d.text(((tx0 + tx1) / 2, ty0 - 28), s['type'], font=fy, fill=(106, 27, 154), anchor='mm')
    # 반짝이
    for (x, y, r) in [(660, 120, 16), (1010, 760, 12), (40, 60, 12), (720, 700, 10)]:
        d.polygon([(x, y - r * 2), (x + r * 0.5, y - r * 0.5), (x + r * 2, y), (x + r * 0.5, y + r * 0.5), (x, y + r * 2), (x - r * 0.5, y + r * 0.5), (x - r * 2, y), (x - r * 0.5, y - r * 0.5)], fill=(245, 195, 59))

    # 아래 제목 띠
    band_y = 790
    d.rounded_rectangle((40, band_y, W - 40, H - 40), 40, fill=(255, 255, 255, 235))
    head = s['head'].replace('\\n', '\n')
    fh = fit(d, head, FB, 64, W - 160)
    lines = head.split('\n'); lh = fh.size + 14
    y = band_y + (H - 40 - band_y) / 2 - lh * len(lines) / 2 + lh / 2
    for i, t in enumerate(lines):
        d.text((W / 2, y + i * lh), t, font=fh, fill=(106, 27, 154) if i == len(lines) - 1 and len(lines) > 1 else INK, anchor='mm')
    bg.convert('RGB').save(out, quality=92)
    return out


if __name__ == '__main__':
    spec = json.load(open(sys.argv[1])); od = sys.argv[2]; os.makedirs(od, exist_ok=True)
    for s in spec: print(make(s, f"{od}/{s['id']}.jpg"))
