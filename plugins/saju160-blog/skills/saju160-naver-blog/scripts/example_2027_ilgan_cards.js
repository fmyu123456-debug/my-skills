const {chromium}=require('playwright');const fs=require('fs');const S=process.argv[2];
const F=`@font-face{font-family:BH;src:url(file://${S}/fonts/BlackHanSans.ttf)}@font-face{font-family:JU;src:url(file://${S}/fonts/Jua.ttf)}
*{margin:0;box-sizing:border-box}body{width:1080px;height:1080px;background:#F5C33B;color:#211C17;font-family:JU;position:relative;overflow:hidden}
.foot{position:absolute;left:0;right:0;bottom:0;height:86px;background:#211C17;color:#F5C33B;font-family:BH;font-size:38px;display:flex;align-items:center;justify-content:center;letter-spacing:1px}
.card{background:#FFFDF8;border:6px solid #211C17;border-radius:28px;box-shadow:12px 12px 0 #211C17}
.pill{display:inline-block;background:#211C17;color:#F5C33B;border-radius:99px;padding:10px 26px;font-size:34px}`;
const D=[['갑목','큰 나무','상관 · 정재','말과 아이디어가\n돈이 되는 해','기회: 기획·영업·발표가 수입으로 이어져요','조심: 홧김에 한 말 한마디'],
['을목','꽃과 풀','식신 · 편재','재능으로\n즐겁게 버는 해','기회: 부업·취미가 돈이 되는 흐름','조심: 욕심내서 벌리는 투자'],
['병화','태양','겁재 · 상관','나를 드러내야\n이기는 해','기회: 경쟁 속에서 실력이 빛나요','조심: 동업·돈 빌려주기'],
['정화','촛불','비견 · 식신','내 편이 늘고\n자신감 오르는 해','기회: 친구·동료와 함께하는 일','조심: 고집 부리다 놓치는 조언'],
['무토','큰 산','정인 · 겁재','배우고 인정받는\n해','기회: 공부·자격증·도와주는 어른','조심: 생각보다 많이 나가는 돈'],
['기토','논밭','편인 · 비견','혼자 깊게\n파고드는 해','기회: 전문 분야 공부, 나만의 무기','조심: 생각만 많고 늦어지는 실행'],
['경금','바위와 쇠','정관 · 정인','승진·인정\n안정의 해','기회: 직장·시험·계약 운이 좋아요','조심: 안정에 기대 멈추는 것'],
['신금','보석','편관 · 편인','단련되며\n빛나는 해','기회: 이직·변화로 한 단계 위로','조심: 압박감, 잠과 건강'],
['임수','바다','정재 · 정관','돈과 명예가\n함께 오는 해','기회: 수입 안정, 연애·결혼 운','조심: 책임이 늘어 생기는 피로'],
['계수','빗물','편재 · 편관','큰 기회와\n큰 책임의 해','기회: 승부수를 던질 타이밍','조심: 무리한 일정과 체력']];
const NM=['갑냥이','을냥이','병냥이','정냥이','무냥이','기냥이','경냥이','신냥이','임냥이','계냥이'];
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1080},deviceScaleFactor:1});
async function shot(html,name){fs.writeFileSync(S+'/blog1/t.html',`<html><head><meta charset=utf-8><style>${F}</style></head><body>${html}<div class="foot">160+ 사주 x MBTI · 160plus.kr</div></body></html>`);await p.goto('file://'+S+'/blog1/t.html',{waitUntil:'load'});await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);await p.screenshot({path:name,type:'jpeg',quality:92})}
// cover
let grid=NM.map((n,i)=>`<div style="text-align:center"><img src="file://${S}/blog1/${i}.webp" style="width:150px;height:150px;object-fit:contain"><div style="font-size:28px">${D[i][0]}</div></div>`).join('');
await shot(`<div style="padding:60px 60px 0"><span class="pill">2027 정미년 · 붉은 양의 해</span>
<div style="font-family:BH;font-size:112px;line-height:1.05;margin-top:28px">일간별<br>2027 신년운세</div>
<div style="font-size:40px;margin-top:18px">띠 말고, <b style="color:#C8452D">태어난 날</b>로 보는 10가지 운</div>
<div class="card" style="margin-top:36px;padding:26px 20px;display:grid;grid-template-columns:repeat(5,1fr);gap:10px 0">${grid}</div></div>`,`${S}/blog1/01_cover.jpg`);
for(let i=0;i<10;i++){const d=D[i];
await shot(`<div style="padding:56px 64px 0"><span class="pill">${d[0]} 일간 · ${d[1]}</span>
<div style="display:flex;align-items:center;gap:26px;margin-top:26px"><img src="file://${S}/blog1/${i}.webp" style="width:300px;height:300px;object-fit:contain">
<div><div style="font-size:34px;opacity:.75">2027년 ${NM[i]}는</div><div style="font-family:BH;font-size:78px;line-height:1.1;white-space:pre-line">${d[3]}</div></div></div>
<div class="card" style="margin-top:34px;padding:34px 40px;font-size:40px;line-height:1.6">
<div><b style="font-family:BH;color:#C8452D">기운</b> &nbsp;${d[2]}</div><div>${d[4]}</div><div>${d[5]}</div></div></div>`,`${S}/blog1/${String(i+2).padStart(2,'0')}_${d[0]}.jpg`)}
// cta
await shot(`<div style="padding:90px 64px 0;text-align:center"><div style="font-family:BH;font-size:96px;line-height:1.1">내 일간이 뭔지<br>모르겠다면?</div>
<div style="font-size:44px;margin-top:30px">생년월일만 넣으면 1분 만에<br>내 사주냥이 + MBTI 160가지 유형</div>
<div class="card" style="margin:50px auto 0;width:760px;padding:34px;font-family:BH;font-size:72px">160plus.kr</div>
<div style="font-size:36px;margin-top:30px">가입 없이 무료로 시작</div></div>`,`${S}/blog1/12_cta.jpg`);
await b.close()})();
