const {chromium}=require('playwright');const fs=require('fs');const QR=require('qrcode');
const S='/tmp/claude-0/-home-user/f9d81222-fa67-50c9-a408-103e37b3f714/scratchpad',C='/home/user/saju-web-v0/deploy/chars';
const OUT=__dirname+'/img';fs.mkdirSync(OUT,{recursive:true});
const cat=(i,m)=>`file://${C}/${m?i+m:'base/'+i}.webp`;
const CSS=`@font-face{font-family:BH;src:url(file://${S}/fonts/BlackHanSans.ttf)}@font-face{font-family:JU;src:url(file://${S}/fonts/Jua.ttf)}
*{margin:0;box-sizing:border-box;word-break:keep-all}body{background:transparent;color:#211C17;font-family:JU}
.pg{width:1080px;height:1080px;background:#F5C33B;position:relative;overflow:hidden}
.grid{background-image:linear-gradient(#0000000d 2px,transparent 2px),linear-gradient(90deg,#0000000d 2px,transparent 2px);background-size:54px 54px}
.card{background:#FFFDF8;border:6px solid #211C17;border-radius:30px;box-shadow:12px 12px 0 #211C17}
.pill{display:inline-block;background:#211C17;color:#F5C33B;border-radius:99px;padding:10px 28px;font-size:34px}
.bh{font-family:BH}.fr{background:#FFFDF8;border:6px solid #211C17;border-radius:40px;box-shadow:10px 10px 0 #211C17}.foot{position:absolute;left:0;right:0;bottom:0;height:84px;background:#211C17;color:#F5C33B;font-family:BH;font-size:36px;display:flex;align-items:center;justify-content:center}
.stk{position:absolute;font-family:BH;border:5px solid #211C17;border-radius:18px;padding:8px 20px;transform:rotate(-6deg);box-shadow:6px 6px 0 #211C17}
.red{background:#C8452D;color:#fff}.wh{background:#FFFDF8}.ink{background:#211C17;color:#F5C33B}`;
const IL=[['갑목','큰 나무','말과 아이디어가 돈이 되는 해','기획·영업·발표가 수입으로','홧김에 한 말 한마디','표현력 UP · 재물운'],
['을목','꽃과 풀','재능으로 즐겁게 버는 해','부업·취미가 돈이 되는 흐름','욕심내서 벌리는 투자','재능 · 부업운'],
['병화','태양','나를 드러내야 이기는 해','경쟁 속에서 실력이 빛나요','동업·돈 빌려주기','경쟁 · 존재감'],
['정화','촛불','내 편이 늘고 자신감 오르는 해','친구·동료와 함께하는 일','고집 부리다 놓치는 조언','동료운 · 자신감'],
['무토','큰 산','배우고 인정받는 해','공부·자격증·도와주는 어른','생각보다 많이 나가는 돈','공부 · 귀인운'],
['기토','논밭','혼자 깊게 파고드는 해','전문 분야 공부, 나만의 무기','생각만 많고 늦어지는 실행','집중 · 전문성'],
['경금','바위와 쇠','승진·인정·안정의 해','직장·시험·계약 운','안정에 기대 멈추는 것','직장운 · 승진'],
['신금','보석','단련되며 빛나는 해','이직·변화로 한 단계 위로','압박감, 잠과 건강','변화 · 성장'],
['임수','바다','돈과 명예가 함께 오는 해','수입 안정, 연애·결혼 운','책임이 늘어 생기는 피로','재물 · 연애운'],
['계수','빗물','큰 기회와 큰 책임의 해','승부수를 던질 타이밍','무리한 일정과 체력','기회 · 승부']];
const NM=['갑냥이','을냥이','병냥이','정냥이','무냥이','기냥이','경냥이','신냥이','임냥이','계냥이'];
const P=[];const add=(n,html,w=1080,h=1080,png=false)=>P.push({n,html,w,h,png});
const ring=IL.map((_,i)=>`<img src="${cat(i)}" style="width:150px;height:150px;object-fit:contain">`).join('');
// c01 표지
add('c01_표지',`<div class="pg grid"><div style="position:absolute;top:56px;left:0;right:0;text-align:center"><span class="pill">띠 말고 태어난 날로 보는</span>
<div class="bh" style="font-size:150px;line-height:1.05;margin-top:26px">2027<br>신년운세</div><div class="bh" style="font-size:78px;margin-top:6px">일간별 총정리</div></div>
<div class="card" style="position:absolute;left:70px;right:70px;top:560px;height:380px;display:flex;flex-wrap:wrap;justify-content:center;align-content:center;padding:10px">${ring}</div>
<div class="stk red" style="right:46px;top:96px;font-size:44px">정미년<br><span style="font-size:30px">붉은 양의 해</span></div>
<div class="stk ink" style="left:40px;top:330px;font-size:36px;transform:rotate(7deg)">10가지 운</div>
<div class="foot">160+ 사주냥이 연구소</div></div>`);
// stickers (transparent)
const stk=(n,t,i,m)=>add(n,`<div style="width:760px;height:200px;display:flex;align-items:center;gap:14px;padding:10px 24px"><div style="width:176px;height:176px;border-radius:50%;background:#FFFDF8;border:5px solid #211C17;overflow:hidden;flex:none"><img src="${cat(i,m)}" style="width:166px;height:166px;object-fit:contain"></div><div class="bh" style="background:#211C17;color:#F5C33B;border-radius:24px;padding:18px 30px;font-size:50px;white-space:nowrap;box-shadow:6px 6px 0 #C8452D">${t}</div></div>`,760,200,true);
stk('s1_한눈에핵심','📌 한눈에 핵심',0,'ENFP');stk('s2_냥TIP','💡 냥냥 TIP',4,'ISFJ');stk('s3_QnA','🙋 자주 묻는 질문',8,'INFP');stk('s4_내번호','🐾 내 번호 찾기',3,'ESFP');
// c02 핵심
add('c02_한눈에핵심',`<div class="pg grid"><div style="padding:80px 70px"><span class="pill">한눈에 보는 핵심</span>
<div class="card" style="margin-top:40px;padding:46px 50px;font-size:44px;line-height:1.55">
<p>🔥 2027년은 <b class="bh">정미년</b>, 불과 따뜻한 흙이 만나는 해</p><p style="margin-top:26px">🌱 같은 해라도 <b class="bh">내 일간</b>에 따라 돈·일·인연의 방향이 달라요</p><p style="margin-top:26px">🐾 일간은 <b class="bh">갑목~계수 10가지</b>, 아래에서 바로 찾기</p></div></div>
<img class=fr src="${cat(5,'ESTJ')}" style="position:absolute;right:40px;bottom:96px;width:230px"><div class="foot">2027 신년운세 일간별 총정리</div></div>`);
// c03 정미년
add('c03_정미년',`<div class="pg grid"><div style="text-align:center;padding-top:70px"><span class="pill">2027년은 어떤 해?</span><div class="bh" style="font-size:96px;margin-top:20px">정미년 丁未</div></div>
<div style="display:flex;justify-content:center;align-items:center;gap:26px;margin-top:40px">
<div class="card" style="width:330px;padding:30px;text-align:center"><div style="font-size:110px">🕯️</div><div class="bh" style="font-size:54px">정화 丁</div><div style="font-size:32px;margin-top:6px">하늘 · 촛불 같은 불</div></div>
<div class="bh" style="font-size:90px">+</div>
<div class="card" style="width:330px;padding:30px;text-align:center"><div style="font-size:110px">🏜️</div><div class="bh" style="font-size:54px">미토 未</div><div style="font-size:32px;margin-top:6px">땅 · 여름 끝 따뜻한 흙</div></div></div>
<div style="text-align:center;margin-top:46px"><span class="bh" style="background:#C8452D;color:#fff;border:5px solid #211C17;border-radius:22px;padding:16px 36px;font-size:52px;box-shadow:8px 8px 0 #211C17">벌리기보다 다듬고 굳히는 해</span></div>
<div class="foot">🐑 붉은 양의 해</div></div>`);
// c04 띠 vs 일간
const row=(a,b,c)=>`<tr><td style="padding:20px;border-top:4px solid #211C17" class="bh">${a}</td><td style="padding:20px;border-top:4px solid #211C17">${b}</td><td style="padding:20px;border-top:4px solid #211C17;background:#FDEBB0">${c}</td></tr>`;
add('c04_띠vs일간',`<div class="pg grid"><div style="padding:70px"><span class="pill">띠 운세 vs 일간 운세</span>
<div class="card" style="margin-top:36px;overflow:hidden"><table style="width:100%;border-collapse:collapse;font-size:38px;text-align:center"><tr class="bh" style="background:#211C17;color:#F5C33B"><td style="padding:20px">기준</td><td>띠</td><td>일간</td></tr>
${row('보는 것','태어난 해','태어난 날')}${row('가짓수','12가지','10가지')}${row('같은 반 친구','거의 다 같음','다 달라요')}${row('사주에서 뜻','집안·사회','바로 나 자신')}</table></div>
<div style="font-size:40px;margin-top:40px;text-align:center">그래서 <b class="bh" style="color:#C8452D">내 얘기</b>에 더 가까운 건 일간이에요</div></div><div class="foot">2027 신년운세 일간별 총정리</div></div>`);
// c05 일간 찾는 법
const st=(n,t,s)=>`<div class="card" style="display:flex;align-items:center;gap:26px;padding:26px 34px;margin-top:26px"><div class="bh" style="width:90px;height:90px;border-radius:50%;background:#C8452D;color:#fff;font-size:56px;display:flex;align-items:center;justify-content:center;border:5px solid #211C17">${n}</div><div><div class="bh" style="font-size:50px">${t}</div><div style="font-size:32px">${s}</div></div></div>`;
add('c05_일간찾는법',`<div class="pg grid"><div style="padding:70px"><span class="pill">💡 내 일간 찾는 법</span>${st(1,'생년월일 준비','양력·음력 상관없어요')}${st(2,'만세력에 넣기','나온 "일주"의 앞 글자 = 일간')}${st(3,'예: 갑자일주 → 갑목','갑=목, 병=화처럼 오행이 붙어요')}</div>
<img class=fr src="${cat(6,'INTJ')}" style="position:absolute;right:50px;bottom:100px;width:200px"><div class="foot">160plus.kr 에서는 1분이면 자동으로</div></div>`);
// c06-15 일간 카드
IL.forEach((d,i)=>add(`c${String(6+i).padStart(2,'0')}_${d[0]}`,`<div class="pg grid">
<div style="position:absolute;left:60px;top:60px"><span class="pill">${['①','②','③','④','⑤','⑥','⑦','⑧','⑨','⑩'][i]} ${d[0]} · ${d[1]}</span></div>
<div class="bh" style="position:absolute;left:60px;top:150px;font-size:84px;line-height:1.1;width:600px">${d[2]}</div>
<img class=fr src="${cat(i)}" style="position:absolute;right:56px;top:96px;width:380px;height:380px;object-fit:contain;transform:rotate(3deg)">
<div class="stk wh" style="right:70px;top:450px;font-size:34px;transform:rotate(5deg)">${NM[i]}</div>
<div class="card" style="position:absolute;left:60px;right:60px;top:560px;padding:30px 40px;font-size:40px;line-height:1.6">
<div><span class="bh" style="background:#211C17;color:#F5C33B;border-radius:12px;padding:2px 16px">👍 기회</span> ${d[3]}</div>
<div style="margin-top:16px"><span class="bh" style="background:#C8452D;color:#fff;border-radius:12px;padding:2px 16px">⚠️ 조심</span> ${d[4]}</div></div>
<div class="stk ink" style="left:60px;top:880px;font-size:34px;transform:rotate(-3deg)"># ${d[5]}</div>
<div class="foot">2027 정미년 · ${d[0]} 일간</div></div>`));
// c16 한눈에 표
add('c16_10일간한눈에',`<div class="pg grid" style="height:1350px"><div style="padding:56px 60px"><span class="pill">2027 일간별 키워드 한눈에</span>
<div class="card" style="margin-top:28px;padding:10px 26px">${IL.map((d,i)=>`<div style="display:flex;align-items:center;gap:20px;padding:11px 0;${i?'border-top:3px dashed #211C1733':''}"><img src="${cat(i)}" style="width:78px;height:78px;object-fit:contain"><div class="bh" style="width:150px;font-size:40px">${d[0]}</div><div style="font-size:36px">${d[2]}</div></div>`).join('')}</div></div>
<div class="foot">저장해 두고 친구 일간도 찾아보세요</div></div>`,1080,1350);
// c17 같은 갑목 다른 MBTI
add('c17_같은갑목다른MBTI',`<div class="pg grid"><div style="text-align:center;padding-top:60px"><span class="pill">같은 갑목인데 왜 다를까?</span></div>
<div style="display:flex;gap:30px;justify-content:center;margin-top:40px">${[['ENFP','기회 오면 바로 뛰어든다','즉흥 · 아이디어'],['ISTJ','계획부터 꼼꼼히 세운다','신중 · 꾸준함']].map(x=>`<div class="card" style="width:440px;padding:26px;text-align:center"><img src="${cat(0,x[0])}" style="width:280px;height:280px;object-fit:contain"><div class="bh" style="font-size:56px">갑목 ${x[0]}</div><div style="font-size:34px;margin-top:8px">${x[1]}</div><div class="bh" style="font-size:30px;margin-top:12px;color:#C8452D">${x[2]}</div></div>`).join('')}</div>
<div class="bh" style="text-align:center;font-size:52px;margin-top:40px">일간 10 × MBTI 16 = <span style="background:#211C17;color:#F5C33B;border-radius:16px;padding:4px 20px">160가지</span></div>
<div class="foot">160+ 사주냥이 연구소</div></div>`);
// c18 FAQ
const qa=(q,a)=>`<div class="card" style="padding:24px 32px;margin-top:22px"><div class="bh" style="font-size:40px">Q. ${q}</div><div style="font-size:34px;margin-top:8px;line-height:1.45">A. ${a}</div></div>`;
add('c18_FAQ',`<div class="pg grid"><div style="padding:60px 60px"><span class="pill">🙋 자주 묻는 질문</span>${qa('띠 운세랑 뭐가 달라요?','띠는 태어난 해, 일간은 태어난 날. 일간이 더 "나"에 가까워요.')}${qa('2027년 양띠는 언제부터?','사주는 입춘(2월 4일)부터 새해. 1월생은 띠가 다를 수 있어요.')}${qa('내 일간은 어떻게 알아요?','만세력 "일주"의 앞 글자. 160plus.kr에선 1분 자동.')}</div><div class="foot">2027 신년운세 일간별 총정리</div></div>`);
module.exports={P,CSS,OUT};
if(require.main===module)(async()=>{
 const qr=await QR.toDataURL('https://160plus.kr/?utm_source=naverblog&utm_medium=post&utm_campaign=p001',{margin:1,width:360,color:{dark:'#211C17',light:'#FFFDF8'}});
 add('c19_QR내번호찾기',`<div class="pg grid"><div style="text-align:center;padding-top:60px"><span class="pill">🐾 내 일간 + 내 번호 1분 찾기</span><div class="bh" style="font-size:80px;margin-top:26px;line-height:1.1">160가지 중<br>나는 몇 번?</div></div>
<div style="display:flex;justify-content:center;align-items:center;gap:40px;margin-top:40px"><div class="card" style="padding:20px"><img src="${qr}" style="width:330px;display:block"></div>
<div style="font-size:38px;line-height:1.6">📷 카메라로 찍거나<br>🔗 <b class="bh">160plus.kr</b><br>✔ 가입 없이 무료</div></div>
<img class=fr src="${cat(2,'ENTP')}" style="position:absolute;left:40px;bottom:96px;width:180px"><img class=fr src="${cat(9,'INFJ')}" style="position:absolute;right:40px;bottom:96px;width:180px"><div class="foot">160+ 사주 × MBTI</div></div>`);
 const b=await chromium.launch();const pg=await b.newPage({deviceScaleFactor:1});
 for(const x of P){await pg.setViewportSize({width:x.w,height:x.h});fs.writeFileSync(__dirname+'/_r.html',`<html><head><meta charset=utf8><style>${CSS}</style></head><body>${x.html}</body></html>`);await pg.goto('file://'+__dirname+'/_r.html',{waitUntil:'load'});await pg.evaluate(()=>document.fonts.ready);await pg.waitForTimeout(150);
  await pg.screenshot({path:`${OUT}/${x.n}.${x.png?'png':'jpg'}`,type:x.png?'png':'jpeg',quality:x.png?undefined:90,omitBackground:x.png,clip:{x:0,y:0,width:x.w,height:x.h}})}
 await b.close();console.log(P.length,'done')})();
