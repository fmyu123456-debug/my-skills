#!/usr/bin/env python3
"""여러 편 블로그 글을 한 복붙 페이지로 (2026-12-15 대량 작업용, 토큰 절약).

사용: python3 scripts/batch_page.py spec.json outdir
spec = {"brand":"몬스터파크","theme":"#e53935","posts":[
  {"id":"mp-01","title":"...","when":"12/18(금) 12:00","cat":"카테고리","tags":"#a #b",
   "pieces":["글 조각(여러 줄)", {"img":"/abs/a.jpg","cap":"사진 설명(선택)","blur":[[x,y,w,h],...]}, {"todo":"붙이지 않는 할 일"}]}]}
결과: outdir/index.html, outdir/img/*.jpg, outdir/txt/<id>.txt (네이버 평문, 사진 자리는 [사진 N]).
페이지 단축키(스킬 규칙): 위 탭 버튼 · 숫자 1~9 글 선택 · t 제목 · g 태그 · v 다음 조각 · r 처음부터.
document.title = "N/전체 글id" → 끝나면 "DONE 글id" (오토핫키용). 글 조각은 앞뒤 빈 줄 포함, richcopy.js로 서식째.
"""
import json, os, sys, html, shutil
from PIL import Image, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def faces(im):
    """얼굴 상자 찾기 (OpenCV YuNet, scripts/models/face_yunet_2023mar.onnx). 상자는 넉넉히 키운다."""
    try:
        import cv2, numpy as np
    except ImportError:
        return []
    model = os.path.join(ROOT, 'scripts', 'models', 'face_yunet_2023mar.onnx')
    a = cv2.cvtColor(np.array(im), cv2.COLOR_RGB2BGR)
    H, W = a.shape[:2]
    k = min(1.0, 1600 / max(H, W))
    small = cv2.resize(a, (int(W * k), int(H * k))) if k < 1 else a
    det = cv2.FaceDetectorYN_create(model, '', (small.shape[1], small.shape[0]), 0.45, 0.3, 5000)
    _, res = det.detect(small)
    out = []
    for r in (res if res is not None else []):
        x, y, w, h = [v / k for v in r[:4]]
        m = w * 0.45
        out.append([max(0, x - m), max(0, y - m * 1.3), w + 2 * m, h + 2.4 * m])
    return out


def prep_img(src, dst, blur=None, autoblur=False):
    im = Image.open(src).convert('RGB')
    if autoblur:
        blur = list(blur or []) + faces(im)
    for (x, y, w, h) in (blur or []):
        box = (int(x), int(y), int(x + w), int(y + h))
        im.paste(im.crop(box).filter(ImageFilter.GaussianBlur(max(28, int(w) // 6))), box)
    if max(im.size) > 1280:
        im.thumbnail((1280, 1280))
    im.save(dst, 'JPEG', quality=86)


def main(spec_path, out):
    S = json.load(open(spec_path, encoding='utf-8'))
    os.makedirs(os.path.join(out, 'img'), exist_ok=True)
    os.makedirs(os.path.join(out, 'txt'), exist_ok=True)
    posts = []
    for p in S['posts']:
        pcs, txt, n = [], [], 0
        for i, pc in enumerate(p['pieces']):
            if isinstance(pc, str):
                pcs.append({'t': 'text', 'v': pc.strip('\n')}); txt.append(pc.strip('\n'))
            elif 'img' in pc:
                n += 1
                name = f"{p['id']}-{n:02d}.jpg"
                prep_img(pc['img'], os.path.join(out, 'img', name), pc.get('blur'), pc.get('autoblur', '얼굴' in os.path.basename(pc['img'])))
                pcs.append({'t': 'img', 'v': 'img/' + name, 'cap': pc.get('cap', '')})
                txt.append(f'[사진 {n}]' + (f"\n{pc['cap']}" if pc.get('cap') else ''))
            elif 'todo' in pc:
                pcs.append({'t': 'todo', 'v': pc['todo']})
        txt.append(p.get('tags', ''))
        if p.get('tags'):  # 2026-12-22 대표 지시: 태그도 글 복사 맨 마지막에
            pcs.append({'t': 'text', 'v': p['tags']})
        open(os.path.join(out, 'txt', p['id'] + '.txt'), 'w', encoding='utf-8').write(p['title'] + '\n\n' + '\n\n'.join(txt) + '\n')
        posts.append({'id': p['id'], 'title': p['title'], 'when': p.get('when', ''), 'cat': p.get('cat', ''), 'tags': p.get('tags', ''), 'pcs': pcs})
    # 2026-12-22: 사진을 글마다 pack/<id>.js 하나로 묶는다 → 올릴 파일이 (글 수+1)개로 준다. img/는 zip·검사용
    import base64
    os.makedirs(os.path.join(out, 'pack'), exist_ok=True)
    for q in posts:
        d = {}
        for c in q['pcs']:
            if c['t'] == 'img':
                d[c['v']] = 'data:image/jpeg;base64,' + base64.b64encode(open(os.path.join(out, c['v']), 'rb').read()).decode()
        open(os.path.join(out, 'pack', q['id'] + '.js'), 'w').write(f"window.PACK=window.PACK||{{}};PACK[{json.dumps(q['id'])}]=" + json.dumps(d) + ';')
    rc = open(os.path.join(ROOT, 'scripts', 'richcopy.js'), encoding='utf-8').read()
    data = json.dumps(posts, ensure_ascii=False).replace('</', '<\\/')
    theme = S.get('theme', '#2e7d32')
    page = f'''<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(S.get('page_title') or S.get('brand','') + ' 복붙')}</title><meta name="claude:search" content="{html.escape(S.get('brand',''))} 글을 네이버에 옮겨 붙이는 복붙 페이지. 글마다 제목, 본문 조각, 사진, 태그를 차례로 복사하고 추천 업로드 시간을 본다."><style>
body{{margin:0;font-family:system-ui,-apple-system,'Apple SD Gothic Neo',sans-serif;background:#f6f3ee;color:#211C17}}
header{{position:sticky;top:0;background:#fff;border-bottom:1px solid #e2dcd2;padding:10px 14px;z-index:2}}
h1{{font-size:17px;margin:0 0 6px}}.tabs{{display:flex;flex-wrap:wrap;gap:5px}}
.tabs button{{border:1.5px solid #211C17;background:#fff;border-radius:8px;padding:5px 9px;font:inherit;font-size:13px;cursor:pointer}}
.tabs button.on{{background:{theme};color:#fff;border-color:{theme}}}.tabs button.done{{opacity:.45}}
main{{max-width:760px;margin:0 auto;padding:14px}}.meta{{color:#6d645a;font-size:13px}}
.bar{{display:flex;gap:6px;flex-wrap:wrap;margin:8px 0}}.bar button{{font:inherit;font-size:14px;font-weight:700;padding:8px 12px;border-radius:9px;border:0;background:#211C17;color:#fff;cursor:pointer}}
.pc{{overflow-wrap:anywhere;background:#fff;border:1.5px solid #e2dcd2;border-radius:10px;padding:10px 12px;margin:8px 0;white-space:pre-wrap;line-height:1.7;font-size:15px;cursor:pointer}}
.pc.cur{{outline:3px solid {theme}}}.pc.did{{opacity:.55}}.pc img{{max-width:100%;border-radius:8px;display:block}}
.pc.todo{{background:#fff7c2;border-color:#e3c840;cursor:default}}.cap{{font-size:13px;color:#6d645a;margin-top:4px}}
.when{{display:inline-block;background:#fff0e6;border:1px solid #f0c9a8;border-radius:8px;padding:3px 8px;font-weight:700}}
#toast{{position:fixed;left:50%;bottom:20px;transform:translateX(-50%);background:#211C17;color:#fff;padding:9px 14px;border-radius:9px;opacity:0;transition:.2s}}#toast.on{{opacity:1}}
</style></head><body><header><h1>{html.escape(S.get('brand',''))} — {len(posts)}편 · 📅 글마다 추천 업로드 시간 표시</h1>
<div class="meta">단축키: 숫자 1~9 글 선택(10편 넘으면 위 버튼) · <b>t</b> 제목 · <b>g</b> 태그 · <b>V</b> 다음 조각 · <b>r</b> 처음부터 · 노란 칸은 할 일(복사 안 함)</div>
<div class="tabs" id="tabs"></div></header><main id="m"></main><div id="toast"></div>
<script>const P={data};let C=0,K=-1;const $=s=>document.querySelector(s);
const DONE=new Set(JSON.parse(localStorage.getItem('bp_done_'+location.pathname)||'[]'));
function toast(t){{const e=$('#toast');e.textContent=t;e.classList.add('on');setTimeout(()=>e.classList.remove('on'),1200)}}
function tabs(){{$('#tabs').innerHTML=P.map((p,i)=>`<button class="${{i===C?'on':''}} ${{DONE.has(p.id)?'done':''}}" data-i="${{i}}">${{i+1}}. ${{p.title.replace(/^\\[[^\\]]*\\]\\s*/,'').slice(0,15)}}</button>`).join('')}}
function load(p){{return new Promise((ok,no)=>{{if(window.PACK&&PACK[p.id])return ok();const s=document.createElement('script');s.src='pack/'+p.id+'.js';s.onload=ok;s.onerror=no;document.head.append(s)}})}}
async function show(i){{C=i;K=-1;const p=P[i];tabs();$('#m').textContent='사진 불러오는 중…';try{{await load(p)}}catch(e){{$('#m').textContent='사진을 불러오지 못했어요. 새로고침해 주세요.';return}}if(C!==i)return;for(const c of p.pcs)if(c.t==='img'&&!c.v.startsWith('data:'))c.v=PACK[p.id][c.v];$('#m').innerHTML=`<div class="when">📅 추천 업로드: ${{p.when}}</div> <span class="meta">카테고리: ${{p.cat}}</span>
<h2 style="font-size:19px">${{p.title}}</h2><div class="bar"><button id="bt">t 제목 복사</button><button id="bv">V 다음 조각</button><button id="bg">g 태그 복사</button><button id="br">r 처음부터</button></div>`+
p.pcs.map((c,k)=>c.t==='img'?`<div class="pc" data-k="${{k}}"><img src="${{c.v}}" loading="lazy">${{c.cap?`<div class="cap">${{c.cap}}</div>`:''}}</div>`:c.t==='todo'?`<div class="pc todo">(할 일) ${{c.v}}</div>`:`<div class="pc" data-k="${{k}}">${{c.v.replace(/&/g,'&amp;').replace(/</g,'&lt;')}}</div>`).join('')+
`<div class="pc todo">태그(g): ${{p.tags}}</div>`;window.scrollTo(0,0)}}
async function cpImg(src){{const im=new Image();im.src=src;await im.decode();const c=document.createElement('canvas');c.width=im.naturalWidth;c.height=im.naturalHeight;c.getContext('2d').drawImage(im,0,0);
 const b=await new Promise(r=>c.toBlob(r,'image/png'));await navigator.clipboard.write([new ClipboardItem({{'image/png':b}})])}}
async function cp(k){{const p=P[C],c=p.pcs[k];if(c.t==='img')await cpImg(c.v);else await navigator.clipboard.writeText('\\n'+c.v+'\\n');
 document.querySelectorAll('.pc').forEach(e=>e.classList.remove('cur'));const el=document.querySelector(`.pc[data-k="${{k}}"]`);if(el){{el.classList.add('cur','did');el.scrollIntoView({{block:'center'}})}}
 const left=p.pcs.slice(k+1).some(x=>x.t!=='todo');document.title=left?`${{k+1}}/${{p.pcs.length}} ${{p.id}}`:`DONE ${{p.id}}`;
 if(!left){{DONE.add(p.id);localStorage.setItem('bp_done_'+location.pathname,JSON.stringify([...DONE]));tabs()}}toast(c.t==='img'?'사진 복사':'글 조각 복사')}}
async function next(){{const p=P[C];let k=K+1;while(k<p.pcs.length&&p.pcs[k].t==='todo')k++;if(k>=p.pcs.length){{toast('이 글 끝 — g로 태그');return}}K=k;await cp(k)}}
document.addEventListener('click',e=>{{const b=e.target.closest('[data-i]');if(b)return show(+b.dataset.i);if(e.target.id==='bt')return navigator.clipboard.writeText(P[C].title).then(()=>toast('제목 복사'));
 if(e.target.id==='bv')return next();if(e.target.id==='bg')return navigator.clipboard.writeText(P[C].tags).then(()=>toast('태그 복사'));if(e.target.id==='br'){{K=-1;document.title='0/'+P[C].pcs.length+' '+P[C].id;return toast('처음부터')}}
 const pc=e.target.closest('.pc[data-k]');if(pc){{K=+pc.dataset.k;cp(K)}}}});
document.addEventListener('keydown',e=>{{if(e.ctrlKey||e.metaKey||e.altKey)return;const k=e.key.toLowerCase();
 if(/^[1-9]$/.test(k)&&+k<=P.length)show(+k-1);else if(k==='t')navigator.clipboard.writeText(P[C].title).then(()=>toast('제목 복사'));else if(k==='g')navigator.clipboard.writeText(P[C].tags).then(()=>toast('태그 복사'));else if(k==='v')next();else if(k==='r'){{K=-1;toast('처음부터')}}}});
show(0);</script><script>window.RICH_THEME='{theme}';</script><script>{rc}</script></body></html>'''
    open(os.path.join(out, 'index.html'), 'w', encoding='utf-8').write(page)
    print(f'OK {len(posts)}편 → {out}')


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
