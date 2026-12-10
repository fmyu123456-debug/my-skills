#!/usr/bin/env node
// 네이버 블로그 복붙 페이지 만들기 (어느 블로그든)
// 사용: node build_copy_page.js post.json 출력폴더
// post.json = { "title": "...", "tags": "#a #b", "id": "p001",
//   "colors": {"hl":"#FFE48A","accent":"#C8452D","ink":"#211C17","gray":"#8A8070","theme":"#F5C33B"},
//   "blocks": [ {"img":"그림경로(post.json 기준)","alt":"설명"}, {"txt":"표시법 글"} ] }
// 글 표시법: **굵게**  ==형광펜==  !!강조색!!  ~~회색 작은 글씨~~
//            줄 맨 앞 "## 01|소제목" (번호+큰 제목), "### 작은 제목", https:// 링크는 자동 파란 굵은 링크
// 결과: 출력폴더/index.html + img/01.jpg… + 출력폴더/../<id>_images.zip(있으면 zip 명령 사용)
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const [, , postFile, outDir] = process.argv;
if (!postFile || !outDir) { console.error('사용: node build_copy_page.js post.json 출력폴더'); process.exit(1); }
const post = JSON.parse(fs.readFileSync(postFile, 'utf8'));
const base = path.dirname(path.resolve(postFile));
const C = Object.assign({ hl: '#FFE48A', accent: '#C8452D', ink: '#211C17', gray: '#8A8070', theme: '#F5C33B' }, post.colors || {});
fs.rmSync(outDir, { recursive: true, force: true }); fs.mkdirSync(outDir + '/img', { recursive: true });

const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
const inl = s => esc(s)
  .replace(/\*\*(.+?)\*\*/g, '<b>$1</b>')
  .replace(/==(.+?)==/g, `<span style="background-color:${C.hl};font-weight:bold">$1</span>`)
  .replace(/!!(.+?)!!/g, `<span style="color:${C.accent};font-weight:bold">$1</span>`)
  .replace(/~~(.+?)~~/g, `<span style="color:${C.gray};font-size:13px">$1</span>`)
  .replace(/(https:\/\/[^\s<]+)/g, '<a href="$1" style="color:#1A5FB4;font-weight:bold">$1</a>');
const plain = s => s.replace(/^#{2,3} /gm, '').replace(/^(\S+)\|/gm, '$1 ').replace(/\*\*|==|!!|~~/g, '');
const P = x => `<p style="margin:0;line-height:1.9">${x}</p>`;
const rich = s => {
  const L = s.split('\n').map(l => {
    if (l.startsWith('## ')) { const [n, ...r] = l.slice(3).split('|');
      return (r.length ? P(`<span style="font-size:15px;color:${C.accent};font-weight:bold">${esc(n)}</span>`) : '') +
        P(`<span style="font-size:24px;font-weight:bold;color:${C.ink}">${inl(r.length ? r.join('|') : n)}</span>`); }
    if (l.startsWith('### ')) return P(`<span style="font-size:19px;font-weight:bold;color:${C.ink}">${inl(l.slice(4))}</span>`);
    return l.trim() ? P(inl(l)) : P('<br>');
  });
  return [P('<br>'), ...L, P('<br>')].join(''); // 앞뒤 빈 줄 → 붙여넣기만 해도 간격 생김
};

let n = 0; const B = [];
for (const b of post.blocks) {
  if (b.img) { const ext = path.extname(b.img).slice(1).toLowerCase(); const name = `img/${String(++n).padStart(2, '0')}.${ext}`;
    fs.copyFileSync(path.resolve(base, b.img), path.join(outDir, name)); B.push({ t: 'img', src: name, alt: b.alt || '' }); }
  else { const s = b.txt.trim(); B.push({ t: 'txt', s: plain(s), h: rich(s) }); }
}
const items = B.map((b, i) => b.t === 'img'
  ? `<li class="blk" data-i="${i}"><span class="no">${i + 1}</span><img src="${b.src}" alt="${esc(b.alt)}" loading="lazy"><div class="row"><button data-copy="${i}">사진 복사</button><button class="sv" data-save="${i}" hidden>저장</button></div></li>`
  : `<li class="blk" data-i="${i}"><span class="no">${i + 1}</span><div class="rt">${b.h}</div><div class="row"><button data-copy="${i}">글 복사</button></div></li>`).join('\n');
const id = post.id || 'post';
const html = `<meta charset="utf-8"><title>${esc(id)} 복붙</title>
<style>
:root{--y:${C.theme};--ink:#211C17;--card:#FFFDF8;--red:${C.accent};--bg:#FBF3DC}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#2a241d;--card:#3a3128}}
:root[data-theme="dark"]{--bg:#2a241d;--card:#3a3128}
body{margin:0;background:var(--bg);color:var(--ink);font-family:system-ui,-apple-system,"Apple SD Gothic Neo","Malgun Gothic",sans-serif}
header{position:sticky;top:0;z-index:5;background:var(--y);color:#211C17;border-bottom:4px solid #211C17;padding:12px 16px}
h1{font-size:18px;margin:0 0 8px}.bar{display:flex;flex-wrap:wrap;gap:8px}
button{font:inherit;font-weight:700;border:3px solid #211C17;border-radius:12px;background:#FFFDF8;color:#211C17;padding:8px 12px;cursor:pointer;box-shadow:3px 3px 0 #211C17}
button.main{background:#211C17;color:var(--y)}button:focus-visible{outline:3px solid var(--red);outline-offset:2px}
#now{font-size:14px;margin-top:8px}.help{max-width:760px;margin:12px auto 0;padding:0 16px;font-size:14px;line-height:1.6}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .help{color:#f4ead4}}
ol{list-style:none;padding:16px;max-width:760px;margin:0 auto}
.blk{position:relative;background:var(--card);border:3px solid #211C17;border-radius:16px;padding:12px;margin-bottom:12px}
.blk.cur{outline:5px solid var(--red)}.blk.done{opacity:.55}
.no{position:absolute;top:-10px;left:-8px;background:#211C17;color:#F5C33B;border-radius:99px;padding:2px 9px;font-size:13px;font-weight:700}
.blk img{display:block;max-width:100%;max-height:420px;margin:0 auto;border-radius:8px}
.rt{margin:4px 0 8px;color:#211C17;background:#fff;border-radius:8px;padding:4px 10px}
.row{display:flex;gap:8px;justify-content:flex-end}
#toast{position:fixed;left:50%;bottom:24px;transform:translateX(-50%);background:#211C17;color:#F5C33B;padding:12px 18px;border-radius:99px;font-weight:700;display:none;z-index:9}
</style>
<header><h1>📋 ${esc(post.title)}</h1>
<div class="bar"><button id="ct">제목 복사</button><button class="main" id="nx">다음 조각 복사 ▶</button><button id="rs">처음부터</button><button id="tg">태그 복사</button></div>
<div id="now"></div></header>
<div class="help">사용법: [다음 조각 복사] → 네이버 글쓰기에 붙여넣기(Ctrl+V) → 다시 [다음 조각 복사]. 빨간 테두리가 지금 차례예요. 글은 굵게·형광펜·색·글자 크기·위아래 빈 줄까지 같이 복사돼서 엔터·스페이스를 따로 안 눌러도 돼요. 사진 복사가 막히면 [저장]이나 zip으로 올려 주세요.</div>
<ol id="list">
${items}
</ol><div id="toast"></div>
<script id="data" type="application/json">${JSON.stringify({ TITLE: post.title, TAGS: post.tags || '', B }).replace(/</g, '\\u003c')}</script>
<script>
const {TITLE,TAGS,B}=JSON.parse(document.getElementById('data').textContent);let cur=0;
const toast=m=>{const t=document.getElementById('toast');t.textContent=m;t.style.display='block';clearTimeout(t._h);t._h=setTimeout(()=>t.style.display='none',1600)};
async function copyText(s){try{await navigator.clipboard.writeText(s);return true}catch(e){const a=document.createElement('textarea');a.value=s;document.body.appendChild(a);a.select();let ok=false;try{ok=document.execCommand('copy')}catch(_){}a.remove();return ok}}
async function copyRich(h,s){try{await navigator.clipboard.write([new ClipboardItem({'text/html':new Blob([h],{type:'text/html'}),'text/plain':new Blob([s],{type:'text/plain'})})]);return true}catch(e){const d=document.createElement('div');d.contentEditable='true';d.innerHTML=h;d.style.cssText='position:fixed;left:-9999px';document.body.appendChild(d);const r=document.createRange();r.selectNodeContents(d);const g=getSelection();g.removeAllRanges();g.addRange(r);let ok=false;try{ok=document.execCommand('copy')}catch(_){}g.removeAllRanges();d.remove();return ok||copyText(s)}}
async function copyImg(src){try{const im=new Image();im.src=src;await im.decode();const c=document.createElement('canvas');c.width=im.naturalWidth;c.height=im.naturalHeight;c.getContext('2d').drawImage(im,0,0);const blob=await new Promise(r=>c.toBlob(r,'image/png'));await navigator.clipboard.write([new ClipboardItem({'image/png':blob})]);return true}catch(e){return false}}
async function copyBlock(i){const b=B[i];const ok=b.t==='img'?await copyImg(b.src):await copyRich(b.h,b.s);toast(ok?(i+1)+'번 '+(b.t==='img'?'사진':'글')+' 복사됨':'복사가 막혔어요. '+(b.t==='img'?'[저장]이나 zip으로 올려 주세요':'글을 직접 드래그해 주세요'));document.querySelector('[data-i="'+i+'"]').classList.add('done');return ok}
function mark(){document.querySelectorAll('.blk').forEach(e=>e.classList.toggle('cur',+e.dataset.i===cur));document.getElementById('now').textContent=cur<B.length?('지금 차례: '+(cur+1)+' / '+B.length+(B[cur].t==='img'?' (사진)':' (글)')):'끝! 마지막으로 [태그 복사] 하세요 🎉';const e=document.querySelector('[data-i="'+cur+'"]');if(e)e.scrollIntoView({block:'center',behavior:'smooth'})}
document.getElementById('nx').onclick=async()=>{if(cur>=B.length){toast('다 끝났어요');return}await copyBlock(cur);cur++;mark()};
document.getElementById('rs').onclick=()=>{cur=0;document.querySelectorAll('.blk').forEach(e=>e.classList.remove('done'));mark()};
document.getElementById('ct').onclick=async()=>toast(await copyText(TITLE)?'제목 복사됨':'복사가 막혔어요');
document.getElementById('tg').onclick=async()=>toast(await copyText(TAGS)?'태그 복사됨':'복사가 막혔어요');
let dl=null;(async()=>{try{dl=window.claude&&await window.claude.use('downloads')}catch(_){}if(dl)document.querySelectorAll('.sv').forEach(b=>b.hidden=false)})();
document.getElementById('list').addEventListener('click',async e=>{const s=e.target.closest('[data-save]');if(s&&dl){const b=B[+s.dataset.save];try{const blob=await(await fetch(b.src)).blob();await dl.save({filename:'${id}_'+b.src.split('/').pop(),data:blob});toast('저장 완료')}catch(_){toast('저장이 취소됐어요')}return}
 const c=e.target.closest('[data-copy]');if(c){const i=+c.dataset.copy;copyBlock(i);cur=i+1;mark()}});
mark();
</script>`;
fs.writeFileSync(path.join(outDir, 'index.html'), html);
const zip = path.resolve(outDir, '..', `${id}_images.zip`);
try { fs.rmSync(zip, { force: true }); execFileSync('zip', ['-qj', zip, ...fs.readdirSync(path.join(outDir, 'img')).map(f => path.join(outDir, 'img', f))]); } catch (_) { }
const t = B.filter(b => b.t === 'txt').reduce((a, b) => a + b.s.length, 0);
console.log(`조각 ${B.length}개 · 사진 ${n}장 · 글자 ${t}자 · 제목 ${post.title.length}자`);
console.log('files 맵(Artifact 올릴 때):', JSON.stringify(Object.fromEntries(B.filter(b => b.t === 'img').map(b => [b.src, path.resolve(outDir, b.src)]))));
