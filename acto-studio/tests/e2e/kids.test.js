import { test, before, after } from 'node:test';
import assert from 'node:assert/strict';
import { startSite, launch } from './helpers.js';
import { findBannedTerms } from '../../site/js/order-logic.js';

const PORT = 8733, URL = `http://127.0.0.1:${PORT}/kids.html`;
let server, browser;
before(async () => { server = await startSite(PORT); browser = await launch(); });
after(async () => { await browser.close(); server.kill(); });

async function open(opts = {}) {
  const ctx = await browser.newContext({ locale: 'ko-KR', ...opts });
  const page = await ctx.newPage();
  await page.goto(URL);
  await page.waitForSelector('.refs li');
  return page;
}

test('both lines list three scenes that link to the order page with the scene', async () => {
  const page = await open();
  assert.equal(await page.locator('.refs[data-line=hero] li').count(), 3);
  assert.equal(await page.locator('.refs[data-line=princess] li').count(), 3);
  assert.match(await page.getAttribute('.refs[data-line=hero] a', 'href'), /^order\.html\?ref=H01$/);
});

test('a typed name reaches the scene links and the closing line', async () => {
  const page = await open();
  await page.fill('#child-name', '서아');
  assert.match(await page.getAttribute('.refs[data-line=princess] a', 'href'), /ref=P01&name=/);
  assert.equal((await page.textContent('#cast-title')).trim(), '다음 주연은 서아');
});

test('launch prices are shown as planned prices', async () => {
  const page = await open();
  const text = await page.innerText('.price');
  for (const p of ['39,000', '99,000', '149,000', '99,000~', '29,000', '+20,000']) assert.ok(text.includes(p), p);
});

test('phone: no horizontal scroll, no third-party names', async () => {
  const page = await open({ viewport: { width: 390, height: 844 } });
  assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth));
  assert.deepEqual(findBannedTerms(await page.innerText('body')), []);
});

test('scene cards play muted looping clips when a clip exists', async () => {
  const page = await open();
  const n = await page.locator('.refs video').count();
  assert.ok(n >= 1, 'at least one clip');
  const v = page.locator('.refs video').first();
  assert.equal(await v.evaluate((el) => el.muted && el.loop && el.playsInline), true);
  assert.ok(await v.getAttribute('poster'));
});
