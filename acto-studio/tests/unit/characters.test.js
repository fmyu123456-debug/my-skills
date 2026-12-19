import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { findBannedTerms } from '../../site/js/order-logic.js';

const sheets = JSON.parse(readFileSync(new URL('../../characters/sheets.json', import.meta.url)));
const count = (k) => sheets.filter((s) => s.kind === k).length;

test('character set: 6 monsters, 3 gowns, 3 friends, 3 hero outfits', () => {
  assert.deepEqual([count('monster'), count('princess'), count('friend'), count('outfit')], [6, 3, 3, 3]);
});

test('ids are unique', () => {
  assert.equal(new Set(sheets.map((s) => s.id)).size, sheets.length);
});

test('no third-party names in prompts or names', () => {
  for (const s of sheets) assert.deepEqual(findBannedTerms(`${s.prompt} ${s.name.ko} ${s.name.en}`), [], s.id);
});
