import { test } from 'node:test';
import assert from 'node:assert/strict';
import { validateOrder, normalizeName, makeOrderId, findBannedTerms, isValidBirthday } from '../../site/js/order-logic.js';

const photo = { name: 'a.jpg', type: 'image/jpeg', size: 1000 };
const good = { childName: '하준', photos: [photo, photo, photo], referenceId: 'H01', story: '공룡 좋아해요',
  consentRequired: true, consentGuardian: true, consentReview: true };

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
  assert.ok(validateOrder({ ...good, consentGuardian: false }).errors.includes('err.guardian'));
  assert.ok(validateOrder({ ...good, consentReview: undefined }).errors.includes('err.review'));
});
test('birthday is optional but must be a real past date', () => {
  assert.equal(validateOrder({ ...good, birthday: '' }).ok, true);
  assert.equal(validateOrder({ ...good, birthday: '2024-02-29' }).ok, true);
  assert.ok(validateOrder({ ...good, birthday: '2023-02-29' }).errors.includes('err.birthday'));
  const today = new Date('2026-12-20T00:00:00Z');
  assert.equal(isValidBirthday('2026-12-21', today), false);
  assert.equal(isValidBirthday('2009-12-31', today), false);
  assert.equal(isValidBirthday('2025-06-01', today), true);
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
