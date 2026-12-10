#!/usr/bin/env python3
"""그린라이트 판정 영상 렌더러 (크레딧 0).
사용법:
  python3 greenlight.py frames story.json out/          # 장면 PNG + timeline.json
  python3 greenlight.py render story.json out/ [--audio narr.mp3] [--bgm bgm.mp3]
story.json 형식은 ../SKILL.md '3. story.json' 참고.
"""
import json, os, sys, subprocess
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
FB = os.environ.get('GL_FONT_B', '/usr/share/fonts/truetype/nanum/NanumSquareRoundB.ttf')
FR = os.environ.get('GL_FONT_R', '/usr/share/fonts/truetype/nanum/NanumSquareRoundR.ttf')
BG = (178, 199, 217); YEL = (254, 229, 0); INK = (25, 25, 25)
LIGHT = {'GREEN': ((34, 170, 90), '그린라이트'), 'RED': ((214, 48, 49), '레드라이트'),
         'YELLOW': ((235, 170, 0), '옐로라이트')}

def F(path, size): return ImageFont.truetype(path, size)

def strip_emoji(t):
    return ''.join(c for c in t if ord(c) < 0x2600 or 0xAC00 <= ord(c) <= 0xD7A3 or 0x3130 <= ord(c) <= 0x318F)

def wrap(d, text, font, maxw):
    lines = []
    for para in text.split('\n'):
        cur = ''
        for ch in para:
            if d.textlength(cur + ch, font=font) > maxw and cur:
                lines.append(cur); cur = ch
            else: cur += ch
        lines.append(cur)
    return lines

def host_img(st, mood, size):
    p = (st.get('host') or {}).get(mood) or (st.get('host') or {}).get('default')
    if p and os.path.exists(p):
        im = Image.open(p).convert('RGBA'); im.thumbnail((size, size)); return im
    im = Image.new('RGBA', (size, size), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((0, 0, size - 1, size - 1), fill=(255, 255, 255, 255), outline=INK, width=6)
    f = F(FB, size // 4); t = '나은'
    d.text((size / 2, size / 2), t, font=f, fill=INK, anchor='mm'); return im

def base(st, upto, hi=None):
    im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im)
    # 머리줄
    d.rectangle((0, 0, W, 150), fill=(166, 188, 208))
    d.text((60, 75), '<', font=F(FB, 56), fill=INK, anchor='lm')
    d.text((W / 2, 75), st.get('them', '소개팅 상대'), font=F(FB, 44), fill=INK, anchor='mm')
    y = 250; fb = F(FR, 58); ft = F(FR, 30); pad = 34; maxw = 680
    boxes = []
    for i, m in enumerate(st['chat'][:upto]):
        lines = wrap(d, strip_emoji(m['text']), fb, maxw); lh = 74
        tw = max(d.textlength(l, font=fb) for l in lines); bw = tw + pad * 2; bh = lh * len(lines) + pad * 2 - 14
        if m['who'] == 'them':
            if i == 0 or st['chat'][i - 1]['who'] != 'them':
                d.rounded_rectangle((30, y, 130, y + 100), 34, fill=(150, 170, 190))
            x0 = 150; col = (255, 255, 255)
        else:
            x0 = W - 40 - bw; col = YEL
        box = (x0, y, x0 + bw, y + bh)
        d.rounded_rectangle(box, 30, fill=col)
        if hi is not None and i == hi:
            d.rounded_rectangle((box[0] - 10, box[1] - 10, box[2] + 10, box[3] + 10), 36, outline=(214, 48, 49), width=10)
        for k, l in enumerate(lines): d.text((x0 + pad, y + pad - 4 + k * lh), l, font=fb, fill=INK)
        if m.get('time'):
            tx = box[0] - 12 if m['who'] == 'me' else box[2] + 12
            d.text((tx, box[3]), m['time'], font=ft, fill=(70, 80, 90), anchor='rd' if m['who'] == 'me' else 'ld')
        boxes.append(box); y = box[3] + 34
    # 아래 표기
    d.text((W / 2, H - 60), st.get('label', '가상 상황'), font=F(FR, 30), fill=(60, 70, 80), anchor='mm')
    d.text((W / 2, H - 105), '@first.meet.kr · 첫 만남 리허설', font=F(FB, 30), fill=(60, 70, 80), anchor='mm')
    return im, d

def panel(im, d, text, st, mood='default', color=(20, 20, 20)):
    top = 1260; d.rounded_rectangle((40, top, W - 40, top + 470), 40, fill=color)
    h = host_img(st, mood, 300).convert('RGBA'); im.paste(h, (70, top + 85), h)
    f = F(FB, 52); lines = wrap(d, text, f, W - 40 - 400 - 40)[:5]
    y = top + 235 - len(lines) * 34
    for l in lines: d.text((400, y), l, font=f, fill=(255, 255, 255)); y += 68

def title_box(d, text, y=170, fill=(20, 20, 20)):
    f = F(FB, 70); lines = wrap(d, text, f, W - 160)
    hh = 90 * len(lines) + 60; d.rounded_rectangle((50, y, W - 50, y + hh), 36, fill=fill)
    for k, l in enumerate(lines): d.text((W / 2, y + 30 + 45 + k * 90), l, font=f, fill=(255, 255, 255), anchor='mm')

def scenes(st):
    n = len(st['chat']); out = []
    # 1 훅: 첫 말풍선 + 큰 질문
    im, d = base(st, 1); title_box(d, st.get('hook', '이거 그린라이트?'), y=900, fill=(214, 48, 49))
    out.append(('hook', im, 2.0))
    for k in range(2, n + 1):
        im, d = base(st, k); out.append((f'chat{k}', im, 1.3))
    im, d = base(st, n); title_box(d, st.get('vote', '그린이면 1, 레드면 2'), y=1300)
    out.append(('vote', im, 2.2))
    for j, p in enumerate(st.get('points', [])):
        im, d = base(st, n, hi=p.get('idx')); panel(im, d, p['text'], st, p.get('mood', 'default'))
        out.append((f'point{j + 1}', im, p.get('sec', 4.5)))
    col, word = LIGHT[st.get('verdict', 'YELLOW').upper()]
    im, d = base(st, n)
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(ov).rectangle((0, 150, W, 1250), fill=(255, 255, 255, 200))
    im = Image.alpha_composite(im.convert('RGBA'), ov).convert('RGB'); d = ImageDraw.Draw(im)
    d.ellipse((W / 2 - 380, 520, W / 2 + 380, 1240), outline=col, width=26)
    d.text((W / 2, 850), word, font=F(FB, 104), fill=col, anchor='mm')
    d.text((W / 2, 990), '판정', font=F(FB, 70), fill=col, anchor='mm')
    panel(im, d, st.get('verdict_line', ''), st, 'verdict')
    out.append(('verdict', im, 3.5))
    im, d = base(st, n); title_box(d, st.get('ask', '여러분 판정은? 1 or 2'), y=760)
    out.append(('ask', im, 2.5))
    return out

def frames(st, od):
    os.makedirs(od, exist_ok=True); tl = []
    for i, (name, im, sec) in enumerate(scenes(st), 1):
        p = os.path.join(od, f'{i:02d}_{name}.png'); im.save(p); tl.append({'file': p, 'sec': sec})
    json.dump(tl, open(os.path.join(od, 'timeline.json'), 'w'), ensure_ascii=False, indent=1)
    return tl

def dur(p):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p]).decode().strip())

def render(st, od, audio=None, bgm=None):
    tl = frames(st, od); total = sum(t['sec'] for t in tl)
    if audio:  # 내레이션 길이에 맞춰 장면 길이를 같은 비율로 늘이거나 줄임(마지막 질문 카드 2.5초는 유지)
        a = dur(audio); fixed = tl[-1]['sec']; scale = max(0.5, (a + 0.3 - fixed) / (total - fixed))
        for t in tl[:-1]: t['sec'] = round(t['sec'] * scale, 3)
        total = sum(t['sec'] for t in tl)
    lst = os.path.join(od, 'list.txt')
    with open(lst, 'w') as f:
        for t in tl: f.write(f"file '{os.path.abspath(t['file'])}'\nduration {t['sec']}\n")
        f.write(f"file '{os.path.abspath(tl[-1]['file'])}'\n")
    out = os.path.join(od, 'greenlight.mp4')
    cmd = ['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', lst]
    if audio: cmd += ['-i', audio]
    if bgm: cmd += ['-stream_loop', '-1', '-i', bgm]
    fc = []; amap = None
    if audio and bgm:
        fc = ['-filter_complex', f'[2:a]volume=0.18,afade=t=out:st={total-2:.2f}:d=2[b];[1:a][b]amix=inputs=2:normalize=0,alimiter=limit=0.95[a]']; amap = '[a]'
    elif audio: amap = '1:a'
    elif bgm: fc = ['-filter_complex', f'[1:a]volume=0.25,afade=t=out:st={total-2:.2f}:d=2[a]']; amap = '[a]'
    cmd += fc + ['-map', '0:v'] + (['-map', amap] if amap else [])
    cmd += ['-t', f'{total:.2f}', '-r', '30', '-pix_fmt', 'yuv420p', '-c:v', 'libx264', '-crf', '20', '-c:a', 'aac', '-movflags', '+faststart', out]
    subprocess.run(cmd, check=True); print(out, f'{total:.1f}s')

if __name__ == '__main__':
    if len(sys.argv) < 4: print(__doc__); sys.exit(1)
    st = json.load(open(sys.argv[2])); od = sys.argv[3]; args = sys.argv[4:]
    g = lambda k: args[args.index(k) + 1] if k in args else None
    if sys.argv[1] == 'frames': frames(st, od)
    else: render(st, od, g('--audio'), g('--bgm'))
