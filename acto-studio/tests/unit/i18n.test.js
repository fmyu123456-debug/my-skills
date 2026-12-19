import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { t, pickLang } from '../../site/js/i18n.js';

const flat = (o, p = '') => Object.entries(o).flatMap(([k, v]) =>
  typeof v === 'object' && v !== null ? flat(v, p + k + '.') : [p + k]);

test('t substitutes vars and falls back to key', () => {
  assert.equal(t({ a: '안녕 {name}' }, 'a', { name: '하준' }), '안녕 하준');
  assert.equal(t({}, 'x.y'), 'x.y');
  assert.equal(t({ x: { y: '깊은 값' } }, 'x.y'), '깊은 값');
});

test('pickLang prefers saved, then browser language', () => {
  assert.equal(pickLang('ko-KR', null), 'ko');
  assert.equal(pickLang('en-US', null), 'en');
  assert.equal(pickLang('en-US', 'ko'), 'ko');
});

test('ko and en have the same keys', () => {
  const ko = JSON.parse(readFileSync(new URL('../../site/i18n/ko.json', import.meta.url)));
  const en = JSON.parse(readFileSync(new URL('../../site/i18n/en.json', import.meta.url)));
  assert.deepEqual(flat(ko).sort(), flat(en).sort());
});
