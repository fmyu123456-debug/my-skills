import { test } from 'node:test';
import assert from 'node:assert/strict';
import { validateOrder, normalizeName, makeOrderId, findBannedTerms } from '../../site/js/order-logic.js';

const photo = { name: 'a.jpg', type: 'image/jpeg', size: 1000 };
const good = { childName: '하준', photos: [photo, photo, photo], referenceId: 'H01', story: '공룡 좋아해요', consentRequired: true };

test('valid order passes', () => assert.deepEqual(validateOrder(good), { ok: true, errors: [] }));
test('name rules', () => {
  assert.ok(validateOrder({ ...good, childName: '  ' }).errors.includes('err.name'));
  assert.ok(validateOrder({ ...good, childName: '가'.repeat(21) }).errors.includes('err.name'));
  assert.equal(validateOrder({ ...good, childName: '하준 🦖' }).ok, true);
  assert.equal(normalizeName('  하   준 '), '하 준');
});
test('photo rules', () => {
  assert.ok(validateOrder({ ...good, photos: [photo, photo] }).errors.includes('err.photosMin'));
  assert.ok(validateOrder({ ...good, photos: Array(6).fill(photo) }).errors.includes('err.photosMax'));
  assert.ok(validateOrder({ ...good, photos: [photo, photo, { ...photo, type: 'application/pdf' }] }).errors.includes('err.photoType'));
});
test('reference, story, consent', () => {
  assert.ok(validateOrder({ ...good, referenceId: '' }).errors.includes('err.reference'));
  assert.ok(validateOrder({ ...good, story: 'a'.repeat(1001) }).errors.includes('err.storyLong'));
  assert.ok(validateOrder({ ...good, consentRequired: false }).errors.includes('err.consent'));
});
test('order id format in Seoul date', () => {
  assert.match(makeOrderId(new Date('2026-12-19T10:00:00+09:00'), () => 0), /^AK-261219-[2-9A-Z]{4}$/);
  assert.match(makeOrderId(new Date('2026-12-19T16:00:00Z'), () => 0.5), /^AK-261220-/);
});
test('banned terms', () => {
  assert.deepEqual(findBannedTerms('우리 애는 Lucario 좋아해요'), ['lucario']);
  assert.deepEqual(findBannedTerms('공룡 좋아함'), []);
  assert.deepEqual(findBannedTerms('피 카 츄'), ['피카츄']);
});
