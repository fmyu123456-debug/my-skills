"""공유용 일정표(사이트 /board/)와 직원용 일정표(/staff/cal.html)를 일정 도감 index.html에서 만든다: 수정 채팅·전화번호·캘린더 연결을 빼고, 비밀번호로 예약 서버에서 읽는다."""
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
cut('/* ---------- 단체 문자', '// 위 선택 단추' if s.index('// 위 선택 단추') > s.index('/* ---------- 단체 문자') else 'function draw(){'); r('head(m);group();drawAsk();', 'head(m);')
cut('if($("grp")){', 'if($("brand"))$("brand").onclick')
r('<img src="plantae.svg" alt="플랜테갤러리 로고" width="172" height="172" hidden>', '')
r('const SRV="Google Calendar",TOOL="list_events",HOL="ko.south_korea#holiday@group.v.calendar.google.com",POLL=60000', 'const POLL=300000')
r('off=new Set(),mcp=null,', 'off=new Set(),'); r('"mp-cal-pref",', '"mp-board-pref",'); r('"mp-cal-pref")', '"mp-board-pref")')
r('"구글 캘린더에서 열기"', '"열기"'); r('캘린더 연결 중</span>', '일정 불러오는 중</span>'); r('textContent="캘린더 연결 중"', 'textContent="일정 불러오는 중"')
# 여쭤보기 칸(손님 문자)은 대표 화면에만 있다. 주문의 보류 표시는 직원도 본다
cut('/* 여쭤보기 */', '/* 버드에 송장 전달 */'); r('<section id="qa" aria-label="여쭤보기"></section>\n', '')
cut('/* 방문 저장 */', '/* 방문 저장 끝 */', '''/* 방문 저장 */
async function putVis(e,v){
  const r=await(await fetch(API,{method:"POST",headers:{"Content-Type":"text/plain;charset=utf-8"},body:JSON.stringify({staff:key,mark:{id:e.eid,v}})})).json();
  if(!r||!r.ok||r.v!==v)throw 0;for(const l of raw.values())for(const x of l)if(x.id===e.id)x.description=withVis(x.description,v);rebuild();draw()}
''')
# 제작 상태·컴플레인은 플랜테 직원 열쇠로만 저장된다. 재발송 일정은 서버가 원래 주문에서 직접 옮겨 만든다
cut('// 재발송 일정: 받는 분', '/* 주문 저장 끝 */', '''/* 주문 저장 */
async function send(o){const r=await(await fetch(API,{method:"POST",headers:{"Content-Type":"text/plain;charset=utf-8"},body:JSON.stringify({staff:key,order:o})})).json();if(!r||!r.ok)throw 0}
async function putMark(e,k,v){await send({id:e.eid,k,v});for(const l of raw.values())for(const x of l)if(x.id===e.id)x.description=withLine(x.description,k,v);rebuild();draw()}
async function putRedo(e,day,why){await send({id:e.eid,k:"재발송",v:why,day});await load()}
''')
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
# 공휴일: 보기 전용 페이지는 캘린더를 못 읽어 여기 적어 둔다(구글 '대한민국의 휴일', 2027년 말까지). 해가 바뀌면 이어서 적는다
OFF = '2026-12-25 크리스마스,2027-01-01 새해첫날,2027-02-07 설날,2027-02-08 설날 연휴,2027-02-09 쉬는 날 설날,2027-03-01 삼일절,2027-05-01 노동절,2027-05-03 쉬는 날 노동절,2027-05-05 어린이날,2027-05-13 부처님오신날,2027-06-06 현충일,2027-07-17 제헌절,2027-07-19 쉬는 날 제헌절,2027-08-15 광복절,2027-08-16 쉬는 날 광복절,2027-09-14 추석 연휴,2027-09-15 추석,2027-09-16 추석 연휴,2027-10-03 개천절,2027-10-04 쉬는 날 개천절,2027-10-09 한글날,2027-10-11 쉬는 날 한글날,2027-12-25 크리스마스,2027-12-27 쉬는 날 크리스마스'
DAYS = '2026-12-24 크리스마스 이브,2026-12-31 섣달 그믐날,2027-04-05 식목일,2027-05-08 어버이날,2027-05-15 스승의날,2027-10-01 국군의날,2027-12-24 크리스마스 이브,2027-12-31 섣달 그믐날'
r('let hol=new Map(),', 'let hol=new Map([["%s",true],["%s",false]].flatMap(([t,off])=>t.split(",").map(x=>[x.slice(0,10),{name:x.slice(11),off}]))),' % (OFF, DAYS))
r('S.sel=m===today().slice(0,7)?today():m+"-01"}', 'if(lo&&(m<lo||m>hi))return;S.sel=m===today().slice(0,7)?today():m+"-01"}')
r('S.sel=add(S.sel,7*n);else', '{const k=add(S.sel,7*n);if(lo&&(k.slice(0,7)<lo||k.slice(0,7)>hi))return;S.sel=k}else')
cut('addEventListener("claude:export"', 'async function start(d)')
cut('async function start(d)', '</script>', 'draw();setInterval(tick,20000);key?load():gate();\n}\n')
for w in ('claude', 'mcp', 'list_events', 'google.com/calendar'): assert w not in s, w
(dst / 't').mkdir(parents=True, exist_ok=True); (dst / 'index.html').write_text(s)
shutil.copy(here / 'logo.png', dst)
for f in (here / 't').glob('*.webp'): shutil.copy(f, dst / 't')

# ---------- 직원용 일정표: 같은 달력을 직원 열쇠로 읽는다. 브랜드는 열쇠로 정해지고, 오늘부터 90일치만 온다 ----------
dst = here.parent / 'monsterpark-booking' / 'staff'
r('<title>몬스터파크 일정표</title>\n<meta name="theme-color" content="#0a0a0a"><link rel="manifest" href="/app/board.webmanifest">', '<title>일정표</title>\n<meta name="theme-color" content="#0a0a0a">')
r('<h1>몬스터파크 일정표</h1>', '<h1 id="h1">일정표</h1>')
r('alt="몬스터파크 로고" width="172" height="172"></div>', 'alt="몬스터파크 로고" width="172" height="172" hidden><img src="plantae.svg" alt="플랜테갤러리 로고" width="172" height="172" hidden></div>')
r('<div class="wrap">\n<div id="msg"', '<div class="wrap">\n<nav id="tab" aria-label="화면 고르기"><a href="cal.html" aria-current="page">일정표</a><a id="todo" href="./?todo">오늘 할 일</a></nav>\n<div id="msg"')
r('#gate{position:fixed', '#tab{display:grid;grid-template-columns:1fr 1fr;gap:8px;max-width:640px;margin:14px 0}#tab a{display:grid;place-items:center;min-height:56px;border:1.5px solid var(--line);border-radius:12px;font-size:19px;font-weight:700;color:inherit;text-decoration:none}#tab [aria-current]{background:var(--ink);border-color:var(--ink);color:var(--bg)}\n#gate{position:fixed')
cut('#gate{position:fixed', '</style>')
cut('<form id="gate" hidden>', '<script>')
r('["mon","몬스터파크"]];', '["mon","몬스터파크"],["pla","플랜테"]];')
r('src:`t/${n}.webp`', 'src:`../board/t/${n}.webp`')
s = s.replace('"mp-board-pref"', '"mp-staff-pref"'); r('KEY="mp-board-key"', 'KEY="mp-staff-key"'); r('const POLL=300000', 'const POLL=60000')
cut('const TXT={', 'function say(){', '''const NAME={pla:"플랜테갤러리",mon:"몬스터파크"},BAD=/^(key|locked|off)$/;
function look(b){S.brand=b==="플랜테갤러리"?"pla":"mon";const[m,p]=document.querySelectorAll(".logo img");m.hidden=S.brand==="pla";p.hidden=!m.hidden;$("h1").textContent=document.title=NAME[S.brand]+" 일정표";document.body.classList.toggle("pla",S.brand==="pla");$("q").placeholder=S.brand==="pla"?"이름, 작품":"이름, 수업";art()}
const home=()=>location.replace("./?todo"+(key?"#"+encodeURIComponent(key):""));
''')
cut('async function load(){', 'setInterval(()=>{if(!document.hidden)load()}', '''function put(r){
  look(r.brand);const from=Date.parse(r.days[0].day+"T00:00:00+09:00"),to=from+90*DAY;
  lo=kst(from).slice(0,7);hi=kst(to-1).slice(0,7);raw.clear();stamp.clear();errs.clear();
  for(let m=lo;m<=hi;m=addM(m,1)){raw.set(m,[]);stamp.set(m,r.at||Date.now())}
  const seen=new Map();
  for(const x of r.list){const id=x.t+x.a,n=(seen.get(id)||0)+1;seen.set(id,n);const k=t=>x.d?{date:kst(t).slice(0,10)}:{dateTime:new Date(t).toISOString()};
    raw.get(kst(Math.max(x.a,from)).slice(0,7))?.push({id:id+"#"+n,summary:x.t,start:k(x.a),end:k(x.b),eid:x.id,description:withVis(x.m,x.v)})}
  for(const d of r.days)if(d.list.length)raw.get(d.day.slice(0,7))?.push({id:"todo"+d.day,summary:"[할일] "+NAME[S.brand],start:{date:d.day},end:{date:add(d.day,1)},description:d.list.join("\\n")});
  say();rebuild();draw()}
async function load(){
  if(busy)return;if(!key)return home();busy=true;const asked=key;$("live").className="wait";$("livet").textContent="불러오는 중";let r=null;
  try{r=await(await fetch(API,{method:"POST",headers:{"Content-Type":"text/plain;charset=utf-8"},body:JSON.stringify({staff:key})})).json()}catch{}
  busy=false;if(asked!==key)return load();if(r&&BAD.test(r.code))return home();
  if(!r?.ok||!Array.isArray(r.list)||!Array.isArray(r.days)){errs.set("x",{});say();return draw()}
  try{localStorage.setItem(KEY,key);localStorage.setItem("staff-brand-"+key,r.brand);sessionStorage.setItem("staff-last",JSON.stringify({key,r}))}catch{}
  put(r)}
''')
r('draw();setInterval(tick,20000);key?load():gate();', '''$("todo").onclick=e=>{e.preventDefault();location.href="./?todo"+(key?"#"+encodeURIComponent(key):"")};
try{const b=localStorage.getItem("staff-brand-"+key);if(b)look(b)}catch{}
draw();setInterval(tick,20000);
// 할 일 화면에서 방금 읽은 것을 먼저 보여 주고 새로 읽는다
try{const l=JSON.parse(sessionStorage.getItem("staff-last")||"null");if(l&&l.key===key)put(l.r)}catch{}
load();''')
for w in ('gate(', '$("gate")', '$("key")', '$("enter")'): assert w not in s, w
(dst / 'cal.html').write_text(s); (dst / 'p').mkdir(exist_ok=True)
for f in (here / 'p').glob('*.webp'): shutil.copy(f, dst / 'p')
