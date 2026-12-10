// 160+ 기획서 '스티커 도감' 톤 포스터 (1080x1080). 대표가 "잘 읽힌다"고 한 스타일.
// 사용: node scripts/poster_sticker.js spec.json
// spec: {"out":"a.jpg","photo":"/abs/photo.jpg","kicker":"부산 원데이클래스","title":"이상해씨\n화분 만들기",
//        "sub":"약 1시간 · 완성품 가져가요","chips":["양정역 4분","재료비 포함"],"foot":"MONSTER PARK","theme":"yellow"}
// theme: yellow(기본, 노랑 바탕) | cream(크림 바탕) | green(플랜테) | red(몬스터파크 강조)
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const spec=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));
const FD=path.resolve(__dirname,'..','guide','fonts');
const T={yellow:{bg:'#F5C33B',card:'#FFFDF8',acc:'#C8452D'},cream:{bg:'#F6F1E7',card:'#FFFDF8',acc:'#C8452D'},
 green:{bg:'#CFE3B8',card:'#FFFDF8',acc:'#2E7D32'},red:{bg:'#FFD7CF',card:'#FFFDF8',acc:'#E53935'}}[spec.theme||'yellow'];
const esc=s=>String(s||'').replace(/&/g,'&amp;').replace(/</g,'&lt;');
const img=spec.photo?'data:image/jpeg;base64,'+fs.readFileSync(spec.photo).toString('base64'):'';
const html=`<!doctype html><meta charset=utf8><style>
@font-face{font-family:BH;src:url(data:font/ttf;base64,${fs.readFileSync(FD+'/BlackHanSans.ttf').toString('base64')})}@font-face{font-family:JU;src:url(data:font/ttf;base64,${fs.readFileSync(FD+'/Jua.ttf').toString('base64')})}
*{margin:0;box-sizing:border-box}body{width:1080px;height:1080px;background:${T.bg};color:#211C17;font-family:JU;position:relative;overflow:hidden}
.ph{position:absolute;left:56px;right:56px;top:56px;height:560px;border:6px solid #211C17;border-radius:36px;box-shadow:12px 12px 0 #211C17;background:#fff url(${img}) center/cover}
.k{position:absolute;left:84px;top:84px;background:#211C17;color:#fff;font-size:36px;border-radius:99px;padding:12px 30px 8px}
.card{position:absolute;left:56px;right:56px;top:650px;bottom:110px;background:${T.card};border:6px solid #211C17;border-radius:36px;box-shadow:12px 12px 0 #211C17;padding:28px 40px;display:flex;flex-direction:column;justify-content:center}
.t{font-family:BH;font-size:${spec.titleSize||104}px;line-height:1.05;white-space:pre-line;letter-spacing:-1px}
.t em{font-style:normal;color:${T.acc}}
.s{font-size:40px;margin-top:14px}
.chips{position:absolute;right:84px;top:560px;display:flex;gap:14px}
.chip{background:${T.acc};color:#fff;font-size:34px;border:5px solid #211C17;border-radius:99px;padding:10px 26px 6px;box-shadow:6px 6px 0 #211C17}
.foot{position:absolute;left:0;right:0;bottom:0;height:80px;background:#211C17;color:${T.bg};font-family:BH;font-size:38px;display:flex;align-items:center;justify-content:center;letter-spacing:4px}
</style>
<div class=ph></div>${spec.kicker?`<div class=k>${esc(spec.kicker)}</div>`:''}
<div class=card><div class=t>${esc(spec.title).replace(/\[(.+?)\]/g,'<em>$1</em>')}</div>${spec.sub?`<div class=s>${esc(spec.sub)}</div>`:''}</div>
<div class=chips>${(spec.chips||[]).map(c=>`<div class=chip>${esc(c)}</div>`).join('')}</div>
${spec.foot?`<div class=foot>${esc(spec.foot)}</div>`:''}`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1080}});
await p.setContent(html);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
await p.screenshot({path:spec.out,type:'jpeg',quality:92});await b.close();console.log('저장',spec.out)})();
