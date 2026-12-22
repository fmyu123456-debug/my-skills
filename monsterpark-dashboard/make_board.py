"""공유용 일정표(사이트 /board/)를 일정 도감 index.html에서 만든다: 수정 채팅·전화번호·캘린더 연결을 빼고, 비밀번호로 예약 서버에서 읽는다."""
import re, shutil, pathlib
here = pathlib.Path(__file__).parent; dst = here.parent / 'monsterpark-booking' / 'board'
s = (here / 'index.html').read_text(); book = (here.parent / 'monsterpark-booking' / 'book.html').read_text()
api = re.search(r"BOOK_API='([^']+)'", book).group(1)
def r(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a); s = s.replace(a, b)
def cut(a, b, new=''):
    global s
    assert s.count(a) == 1 and s.count(b) >= 1, (a, b); i = s.index(a); j = s.index(b, i); s = s[:i] + new + s[j:]
s = re.sub(r'<meta name="claude:search"[^>]*>', '<meta name="robots" content="noindex,nofollow">\n<meta name="referrer" content="no-referrer">', s)
r('몬스터파크 일정 도감</title>', '몬스터파크 일정표</title>\n<meta name="theme-color" content="#0a0a0a"><link rel="manifest" href="/app/board.webmanifest"><link rel="icon" href="/app/icon-192.png"><link rel="apple-touch-icon" href="/app/apple.png">'); r('<h1 id="h1">몬스터파크 일정 도감</h1>', '<h1>몬스터파크 일정표</h1>')
cut('.wrap{padding-bottom:120px}', '</style>', '''#gate{position:fixed;inset:0;z-index:9;background:#0a0a0a;color:#fff;display:grid;place-content:center;justify-items:center;gap:14px;padding:24px;text-align:center}
#gate img{width:170px;height:170px}#gate label{font-weight:700;font-size:18px}
#key{width:min(300px,80vw);height:54px;border:0;border-radius:14px;padding:0 16px;font-size:18px;text-align:center;background:#fff;color:#17181c}
#gate button{width:min(300px,80vw);height:54px;border-radius:14px;background:#d81f26;color:#fff;font-weight:700;font-size:18px;text-align:center}#gate button:disabled{opacity:.5}
#gerr{min-height:26px;margin:0;color:#ff9a9d}
''')
cut('<section id="chat"', '<script>', '''<form id="gate" hidden><img src="logo.png" alt="몬스터파크 로고"><label for="key">일정표 비밀번호</label><input id="key" type="password" autocomplete="current-password" autocapitalize="off" spellcheck="false" maxlength="60"><button id="enter">열기</button><p id="gerr" role="alert"></p></form>
''')
r('placeholder="이름, 작품, 수업, 전화번호"', 'placeholder="이름, 수업"')
r(',["pla","플랜테"],["etc","기타"]', '')
# 공유용은 몬스터파크만, 매출 없이
cut('<nav id="brand"', '<div id="msg"'); r('brand:"all",view', 'brand:"mon",view'); r('const BOARD=false,MONEY=true', 'const BOARD=true,MONEY=false')
cut('// 체험단 블로그·인스타 바로 열기', 'function item(e){'); r('!BOARD&&e.cat==="rev"&&h("span",{class:"sns"},snsLinks(e).map(([n,u])=>h("a",{href:u,target:"_blank",rel:"noopener noreferrer"},n))),', '')
cut('/* ---------- 단체 문자', '// 위 선택 단추' if s.index('// 위 선택 단추') > s.index('/* ---------- 단체 문자') else 'function draw(){'); r('head(m);group();', 'head(m);')
cut('if($("grp")){', 'if($("brand"))$("brand").onclick')
r('<img src="plantae.svg" alt="플랜테갤러리 로고" width="172" height="172" hidden>', '')
r('const SRV="Google Calendar",TOOL="list_events",HOL="ko.south_korea#holiday@group.v.calendar.google.com",POLL=60000', 'const POLL=300000')
r('off=new Set(),mcp=null,', 'off=new Set(),'); r('"mp-cal-pref",', '"mp-board-pref",'); r('"mp-cal-pref")', '"mp-board-pref")')
r('"구글 캘린더에서 열기"', '"열기"'); r('캘린더 연결 중</span>', '일정 불러오는 중</span>'); r('textContent="캘린더 연결 중"', 'textContent="일정 불러오는 중"')
cut('/* ---------- 구글 캘린더 연결', '/* ---------- 머리 그림', '''/* ---------- 예약 서버에서 읽기 (보기 전용) ---------- */
const API="%s",KEY="mp-board-key";let key="",lo="",hi="",busy=false;
try{key=localStorage.getItem(KEY)||""}catch{}
// 공유 링크 뒤의 #열쇠 로 비밀번호를 치지 않고 바로 연다 (# 뒤는 사이트 서버로 보내지지 않는다)
const fromLink=()=>{try{return decodeURIComponent(location.hash.slice(1)).trim()}catch{return""}};key=fromLink()||key;
addEventListener("hashchange",()=>{const k=fromLink();if(k&&k!==key){key=k;load()}});
const TXT={key:"비밀번호가 맞지 않아요.",locked:"비밀번호를 여러 번 틀려 잠시 잠겼어요. 10분 뒤에 다시 해 주세요.",off:"지금은 일정표 공유가 꺼져 있어요."};
function gate(t){$("gate").hidden=false;$("gerr").textContent=t||"";$("key").focus()}
function say(){const M=$("msg");M.hidden=!errs.size;if(errs.size)M.replaceChildren("일정을 새로 불러오지 못했어요. 인터넷 연결을 확인해 주세요.",h("button",{onclick:load},"다시 시도"))}
function need(){}
async function load(){
  if(busy||!key)return;busy=true;$("enter").disabled=true;$("live").className="wait";$("livet").textContent="불러오는 중";let r=null;
  try{r=await(await fetch(API,{method:"POST",headers:{"Content-Type":"text/plain;charset=utf-8"},body:JSON.stringify({board:key})})).json()}catch{}
  busy=false;$("enter").disabled=false;
  if(r&&TXT[r.code]){raw.clear();stamp.clear();errs.clear();rebuild();say();draw();if(r.code!=="locked"){key="";try{localStorage.removeItem(KEY)}catch{}}return gate(TXT[r.code])}
  if(!r?.ok||!Array.isArray(r.list)){errs.set("x",{});say();draw();if(!$("gate").hidden)$("gerr").textContent="서버가 답하지 않아요. 잠시 뒤 다시 해 주세요.";return}
  try{localStorage.setItem(KEY,key)}catch{}
  lo=kst(r.from).slice(0,7);hi=kst(r.to-1).slice(0,7);raw.clear();stamp.clear();errs.clear();
  for(let m=lo;m<=hi;m=addM(m,1)){raw.set(m,[]);stamp.set(m,r.at||Date.now())}
  const seen=new Map();
  for(const x of r.list){const id=x.t+x.a,n=(seen.get(id)||0)+1;seen.set(id,n);const k=t=>x.d?{date:kst(t).slice(0,10)}:{dateTime:new Date(t).toISOString()};
    const m=kst(Math.max(x.a,r.from)).slice(0,7);raw.get(m)?.push({id:id+"#"+n,summary:x.t,start:k(x.a),end:k(x.b),created:new Date(x.c).toISOString(),description:x.m?"요청사항: "+x.m:""})}
  $("gate").hidden=true;$("key").value="";say();rebuild();draw()}
$("gate").onsubmit=e=>{e.preventDefault();key=$("key").value.trim();if(!key)return gate("비밀번호를 적어 주세요.");$("gerr").textContent="확인하는 중…";load()};
setInterval(()=>{if(!document.hidden)load()},POLL);
document.addEventListener("visibilitychange",()=>{const s=[...stamp.values()][0]||0;if(!document.hidden&&Date.now()-s>POLL)load()});

''' % api)
r('$("live").onclick=retry', '$("live").onclick=load')
r('S.sel=m===today().slice(0,7)?today():m+"-01"}', 'if(lo&&(m<lo||m>hi))return;S.sel=m===today().slice(0,7)?today():m+"-01"}')
r('S.sel=add(S.sel,7*n);else', '{const k=add(S.sel,7*n);if(lo&&(k.slice(0,7)<lo||k.slice(0,7)>hi))return;S.sel=k}else')
cut('addEventListener("claude:export"', 'async function start(d)')
cut('async function start(d)', '</script>', 'draw();setInterval(tick,20000);key?load():gate();\n}\n')
for w in ('claude', 'mcp', 'list_events', 'google.com/calendar'): assert w not in s, w
(dst / 't').mkdir(parents=True, exist_ok=True); (dst / 'index.html').write_text(s)
shutil.copy(here / 'logo.png', dst)
for f in (here / 't').glob('*.webp'): shutil.copy(f, dst / 't')
