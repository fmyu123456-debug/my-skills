const fs=require('fs');const D=__dirname,P=D+'/pub';
fs.rmSync(P,{recursive:true,force:true});fs.mkdirSync(P+'/img',{recursive:true});
let n=0;
const img=(src,alt)=>{const ext=src.split('.').pop();const name=`img/${String(++n).padStart(2,'0')}.${ext}`;fs.copyFileSync(D+'/'+src,P+'/'+name);return {t:'img',src:name,alt}};
const txt=s=>({t:'txt',s:s.trim()});
const U='https://160plus.kr/?utm_source=naverblog&utm_medium=post&utm_campaign=p001';
const IL=[['갑목','상관','c06_갑목.jpg','말과 아이디어가 돈이 되는 해예요. 정화가 갑목에게는 "표현하는 힘"이라 기획·영업·발표처럼 말로 하는 일이 수입으로 이어지기 쉬워요.\n조심할 건 홧김에 한 말 한마디. 말이 무기인 해라 말실수도 크게 돌아와요.'],
['을목','식신','c07_을목.jpg','재능으로 즐겁게 버는 해예요. 좋아서 하던 취미나 부업이 돈이 되는 흐름이 생겨요.\n다만 잘된다 싶을 때 욕심내서 여기저기 벌리는 투자는 조심.'],
['병화','겁재','c08_병화.jpg','나를 드러내야 이기는 해예요. 경쟁자가 늘지만 그 속에서 실력이 더 빛나요.\n동업이나 돈 빌려주기는 한 번 더 생각해 보세요.'],
['정화','비견','c09_정화.jpg','내 편이 늘고 자신감이 오르는 해예요. 친구·동료와 같이 하는 일이 잘 풀려요.\n고집 부리다가 좋은 조언을 놓치지 않게만 조심.'],
['무토','정인','c10_무토.jpg','배우고 인정받는 해예요. 공부·자격증, 그리고 도와주는 어른(귀인) 운이 좋아요.\n배우는 데 돈이 생각보다 많이 나갈 수 있어요.'],
['기토','편인','c11_기토.jpg','혼자 깊게 파고드는 해예요. 남들이 안 하는 분야를 파면 나만의 무기가 생겨요.\n생각만 많고 실행이 늦어지는 건 조심.'],
['경금','정관','c12_경금.jpg','승진·인정·안정의 해예요. 직장, 시험, 계약 운이 좋아요.\n안정에 기대서 멈춰 버리지 않는 게 포인트.'],
['신금','편관','c13_신금.jpg','단련되며 빛나는 해예요. 압박이 오지만 이직·변화로 한 단계 올라갈 기회예요.\n스트레스로 잠과 건강이 무너지지 않게 챙기세요.'],
['임수','정재','c14_임수.jpg','돈과 명예가 함께 오는 해예요. 수입이 안정되고 연애·결혼 운도 좋아요.\n책임이 늘어서 생기는 피로는 미리 대비하세요.'],
['계수','편재','c15_계수.jpg','큰 기회와 큰 책임의 해예요. 승부수를 던질 타이밍이 와요.\n무리한 일정으로 체력이 바닥나지 않게 조심.']];
const B=[];
B.push(img('img/c01_표지.jpg','표지'));
B.push(txt(`올해 운세, 띠로만 보셨나요?\n그런데 같은 양띠 친구랑 나랑 운이 똑같다고 생각하면 좀 이상하지 않나요?\n\n사주에서 "나 자신"을 뜻하는 건 띠가 아니라 태어난 날의 글자, 일간(日干)이에요.\n오늘은 2027년 정미년 운세를 일간 10가지로 나눠서 한 번에 정리해 드릴게요.`));
B.push(img('img/s1_한눈에핵심.png','스티커 한눈에 핵심'));
B.push(img('img/c02_한눈에핵심.jpg','한눈에 핵심'));
B.push(txt(`✔ 2027년은 정미년(丁未), 촛불 같은 불(정화)과 따뜻한 흙(미토)이 만나는 해\n✔ 같은 해라도 내 일간에 따라 돈·일·인연 흐름이 달라요\n✔ 일간은 갑목부터 계수까지 10가지, 아래에서 내 것만 찾아 읽으면 돼요`));
B.push(txt(`01 2027년 정미년은 어떤 해?`));
B.push(img('img/c03_정미년.jpg','정미년'));
B.push(txt(`정미년은 하늘에 정화(丁, 촛불 같은 불), 땅에 미토(未, 여름 끝의 따뜻한 흙)가 있는 해예요. 띠로는 붉은 양의 해죠.\n\n불이 흙을 데우는 모양이라 새로 크게 벌리기보다는 지금 가진 걸 다듬고 굳히기 좋은 해로 봐요.\n참고로 사주에서는 설날이 아니라 입춘(2027년 2월 4일)부터 새해로 쳐요.`));
B.push(txt(`02 띠 운세와 일간 운세, 뭐가 달라요?`));
B.push(img('img/c04_띠vs일간.jpg','띠 vs 일간'));
B.push(txt(`띠는 태어난 해로 정해져서 같은 반 친구들이 거의 다 같아요.\n일간은 태어난 날로 정해져서 친구끼리도 다 달라요.\n그래서 "내 얘기"에 더 가까운 건 일간이에요.`));
B.push(img('img/s2_냥TIP.png','스티커 냥냥 TIP'));
B.push(txt(`03 내 일간 1분 만에 찾는 법`));
B.push(img('img/c05_일간찾는법.jpg','일간 찾는 법'));
B.push(txt(`① 생년월일을 준비해요 (양력·음력 둘 다 괜찮아요)\n② 만세력에 넣으면 "○○일주"가 나와요\n③ 그 앞 글자가 내 일간이에요. 예) 갑자일주 → 갑목\n\n귀찮으면 글 맨 아래 링크에서 생일만 넣으면 자동으로 알려 줘요.`));
B.push(txt(`04 2027 일간별 운세 10가지`));
IL.forEach((d,i)=>{B.push(img('img/'+d[2],d[0]));B.push(txt(`${['①','②','③','④','⑤','⑥','⑦','⑧','⑨','⑩'][i]} ${d[0]} (2027년 정화 = ${d[1]})\n${d[3]}`))});
B.push(img('img/c16_10일간한눈에.jpg','10일간 한눈에'));
B.push(txt(`한 장으로 저장해 두고 가족·친구 일간도 찾아보세요 📌`));
B.push(txt(`05 같은 갑목인데 왜 성격이 다를까?`));
B.push(img('img/c17_같은갑목다른MBTI.jpg','같은 갑목 다른 MBTI'));
B.push(txt(`같은 갑목이라도 ENFP는 기회가 오면 바로 뛰어들고, ISTJ는 계획부터 세워요.\n일간 10가지에 MBTI 16가지를 곱하면 160가지 조합이 나와요. 운의 방향은 일간이, 그 운을 쓰는 방식은 MBTI가 보여 준다고 생각하면 쉬워요.`));
B.push(img('img/s3_QnA.png','스티커 자주 묻는 질문'));
B.push(img('img/c18_FAQ.jpg','FAQ'));
B.push(txt(`Q. 띠 운세랑 뭐가 달라요?\nA. 띠는 태어난 해, 일간은 태어난 날 기준이에요. 일간이 "나"에 더 가까워요.\n\nQ. 2027년 양띠는 언제부터예요?\nA. 사주는 입춘(2월 4일)부터 새해예요. 1월생은 띠가 다를 수 있어요.\n\nQ. 내 일간은 어떻게 알아요?\nA. 만세력 "일주"의 앞 글자예요. 아래 링크에서는 생일만 넣으면 1분이면 나와요.`));
B.push(img('img/s4_내번호.png','스티커 내 번호 찾기'));
B.push(txt(`06 내 일간 + MBTI로 160가지 중 내 번호 찾기\n\n제가 직접 만들어 운영하는 "160+ 사주냥이"에서 생일과 MBTI만 넣으면 내 일간, 160가지 중 내 번호, 나만의 사주냥이 캐릭터가 무료로 나와요. 가입은 필요 없어요.\n\n👉 ${U}`));
B.push(img('img/c19_QR내번호찾기.jpg','QR'));
B.push(txt(`🐾 160+ 사주냥이 더 보기`));
B.push(img('end/e1.jpg','160냥이 도감'));
B.push(img('end/e2.jpg','크리스마스 배경화면'));
B.push(img('end/e3.jpg','이렇게 해요'));
B.push(txt(`📚 같이 보면 좋은 글\n- 갑목 ENFP 특징 (다음 글로 올라와요)\n- 2027 정미년 띠별 운세 (준비 중)\n\n💬 여러분 일간은 뭐였어요? 댓글에 "갑목 ENFP"처럼 남겨 주시면 2027년 한 줄 운세 달아 드릴게요!\n\n※ 사주 풀이는 재미와 참고용이에요.`));
const TITLE='2027 신년운세 일간별 총정리, 띠 말고 태어난 날로 보는 10가지 운';
const TAGS='#160플러스 #사주냥이 #사주MBTI #일간별운세 #2027운세 #정미년 #일간 #2027신년운세 #정미년운세 #무료사주';
const esc=s=>s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
const items=B.map((b,i)=>b.t==='img'
 ?`<li class="blk img" data-i="${i}"><span class="no">${i+1}</span><img src="${b.src}" alt="${b.alt}" loading="lazy"><div class="row"><button data-copy="${i}">사진 복사</button><button class="sv" data-save="${i}">저장</button></div></li>`
 :`<li class="blk txt" data-i="${i}"><span class="no">${i+1}</span><pre>${esc(b.s)}</pre><div class="row"><button data-copy="${i}">글 복사</button></div></li>`).join('\n');
const html=`<title>2027 일간별 복붙</title>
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
pre{white-space:pre-wrap;font:inherit;line-height:1.7;margin:4px 0 8px}
.row{display:flex;gap:8px;justify-content:flex-end}
#toast{position:fixed;left:50%;bottom:24px;transform:translateX(-50%);background:#211C17;color:#F5C33B;padding:12px 18px;border-radius:99px;font-weight:700;display:none;z-index:9}
.help{max-width:760px;margin:12px auto 0;padding:0 16px;font-size:14px;line-height:1.6}
</style>
<header><h1>📋 2027 신년운세 일간별 총정리 (p001)</h1>
<div class="bar"><button id="ct">제목 복사</button><button class="main" id="nx">다음 조각 복사 ▶</button><button id="rs">처음부터</button><button id="tg">태그 복사</button></div>
<div id="now">1번부터 시작해요</div></header>
<div class="help">사용법: [다음 조각 복사] 누르기 → 네이버 글쓰기에 붙여넣기(Ctrl+V) → 다시 [다음 조각 복사]. 빨간 테두리가 지금 차례예요. 사진 복사가 안 되면 [저장]이나 zip 파일로 올려 주세요. 짧은 "01~06" 한 줄 글은 네이버에서 '소제목'으로 바꿔 주세요.</div>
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
async function copyBlock(i){const b=B[i];const ok=b.t==='img'?await copyImg(b.src):await copyText(b.s);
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
