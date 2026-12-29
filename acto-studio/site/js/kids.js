import { t, pickLang, applyI18n, loadDict, LANG_KEY } from './i18n.js';
import { normalizeName } from './order-logic.js';

const NAME_KEY = 'acto.childName';
const state = { lang: 'ko', dict: {}, refs: [] };
const $ = (s) => document.querySelector(s);
const reduceMotion = () => window.matchMedia?.('(prefers-reduced-motion: reduce)').matches;
let io = null;
function watchVideo(v) {
  if (reduceMotion() || !('IntersectionObserver' in window)) return;
  io ??= new IntersectionObserver((es) => {
    for (const e of es) {
      if (e.isIntersecting) e.target.play().catch(() => {});
      else e.target.pause();
    }
  }, { threshold: 0.4 });
  io.observe(v);
}
const currentName = () => normalizeName($('#child-name').value);

function orderHref(extra = {}) {
  const q = new URLSearchParams(extra);
  const name = currentName();
  if (name) q.set('name', name);
  const s = q.toString();
  return s ? `order.html?${s}` : 'order.html';
}

function renderRefs() {
  for (const ul of document.querySelectorAll('.refs')) {
    if (io) ul.querySelectorAll('video').forEach((v) => io.unobserve(v));
    ul.innerHTML = '';
    for (const r of state.refs.filter((x) => x.line === ul.dataset.line)) {
      const li = document.createElement('li');
      li.innerHTML = `<a><div class="frame"><img alt="" loading="lazy"></div><p class="cap"><b></b><span></span></p></a>`;
      li.querySelector('a').href = orderHref({ ref: r.id });
      li.querySelector('img').src = r.poster;
      if (r.video) {
        const v = document.createElement('video');
        Object.assign(v, { muted: true, loop: true, playsInline: true, preload: 'none', poster: r.poster, src: r.video });
        v.setAttribute('muted', ''); v.setAttribute('playsinline', ''); v.setAttribute('aria-hidden', 'true');
        li.querySelector('.frame').replaceChildren(v);
        watchVideo(v);
      }
      li.querySelector('b').textContent = t(state.dict, r.titleKey);
      li.querySelector('span').textContent = t(state.dict, 'kidsPage.pick');
      ul.append(li);
    }
  }
}

function renderName() {
  const name = currentName();
  $('#cast-title').textContent = name ? t(state.dict, 'kidsPage.castNamed', { name }) : t(state.dict, 'kidsPage.cast');
  document.querySelectorAll('.js-starring').forEach((el) => {
    el.textContent = name ? t(state.dict, 'kids.starring', { name }) : t(state.dict, el.dataset.starringKey);
  });
  document.querySelectorAll('.js-order-link').forEach((a) => { a.href = orderHref(); });
  renderRefs();
}

async function setLang(lang) {
  state.lang = lang;
  state.dict = await loadDict(lang);
  document.documentElement.lang = lang;
  document.title = t(state.dict, 'kidsPage.title');
  applyI18n(document, state.dict);
  renderName();
}

function wireMenu() {
  const bar = $('.bar'), btn = $('#menu-btn');
  const set = (open) => { bar.classList.toggle('open', open); btn.setAttribute('aria-expanded', String(open)); };
  btn.addEventListener('click', () => set(!bar.classList.contains('open')));
  $('#menu').addEventListener('click', (e) => { if (e.target.closest('a')) set(false); });
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape') set(false); });
}

async function init() {
  let saved = null;
  try { saved = localStorage.getItem(LANG_KEY); } catch {}
  const input = $('#child-name');
  try { input.value = sessionStorage.getItem(NAME_KEY) || ''; } catch {}
  state.refs = await fetch('data/references.json').then((r) => r.json());
  await setLang(pickLang(navigator.language, saved));
  input.addEventListener('input', () => {
    renderName();
    try { sessionStorage.setItem(NAME_KEY, currentName()); } catch {}
  });
  $('#lang-toggle').addEventListener('click', () => {
    const next = state.lang === 'ko' ? 'en' : 'ko';
    try { localStorage.setItem(LANG_KEY, next); } catch {}
    setLang(next);
  });
  wireMenu();
}

init();
