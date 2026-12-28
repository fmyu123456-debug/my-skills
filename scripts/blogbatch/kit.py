#!/usr/bin/env python3
"""몬스터파크 대량 글 도구: 배너·장면 카드·정보 카드·포스터 + DSL → batch_page spec."""
import json, os, re, subprocess, sys, textwrap
from PIL import Image, ImageDraw, ImageFont, ImageFilter

S = os.environ.get('MP_S', '/tmp/claude-0/s/240744173653/scratchpad')
R = '/home/user/my-skills'
FD = R + '/guide/fonts/'
OUT = S + '/mpk/gen'
os.makedirs(OUT, exist_ok=True)
INK = (33, 28, 23)
TH = {'괴담': ((24, 22, 38), (190, 160, 255), (255, 255, 255)), '도감': ((207, 227, 184), (46, 125, 50), INK),
      '이모저모': ((245, 195, 59), (200, 69, 45), INK), '클래스': ((255, 215, 207), (229, 57, 53), INK),
      '겨울': ((214, 234, 248), (21, 101, 192), INK)}


def F(n, s):
    return ImageFont.truetype(FD + n, s)


def wrap(d, txt, font, w):
    txt = txt.replace('·', '/')
    out = []
    for para in txt.split('\n'):
        line = ''
        for ch in para:
            if d.textlength(line + ch, font=font) > w and line:
                # 단어 중간 줄바꿈 줄이기: 마지막 공백에서 끊기
                if ' ' in line:
                    a, b = line.rsplit(' ', 1); out.append(a); line = b + ch
                else:
                    out.append(line); line = ch
            else:
                line += ch
        out.append(line)
    return out


def card_box(d, xy, fill, r=36, sh=10):
    x0, y0, x1, y1 = xy
    d.rounded_rectangle((x0 + sh, y0 + sh, x1 + sh, y1 + sh), r, fill=INK)
    d.rounded_rectangle(xy, r, fill=fill, outline=INK, width=6)


def banner(series, name):
    # 2026-12-15 대표 지시: 드라이브 원본 머리말 배너를 그대로 쓴다
    _o = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../guide/assets/mp-originals', 'banner_%s.png' % ('클래스' if series in ('클래스', '겨울') else series))
    if os.path.exists(_o): return os.path.abspath(_o)
    p = f'{OUT}/banner_{name}.png'
    if os.path.exists(p): return p
    bg, acc, fg = TH[series]
    im = Image.new('RGB', (1080, 300), bg); d = ImageDraw.Draw(im)
    card_box(d, (40, 40, 1030, 250), (255, 253, 248) if series != '괴담' else (40, 36, 60))
    t = {'괴담': '포켓몬 괴담', '도감': '포켓몬 도감 TMI', '이모저모': '포켓몬 이모저모', '클래스': '부산 원데이클래스', '겨울': '크리스마스 특집'}[series]
    f = F('BlackHanSans.ttf', 96)
    d.text((535, 128), t, font=f, fill=acc if series != '괴담' else (220, 200, 255), anchor='mm')
    d.text((535, 212), 'MONSTER PARK / 부산 양정', font=F('Jua.ttf', 34), fill=(120, 110, 100) if series != '괴담' else (170, 160, 200), anchor='mm')
    im.save(p); return p


def art(i):
    if isinstance(i, str) and '_' in i:  # 2026-12-15: 같은 포켓몬 카드가 반복될 때 그림체를 바꾼다 (home·도트 등)
        return f'{S}/artv/{i}.png'
    return f'{S}/mp/art{i}.png' if os.path.exists(f'{S}/mp/art{i}.png') else f'{S}/mpk/art/art{i}.png'


def safe(t):  # 2026-12-22: 카드 글꼴에 없는 글자(→ ①②③)는 네모로 깨져서 바꾼다
    t = t.replace(' · ', ' / ')
    for a, b in (('→', '>'), ('①', '1) '), ('②', '2) '), ('③', '3) '), ('℃', '도'), ('·', ', ')): t = t.replace(a, b)
    return t.replace(')  ', ') ')


def scene(name, pid, chip, text, series='괴담', art2=None):
    """공식 아트워크 + 위 칩 + 아래 글 상자 (1080x1080)."""
    chip, text = safe(chip), safe(text)
    p = f'{OUT}/{name}.jpg'
    bg, acc, fg = TH[series]
    im = Image.new('RGB', (1080, 1080), bg); d = ImageDraw.Draw(im)
    if series == '괴담':  # 어두운 안개
        for r in range(520, 0, -20):
            c = tuple(min(255, int(v + (520 - r) * 0.06)) for v in bg)
            d.ellipse((540 - r, 420 - r, 540 + r, 420 + r), fill=c)
    ids = [pid] + ([art2] if art2 else [])
    for k, i in enumerate(ids):
        a = Image.open(art(i)).convert('RGBA'); a = a.crop(a.getchannel('A').getbbox() or (0, 0) + a.size)
        lim = 560 if not art2 else 440
        if max(a.size) < lim * 0.7:  # 작은 도트 그림은 계단 그대로 키운다
            sc = lim * 0.9 / max(a.size); a = a.resize((round(a.width * sc), round(a.height * sc)), Image.NEAREST)
        a.thumbnail((lim, lim))
        if series == '괴담':
            sh = Image.new('RGBA', a.size, (0, 0, 0, 0)); sh.putalpha(a.getchannel('A').filter(ImageFilter.GaussianBlur(18)).point(lambda v: v * 0.8))
            glow = Image.new('RGBA', a.size, (150, 120, 255, 0)); glow.putalpha(sh.getchannel('A'))
            x = (1080 - a.width) // 2 if not art2 else (60 + k * 520)
            im.paste(glow, (x, 170), glow)
        x = (1080 - a.width) // 2 if not art2 else (60 + k * 520)
        im.paste(a, (x, 150 + (560 - a.height) // 2 if not art2 else 210), a)
    f = F('BlackHanSans.ttf', 46)
    w = d.textlength(chip, font=f) + 70
    d.rounded_rectangle(((1080 - w) / 2, 50, (1080 + w) / 2, 128), 40, fill=acc if series != '괴담' else (220, 200, 255))
    d.text((540, 89), chip, font=f, fill=(255, 255, 255) if series != '괴담' else (24, 22, 38), anchor='mm')
    fb = F('Jua.ttf', 50)
    lines = wrap(d, text, fb, 900)[:3]
    h = 60 * len(lines) + 70
    y0 = 1040 - h
    card_box(d, (50, y0, 1020, 1030), (255, 253, 248), sh=8)
    for i, ln in enumerate(lines):
        d.text((535, y0 + 38 + 30 + i * 60), ln, font=fb, fill=INK, anchor='mm')
    im.save(p, quality=90); return p


def info(name, title, rows, series='클래스', note=''):
    """정보 카드: 제목 + '이름표 | 값' 줄들."""
    title, note = safe(title), safe(note); rows = [(safe(k), safe(v)) for k, v in rows]
    p = f'{OUT}/{name}.jpg'
    bg, acc, fg = TH[series]
    im = Image.new('RGB', (1080, 1080), bg); d = ImageDraw.Draw(im)
    card_box(d, (50, 50, 1020, 1000), (255, 253, 248))
    ft = F('BlackHanSans.ttf', 72)
    tl = wrap(d, title, ft, 860)
    y = 120
    for ln in tl:
        d.text((535, y), ln, font=ft, fill=acc, anchor='mm'); y += 86
    y += 20
    fk, fv = F('BlackHanSans.ttf', 44), F('Jua.ttf', 44)
    n = len(rows); step = min(110, (900 - y - (60 if note else 0)) // max(1, n))
    for k, v in rows:
        d.rounded_rectangle((100, y, 970, y + step - 16), 22, fill=(246, 241, 231))
        d.text((130, y + (step - 16) / 2), k, font=fk, fill=INK, anchor='lm')
        fv2 = fv; z = 44
        while d.textlength(v, font=fv2) > 800 - d.textlength(k, font=fk) and z > 26: z -= 2; fv2 = F('Jua.ttf', z)
        d.text((950, y + (step - 16) / 2), v, font=fv2, fill=(70, 62, 55), anchor='rm')
        y += step
    if note:
        d.text((535, 950), note.replace('·', '/'), font=F('Jua.ttf', 32), fill=(120, 110, 100), anchor='mm')
    im.save(p, quality=90); return p


def photo_card(name, src, chip, series='클래스', label=''):
    """실물 사진 + 칩 글씨 (사진 위 정보 한 줄)."""
    p = f'{OUT}/{name}.jpg'
    bg, acc, fg = TH[series]
    ph = Image.open(src).convert('RGB')
    im = Image.new('RGB', (1080, 1080), bg); d = ImageDraw.Draw(im)
    ph.thumbnail((940, 800))
    x = (1080 - ph.width) // 2; y = 150 + (800 - ph.height) // 2
    d.rounded_rectangle((x + 10, y + 10, x + ph.width + 10, y + ph.height + 10), 30, fill=INK)
    im.paste(ph, (x, y))
    f = F('BlackHanSans.ttf', 54); w = d.textlength(chip, font=f) + 80
    d.rounded_rectangle(((1080 - w) / 2, 40, (1080 + w) / 2, 125), 44, fill=acc)
    d.text((540, 83), chip, font=f, fill=(255, 255, 255), anchor='mm')
    if label:
        d.text((540, 1035), label.replace('·', '/'), font=F('Jua.ttf', 34), fill=INK, anchor='mm')
    im.save(p, quality=90); return p


def poster(name, **spec):
    # 2026-12-15 대표 지시: 대표 썸네일은 캔바로 만든 것(사진 꽉 채움 + 아래 굵은 글씨)을 쓴다
    _cv = f'{S}/cv/out/{name}.jpg'
    if os.path.exists(_cv): return _cv
    p = f'{OUT}/poster_{name}.jpg'
    spec.setdefault('foot', 'MONSTER PARK / 부산 양정')
    if 'photo' in spec and spec['photo'].endswith('.png'):
        j = f'{OUT}/_ph_{name}.jpg'; im = Image.open(spec['photo']).convert('RGBA')
        bgc = Image.new('RGBA', im.size, (255, 255, 255, 255)); bgc.alpha_composite(im); bgc.convert('RGB').save(j); spec['photo'] = j
    sys.path.insert(0, R + '/scripts'); import batch_page

    def fix(x, n):
        x = os.path.abspath(x)
        if '얼굴' in os.path.basename(x) or x.endswith('.png'):
            j = f'{OUT}/_pb_{name}_{n}.jpg'
            if x.endswith('.png'):
                im = Image.open(x).convert('RGBA'); bgc = Image.new('RGBA', im.size, (255, 255, 255, 255)); bgc.alpha_composite(im); bgc.convert('RGB').save(j); x = j
            if '얼굴' in os.path.basename(x) or '얼굴' in name:
                batch_page.prep_img(x, j, autoblur=True); x = j
            else:
                pass
        return x
    if 'photo' in spec: spec['photo'] = fix(spec['photo'], 0)
    if 'photos' in spec: spec['photos'] = [fix(x, i + 1) for i, x in enumerate(spec['photos'])]
    spec['out'] = p
    sp = f'{OUT}/_spec_{name}.json'; json.dump(spec, open(sp, 'w'), ensure_ascii=False)
    subprocess.run(['node', R + '/scripts/poster_sticker.js', sp], check=True, cwd=R, stdout=subprocess.DEVNULL)
    return p


def artjpg(i, dark=False, bg=None):
    p = f'{OUT}/_art{i}.jpg'
    a = Image.open(art(i)).convert('RGBA')
    c = bg or ((24, 22, 38) if dark else (255, 255, 255))
    im = Image.new('RGBA', (900, 560), c + (255,))
    if dark:
        d = ImageDraw.Draw(im)
        for r in range(420, 0, -15):
            d.ellipse((450 - r * 1.3, 280 - r, 450 + r * 1.3, 280 + r), fill=tuple(min(255, int(v + (420 - r) * 0.12)) for v in c) + (255,))
    a.thumbnail((520, 520))
    im.alpha_composite(a, ((900 - a.width) // 2, (560 - a.height) // 2))
    im.convert('RGB').save(p, quality=92); return p


def adcard():
    # 2026-12-15 대표 지시: 마무리 카드는 대표 원본 11종 포스터(1215)
    _o = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../guide/assets/mp-originals/poster_11종_1215.png'))
    if os.path.exists(_o): return _o
    p = f'{OUT}/ad_11.jpg'
    im = Image.new('RGB', (1080, 1350), (255, 215, 207)); d = ImageDraw.Draw(im)
    card_box(d, (50, 50, 1020, 1290), (255, 253, 248))
    d.text((535, 140), '몬스터파크 수업 11종', font=F('BlackHanSans.ttf', 84), fill=(229, 57, 53), anchor='mm')
    d.text((535, 215), '부산 부산진구 양정 / 양정역 9번 출구 도보 4분', font=F('Jua.ttf', 36), fill=(110, 100, 90), anchor='mm')
    sec = [('크리스마스 특집 4종 (12/15 ~ 1/15)', [('연말 한정 클래스', '60,000원'), ('이브이 스노우돔', '30,000원'), ('팽도리 스노우돔', '40,000원'), ('포켓몬 리스', '40,000원')]),
           ('정규 수업 7종', [('이상해씨 화분', '60,000원'), ('메타몽 섬', '50,000원'), ('포켓몬 테라리움', '40,000원'), ('포켓몬카드 압화', '70,000원'),
                          ('나만의 포켓몬 카드', '30,000원'), ('이끼만보 (성인/청소년)', '45,000원'), ('피카츄 무드등 (성인/청소년)', '50,000원')])]
    y = 280; fk, fv = F('Jua.ttf', 42), F('BlackHanSans.ttf', 42)
    for h, rows in sec:
        d.rounded_rectangle((100, y, 970, y + 64), 32, fill=INK)
        d.text((535, y + 32), h, font=F('BlackHanSans.ttf', 38), fill=(255, 255, 255), anchor='mm'); y += 84
        for k, v in rows:
            d.text((130, y + 30), k, font=fk, fill=INK, anchor='lm'); d.text((950, y + 30), v, font=fv, fill=(229, 57, 53), anchor='rm'); y += 66
        y += 14
    d.text((535, 1240), '예약 naver.me/G4wvUDGW / 인스타 monster.park_', font=F('Jua.ttf', 36), fill=(110, 100, 90), anchor='mm')
    im.save(p, quality=90); return p


def adcard7():
    """1월 15일 뒤에도 쓰는 정규 7종 마무리 카드 (2026-12-28)."""
    p = f'{OUT}/ad_7.jpg'
    im = Image.new('RGB', (1080, 1080), (255, 215, 207)); d = ImageDraw.Draw(im)
    card_box(d, (50, 50, 1020, 1020), (255, 253, 248))
    d.text((535, 140), '몬스터파크 정규 수업 7종', font=F('BlackHanSans.ttf', 78), fill=(229, 57, 53), anchor='mm')
    d.text((535, 215), '부산 부산진구 양정 / 양정역 9번 출구 도보 4분', font=F('Jua.ttf', 36), fill=(110, 100, 90), anchor='mm')
    y = 285
    for k, v in [('나만의 포켓몬 카드', '30,000원'), ('포켓몬 테라리움', '40,000원'), ('이끼만보 (성인/청소년)', '45,000원'), ('메타몽 섬', '50,000원'),
                 ('피카츄 무드등 (성인/청소년)', '50,000원'), ('이상해씨 화분', '60,000원'), ('포켓몬카드 압화', '70,000원')]:
        d.rounded_rectangle((100, y, 970, y + 76), 24, fill=(255, 240, 234))
        d.text((130, y + 38), k, font=F('Jua.ttf', 42), fill=INK, anchor='lm'); d.text((940, y + 38), v, font=F('BlackHanSans.ttf', 42), fill=(229, 57, 53), anchor='rm'); y += 90
    d.text((535, 965), '예약 naver.me/G4wvUDGW / 인스타 monster.park_', font=F('Jua.ttf', 36), fill=(110, 100, 90), anchor='mm')
    im.save(p, quality=92); return p
