import { test } from 'node:test';
import assert from 'node:assert/strict';
import { fitSize } from '../../site/js/photo.js';

test('fitSize shrinks the long side to 1600 and keeps the ratio', () => {
  assert.deepEqual(fitSize(4032, 3024), { w: 1600, h: 1200 });
  assert.deepEqual(fitSize(3024, 4032), { w: 1200, h: 1600 });
});

test('fitSize never enlarges', () => {
  assert.deepEqual(fitSize(800, 600), { w: 800, h: 600 });
});
