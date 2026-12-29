import { test } from 'node:test';
import assert from 'node:assert/strict';
import { buildRow, isDuplicate, safeCell, HEADERS } from '../../backend/rows.js';

const body = {
  orderId: 'AK-261219-ABCD', lang: 'ko', line: 'hero', childName: '하준', referenceId: 'H01',
  story: '=HYPERLINK("http://x")', consentRequired: true, consentPromo: false,
  consentGuardian: true, consentReview: true, consentAlimtalk: true, birthday: '2025-06-01',
  contact: { name: '김예원', phone: '010-1234-5678', instagram: '@yewon' }, photos: [],
};

test('buildRow follows the 22 fixed columns', () => {
  const row = buildRow(body, new Date('2026-12-19T05:00:00Z'), 'https://drive/x');
  assert.equal(HEADERS.length, 22);
  assert.equal(row.length, 22);
  assert.equal(row[1], 'AK-261219-ABCD');
  assert.equal(row[2], '접수');
  assert.equal(row[3], '히어로');
  assert.equal(row[10], '아니오');
  assert.equal(row[11], 'https://drive/x');
  assert.equal(row[13], false);
  assert.deepEqual(row.slice(17), ['예', '예', '예', '2025-06-01', false]);
  assert.equal(buildRow({ ...body, consentAlimtalk: false }, new Date(), '')[20], '');
});

test('cells that start like a formula are neutralised', () => {
  const row = buildRow(body, new Date(), '');
  assert.equal(row[6], "'=HYPERLINK(\"http://x\")");
  assert.equal(safeCell('+82 10'), "'+82 10");
  assert.equal(safeCell('하준'), '하준');
});

test('isDuplicate finds an order id already in the sheet', () => {
  assert.equal(isDuplicate(['AK-261219-ABCD'], 'AK-261219-ABCD'), true);
  assert.equal(isDuplicate(['AK-261219-ZZZZ'], 'AK-261219-ABCD'), false);
});
