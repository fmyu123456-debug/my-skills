export function t(dict, key, vars = {}) {
  const v = key.split('.').reduce((o, k) => (o && typeof o === 'object' ? o[k] : undefined), dict);
  if (typeof v !== 'string') return key;
  return v.replace(/\{(\w+)\}/g, (m, k) => (k in vars ? String(vars[k]) : m));
}

export function pickLang(navigatorLang, saved) {
  if (saved === 'ko' || saved === 'en') return saved;
  return String(navigatorLang || '').toLowerCase().startsWith('ko') ? 'ko' : 'en';
}

export function applyI18n(root, dict) {
  root.querySelectorAll('[data-i18n]').forEach((el) => {
    el.textContent = t(dict, el.dataset.i18n);
  });
  root.querySelectorAll('[data-i18n-attr]').forEach((el) => {
    el.dataset.i18nAttr.split(',').forEach((pair) => {
      const [attr, key] = pair.split(':').map((s) => s.trim());
      el.setAttribute(attr, t(dict, key));
    });
  });
}

export const LANG_KEY = 'acto.lang';

export async function loadDict(lang) {
  const res = await fetch(`i18n/${lang}.json`);
  return res.json();
}
