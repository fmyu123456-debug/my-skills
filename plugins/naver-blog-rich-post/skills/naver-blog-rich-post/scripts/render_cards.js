#!/usr/bin/env node
// 카드·포스터·스티커 그리기 (Playwright, HTML → JPG/PNG)
// 사용: node render_cards.js cards.js 출력폴더
// cards.js 는 module.exports = { css: '추가 CSS(선택)', cards: [ {name:'c01_표지', html:'<div class="pg">…</div>', w:1080, h:1080, png:false}, … ] }
//   png:true 면 투명 배경 PNG(스티커). 그림 경로는 file:// 절대경로로.
// 기본 CSS(브랜드 틀): .pg(노란 1080 판) .grid(모눈) .card(흰 카드+먹테두리+그림자) .pill(검정 알약 태그)
//   .bh(Black Han Sans) .foot(아래 검정 띠) .stk(기울인 스티커) .red/.wh/.ink(스티커 색) .fr(흰 액자: 흰 배경 캐릭터용)
// 지켜야 할 것: HTML을 파일로 쓰고 page.goto(file://)로 연다 — setContent로 하면 로컬 폰트·그림이 안 뜬다.
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const [, , cardsFile, outDir] = process.argv;
const F = path.resolve(__dirname, '../assets/fonts');
const { css = '', cards, colors = {} } = require(path.resolve(cardsFile));
const Y = colors.theme || '#F5C33B', INK = colors.ink || '#211C17', ACC = colors.accent || '#C8452D';
const BASE = `@font-face{font-family:BH;src:url(file://${F}/BlackHanSans.ttf)}@font-face{font-family:JU;src:url(file://${F}/Jua.ttf)}@font-face{font-family:HM;src:url(file://${F}/Hahmlet.ttf)}
*{margin:0;box-sizing:border-box;word-break:keep-all}body{background:transparent;color:${INK};font-family:JU}
.pg{width:1080px;height:1080px;background:${Y};position:relative;overflow:hidden}
.grid{background-image:linear-gradient(#0000000d 2px,transparent 2px),linear-gradient(90deg,#0000000d 2px,transparent 2px);background-size:54px 54px}
.card{background:#FFFDF8;border:6px solid ${INK};border-radius:30px;box-shadow:12px 12px 0 ${INK}}
.pill{display:inline-block;background:${INK};color:${Y};border-radius:99px;padding:10px 28px;font-size:34px}
.bh{font-family:BH}.foot{position:absolute;left:0;right:0;bottom:0;height:84px;background:${INK};color:${Y};font-family:BH;font-size:36px;display:flex;align-items:center;justify-content:center}
.stk{position:absolute;font-family:BH;border:5px solid ${INK};border-radius:18px;padding:8px 20px;transform:rotate(-6deg);box-shadow:6px 6px 0 ${INK}}
.red{background:${ACC};color:#fff}.wh{background:#FFFDF8}.ink{background:${INK};color:${Y}}
.fr{background:#FFFDF8;border:6px solid ${INK};border-radius:40px;box-shadow:10px 10px 0 ${INK}}` + css;
(async () => {
  fs.mkdirSync(outDir, { recursive: true });
  const b = await chromium.launch(); const pg = await b.newPage();
  const tmp = path.join(outDir, '_render.html');
  for (const x of cards) {
    const w = x.w || 1080, h = x.h || 1080;
    await pg.setViewportSize({ width: w, height: h });
    fs.writeFileSync(tmp, `<html><head><meta charset=utf8><style>${BASE}</style></head><body>${x.html}</body></html>`);
    await pg.goto('file://' + tmp, { waitUntil: 'load' }); await pg.evaluate(() => document.fonts.ready); await pg.waitForTimeout(150);
    const bad = await pg.evaluate(() => [...document.images].filter(i => !i.naturalWidth).length);
    if (bad) console.warn(`⚠️ ${x.name}: 그림 ${bad}개 안 뜸`);
    await pg.screenshot({ path: path.join(outDir, `${x.name}.${x.png ? 'png' : 'jpg'}`), type: x.png ? 'png' : 'jpeg', quality: x.png ? undefined : 90, omitBackground: !!x.png, clip: { x: 0, y: 0, width: w, height: h } });
  }
  fs.rmSync(tmp, { force: true });
  // 한눈에 보기(contact sheet) — 직접 열어 흰 네모·깨짐·줄바꿈 확인용
  const fl = fs.readdirSync(outDir).filter(f => /\.(jpg|png)$/.test(f) && f !== '_sheet.jpg').sort();
  const sh = path.join(outDir, '_sheet.html');
  fs.writeFileSync(sh, `<body style="margin:0;background:#888;display:flex;flex-wrap:wrap;gap:6px">${fl.map(f => `<div><img src="${encodeURI(f)}" style="width:290px;display:block"><div style="font:12px sans-serif">${f}</div></div>`).join('')}</body>`);
  await pg.setViewportSize({ width: 1500, height: 1000 }); await pg.goto('file://' + sh); await pg.waitForTimeout(800);
  await pg.screenshot({ path: path.join(outDir, '_sheet.jpg'), fullPage: true, type: 'jpeg', quality: 70 }); fs.rmSync(sh, { force: true });
  await b.close(); console.log(`${cards.length}장 완료 → ${outDir} (_sheet.jpg 로 확인)`);
})();
