const fs=require('fs');const D=__dirname,P=D+'/pub';
fs.rmSync(P,{recursive:true,force:true});fs.mkdirSync(P+'/img',{recursive:true});
let n=0;
const img=(src,alt)=>{const ext=src.split('.').pop();const name=`img/${String(++n).padStart(2,'0')}.${ext}`;fs.copyFileSync(D+'/'+src,P+'/'+name);return {t:'img',src:name,alt}};
const esc0=s=>s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
const INK='#211C17',BRICK='#C8452D',HL='#FFE48A',GRAY='#8A8070';
const inl=s=>esc0(s).replace(/\*\*(.+?)\*\*/g,'<b>$1</b>').replace(/==(.+?)==/g,`<span style="background-color:${HL};font-weight:bold">$1</span>`).replace(/!!(.+?)!!/g,`<span style="color:${BRICK};font-weight:bold">$1</span>`).replace(/~~(.+?)~~/g,`<span style="color:${GRAY};font-size:13px">$1</span>`).replace(/(https:\/\/[^\s<]+)/g,'<a href="$1" style="color:#1A5FB4;font-weight:bold">$1</a>');
const plain=s=>s.replace(/^#{2,3} /gm,'').replace(/\*\*|==|!!|~~/g,'');
const P_=x=>`<p style="margin:0;line-height:1.9">${x}</p>`;
const rich=s=>{const L=s.split('\n').map(l=>{if(l.startsWith('## ')){const [n,...r]=l.slice(3).split('|');return P_(r.length?`<span style="font-size:15px;color:${BRICK};font-weight:bold">${esc0(n)}</span>`:'')+P_(`<span style="font-size:24px;font-weight:bold;color:${INK}">${inl(r.length?r.join('|'):n)}</span>`)}
 if(l.startsWith('### '))return P_(`<span style="font-size:19px;font-weight:bold;color:${INK}">${inl(l.slice(4))}</span>`);
 return l.trim()?P_(inl(l)):P_('<br>')});return [P_('<br>'),...L,P_('<br>')].join('')};
const txt=s=>({t:'txt',s:plain(s.trim()),h:rich(s.trim())});
const U='https://160plus.kr/?utm_source=naverblog&utm_medium=post&utm_campaign=p001';
const IL=[['갑목','상관','c06_갑목.jpg','==말과 아이디어가 돈이 되는 해==예요.\n정화가 갑목에게는 **"표현하는 힘"**이라 **기획·영업·발표**처럼 말로 하는 일이 수입으로 이어지기 쉬워요.\n!!⚠️ 조심!! 홧김에 한 말 한마디. 말이 무기인 해라 말실수도 크게 돌아와요.'],
['을목','식신','c07_을목.jpg','==재능으로 즐겁게 버는 해==예요.\n좋아서 하던 **취미나 부업이 돈이 되는 흐름**이 생겨요.\n!!⚠️ 조심!! 잘된다 싶을 때 욕심내서 여기저기 벌리는 투자.'],
['병화','겁재','c08_병화.jpg','==나를 드러내야 이기는 해==예요.\n경쟁자가 늘지만 그 속에서 **실력이 더 빛나요.**\n!!⚠️ 조심!! 동업이나 돈 빌려주기는 한 번 더 생각해 보세요.'],
['정화','비견','c09_정화.jpg','==내 편이 늘고 자신감이 오르는 해==예요.\n**친구·동료와 같이 하는 일**이 잘 풀려요.\n!!⚠️ 조심!! 고집 부리다가 좋은 조언을 놓치는 것.'],
['무토','정인','c10_무토.jpg','==배우고 인정받는 해==예요.\n**공부·자격증**, 그리고 **도와주는 어른(귀인) 운**이 좋아요.\n!!⚠️ 조심!! 배우는 데 돈이 생각보다 많이 나갈 수 있어요.'],
['기토','편인','c11_기토.jpg','==혼자 깊게 파고드는 해==예요.\n남들이 안 하는 분야를 파면 **나만의 무기**가 생겨요.\n!!⚠️ 조심!! 생각만 많고 실행이 늦어지는 것.'],
['경금','정관','c12_경금.jpg','==승진·인정·안정의 해==예요.\n**직장, 시험, 계약 운**이 좋아요.\n!!⚠️ 조심!! 안정에 기대서 멈춰 버리는 것.'],
['신금','편관','c13_신금.jpg','==단련되며 빛나는 해==예요.\n압박이 오지만 **이직·변화로 한 단계 올라갈 기회**예요.\n!!⚠️ 조심!! 스트레스로 잠과 건강이 무너지지 않게.'],
['임수','정재','c14_임수.jpg','==돈과 명예가 함께 오는 해==예요.\n**수입이 안정**되고 **연애·결혼 운**도 좋아요.\n!!⚠️ 조심!! 책임이 늘어서 생기는 피로.'],
['계수','편재','c15_계수.jpg','==큰 기회와 큰 책임의 해==예요.\n**승부수를 던질 타이밍**이 와요.\n!!⚠️ 조심!! 무리한 일정으로 체력이 바닥나는 것.']];
const B=[];
B.push(img('img/c01_표지.jpg','표지'));
B.push(txt(`올해 운세, **띠로만** 보셨나요?\n그런데 같은 양띠 친구랑 나랑 운이 똑같다고 생각하면 좀 이상하지 않나요?\n\n사주에서 **"나 자신"**을 뜻하는 건 띠가 아니라\n==태어난 날의 글자, 일간(日干)==이에요.\n\n오늘은 **2027년 정미년 운세를 일간 10가지로** 나눠서 한 번에 정리해 드릴게요.`));
B.push(img('img/s1_한눈에핵심.png','스티커 한눈에 핵심'));
B.push(img('img/c02_한눈에핵심.jpg','한눈에 핵심'));
B.push(txt(`✔ 2027년은 **정미년(丁未)**, ==촛불 같은 불 + 따뜻한 흙==이 만나는 해\n✔ 같은 해라도 **내 일간에 따라** 돈·일·인연 흐름이 달라요\n✔ 일간은 **갑목부터 계수까지 10가지**, 아래에서 내 것만 찾아 읽으면 돼요`));
B.push(txt(`## 01|2027년 정미년은 어떤 해?`));
B.push(img('img/c03_정미년.jpg','정미년'));
B.push(txt(`정미년은 하늘에 **정화(丁, 촛불 같은 불)**, 땅에 **미토(未, 여름 끝의 따뜻한 흙)**가 있는 해예요.\n띠로는 **붉은 양의 해**죠.\n\n불이 흙을 데우는 모양이라\n==새로 크게 벌리기보다 지금 가진 걸 다듬고 굳히기 좋은 해==로 봐요.\n\n~~참고로 사주에서는 설날이 아니라 입춘(2027년 2월 4일)부터 새해로 쳐요.~~`));
B.push(txt(`## 02|띠 운세와 일간 운세, 뭐가 달라요?`));
B.push(img('img/c04_띠vs일간.jpg','띠 vs 일간'));
B.push(txt(`**띠**는 태어난 **해**로 정해져서 같은 반 친구들이 거의 다 같아요.\n**일간**은 태어난 **날**로 정해져서 친구끼리도 다 달라요.\n\n그래서 ==내 얘기에 더 가까운 건 일간==이에요.`));
B.push(img('img/s2_냥TIP.png','스티커 냥냥 TIP'));
B.push(txt(`## 03|내 일간 1분 만에 찾는 법`));
B.push(img('img/c05_일간찾는법.jpg','일간 찾는 법'));
B.push(txt(`**①** 생년월일을 준비해요 ~~(양력·음력 둘 다 괜찮아요)~~\n**②** 만세력에 넣으면 **"○○일주"**가 나와요\n**③** 그 ==앞 글자가 내 일간==이에요. 예) 갑자일주 → **갑목**\n\n귀찮으면 글 맨 아래 링크에서 **생일만 넣으면 자동**으로 알려 줘요.`));
B.push(txt(`## 04|2027 일간별 운세 10가지`));
IL.forEach((d,i)=>{B.push(img('img/'+d[2],d[0]));B.push(txt(`### ${['①','②','③','④','⑤','⑥','⑦','⑧','⑨','⑩'][i]} ${d[0]} ~~(2027년 정화 = ${d[1]})~~\n${d[3]}`))});
B.push(img('img/c16_10일간한눈에.jpg','10일간 한눈에'));
B.push(txt(`📌 ==한 장으로 저장==해 두고 **가족·친구 일간**도 찾아보세요!`));
B.push(txt(`## 05|같은 갑목인데 왜 성격이 다를까?`));
B.push(img('img/c17_같은갑목다른MBTI.jpg','같은 갑목 다른 MBTI'));
B.push(txt(`같은 갑목이라도 **ENFP**는 기회가 오면 바로 뛰어들고, **ISTJ**는 계획부터 세워요.\n\n일간 10가지 × MBTI 16가지 = ==160가지 조합==\n운의 방향은 **일간**이, 그 운을 쓰는 방식은 **MBTI**가 보여 준다고 생각하면 쉬워요.`));
B.push(img('img/s3_QnA.png','스티커 자주 묻는 질문'));
B.push(img('img/c18_FAQ.jpg','FAQ'));
B.push(txt(`**Q. 띠 운세랑 뭐가 달라요?**\nA. 띠는 태어난 해, 일간은 태어난 날 기준이에요. ==일간이 "나"에 더 가까워요.==\n\n**Q. 2027년 양띠는 언제부터예요?**\nA. 사주는 ==입춘(2월 4일)부터== 새해예요. 1월생은 띠가 다를 수 있어요.\n\n**Q. 내 일간은 어떻게 알아요?**\nA. 만세력 "일주"의 앞 글자예요. 아래 링크에서는 ==생일만 넣으면 1분==이면 나와요.`));
B.push(img('img/s4_내번호.png','스티커 내 번호 찾기'));
B.push(txt(`## 06|내 일간 + MBTI로 160가지 중 내 번호 찾기\n\n제가 직접 만들어 운영하는 **"160+ 사주냥이"**에서\n**생일과 MBTI만** 넣으면 ==내 일간 · 160가지 중 내 번호 · 나만의 사주냥이 캐릭터==가 무료로 나와요.\n가입은 필요 없어요.\n\n👉 ${U}`));
B.push(img('img/c19_QR내번호찾기.jpg','QR'));
B.push(txt(`### 🐾 160+ 사주냥이 더 보기`));
B.push(img('end/e1.jpg','160냥이 도감'));
B.push(img('end/e2.jpg','크리스마스 배경화면'));
B.push(img('end/e3.jpg','이렇게 해요'));
B.push(txt(`**📚 같이 보면 좋은 글**\n- 갑목 ENFP 특징 ~~(다음 글로 올라와요)~~\n- 2027 정미년 띠별 운세 ~~(준비 중)~~\n\n💬 여러분 일간은 뭐였어요?\n댓글에 ==갑목 ENFP==처럼 남겨 주시면 **2027년 한 줄 운세** 달아 드릴게요!\n\n~~※ 사주 풀이는 재미와 참고용이에요.~~`));
const TITLE='2027 신년운세 일간별 총정리, 띠 말고 태어난 날로 보는 10가지 운';
const TAGS='#160플러스 #사주냥이 #사주MBTI #일간별운세 #2027운세 #정미년 #일간 #2027신년운세 #정미년운세 #무료사주';
const esc=s=>s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
const items=B.map((b,i)=>b.t==='img'
 ?`<li class="blk img" data-i="${i}"><span class="no">${i+1}</span><img src="${b.src}" alt="${b.alt}" loading="lazy"><div class="row"><button data-copy="${i}">사진 복사</button><button class="sv" data-save="${i}">저장</button></div></li>`
 :`<li class="blk txt" data-i="${i}"><span class="no">${i+1}</span><div class="rt">${b.h}</div><div class="row"><button data-copy="${i}">글 복사</button></div></li>`).join('\n');
const html=`<meta charset="utf-8"><title>2027 일간별 복붙</title>
<style>
:root{--y:#F5C33B;--ink:#211C17;--card:#FFFDF8;--red:#C8452D;--bg:#FBF3DC}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#2a241d;--card:#3a3128}}
:root[data-theme="dark"]{--bg:#2a241d;--card:#3a3128}
body{margin:0;background:var(--bg);color:var(--ink);font-family:system-ui,-apple-system,"Apple SD Gothic Neo","Malgun Gothic",sans-serif}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) body{color:#f4ead4}}
header{position:sticky;top:0;z-index:5;background:var(--y);color:#211C17;border-bottom:4px solid #211C17;padding:12px 16px}
h1{font-size:18px;margin:0 0 8px}
.bar{display:flex;flex-wrap:wrap;gap:8px}
button,.row a{font:inherit;font-weight:700;border:3px solid #211C17;border-radius:12px;background:#FFFDF8;color:#211C17;padding:8px 12px;cursor:pointer;text-decoration:none;box-shadow:3px 3px 0 #211C17}
button.main{background:#211C17;color:#F5C33B}
button:focus-visible,.row a:focus-visible{outline:3px solid var(--red);outline-offset:2px}
#now{font-size:14px;margin-top:8px}
ol{list-style:none;margin:0;padding:16px;max-width:760px;margin-inline:auto}
.blk{position:relative;background:var(--card);border:3px solid #211C17;border-radius:16px;padding:12px;margin-bottom:12px}
.blk.cur{outline:5px solid var(--red)}
.blk.done{opacity:.55}
.no{position:absolute;top:-10px;left:-8px;background:#211C17;color:#F5C33B;border-radius:99px;padding:2px 9px;font-size:13px;font-weight:700}
.blk img{display:block;max-width:100%;max-height:420px;margin:0 auto;border-radius:8px}
.rt{margin:4px 0 8px;color:#211C17;background:#fff;border-radius:8px;padding:4px 10px}
.row{display:flex;gap:8px;justify-content:flex-end}
#toast{position:fixed;left:50%;bottom:24px;transform:translateX(-50%);background:#211C17;color:#F5C33B;padding:12px 18px;border-radius:99px;font-weight:700;display:none;z-index:9}
.help{max-width:760px;margin:12px auto 0;padding:0 16px;font-size:14px;line-height:1.6}
</style>
<header><h1>📋 2027 신년운세 일간별 총정리 (p001)</h1>
<div class="bar"><button id="ct">제목 복사</button><button class="main" id="nx">다음 조각 복사 ▶</button><button id="rs">처음부터</button><button id="tg">태그 복사</button></div>
<div id="now">1번부터 시작해요</div></header>
<div class="help">사용법: [다음 조각 복사] 누르기 → 네이버 글쓰기에 붙여넣기(Ctrl+V) → 다시 [다음 조각 복사]. 빨간 테두리가 지금 차례예요. 사진 복사가 안 되면 [저장]이나 zip 파일로 올려 주세요. 글은 굵게·형광펜·색·글자 크기·위아래 빈 줄까지 같이 복사돼요. 엔터나 스페이스 따로 안 눌러도 돼요.</div>
<ol id="list">
${items}
</ol>
<div id="toast"></div>
<script id="data" type="application/json">${JSON.stringify({TITLE,TAGS,B}).replace(/</g,'\\u003c')}</script>
<script>
const {TITLE,TAGS,B}=JSON.parse(document.getElementById('data').textContent);
let cur=0;
const toast=m=>{const t=document.getElementById('toast');t.textContent=m;t.style.display='block';clearTimeout(t._h);t._h=setTimeout(()=>t.style.display='none',1600)};
async function copyText(s){try{await navigator.clipboard.writeText(s);return true}catch(e){const a=document.createElement('textarea');a.value=s;document.body.appendChild(a);a.select();let ok=false;try{ok=document.execCommand('copy')}catch(_){}a.remove();return ok}}
async function copyImg(src){try{const im=new Image();im.src=src;await im.decode();const c=document.createElement('canvas');c.width=im.naturalWidth;c.height=im.naturalHeight;c.getContext('2d').drawImage(im,0,0);
 const blob=await new Promise(r=>c.toBlob(r,'image/png'));await navigator.clipboard.write([new ClipboardItem({'image/png':blob})]);return true}catch(e){return false}}
async function copyRich(h,s){try{await navigator.clipboard.write([new ClipboardItem({'text/html':new Blob([h],{type:'text/html'}),'text/plain':new Blob([s],{type:'text/plain'})})]);return true}catch(e){const d=document.createElement('div');d.contentEditable='true';d.innerHTML=h;d.style.cssText='position:fixed;left:-9999px';document.body.appendChild(d);const r=document.createRange();r.selectNodeContents(d);const g=getSelection();g.removeAllRanges();g.addRange(r);let ok=false;try{ok=document.execCommand('copy')}catch(_){}g.removeAllRanges();d.remove();return ok||copyText(s)}}
async function copyBlock(i){const b=B[i];const ok=b.t==='img'?await copyImg(b.src):await copyRich(b.h,b.s);
 toast(ok?(i+1)+'번 '+(b.t==='img'?'사진':'글')+' 복사됨':'복사가 막혔어요. '+(b.t==='img'?'[저장]이나 zip으로 올려 주세요':'글을 직접 드래그해 주세요'));
 document.querySelector('[data-i="'+i+'"]').classList.add('done');return ok}
function mark(){document.querySelectorAll('.blk').forEach(e=>e.classList.toggle('cur',+e.dataset.i===cur));
 document.getElementById('now').textContent=cur<B.length?('지금 차례: '+(cur+1)+' / '+B.length+(B[cur].t==='img'?' (사진)':' (글)')):'끝! 마지막으로 [태그 복사] 하세요 🎉';
 const e=document.querySelector('[data-i="'+cur+'"]');if(e)e.scrollIntoView({block:'center',behavior:'smooth'})}
document.getElementById('nx').onclick=async()=>{if(cur>=B.length){toast('다 끝났어요');return}await copyBlock(cur);cur++;mark()};
document.getElementById('rs').onclick=()=>{cur=0;document.querySelectorAll('.blk').forEach(e=>e.classList.remove('done'));mark()};
document.getElementById('ct').onclick=async()=>toast(await copyText(TITLE)?'제목 복사됨':'복사가 막혔어요');
document.getElementById('tg').onclick=async()=>toast(await copyText(TAGS)?'태그 복사됨':'복사가 막혔어요');
let dl=null;document.querySelectorAll('.sv').forEach(b=>b.hidden=true);
(async()=>{try{dl=window.claude&&await window.claude.use('downloads')}catch(_){}if(dl)document.querySelectorAll('.sv').forEach(b=>b.hidden=false)})();
document.getElementById('list').addEventListener('click',async e=>{const s=e.target.closest('[data-save]');if(s&&dl){const b=B[+s.dataset.save];try{const blob=await (await fetch(b.src)).blob();await dl.save({filename:'p001_'+b.src.split('/').pop(),data:blob});toast('저장 완료')}catch(_){toast('저장이 취소됐어요')}}});
document.getElementById('list').addEventListener('click',e=>{const b=e.target.closest('[data-copy]');if(b){const i=+b.dataset.copy;copyBlock(i);cur=i+1;mark()}});
mark();
</script>`;
fs.writeFileSync(P+'/index.html',html);
fs.writeFileSync(D+'/blocks.json',JSON.stringify({TITLE,TAGS,B},null,1));
console.log(B.length,'blocks',n,'imgs');
