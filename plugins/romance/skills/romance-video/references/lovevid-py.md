# lovevid.py 전체 코드 (romance-video 6절에서 옮김)

프로젝트 zip '연애영상_프로젝트.zip'에 들어 있다. 없으면 아래 내용을 그대로 lovevid.py로 저장한다(1편과 똑같이 재현되는 것 확인함).

- 명령: `prompts` / `contact` / `voice` / `test` / `render` (쓰는 순서는 SKILL.md 단계 표 참고)
- 2026-12-02 반영 완료: CHAR에 "N"(나은 설명) 추가 → 프롬프트에 {N}으로 쓴다. 모든 컷 medias에 기존 시트(68d4c7fa-…)와 나은 시트(f4cbcbfd-17ea-4721-afdf-f47a745188c6)를 함께 넣는다. 나머지 코드는 1편 그대로.
- 2026-12-02 반영 완료: `voice`가 TEMPO를 자동 계산해 초당 약 5.8 한글 음절(TARGET_SPS)이 되게 맞추고, 결과 속도(syl/sec)를 출력한다(0.8~2.0 범위로 제한). 편마다 직접 정하려면 story.json에 "tempo": 1.25 처럼 넣는다.

```python
#!/usr/bin/env python3
# 연애 영상 제작 도구: prompts / contact / voice / test / render
import sys, os, re, json, subprocess
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
REF_SHEET = "68d4c7fa-b6bf-414a-888c-701e8cdd070b"
NAEUN_SHEET = "f4cbcbfd-17ea-4721-afdf-f47a745188c6"  # 나은 캐릭터 시트 (2026-11-30)
CHAR = {"A": "the black-haired man in the black knit sweater (narrator)",
        "B": "the woman with long wavy chestnut-brown hair in the cream cardigan",
        "C": "the man with ash-brown two-block hair, round glasses and navy checked shirt",
        "N": ("Naeun, a 29-year-old office worker woman with a black bob haircut, a red hairpin on the right side, "
              "ivory knit sweater, beige pants and a small red mini bag, usually with a deadpan straight face")}
SUF_CHAR = (" Use the reference sheet ONLY for character design and art style; do not copy its lineup pose "
            "and do not add anyone not described. Dynamic pose, closer framing, cozy detailed background, no text.")
SUF_OBJ = " Same chibi webtoon art style as the reference sheet. No people, no text."
W, H, FPS = 1080, 1920, 30
STEP = 1.1
GAP, TEMPO = 0.14, 1.2
TARGET_SPS = 5.8  # 내레이션 목표 속도: 초당 한글 음절 (5.5~6.0). story.json의 "tempo"가 있으면 그 값을 그대로 쓴다
def fontp(name):
    for d in ['/root/.fonts', os.path.expanduser('~/.fonts'), HERE, '/usr/share/fonts']:
        p = os.path.join(d, name)
        if os.path.exists(p): return p
    return '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
FB, FM = fontp('Pretendard-Bold.otf'), fontp('Pretendard-Medium.otf')
def font(p, s): return ImageFont.truetype(p, s)
def load(path):
    s = json.load(open(path))
    for l in s['lines']:
        for k, v in CHAR.items(): l['p'] = l['p'].replace('{' + k + '}', v)
    return s
def cmd_prompts(sp):
    s = load(sp); reqs = []
    for i, l in enumerate(s['lines'], 1):
        reqs.append({"index": i, "params": {"model": "gpt_image_2_6", "aspect_ratio": "1:1",
                     "prompt": l['p'].rstrip('.') + '.' + (SUF_OBJ if l.get('obj') else SUF_CHAR),
                     "medias": [{"value": REF_SHEET, "role": "image_references"},
                                {"value": NAEUN_SHEET, "role": "image_references"}]}})
    for k in range(0, len(reqs), 8):
        fn = f'reqs_{k // 8}.json'; json.dump(reqs[k:k + 8], open(fn, 'w'), ensure_ascii=False); print(fn)
def cmd_contact(folder='img'):
    fs = sorted([f for f in os.listdir(folder) if f.endswith('.png')], key=lambda x: int(x[:-4]))
    c, w = 6, 250
    sh = Image.new('RGB', (c * w, ((len(fs) + c - 1) // c) * w), 'white'); d = ImageDraw.Draw(sh)
    for k, f in enumerate(fs):
        sh.paste(Image.open(os.path.join(folder, f)).convert('RGB').resize((w, w)), ((k % c) * w, (k // c) * w))
        d.text(((k % c) * w + 5, (k // c) * w + 5), f[:-4], fill='red')
    sh.save('contact.jpg'); print('contact.jpg', len(fs))
def probe(p):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p],
                                capture_output=True, text=True).stdout)
def cmd_voice(raw, sp):
    s = load(sp); N = [l['n'] for l in s['lines']]
    dur = probe(raw)
    out = subprocess.run(['ffmpeg', '-i', raw, '-af', 'silencedetect=noise=-38dB:d=0.12', '-f', 'null', '-'],
                         capture_output=True, text=True).stderr
    ss = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', out)]
    se = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', out)]
    segs, t = [], 0.0
    for a, b in zip(ss, se + [dur] * (len(ss) - len(se))):
        if a - t > 0.05: segs.append((t, a))
        t = b
    if dur - t > 0.05: segs.append((t, dur))
    w = [max(1, len(re.sub(r'[\s,.?!~…"]', '', n))) for n in N]
    if len(segs) == len(N):
        starts = [a for a, _ in segs]
    else:
        tot = sum(b - a for a, b in segs); totw = sum(w); acc = 0; starts = []
        def at(fr):
            x = fr * tot
            for a, b in segs:
                if x <= b - a: return a + x
                x -= b - a
            return segs[-1][1]
        sst = [a for a, _ in segs]
        for k in range(len(N)):
            st = at(acc / totw); acc += w[k]
            near = min(sst, key=lambda q: abs(q - st))
            starts.append(near if abs(near - st) < 0.45 else st)
        for k in range(1, len(starts)):
            starts[k] = max(starts[k], starts[k - 1] + 0.3)
    parts, mp, t = [], [], 0.0
    for k, (a, b) in enumerate(segs):
        a2, b2 = max(0, a - 0.03), min(dur, b + 0.06)
        parts.append((a2, b2)); mp.append((a2, b2, t)); t += (b2 - a2) + (GAP if k < len(segs) - 1 else 0)
    syl = sum(len(re.findall(r'[가-힣]', n)) for n in N)
    TEMPO = float(s.get('tempo') or 0) or (min(2.0, max(0.8, t * TARGET_SPS / syl)) if syl else 1.2)
    def m(x):
        for a2, b2, t0 in mp:
            if x <= b2: return t0 + max(0, x - a2)
        return t
    fl, lab = [], []
    for i, (a, b) in enumerate(parts):
        fl.append(f"[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS[s{i}]"); lab.append(f"[s{i}]")
        if i < len(parts) - 1:
            fl.append(f"anullsrc=r=44100:cl=mono,atrim=0:{GAP}[g{i}]"); lab.append(f"[g{i}]")
    fl.append("".join(lab) + f"concat=n={len(lab)}:v=0:a=1,atempo={TEMPO},loudnorm=I=-15:TP=-1.5[out]")
    open('fg.txt', 'w').write(";".join(fl))
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', raw, '-filter_complex_script', 'fg.txt', '-map', '[out]',
                    '-ac', '1', '-ar', '44100', '-b:a', '160k', 'narr.mp3'], check=True)
    ns = [m(x) / TEMPO for x in starts]; ns[0] = 0.0
    json.dump({'starts': ns, 'dur': probe('narr.mp3')}, open('timing.json', 'w'))
    nd = probe('narr.mp3')
    print('raw', round(dur, 1), 's -> narr.mp3', round(nd, 1), 's, segments', len(segs), '/ lines', len(N))
    print('tempo', round(TEMPO, 3), '| syllables', syl, '| syl/sec', round(syl / nd, 2) if nd else 0, '(target', TARGET_SPS, ')')
class R:
    def __init__(self, sp):
        self.s = load(sp); self.L = self.s['lines']
        if os.path.exists('timing.json') and os.path.exists('narr.mp3'):
            tm = json.load(open('timing.json')); self.starts = [0.0] + tm['starts'][1:]; self.total = tm['dur'] + 1.2; self.audio = 'narr.mp3'
        else:
            self.starts = [i * STEP for i in range(len(self.L))]; self.total = len(self.L) * STEP + 1.3; self.audio = None
        self.groups = [[i - 1 for i in g] for g in self.s.get('groups') or [list(range(k, min(k + 2, len(self.L) + 1))) for k in range(1, len(self.L) + 1, 2)]]
        assert sorted(sum(self.groups, [])) == list(range(len(self.L))), 'groups must cover every line once'
        self.bg = self.build_bg(); self.cache = {}
    def build_bg(self):
        bg = Image.new('RGB', (W, H), 'white'); d = ImageDraw.Draw(bg)
        top, bot = (0xE6, 0xDA, 0xAE), (0xFF, 0xFB, 0xDE)
        for y in range(286):
            t = y / 285; d.line([(0, y), (W, y)], fill=tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3)))
        ic = (255, 255, 255)
        d.line([(58, 72), (108, 72)], fill=ic, width=6); d.line([(58, 72), (80, 50)], fill=ic, width=6); d.line([(58, 72), (80, 94)], fill=ic, width=6)
        d.ellipse([838, 44, 880, 86], outline=ic, width=6); d.line([(874, 82), (892, 100)], fill=ic, width=6)
        for k in range(3): d.ellipse([987 + k * 20, 66, 999 + k * 20, 78], fill=ic)
        fa = (200, 190, 150)
        d.line([(40, 200), (110, 200)], fill=fa, width=7); d.line([(40, 200), (70, 170)], fill=fa, width=7); d.line([(40, 200), (70, 230)], fill=fa, width=7)
        f = font(FB, 66); name = "첫 만남 리허설"
        d.text(((W - d.textlength(name, font=f)) / 2, 160), name, font=f, fill=(60, 50, 40))
        av = os.path.join(HERE, 'avatar.png') if not os.path.exists('avatar.png') else 'avatar.png'
        if os.path.exists(av):
            a = Image.open(av).convert('RGB').resize((104, 104), Image.LANCZOS)
            mk = Image.new('L', (416, 416), 0); ImageDraw.Draw(mk).ellipse([0, 0, 415, 415], fill=255); mk = mk.resize((104, 104), Image.LANCZOS)
            d.ellipse([938, 142, 1050, 254], fill=(255, 255, 255)); bg.paste(a, (942, 146), mk)
        d.line([(0, 286), (W, 286)], fill=(70, 70, 70), width=3)
        ft = font(FB, 58)
        while d.textlength(self.s['title'], font=ft) > 980: ft = font(FB, ft.size - 2)
        d.text((50, 326), self.s['title'], font=ft, fill=(20, 20, 20))
        d.text((52, 414), f"first.meet.kr  |  실화 바탕 각색  |  {self.s.get('date', '')}", font=font(FM, 34), fill=(90, 90, 90))
        d.line([(0, 490), (W, 490)], fill=(150, 150, 150), width=2)
        return bg
    def img(self, i):
        if i not in self.cache:
            self.cache[i] = Image.open(f'img/{i}.png').convert('RGB').resize((1040, 1040), Image.LANCZOS)
        return self.cache[i]
    def frame(self, t):
        L, st = self.L, self.starts
        li = max(k for k in range(len(L)) if st[k] <= t)
        grp = next(g for g in self.groups if li in g)
        im = self.bg.copy()
        z = 1.0 + 0.04 * min((t - st[li]) / 2.5, 1)
        cs = int(1020 / z); off = (1040 - cs) // 2
        im.paste(self.img(li + 1).crop((off, off, off + cs, off + cs)).resize((960, 960), Image.BILINEAR), (60, 890))
        d = ImageDraw.Draw(im)
        for n, idx in enumerate(grp):
            if idx > li: break
            txt = L[idx]['t']; f = font(FB, 66)
            while d.textlength(txt, font=f) > 980: f = font(FB, f.size - 2)
            col = (230, 40, 40) if L[idx].get('red') else (15, 15, 15)
            d.text(((W - d.textlength(txt, font=f)) / 2, 560 + n * 125), txt, font=f, fill=col)
        return im
    def render(self, out):
        n = int(self.total * FPS)
        a = ['-i', self.audio, '-af', 'apad', '-shortest'] if self.audio else ['-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo', '-shortest']
        p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-'] + a +
                             ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '128k',
                              '-movflags', '+faststart', 'tmp_render.mp4'], stdin=subprocess.PIPE)
        for k in range(n): p.stdin.write(self.frame(k / FPS).tobytes())
        p.stdin.close(); p.wait()
        if p.returncode == 0: os.replace('tmp_render.mp4', out)
        print('rc', p.returncode, out, round(self.total, 1), 's')
if __name__ == '__main__':
    c = sys.argv[1]
    if c == 'prompts': cmd_prompts(sys.argv[2])
    elif c == 'contact': cmd_contact(sys.argv[2] if len(sys.argv) > 2 else 'img')
    elif c == 'voice': cmd_voice(sys.argv[2], sys.argv[3])
    elif c == 'test':
        r = R(sys.argv[2])
        for t in sys.argv[3:]: r.frame(float(t)).save(f'test_{t}.png'); print(f'test_{t}.png')
    elif c == 'render': R(sys.argv[2]).render(sys.argv[3] if len(sys.argv) > 3 else 'out.mp4')
```
