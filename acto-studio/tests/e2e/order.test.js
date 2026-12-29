import { test, before, after } from 'node:test';
import assert from 'node:assert/strict';
import { startSite, launch } from './helpers.js';

const PORT = 8732, BASE = `http://127.0.0.1:${PORT}`;
const ENDPOINT = 'https://orders.example.test/exec';
// 16x16 grey PNG
const PNG = Buffer.from('iVBORw0KGgoAAAANSUhEUgAAABAAAAAQCAIAAACQkWg2AAAAGUlEQVR4nGOsyEthIAUwkaR6VMOohiGlAQAkbAFqC4f0wwAAAABJRU5ErkJggg==', 'base64');
const img = (i) => ({ name: `p${i}.png`, mimeType: 'image/png', buffer: PNG });

let server, browser;
before(async () => { server = await startSite(PORT); browser = await launch(); });
after(async () => { await browser.close(); server.kill(); });

async function open({ status = 200, delay = 0, query = '?ref=H01' } = {}) {
  const ctx = await browser.newContext({ locale: 'ko-KR' });
  const page = await ctx.newPage();
  const sent = [];
  await page.route('**/js/config.js', (r) => r.fulfill({ contentType: 'text/javascript', body: `export const ORDER_ENDPOINT = ${JSON.stringify(ENDPOINT)};` }));
  await page.route(ENDPOINT, async (r) => {
    sent.push(JSON.parse(r.request().postData()));
    if (delay) await new Promise((res) => setTimeout(res, delay));
    const body = JSON.parse(r.request().postData());
    await r.fulfill({ status, contentType: 'application/json', headers: { 'access-control-allow-origin': '*' },
      body: JSON.stringify(status === 200 ? { ok: true, orderId: body.orderId } : { ok: false }) });
  });
  await page.goto(`${BASE}/order.html${query}`);
  await page.waitForSelector('.ref input');
  return { page, sent };
}

async function fillValid(page, n = 3) {
  await page.fill('#child-name', '하준');
  await page.setInputFiles('#photos', Array.from({ length: n }, (_, i) => img(i)));
  await page.waitForFunction((k) => document.querySelectorAll('.thumbs li').length === k, n);
  await page.fill('#story', '공룡을 좋아하고 하늘을 나는 게 꿈이에요.');
  await page.fill('#parent-name', '김예원');
  await page.fill('#phone', '010-1234-5678');
  await page.check('#consent-guardian');
  await page.check('#consent-required');
  await page.check('#consent-review');
}

test('ref in the URL preselects that scene', async () => {
  const { page } = await open();
  assert.equal(await page.isChecked('.ref input[value=H01]'), true);
});

test('two photos only: shows the minimum-photo error and sends nothing', async () => {
  const { page, sent } = await open();
  await fillValid(page, 2);
  await page.click('#submit');
  await page.waitForSelector('#errors li');
  assert.match(await page.textContent('#errors'), /3장/);
  assert.equal(sent.length, 0);
});

test('double click sends one order with three jpeg photos', async () => {
  const { page, sent } = await open({ delay: 400 });
  await fillValid(page);
  await page.dblclick('#submit');
  await page.waitForSelector('#done:not([hidden])');
  assert.equal(sent.length, 1);
  assert.equal(sent[0].photos.length, 3);
  for (const p of sent[0].photos) assert.ok(p.dataUrl.startsWith('data:image/jpeg'));
  assert.match(sent[0].orderId, /^AK-\d{6}-[A-Z0-9]{4}$/);
  assert.match(await page.textContent('#done'), new RegExp(sent[0].orderId));
});

test('guardian and review consents are required, birthday and alimtalk are sent when given', async () => {
  const { page, sent } = await open();
  await fillValid(page);
  await page.uncheck('#consent-guardian');
  await page.uncheck('#consent-review');
  await page.click('#submit');
  await page.waitForSelector('#errors li');
  const errs = await page.textContent('#errors');
  assert.match(errs, /법정대리인/);
  assert.match(errs, /후기/);
  assert.equal(sent.length, 0);
  await page.check('#consent-guardian');
  await page.check('#consent-review');
  await page.check('#consent-alimtalk');
  await page.fill('#birthday', '2025-06-01');
  await page.click('#submit');
  await page.waitForSelector('#done:not([hidden])');
  assert.equal(sent[0].consentGuardian, true);
  assert.equal(sent[0].consentReview, true);
  assert.equal(sent[0].consentAlimtalk, true);
  assert.equal(sent[0].birthday, '2025-06-01');
});

test('a file that is not an image shows the decode message', async () => {
  const { page } = await open();
  await page.setInputFiles('#photos', [{ name: 'x.jpg', mimeType: 'image/jpeg', buffer: Buffer.from('not an image') }]);
  await page.waitForSelector('#photo-msg:not(:empty)');
  assert.match(await page.textContent('#photo-msg'), /JPG/);
});

test('server error keeps the form filled and offers a retry with the same order id', async () => {
  const { page, sent } = await open({ status: 500 });
  await fillValid(page);
  await page.click('#submit');
  await page.waitForSelector('#retry:not([hidden])');
  assert.equal(await page.inputValue('#child-name'), '하준');
  assert.match(await page.inputValue('#story'), /공룡/);
  await page.click('#retry');
  await page.waitForFunction((n) => window.__sent >= n || true, 2);
  await page.waitForTimeout(300);
  assert.equal(sent.length, 2);
  assert.equal(sent[0].orderId, sent[1].orderId);
});

test('other companies\' characters in the story show a notice but still submit', async () => {
  const { page, sent } = await open();
  await fillValid(page);
  await page.fill('#story', '루카리오처럼 싸우고 싶어요');
  assert.equal(await page.isVisible('#ip-note'), true);
  await page.click('#submit');
  await page.waitForSelector('#done:not([hidden])');
  assert.equal(sent.length, 1);
});
