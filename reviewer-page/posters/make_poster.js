// 160+ 기획서 '스티커 도감' 톤 포스터 (1080x1080). v2: 가운데 정렬, 제목 자동 맞춤, 글자 간격·줄 간격 여유.
// 사용: node scripts/poster_sticker.js spec.json
// spec: {"out":"a.jpg","photo":"/abs/photo.jpg","kicker":"부산 원데이클래스","title":"[이상해씨] 화분\n직접 만들기",
//   "sub":"약 1시간 · 완성품은 가져가요","chips":["양정역 4분","재료비 포함"],"foot":"MONSTER PARK","theme":"yellow",
//   "titleFont":"Pretendard-Black.ttf","bodyFont":"Pretendard-SemiBold.ttf","fontDir":"/abs/fonts"}
// photo 대신 "photos":[4장] 이면 2x2 격자(비교 글용). [단어] = 포인트 색. 폰트 파일은 fontDir(기본 guide/fonts) 또는 절대 경로. 폰트 받기: python3 scripts/get_fonts.py
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const spec=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));
const FD=spec.fontDir||path.resolve(__dirname,'..','guide','fonts');
const ff=n=>{const p=path.isAbsolute(n)?n:path.join(FD,n);return `url(data:font/ttf;base64,${fs.readFileSync(p).toString('base64')})`};
const T={yellow:{bg:'#F5C33B',acc:'#C8452D'},cream:{bg:'#F6F1E7',acc:'#C8452D'},green:{bg:'#CFE3B8',acc:'#2E7D32'},red:{bg:'#FFD7CF',acc:'#E53935'}}[spec.theme||'yellow'];
const esc=s=>String(s||'').replace(/&/g,'&amp;').replace(/</g,'&lt;');
const grid=(spec.photos||[]).map(f=>'data:image/jpeg;base64,'+fs.readFileSync(f).toString('base64'));
const img=spec.photo?'data:image/jpeg;base64,'+fs.readFileSync(spec.photo).toString('base64'):'';
const html=`<!doctype html><meta charset=utf8><style>
@font-face{font-family:TT;src:${ff(spec.titleFont||'WantedSans-ExtraBlack.ttf')}}@font-face{font-family:BD;src:${ff(spec.bodyFont||'WantedSans-Medium.ttf')}}
*{margin:0;box-sizing:border-box}body{width:1080px;height:1080px;background:${T.bg};color:#211C17;font-family:BD;position:relative;overflow:hidden;word-break:keep-all}
.ph{position:absolute;left:60px;right:60px;top:60px;height:540px;border:6px solid #211C17;border-radius:40px;box-shadow:12px 12px 0 #211C17;background:#fff url(${img}) ${spec.pos||'center'}/${spec.fit||'cover'} no-repeat}
.g{position:absolute;left:60px;right:60px;top:60px;height:540px;border:6px solid #211C17;border-radius:40px;box-shadow:12px 12px 0 #211C17;overflow:hidden;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:6px;background:#211C17}.g div{background:center/cover}
.k{position:absolute;left:50%;transform:translateX(-50%);top:30px;background:#211C17;color:#fff;font-size:34px;border-radius:99px;padding:14px 36px;white-space:nowrap;letter-spacing:.5px}
.card{position:absolute;left:60px;right:60px;top:636px;bottom:112px;background:#FFFDF8;border:6px solid #211C17;border-radius:40px;box-shadow:12px 12px 0 #211C17;padding:30px 50px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;gap:18px}
.t{font-family:TT;line-height:1.18;white-space:pre-line;letter-spacing:.5px}
.t em{font-style:normal;color:${T.acc}}
.row{display:flex;align-items:center;gap:16px;flex-wrap:wrap;justify-content:center}
.s{font-size:34px;color:#4a423a;letter-spacing:.3px}
.pr{font-family:TT;color:#211C17;font-weight:400;font-size:40px}.chip{background:${T.acc};color:#fff;font-size:28px;border-radius:99px;padding:8px 22px;white-space:nowrap}
.foot{position:absolute;left:0;right:0;bottom:0;height:78px;background:#211C17;color:${T.bg};font-family:TT;font-size:32px;display:flex;align-items:center;justify-content:center;letter-spacing:6px}
</style>
${grid.length?`<div class=g style="${grid.length==2?'grid-template-rows:1fr':''}">${grid.map(u=>`<div style="background-image:url(${u})"></div>`).join('')}</div>`:'<div class=ph></div>'}${spec.kicker?`<div class=k>${esc(spec.kicker)}</div>`:''}
<div class=card><div class=t id=t>${esc(spec.title).replace(/\[(.+?)\]/g,'<em>$1</em>')}</div>
<div class=row>${spec.sub?`<span class=s>${esc(spec.sub).replace(/^([\d,]+원)/,'<b class=pr>$1</b>')}</span>`:''}${(spec.chips||[]).map(c=>`<span class=chip>${esc(c)}</span>`).join('')}</div></div>
${spec.foot?`<div class=foot>${esc(spec.foot)}</div>`:''}`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1080}});
await p.setContent(html);await p.evaluate(()=>document.fonts.ready);
// 제목 자동 맞춤: 카드 안쪽 폭·높이에 맞을 때까지 줄임 (최대 96px)
await p.evaluate(()=>{const t=document.getElementById('t'),c=document.querySelector('.card');let s=96;t.style.fontSize=s+'px';
 while(s>48&&(t.scrollWidth>c.clientWidth-100||c.scrollHeight>c.clientHeight)){s-=2;t.style.fontSize=s+'px'}});
await p.waitForTimeout(200);await p.screenshot({path:spec.out,type:'jpeg',quality:92});await b.close();console.log('저장',spec.out)})();
