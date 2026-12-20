export const BANNED_TERMS = [
  '포켓몬', 'pokemon', '피카츄', 'pikachu', '루카리오', 'lucario', '개굴닌자', 'greninja',
  '디즈니', 'disney', '엘사', 'elsa', '겨울왕국', 'frozen', '마블', 'marvel',
  '스파이더맨', 'spiderman', '아이언맨', 'ironman', '몬스터파크',
];
const PHOTO_TYPES = ['image/jpeg', 'image/png', 'image/webp', 'image/heic', 'image/heif'];
const ID_CHARS = '23456789ABCDEFGHJKMNPQRSTUVWXYZ';

export const normalizeName = (s) => String(s ?? '').trim().replace(/\s+/g, ' ');

export function validateOrder(o) {
  const errors = [];
  const name = normalizeName(o.childName);
  const len = [...name].length;
  if (len < 1 || len > 20) errors.push('err.name');
  const photos = o.photos || [];
  if (photos.length < 3) errors.push('err.photosMin');
  if (photos.length > 5) errors.push('err.photosMax');
  if (photos.some((p) => !PHOTO_TYPES.includes(String(p.type).toLowerCase()))) errors.push('err.photoType');
  if (!o.referenceId) errors.push('err.reference');
  if ([...String(o.story ?? '')].length > 1000) errors.push('err.storyLong');
  if (o.consentRequired !== true) errors.push('err.consent');
  if (o.consentGuardian !== true) errors.push('err.guardian');
  if (o.consentReview !== true) errors.push('err.review');
  if (o.birthday && !isValidBirthday(o.birthday)) errors.push('err.birthday');
  return { ok: errors.length === 0, errors };
}

// Optional child birthday, YYYY-MM-DD, a real date from 2010 up to today.
export function isValidBirthday(s, today = new Date()) {
  const m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(String(s));
  if (!m) return false;
  const d = new Date(Date.UTC(+m[1], +m[2] - 1, +m[3]));
  if (d.getUTCMonth() !== +m[2] - 1 || d.getUTCDate() !== +m[3]) return false;
  return +m[1] >= 2010 && d.getTime() <= today.getTime();
}

export function makeOrderId(now, rand = Math.random) {
  const seoul = new Date(now.getTime() + 9 * 3600 * 1000);
  const ymd = seoul.toISOString().slice(2, 10).replace(/-/g, '');
  let tail = '';
  for (let i = 0; i < 4; i++) tail += ID_CHARS[Math.floor(rand() * ID_CHARS.length) % ID_CHARS.length];
  return `AK-${ymd}-${tail}`;
}

export function findBannedTerms(text) {
  const flat = String(text ?? '').toLowerCase().replace(/[\s\-_.·]+/g, '');
  return BANNED_TERMS.filter((term) => flat.includes(term));
}
