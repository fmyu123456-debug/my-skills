---
name: "romance-video"
description: "'연애 영상' 프로젝트 — 첫 만남 리허설(@first.meet.kr) 연애·소개팅·썸 썰을 썰레몬 형식(베이지 헤더·가운데 자막·정사각형 치비 그림·애니 내레이션·브금)으로 만들 때. '연애 영상 ㄱ', '다음 연애 영상', '연애 영상 만들어', '연애 새 방식 ㄱ'."
---

# 연애 영상 (첫 만남 리허설 · 썰레몬 형식)

이 시리즈는 기존 first-meet-ssul-reel(릴스 기준 v2, 22~30초, 검정 자막 박스)과 다른 형식이다. 사용자가 '연애 영상'이라고 하면 이 스킬을 쓴다. 답변은 항상 한국어. 업로드는 사용자가 "올려"라고 할 때만.

완성 예시: 1편 「감튀 싸 갔다고 추잡하다는 소개팅남」(2026-11-27, 78초, 50컷, 애니 내레이션), 2편 「1시간 40분 지각한 애프터녀, 손에 든 상자」(브금 포함), 3편 「1,700원 정산 요구한 소개팅남의 최후」(2026-11-28, 85초, 52컷, 브금 포함).

## 0. 준비물
- 프로젝트 zip '연애영상_프로젝트.zip'(lovevid.py, avatar.png, character_sheet.png, Pretendard 폰트, ep01 예시 JSON). 작업 공간에 없으면 사용자에게 zip 첨부를 요청한다. 받기 전이라도 아래 6번의 lovevid.py 전체 코드로 새로 만들 수 있다.
- avatar.png = 사용자 인스타 프로필(@first.meet.kr) 원형 사진. zip이 없고 프로필 캡처도 없으면 사용자에게 캡처를 요청한다(원본 1080폭 캡처에서 중심 (190,488) 반지름 80 원으로 자르면 말풍선·+버튼을 피한다).
- 폰트: Pretendard Bold/Medium(~/.fonts). 없으면 zip 안의 것을 ~/.fonts에 복사.

## 1. 썰 고르기 (각색 필수)
- 주제는 연애·소개팅·썸만. 밋밋하면 누가 봐도 흥미진진하게 각색한다.
- 이미 만든 편: 1편 감튀 포장(주선자 시점, 반전). 같은 썰 다시 쓰지 않기.
- 소스: 블라인드 썸·연애, 네이트판, 인스티즈, 기사화된 커뮤니티 사연. WebSearch로 찾고, 반전·갑론을박이 있는 것을 고른다.
- 원문 문장을 그대로 옮기지 않는다. 구조만 빌려 장소·음식·직업·인물·날짜를 모두 바꾼다. 화면 메타줄에 '실화 바탕 각색', 캡션 끝에 '(실제 사연을 각색했습니다)'.

## 2. 대본 (약 50줄)
- 구조: 훅 2~3줄(결과부터) → 상황 → 꼬임 → 반전 → 후일담 → '여러분 생각은?' + A vs B 질문 → '댓글로 알려주세요!'.
- 한 줄 = 그림 1컷 = 자막 1줄, 10~15자. 화면 자막은 해요체(내레이션과 같은 말). 따옴표 대사 가능.
- 각 줄에 내레이션 문장 n을 따로 둔다: 화면 글자와 같게, 쉼표·마침표로 끝내고, 'vs'처럼 읽기 어색한 건 '아니면'으로, 숫자는 한글로.
- 반전 대사·마지막 질문 같은 핵심 2~3줄은 빨간 글씨(red).
- 대본은 story JSON으로 저장: {title(20자 안팎 훅), date, lines:[{t,n,p,red,obj}], groups}. groups = 한 화면에 쌓일 줄 번호 묶음(최대 2줄, 이야기 흐름대로 — 다른 장면 줄을 한 화면에 섞지 않기).
- 만들기 전에 대본(표)을 사용자에게 먼저 보여 주고, 재료가 부족하면 먼저 알린다.

## 3. 인물·그림 (힉스필드)
- 인물 고정(프로필 그림 기반 치비 웹툰체): A 주선자/나 = 검은 머리·검정 니트 / B 여주 = 긴 웨이브 갈색 머리·크림 가디건 / C 소개팅남 = 애쉬브라운 투블럭·동그란 안경·네이비 체크셔츠. 프롬프트에 {A}{B}{C}로 쓰면 lovevid.py가 풀어 준다.
- 캐릭터 시트 job 68d4c7fa-b6bf-414a-888c-701e8cdd070b 를 모든 컷의 medias(role image_references)로 넣는다. 새 인물이 꼭 필요하면 시트를 새로 1장 뽑아 그 job을 기준으로 쓴다(한 편 안 그림체 통일은 고정 원칙).
- 모델 gpt_image_2_6, 1:1. 컷 프롬프트 끝 문구는 lovevid.py가 붙인다: 인물 컷은 '시트는 디자인·그림체만 참고, 나란히 선 구도 복사 금지, 설명 안 된 사람 추가 금지', 사물 컷(obj)은 '사람 없음'. (처음에 이 문구 없이 뽑았더니 세 명이 나란히 선 똑같은 구도가 10장 나왔다.)
- 동시 작업 한도 8개 → `python3 lovevid.py prompts story.json` 으로 8개씩 나뉜 reqs_*.json을 만들어 generate_image_batch로 한 묶음씩 보내고 jobs_wait. 실패한 제출(submission_failed)은 작업이 안 생긴 것이라 다시 보내도 된다. 이미 생성된 작업은 재시도로 다시 보내지 않는다.
- 결과는 d8j0ntlcm91z4.cloudfront.net 에서 img/N.png로 받고 `python3 lovevid.py contact img` 로 한 장에 모아 직접 본다: 구도 반복, 엉뚱한 인물 등장, 글자 섞임을 확인하고 문제 컷만 다시 뽑는다.
- 비용: 기준 그림을 붙이면 실제로 장당 약 1.1크레딧(1편 61장에 66.61). 50컷이면 약 55~60크레딧 — 생성 전에 이 견적을 말한다. 끝나면 balance로 실제 사용량과 잔액을 보고한다.

## 4. 내레이션 (애니)
- ElevenLabs Annie, voice_id Lb7qkOn5hF8p7qfCDH8q, eleven_v4, voice_settings stability 0.3, generations_count 1. 다른 모델·목소리로 바꾸지 않는다. 사용자가 다른 TTS 이름을 지정하면 그것으로.
- 내레이션 전체를 한 노드(creative_add_flow_node, node_type tts)로: 줄마다 줄바꿈, 맨 앞과 반전 직전에 [excited]. estimate_only로 견적(글자 수만큼, 1편 680) → 실행 → creative_get_generations 로 완료 확인 → full_res_url을 narr_raw.mp3로 받기.
- `python3 lovevid.py voice narr_raw.mp3 story.json` : 쉼을 0.14초로 줄이고 1.2배속 + 음량 정리 → narr.mp3, 줄마다 시작 시간 timing.json(무음 구간과 글자 수로 맞춤). 1편: 104초 → 77초.
- 생성 전 잔액(account_get_usage 한도−사용량)을 적고, 끝나면 '생성 전 − 실제 사용'으로 보고.

## 5. 렌더 (크레딧 0)
- `python3 lovevid.py test story.json 2.0 37.1 ...` 로 복잡한 순간 4~5장을 먼저 보고 글자 잘림·겹침 확인 → `python3 lovevid.py render story.json 결과.mp4`. narr.mp3가 없으면 무음·줄당 1.1초.
- 화면(1080×1920, 30fps): 0~286 베이지 그라데이션 헤더(아이콘, '첫 만남 리허설', 오른쪽 원형 프로필) → 제목 블록(굵게 58px, 메타줄 'first.meet.kr | 실화 바탕 각색 | 날짜') → 흰 바탕, y=560부터 가운데 정렬 굵은 66px 자막(줄 간격 125, 최대 2줄) → y=890에 960 정사각형 그림.
- 효과: 그림은 줄이 바뀔 때 바로 교체(번쩍임·페이드 같은 전환 효과 금지 — 사용자가 거슬린다고 함), 컷마다 아주 느린 확대(4%)만. 글자도 바로 뜬다.
- 브금은 영상에 직접 넣는다(2026-11-28 사용자 확정 "브금 지난번꺼처럼 넣어서 만들어줘"). 곡은 2편에 쓴 ElevenLabs 곡을 그대로 재사용: flow XS23VE5KZsaBqZjf2rma, 노드 WABurXvlamjVrDKDxBcR('연애영상 2편 브금 (cute puppy 풍)'), generation CGlNzxtuhork2RyPqyeX → creative_get_generations로 full_res_url을 받아 bgm_src.mp3로 저장(새로 생성하지 않으니 크레딧 0). 34초 곡이라 acrossfade 1.5초로 이어 붙여 영상 길이만큼 늘리고 loudnorm I=-36(내레이션 약 -16 LUFS → 약 20dB 작게 — 2026-12-11 대표 확정 −18~−22dB), 시작 0.3초 페이드인·끝 2초 페이드아웃, narr.mp3와 amix(normalize=0)+alimiter → render한 mp4의 오디오만 교체(-c:v copy). 그 곡을 못 받으면 같은 프롬프트("Instrumental only, no vocals. Cute, bouncy, playful … ukulele strumming, cheerful whistling melody, glockenspiel, soft hand claps, light pizzicato, gentle bass … 120 BPM, major key, seamless loopable groove … no intro, no ending, no fade out")로 eleven_music_v2_5 instrumental 1개를 만든다. 남의 영상에서 뽑은 음원은 쓰지 않는다. 캡션·인수인계 안내에는 "브금이 영상에 이미 들어 있음 — 인스타 음악 추가하지 말 것".
- 자막 싱크: lovevid.py voice의 글자 수 배분이 어긋나면(구간 수 ≠ 줄 수) 그대로 두지 말고 확인한다. Scribe 받아쓰기는 견적(35)보다 실제가 훨씬 비쌌다(85초에 629) — 꼭 필요할 때만.
- ffprobe로 해상도·fps·길이 확인 후 SendUserFile로 전달.

## 6. lovevid.py
프로젝트 zip에 들어 있다. 없으면 아래 내용을 그대로 lovevid.py로 저장한다(1편과 똑같이 재현되는 것 확인함).

```python
#!/usr/bin/env python3
# 연애 영상 제작 도구: prompts / contact / voice / test / render
import sys, os, re, json, subprocess
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
REF_SHEET = "68d4c7fa-b6bf-414a-888c-701e8cdd070b"
CHAR = {"A": "the black-haired man in the black knit sweater (narrator)",
        "B": "the woman with long wavy chestnut-brown hair in the cream cardigan",
        "C": "the man with ash-brown two-block hair, round glasses and navy checked shirt"}
SUF_CHAR = (" Use the reference sheet ONLY for character design and art style; do not copy its lineup pose "
            "and do not add anyone not described. Dynamic pose, closer framing, cozy detailed background, no text.")
SUF_OBJ = " Same chibi webtoon art style as the reference sheet. No people, no text."
W, H, FPS = 1080, 1920, 30
STEP = 1.1
GAP, TEMPO = 0.14, 1.2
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
                     "medias": [{"value": REF_SHEET, "role": "image_references"}]}})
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
    print('raw', round(dur, 1), 's -> narr.mp3', round(probe('narr.mp3'), 1), 's, segments', len(segs), '/ lines', len(N))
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

## 7. 캡션·댓글 (복붙용, 순서 고정)
인스타 → 유튜브(제목·설명·태그) → 네이버클립(태그 최대 5개) → 틱톡.
- 인스타: 첫 줄 '소개팅 썰｜' + 훅 → 요약 3줄 → '1⃣ … 2⃣ …' 숫자로 답하는 질문 → '매일 밤 9시, 소개팅 썰과 대화 팁 → @first.meet.kr' → '(실제 사연을 각색했습니다)' → #소개팅썰 #연애썰 #소개팅 #첫만남 #연애공감.
- 고정 댓글 1개: 주선자/운영자 시점 한 줄 의견 + 1 vs 2 질문.
- 캡션·영상 어디에도 'AI 상대역·AI 연인·매칭' 같은 말, 가격·결제 홍보는 넣지 않는다.

## 8. 마무리 보고
- 썰 제목, 길이, 컷 수, 파일.
- 힉스필드 실제 사용 크레딧·잔액(balance 전후 차이), ElevenLabs 사용·생성 전/후 잔액, 보이스 설정.
- 다시 뽑은 컷과 이유, 사용자가 확인할 컷(예: 인물이 헷갈릴 수 있는 컷)을 짧게.
- 메모리에 만든 편 제목을 기록한다(다음 편 중복 방지).

## 9. 2026-11-30 대표 결정 반영 (위 내용과 다르면 이 절이 우선)
- 고정 주인공 '나은'으로 연재한다: 29살 회사원, 검은 단발·오른쪽 빨간 머리핀·아이보리 니트·베이지 바지·빨간 미니 가방, 대표 표정은 정색, 나은 1인칭 해요체. 3번의 A/B/C 고정 인물 대신 나은이 주인공이고 상대역·친구는 편마다 정한다.
- 나은 캐릭터 시트는 힉스필드 job f4cbcbfd-17ea-4721-afdf-f47a745188c6. 기존 시트(68d4c7fa-b6bf-414a-888c-701e8cdd070b)와 함께 모든 컷의 medias(role image_references)에 넣는다. lovevid.py의 CHAR에 "N"(나은 설명)을 추가하고 프롬프트에 {N}으로 쓴다.
- 구조: 반전 결과를 첫 카드(첫 줄)에 둔다. 자기소개·배경 설명은 사건 뒤로 보내 첫 4초 안에 사건이 나오게 한다(나은 1편 힉스필드 바이럴 점검: 훅 점수 26, 4초 지점에서 가장 낮음).
- 끝은 숫자로 답하는 판결 질문으로 맺는다(예: '남 7 : 여 3?').
- 썰 편 사이에 카톡 채점형('이 답장 몇 점?') 편을 섞는다.
- 화면 메타줄·캡션은 '실화 기반 각색'으로 표기한다.
- 내레이션 속도: 쉼 0.14초, 전체가 초당 약 5.8음절(5.5~6.0)이 되게 TEMPO를 맞춘다. 한글 음절 수 ÷ 길이로 재서 보고한다(나은 1편은 5.6). 5.8은 영어 권장 속도를 한국어로 환산한 추정값이니 올린 뒤 유지율로 다시 확인한다.
- 목소리는 애니 고정. 대사만 다른 목소리로 넣기, 문장별 감정 지시 강화는 대표가 11-30 샘플 5종에서 고르기 전이므로 아직 적용하지 않는다.
- ElevenLabs는 감정 지시 문구([excited] 등)와 목소리 디자인 미리듣기도 글자 수만큼 과금된다. 견적에 넣는다.
- 유튜브는 2026-07-16부터 반복 양산물을 제재한다. 편마다 훅과 대본 구조를 다르게 짠다.
- 광고는 무료 릴스에서 훅 3개를 검증한 뒤, '무료 3턴 체험' 목표로만 한다. 영상·캡션에 가격·결제 홍보를 넣지 않는 규칙은 그대로다.

## 10. 알고리즘 기준 (2026-12-01 학습, 모든 연애 영상에 적용)
- 인스타 릴스 순위 신호는 시청 시간 → 보내기(DM) → 좋아요 순서. 보내기는 좋아요보다 3~5배 무겁다. '친구한테 보낼 이유'가 영상 안에 있어야 한다(소개팅 앞둔 친구, 썸 타는 친구, 주선자).
- 유튜브 쇼츠는 '본 사람 vs 넘긴 사람'으로 판단하고 첫 1~2초에 갈린다. 인사말·자기소개 없이 결과·질문 카드로 시작. 2026-10-01부터 독창적인 콘텐츠를 우대하니 남의 썰 문장을 옮기지 않는다.
- 데이팅 숏폼에서 가장 잘 터지는 건 돈 갈등(계산·더치페이)·잠수·반전 있는 1인칭 썰. 이상적인 커플 모습보다 '내 얘기 같은' 장면.
- 판정·티어·고르기형은 댓글이 가장 많고, 반박형('다들 이렇게 생각하지만')은 시청 시간이 가장 길다.
- 우리 계정 실측: 편당 110~190회, 반응 0. 공유/조회 1% 이상이 터지는 신호(포켓몬 계정 잠만보 약 4.5%). 그래서 연애 영상은 댓글 숫자 하나로 답하는 질문 + 정답·판결은 고정댓글로.
- 마지막 화면은 질문 카드로 2.5초 멈춤.

## 11. 새 방식 (레퍼런스 체크표에서 대표가 고른 61개)
체크표: https://claude.ai/artifact/GE6Q8HRBBKdz4TZHUUay3u (연애 탭, L001~L100). '연애 새 방식 ㄱ'을 누르면 아래 순서에서 아직 안 만든 다음 번호 1편을 만든다. '연애 영상 ㄱ'은 기존처럼 나은의 자유 썰 1편.

만드는 순서 (★ 추천 먼저, 같은 포맷이 연달아 오지 않게 섞음):
L001 쿠폰 쓴 소개팅남 판결 ★ → L019 첫 카톡 채점 ★ → L026 "주말에 뭐 해요?" 1·2 ★ → L032 계산 다 vs 반반 ★ → L046 소개팅 앞둔 친구한테 보내세요 ★ → L052 같은 소개팅 남녀 머릿속 ★ → L040 호구조사 말고 할 질문 ★ → L068 애프터 할까 말까 투표→결과 ★ → L011 첫 만남 레드플래그 3 → L007 선물 들고 온 남자 판결 → L020 애프터 신청 카톡 3가지 → L034 잘생긴 노잼 vs 평범한 꿀잼 → L096 POV 호구조사 무한반복 → L053 '잘 들어가세요' 남녀 해석 → L029 애프터 거절 1·2 → L079 오마카세 예약남 반반? → L013 레드? 그린? 3초 판정 5문제 → L048 썸 친구에게 신호 해석 → L039 첫 질문 TOP3 → L022 소개팅 전날 카톡 호감 신호 → L099 애프터만 하고 끝나는 앱 매칭 판결 → L036 연락 자주 vs 만나면 잘함 → L066 POV 주선자 실시간 질문 → L069 이 남자 다시 만날까→결과 → L012 그린플래그 3 → L027 "저 어때요?" 1·2·3 → L054 애프터 안 하는 이유 남녀 → L021 읽씹 후 다시 연락 채점 → L043 하면 안 되는 말 TOP3 → L033 애프터 연락 바로 vs 다음 날 → L083 계속 남자가 내면 생기는 일(블라 각색) → L015 카톡 레드플래그 답장 패턴 → L095 노잼 소개팅만 하는 친구에게 → L097 '편하다'는 말 남녀 해석 → L028 "취미가 뭐예요?" 최악 vs 최고 → L041 침묵 3초 깨는 한마디 → L023 'ㅋㅋ' 개수 호감도 → L070 나은 카톡 답장 올까→결과 → L018 다들 하는 레드플래그 → L035 카페 vs 저녁 → L057 첫 소개팅 준비물 체크리스트 → L030 "전 연애 왜 끝났어요?" 답장 → L024 이모티콘 하나로 끝난 썸 → L055 옷차림 남녀 포인트 → L042 칭찬 잘못 vs 잘한 칭찬 → L037 반말 시점 → L098 먼저 카톡 보낸 쪽이 지는 걸까 → L058 대화 주제 7개 → L093 낯가리는 사람 편하게 하는 말 → L038 소개팅앱 vs 지인 소개 → L025 주선자 단톡방 → L059 애프터 성공 체크리스트 → L044 대화 리허설: 나은이 연습해봤더니 → L045 애프터 확률 높이는 마지막 한마디 → L061 좋은 질문 vs 피할 질문

후순위(근거 확인 전까지 건너뜀): L016 남자들이 말하는 여자 레드플래그(실제 설문 출처 필요), L084 첫인상 결정 몇 초, L085 애프터 확률 높은 요일·시간, L086 소개팅 몇 번 해야 연애할까, L087 대화 비율, L088 삼프터 진실. 12절 근거 규칙을 통과한 것만 만든다.

겹침 주의: L039·L040·L058·L061(대화 질문류), L053·L097(남녀 해석), L068·L069·L070(질문 편→결과 편)은 앞 편과 질문·예시가 겹치지 않게 짠다. 이미 만든 6편(감튀 포장, 1시간40분 지각 케이크, 1,700원 정산, 러닝복·러닝화 선물, 나은1 5년 전 사진, 나은2 엄마 애프터)과 같은 사건은 쓰지 않는다.

포맷별 구조 (틀은 썰레몬 화면·나은·애니·브금 그대로, 대본만 포맷에 맞춤):
- 판결(썰): 9절 구조 그대로(반전 첫 카드 → 사건 → 몇 대 몇 판결 질문). 60~85초.
- 카톡 채점: 폰 카톡 목업 컷이 중심. 첫 카드 '이 카톡 몇 점?' → 카톡 2~3개 → 점수 공개 → '여러분은 몇 점?'. 30~45초.
- 고르기형 답장 / 밸런스: 첫 카드에 질문, 1번·2번(·3번) 답을 나은이 말하는 컷 → '숫자로 댓글' → 정답·이유는 고정댓글. 25~40초.
- 레드·그린플래그 / TOP3: 3위부터 공개, 1위 직전 '1위는 의외' 카드. 30~45초.
- 리허설·저장용: 마지막에 한 장으로 정리된 카드(저장 유도). '첫 만남 리허설' 서비스 이름은 말해도 되지만 가격·결제·AI 상대역·매칭 표현 금지.
- 공유형: 첫 카드에 보낼 대상 지목('내일 소개팅인 친구한테'). 끝은 대상이 공감할 한 줄.
- 남녀 시각: 같은 순간 두 컷(나은 생각 / 상대 생각). 판정은 댓글로.
- POV: 대사 적고 나은 표정 위주, 22~30초 짧게, 루프되게 끝.
- 질문 편 → 결과 편: 질문 편 끝에 '결과는 다음 편' + 팔로우 유도. 결과 편은 다음 작업 때 댓글 결과를 반영해 만든다(댓글 0이면 나은의 선택으로).
- 편마다 훅 문장 형태·컷 구성·연출(목업·카드·POV)을 바꾼다. 한 편 안 그림체는 통일.

기록: 만든 번호·제목·포맷을 메모리에 남겨 다음 번호를 정한다.

## 11-1. 훅은 '터지는 후킹 100개'에서 고른다 (2026-12-01 대표 지시 "적용시켜 학습해 전부")
- 기준 문서: https://claude.ai/artifact/V1KuAZo2ioP4SGkVAe9Nju (10유형 × 10개).
- 연애는 '썰·이야기 첫 문장형'(사건 한가운데서 시작)과 '결과 먼저형'(결말부터)을 기본으로 하고, '호명·공감형'·'숫자·비교형'(1,700원처럼 금액·시간)을 번갈아 시험한다. 마지막 2초는 '참여·고르기형'(숫자 하나·A vs B·유죄 vs 무죄)으로 끝낸다.
- 편마다 제목·첫 줄 훅 후보 3개를 쓰고 5점 기준(2초 안에 이해·감정·피드와 다른 화면·끝까지 볼 이유·보상 약속)으로 고른다. 보고 메시지에 고른 훅과 유형 번호를 적는다.
- 첫 4초 안에 사건이 나오게 하고, 캡션에 공유 트리거(예: '이 사람 생각나는 친구한테')를 한 줄 넣는다.
- 10편 기준 편당 300회·외부 좋아요가 안 나오면 훅 유형부터 바꿔 본다.

## 12. 근거 규칙 (2026-12-01 대표 지시 — 정보성 영상은 예외 없음)
- 정보성 영상(대화 팁, 레드·그린플래그, 체크리스트, 남녀 차이, 숫자·통계, '연구에 따르면')은 대본을 쓰기 전에 근거 자료부터 찾는다. 쓸 수 있는 근거: 논문·학술 연구, 정부·공공기관 통계, 결혼정보회사·조사기관의 설문(기관·연도·표본 수가 있는 것), 그런 자료를 인용한 신뢰할 언론 기사.
- 블로그·커뮤니티 글·다른 숏폼·내 기억은 근거로 쓰지 않는다(썰 소재로만). 근거를 못 찾은 문장은 빼거나 그 주제를 후순위로 미루고, 대표에게 먼저 알린다.
- 대본을 보여 줄 때 정보 문장마다 출처 표(자료 제목·기관·연도·링크)를 같이 보여 준다. 숫자는 원문 그대로, 자료마다 다르면 범위로.
- 화면 마지막 카드나 캡션에 '출처: 기관/연구 (연도)' 한 줄을 넣는다.
- 근거 없는 의견·경험담은 '나은 생각'·'의견'으로 분명히 구분한다. 남녀 차이는 연구 결과가 있을 때만 일반화하고, 없으면 '이렇게 느끼는 사람도 있다'로 쓴다.
- 각색 썰(판결형)은 이야기라서 통계가 필요 없지만, 썰 안에 넣는 팁·숫자는 같은 규칙을 따른다.