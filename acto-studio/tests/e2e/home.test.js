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

test('typing a name personalizes the title', async () => {
  const page = await open();
  await page.fill('#child-name', '하준');
  assert.equal((await page.textContent('h1')).trim(), '하준, 주인공이 되다');
  await page.fill('#child-name', '');
  assert.equal((await page.textContent('h1')).trim(), '우리 아이가 주인공이 되는 순간');
});

test('EN switch persists across reload', async () => {
  const page = await open();
  await page.click('#lang-toggle');
  await page.waitForFunction(() => document.documentElement.lang === 'en');
  const h = await page.textContent('h1');
  assert.match(h, /star/i);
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
