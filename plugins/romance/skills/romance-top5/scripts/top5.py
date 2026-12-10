# 연애 TOP5 랭킹 렌더러 (PIL 프레임 → ffmpeg). 사용: python3 top5.py spec.json outdir [--thumb]
import json, sys, os, math, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
FD = os.environ.get('TOP5_FONTS', os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../../../guide/fonts/'))
INK = (33, 28, 23); BRICK = (200, 69, 45); CREAM = (246, 241, 231); YEL = (255, 214, 64)
def F(name, size): return ImageFont.truetype(FD + name, size)
XB = lambda s: F('WantedSans-ExtraBlack.ttf', s)
MD = lambda s: F('WantedSans-Medium.ttf', s)
BH = lambda s: F('BlackHanSans.ttf', s)

spec = json.load(open(sys.argv[1])); OUT = sys.argv[2]; os.makedirs(OUT, exist_ok=True)
BASE = os.path.dirname(os.path.abspath(sys.argv[1]))
_cache = {}
def photo(name, focus_y=0.5):
    if name not in _cache:
        im = Image.open(os.path.join(BASE, name)).convert('RGB')
        s = max(W * 1.12 / im.width, H * 1.12 / im.height)
        im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
        _cache[name] = im
    return _cache[name]

def kenburns(name, p, focus_y=0.5, zoom_in=True, dark=0.38):
    g = spec.get('grad', 1.0)  # 그림체(밝은 일러스트)는 0.5 정도로 낮춘다
    im = photo(name)
    z = 1.0 + 0.10 * (p if zoom_in else 1 - p)
    sw = im.width / z; sh = sw * H / W
    if sh > im.height: sh = im.height; sw = sh * W / H
    cx = im.width / 2 + (p - 0.5) * 30
    cy = focus_y * im.height
    x0 = max(0, min(im.width - sw, cx - sw / 2)); y0 = max(0, min(im.height - sh, cy - sh / 2))
    fr = im.crop((int(x0), int(y0), int(x0 + sw), int(y0 + sh))).resize((W, H), Image.BILINEAR)
    # darken + top/bottom gradient for legibility
    ov = Image.new('L', (1, H))
    for y in range(H):
        t = y / H
        a = dark + g * (0.35 * max(0, (0.40 - t) / 0.40) + 0.45 * max(0, (t - 0.62) / 0.38))
        ov.putpixel((0, y), int(255 * min(0.92, a)))
    ov = ov.resize((W, H))
    return Image.composite(Image.new('RGB', (W, H), (12, 10, 8)), fr, ov)

def tsize(d, txt, font):
    b = d.multiline_textbbox((0, 0), txt, font=font, spacing=int(font.size * 0.18)); return b[2] - b[0], b[3] - b[1]

def fit(d, txt, fontf, maxw, start, minsize=30):
    s = start
    while s > minsize and tsize(d, txt, fontf(s))[0] > maxw: s -= 2
    return fontf(s)

def card(img, box, fill=(255, 255, 255), r=36, border=6, shadow=12):
    d = ImageDraw.Draw(img)
    x0, y0, x1, y1 = box
    d.rounded_rectangle((x0 + shadow, y0 + shadow, x1 + shadow, y1 + shadow), r, fill=INK)
    d.rounded_rectangle(box, r, fill=fill, outline=INK, width=border)

def rich_center(d, y, parts, font, cx=W // 2):
    """parts: [(text,color)] on one line, centered"""
    tw = sum(d.textlength(t, font=font) for t, _ in parts); x = cx - tw / 2
    for t, c in parts:
        d.text((x, y), t, font=font, fill=c); x += d.textlength(t, font=font)

def ease(t): t = max(0, min(1, t)); return 1 - (1 - t) ** 3

def pop_layer(base, layer, p):
    """scale-in + fade the RGBA layer (full canvas) around its bbox center"""
    if p >= 1: base.alpha_composite(layer); return
    if p <= 0: return
    bb = layer.getbbox()
    if not bb: return
    e = ease(p); s = 0.82 + 0.18 * e
    sub = layer.crop(bb); nw, nh = max(1, int(sub.width * s)), max(1, int(sub.height * s))
    sub = sub.resize((nw, nh), Image.BILINEAR)
    a = sub.getchannel('A').point(lambda v: int(v * e)); sub.putalpha(a)
    cx, cy = (bb[0] + bb[2]) / 2, (bb[1] + bb[3]) / 2
    base.alpha_composite(sub, (int(cx - nw / 2), int(cy - nh / 2)))

def layer(): return Image.new('RGBA', (W, H), (0, 0, 0, 0))

def series_pill(img, text):
    d = ImageDraw.Draw(img); f = XB(40)
    tw = d.textlength(text, font=f); x0 = (W - tw) / 2 - 34
    d.rounded_rectangle((x0, 262, x0 + tw + 68, 330), 34, fill=INK)
    d.text((x0 + 34, 270), text, font=f, fill=YEL)

def bubble(L, y, text, side, color=(255, 255, 255), size=54):
    d = ImageDraw.Draw(L); f = fit(d, text, XB, 760, size)
    tw, th = tsize(d, text, f); pw, ph = 44, 30
    bw, bh = tw + pw * 2, th + ph * 2 + 10
    x0 = 90 if side == 'L' else W - 90 - bw
    d.rounded_rectangle((x0 + 8, y + 8, x0 + bw + 8, y + bh + 8), 40, fill=INK)
    d.rounded_rectangle((x0, y, x0 + bw, y + bh), 40, fill=color, outline=INK, width=5)
    d.multiline_text((x0 + pw, y + ph), text, font=f, fill=INK, spacing=int(f.size * 0.18))
    return y + bh

def who_tag(L, y, text, side):
    d = ImageDraw.Draw(L); f = XB(34); tw = d.textlength(text, font=f)
    x0 = 96 if side == 'L' else W - 96 - tw
    d.text((x0, y), text, font=f, fill=(255, 255, 255), stroke_width=4, stroke_fill=INK)
    return y + 48

def render_frame(t):
    seg = next(s for s in spec['segments'] if s['start'] <= t < s['end']) if t < spec['segments'][-1]['end'] else spec['segments'][-1]
    p = (t - seg['start']) / (seg['end'] - seg['start']); lt = t - seg['start']
    img = kenburns(seg['photo'], p, seg.get('focus_y', 0.5), seg.get('zoom_in', True), seg.get('dark', spec.get('dark_default', 0.38))).convert('RGBA')
    k = seg['kind']
    if k == 'hook':
        L = layer(); card(L, (60, 350, 1020, 620), fill=CREAM)
        d = ImageDraw.Draw(L)
        rich_center(d, 375, [('이거 하면', INK)], XB(100))
        rich_center(d, 492, [('애프터 ', INK), ('없음', BRICK)], XB(100))
        pop_layer(img, L, lt / 0.18 if t > 0.05 else 1)   # first frame already full (no blank start)
        if lt >= seg['t2'] - seg['start']:
            L2 = layer(); d2 = ImageDraw.Draw(L2)
            card(L2, (110, 700, 970, 1010), fill=YEL)
            rich_center(d2, 725, [('소개팅 별로인 사람', INK)], XB(66))
            rich_center(d2, 815, [('TOP 5', BRICK)], BH(170))
            pop_layer(img, L2, (lt - (seg['t2'] - seg['start'])) / 0.18)
    elif k == 'rank':
        series_pill(img, '소개팅 별로인 사람 TOP5')
        L = layer(); card(L, (60, 360, 1020, 620)); d = ImageDraw.Draw(L)
        d.text((92, 372), str(seg['rank']), font=BH(230), fill=BRICK)
        d.text((92 + d.textlength(str(seg['rank']), font=BH(230)) + 4, 520), '위', font=BH(70), fill=BRICK)
        ff = fit(d, seg['title'], XB, 640, 74)
        tw, th = tsize(d, seg['title'], ff)
        d.multiline_text((330, 490 - th / 2 - 6), seg['title'], font=ff, fill=INK, spacing=int(ff.size * 0.18))
        pop_layer(img, L, lt / 0.16)
        y = seg.get('bubble_y', 1010)  # 그림에서 얼굴을 가리면 장면별로 내린다
        for i, b in enumerate(seg['bubbles']):
            bt = spec.get('bubble_t0', 0.55) + i * spec.get('bubble_gap', 0.75)
            if lt >= bt:
                Lb = layer(); yy = who_tag(Lb, y, b['who'], b['side'])
                yend = bubble(Lb, yy, b['text'], b['side'], (255, 255, 255) if b['side'] == 'L' else (255, 236, 160))
                pop_layer(img, Lb, (lt - bt) / 0.15)
            else:
                Lb = layer(); yy = who_tag(Lb, y, b['who'], b['side']); yend = bubble(Lb, yy, b['text'], b['side'])
            y = yend + 34
        dd = ImageDraw.Draw(img)
        dd.text((W - 60 - dd.textlength('예시 상황', font=MD(30)), 1640), '예시 상황', font=MD(30), fill=(235, 230, 220))
    elif k == 'tease':
        series_pill(img, '소개팅 별로인 사람 TOP5')
        L = layer(); card(L, (60, 360, 1020, 620), fill=INK); d = ImageDraw.Draw(L)
        rich_center(d, 380, [('대망의 ', (255, 255, 255)), ('1위', YEL), ('는...', (255, 255, 255))], XB(104))
        rich_center(d, 512, [('진짜 다들 공감함', CREAM)], XB(64)) if lt >= seg['t2'] - seg['start'] else None
        pop_layer(img, L, lt / 0.16)
        # pulsing question mark
        q = layer(); dq = ImageDraw.Draw(q); s = 1 + 0.06 * math.sin(lt * 9)
        qs, qy = seg.get('q_size', 380), seg.get('q_y', 820)
        f = BH(int(qs * s)); tw = dq.textlength('?', font=f)
        dq.text(((W - tw) / 2, qy - (s - 1) * qs / 1.9), '?', font=f, fill=YEL, stroke_width=10, stroke_fill=INK)
        img.alpha_composite(q)
    elif k == 'cta':
        L = layer(); card(L, (60, 350, 1020, 620), fill=CREAM); d = ImageDraw.Draw(L)
        rich_center(d, 372, [('너는 ', INK), ('몇 위', BRICK), (' 당해 봤어?', INK)], fit(d, '너는 몇 위 당해 봤어?', XB, 860, 92))
        rich_center(d, 500, [('댓글로 순위만 적어 줘', INK)], XB(64))
        pop_layer(img, L, lt / 0.16)
        # recap list
        R = layer(); card(R, (110, 700, 970, 1330)); dr = ImageDraw.Draw(R)
        for i, (n, txt) in enumerate(spec['recap']):
            yy = 730 + i * 118
            dr.text((150, yy), f'{n}위', font=BH(72), fill=BRICK)
            dr.text((300, yy + 10), txt, font=fit(dr, txt, XB, 640, 58), fill=INK)
        pop_layer(img, R, (lt - 0.35) / 0.18)
        if lt >= 1.1:
            P = layer(); dp = ImageDraw.Draw(P); f = XB(50); txt = '소개팅 앞둔 친구한테 보내기'
            tw = dp.textlength(txt, font=f); x0 = (W - tw) / 2 - 40
            dp.rounded_rectangle((x0 + 8, 1418, x0 + tw + 88, 1520), 51, fill=INK)
            dp.rounded_rectangle((x0, 1410, x0 + tw + 80, 1512), 51, fill=YEL, outline=INK, width=5)
            dp.text((x0 + 40, 1430), txt, font=f, fill=INK)
            pop_layer(img, P, (lt - 1.1) / 0.18)
    d = ImageDraw.Draw(img)
    d.text((60, 1700), '@first.meet.kr', font=XB(36), fill=(255, 255, 255), stroke_width=3, stroke_fill=INK)
    # loop: last 0.4s crossfade back to the opening frame
    tot = spec['segments'][-1]['end']
    if t > tot - 0.4 and spec.get('loop_frame'):
        a = (t - (tot - 0.4)) / 0.4
        img = Image.blend(img.convert('RGB'), Image.open(spec['loop_frame']).convert('RGB'), ease(a)).convert('RGBA')
    return img.convert('RGB')

if __name__ == '__main__':
    if '--frames' in sys.argv:
        for t in [float(x) for x in sys.argv[sys.argv.index('--frames') + 1].split(',')]:
            render_frame(t).save(f'{OUT}/f_{t:05.2f}.jpg', quality=88)
        sys.exit()
    tot = spec['segments'][-1]['end']; n = int(round(tot * FPS))
    if spec.get('loop_frame') is None:
        render_frame(0.0).save(f'{OUT}/loop0.png'); spec['loop_frame'] = f'{OUT}/loop0.png'
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-pix_fmt', 'yuv420p', f'{OUT}/video.mp4'], stdin=subprocess.PIPE)
    for i in range(n):
        p.stdin.write(render_frame(i / FPS).tobytes())
    p.stdin.close(); p.wait(); print('frames', n)
