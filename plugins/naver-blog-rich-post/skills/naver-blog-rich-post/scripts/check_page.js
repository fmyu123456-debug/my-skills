#!/usr/bin/env node
// 복붙 페이지 점검: 그림 깨짐 0개인지 + 글 조각을 실제로 복사→붙여넣기 해서 서식·빈 줄이 남는지 확인
// 사용: node check_page.js 출력폴더   (Playwright 필요. 로컬 서버를 잠깐 띄움)
const { chromium } = require('playwright'); const http = require('http'); const fs = require('fs'); const path = require('path');
const dir = path.resolve(process.argv[2] || '.');
const types = { '.html': 'text/html; charset=utf-8', '.jpg': 'image/jpeg', '.png': 'image/png', '.webp': 'image/webp' };
const srv = http.createServer((q, r) => { const f = path.join(dir, decodeURIComponent(q.url.split('?')[0]) === '/' ? 'index.html' : decodeURIComponent(q.url.split('?')[0]));
  fs.readFile(f, (e, d) => { if (e) { r.writeHead(404); r.end(); return; } r.writeHead(200, { 'content-type': types[path.extname(f)] || 'application/octet-stream' }); r.end(d); }); }).listen(0);
(async () => {
  const url = `http://localhost:${srv.address().port}/`;
  const b = await chromium.launch(); const c = await b.newContext({ viewport: { width: 420, height: 900 }, permissions: ['clipboard-read', 'clipboard-write'] });
  const p = await c.newPage(); await p.goto(url);
  await p.evaluate(() => document.querySelectorAll('img').forEach(i => i.loading = 'eager')); await p.waitForTimeout(2500);
  const broken = await p.evaluate(() => [...document.images].filter(i => !i.complete || !i.naturalWidth).map(i => i.src));
  const ti = await p.evaluate(() => { const B = JSON.parse(document.getElementById('data').textContent).B; return B.findIndex(x => x.t === 'txt'); });
  await p.click(`[data-copy="${ti}"]`); await p.waitForTimeout(400);
  await p.evaluate(() => { const e = document.createElement('div'); e.id = 'ed'; e.contentEditable = 'true'; document.body.prepend(e); e.focus(); });
  await p.keyboard.press('Control+V'); await p.waitForTimeout(300);
  const h = await p.$eval('#ed', e => e.innerHTML);
  console.log('그림 깨짐:', broken.length, broken);
  console.log('붙여넣기 서식 남음:', /<b>|font-weight/.test(h) ? 'O' : 'X', '/ 빈 줄 남음:', /<p[^>]*><br><\/p>/.test(h) ? 'O' : 'X');
  await b.close(); srv.close();
})();
