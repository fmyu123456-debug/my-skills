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
  await page.waitForSelector('h1[aria-label]');
  return page;
}

test('hero is one muted inline video with a poster and nothing to click', async () => {
  const page = await open();
  const v = page.locator('.reel video');
  for (const a of ['muted', 'playsinline', 'autoplay', 'poster']) assert.ok(await v.getAttribute(a) !== null, a);
  assert.equal(await page.locator('.reel a, .reel button').count(), 0);
});

test('typing a name turns the kids credits into a starring credit', async () => {
  const page = await open();
  await page.fill('#child-name', '하준');
  assert.equal((await page.locator('.js-starring').first().textContent()).trim(), '주연 하준');
  assert.match(await page.getAttribute('.js-order-link', 'href'), /order\.html\?name=%ED%95%98%EC%A4%80/);
  await page.fill('#child-name', '');
  assert.equal((await page.locator('.js-starring').first().textContent()).trim(), 'Acto Kids 샘플');
});

test('studio comes first: the big wordmark is the h1, named for screen readers, and five works carry credits', async () => {
  const page = await open();
  assert.equal(await page.getAttribute('h1', 'aria-label'), '액토 스튜디오');
  assert.equal((await page.textContent('h1')).trim(), 'Acto');
  assert.equal(await page.locator('.work .cap b:not(:empty)').count(), 5);
});

test('the small top-left mark hides while the big wordmark is on screen', async () => {
  const page = await open();
  await page.waitForFunction(() => document.querySelector('.bar').classList.contains('on-hero'));
  await page.evaluate(() => window.scrollTo(0, window.innerHeight * 1.5));
  await page.waitForFunction(() => !document.querySelector('.bar').classList.contains('on-hero'));
});

test('home shows no prices and at most one AI mention', async () => {
  const page = await open();
  const text = await page.innerText('body');
  assert.doesNotMatch(text, /\d[\d,]*\s*(만\s*)?원|₩/);
  assert.ok((text.match(/\bAI\b/g) || []).length <= 1);
});

test('EN switch persists across reload', async () => {
  const page = await open();
  await page.click('#lang-toggle');
  await page.waitForFunction(() => document.documentElement.lang === 'en');
  assert.equal(await page.getAttribute('h1', 'aria-label'), 'Acto Studio');
  await page.reload();
  await page.waitForFunction(() => document.documentElement.lang === 'en');
});

test('phone: no horizontal scroll and the menu button opens the nav', async () => {
  const page = await open({ viewport: { width: 390, height: 844 } });
  assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth));
  assert.equal(await page.locator('#menu a').first().isVisible(), false);
  await page.click('#menu-btn');
  assert.equal(await page.locator('#menu a').first().isVisible(), true);
  assert.equal(await page.getAttribute('#menu-btn', 'aria-expanded'), 'true');
});

test('work cards are clips labelled with their look, and the phone strip shows a position counter', async () => {
  const page = await open({ viewport: { width: 390, height: 844 } });
  assert.equal(await page.locator('.strip video.js-inview').count(), 5);
  assert.equal(await page.locator('.cap em:not(:empty)').count(), 5);
  assert.equal((await page.textContent('#strip-count')).trim(), '1 / 5');
  await page.evaluate(() => { const s = document.querySelector('.strip'); s.scrollLeft = s.scrollWidth; });
  await page.waitForFunction(() => document.querySelector('#strip-count').textContent.trim() === '5 / 5');
});

test('share preview tags exist and owner-only blocks stay hidden while unfilled', async () => {
  const page = await open();
  assert.equal(await page.getAttribute('meta[property="og:image"]', 'content'), 'media/og.jpg');
  assert.equal(await page.locator('#biz').isVisible(), false);
  assert.equal(await page.locator('#people').isVisible(), false);
});

test('apply link goes to the order page', async () => {
  const page = await open();
  await page.click('.js-order-link');
  await page.waitForURL(/order\.html/);
});

test('page text has no third-party character names', async () => {
  for (const locale of ['ko-KR', 'en-US']) {
    const page = await open({ locale });
    assert.deepEqual(findBannedTerms(await page.innerText('body')), []);
  }
});
