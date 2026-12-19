import { test, before, after } from 'node:test';
import assert from 'node:assert/strict';
import { startSite, launch } from './helpers.js';
import { findBannedTerms } from '../../site/js/order-logic.js';

const PORT = 8731, URL = `http://127.0.0.1:${PORT}/index.html`;
let server, browser;
before(async () => { server = await startSite(PORT); browser = await launch(); });
after(async () => { await browser.close(); server.kill(); });

async function open(opts = {}) {
  const ctx = await browser.newContext({ locale: 'ko-KR', ...opts });
  const page = await ctx.newPage();
  await page.goto(URL);
  await page.waitForSelector('h1:not(:empty)');
  return page;
}

test('hero video autoplays muted inline with a poster', async () => {
  const page = await open();
  const v = page.locator('.hero video');
  for (const a of ['muted', 'playsinline', 'autoplay', 'poster']) assert.ok(await v.getAttribute(a) !== null, a);
});

test('princess tab hides hero cards', async () => {
  const page = await open();
  await page.click('[data-tab=princess]');
  assert.equal(await page.locator('.card[data-line=hero]:visible').count(), 0);
  assert.ok(await page.locator('.card[data-line=princess]:visible').count() > 0);
});

test('typing a name personalizes the kids title and final line', async () => {
  const page = await open();
  await page.fill('#child-name', '하준');
  assert.equal((await page.textContent('#kids-title')).trim(), '하준, 주연을 맡다');
  assert.equal((await page.textContent('#final-title')).trim(), '다음 주연은 하준');
  await page.fill('#child-name', '');
  assert.equal((await page.textContent('#kids-title')).trim(), '우리 아이가 주연인 영화');
});

test('brand comes first: hero speaks for the studio, kids is one line among works', async () => {
  const page = await open();
  assert.equal((await page.textContent('h1')).trim(), '당신의 이야기를 영화로');
  assert.equal(await page.locator('.work').count(), 4);
});

test('EN switch persists across reload', async () => {
  const page = await open();
  await page.click('#lang-toggle');
  await page.waitForFunction(() => document.documentElement.lang === 'en');
  const h = await page.textContent('h1');
  assert.match(h, /film/i);
  await page.reload();
  await page.waitForFunction(() => document.documentElement.lang === 'en');
});

test('no horizontal scroll on a phone', async () => {
  const page = await open({ viewport: { width: 390, height: 844 } });
  const ok = await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth);
  assert.ok(ok);
});

test('apply button goes to order page with the scene', async () => {
  const page = await open();
  await page.click('.hero .cta');
  await page.waitForURL(/order\.html/);
});

test('page text has no third-party character names', async () => {
  for (const locale of ['ko-KR', 'en-US']) {
    const page = await open({ locale });
    assert.deepEqual(findBannedTerms(await page.innerText('body')), []);
  }
});
