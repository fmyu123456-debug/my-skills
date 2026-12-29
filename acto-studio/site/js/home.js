import { t, pickLang, applyI18n, loadDict, LANG_KEY } from './i18n.js';
import { normalizeName } from './order-logic.js';
import { INSTAGRAM, PEOPLE, BUSINESS } from './config.js';

const NAME_KEY = 'acto.childName';
const state = { lang: 'ko', dict: {} };
const $ = (s) => document.querySelector(s);

const currentName = () => normalizeName($('#child-name').value);

// Kids samples read like film credits; a typed name becomes the "starring" credit.
function renderStarring() {
  const name = currentName();
  document.querySelectorAll('.js-starring').forEach((el) => {
    const line = t(state.dict, el.dataset.starringKey);
    el.textContent = name ? t(state.dict, 'kids.starring', { name }) : line;
  });
  document.querySelectorAll('.js-order-link').forEach((a) => {
    a.href = name ? `order.html?name=${encodeURIComponent(name)}` : 'order.html';
  });
}

// Phone: the work strip scrolls sideways, so show where you are in it.
function renderCount() {
  const strip = $('.strip'), out = $('#strip-count');
  const cards = [...strip.querySelectorAll('.work')];
  const w = cards[0].getBoundingClientRect().width + 12;
  const n = Math.min(cards.length, Math.round(strip.scrollLeft / w) + 1);
  out.textContent = t(state.dict, 'strip.count', { n, total: cards.length });
}

// Details the owner fills in js/config.js; each block stays hidden while empty.
function renderOwnerInfo() {
  const ig = $('#ig');
  if (INSTAGRAM) ig.href = `https://www.instagram.com/${encodeURIComponent(INSTAGRAM)}/`;
  const people = Object.entries(PEOPLE).filter(([, v]) => v);
  const pp = $('#people');
  pp.hidden = !people.length;
  pp.textContent = people.map(([k, v]) => `${t(state.dict, 'people.' + k)} ${v}`).join('   ');
  const biz = $('#biz');
  biz.hidden = !BUSINESS.regNo;
  biz.replaceChildren(...Object.entries(BUSINESS).filter(([, v]) => v).flatMap(([k, v]) => {
    const dt = document.createElement('dt'), dd = document.createElement('dd');
    dt.textContent = t(state.dict, 'biz.' + k); dd.textContent = v;
    return [dt, dd];
  }));
}

async function setLang(lang) {
  state.lang = lang;
  state.dict = await loadDict(lang);
  document.documentElement.lang = lang;
  document.title = t(state.dict, 'meta.title');
  applyI18n(document, state.dict);
  renderStarring();
  renderCount();
  renderOwnerInfo();
}

function wireVideo() {
  const v = $('.reel video');
  const still = matchMedia('(prefers-reduced-motion: reduce)');
  const apply = () => { if (still.matches) { v.pause(); v.removeAttribute('autoplay'); } else v.play().catch(() => {}); };
  apply();
  still.addEventListener?.('change', apply);
  new IntersectionObserver(([e]) => { if (still.matches) return; e.isIntersecting ? v.play().catch(() => {}) : v.pause(); }).observe(v);
}

// Small clips play only while on screen, never under reduced motion.
function wireClips() {
  const still = matchMedia('(prefers-reduced-motion: reduce)');
  const io = new IntersectionObserver((es) => {
    for (const e of es) {
      if (still.matches || !e.isIntersecting) e.target.pause();
      else e.target.play().catch(() => {});
    }
  }, { threshold: 0.4 });
  document.querySelectorAll('.js-inview').forEach((v) => io.observe(v));
}

// The big wordmark is the logo on the first screen; the small mark takes over after it.
function wireMark() {
  const bar = $('.bar');
  bar.classList.add('on-hero');
  new IntersectionObserver(([e]) => bar.classList.toggle('on-hero', e.intersectionRatio > 0.35), { threshold: [0, 0.35, 1] }).observe($('.word'));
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
  await setLang(pickLang(navigator.language, saved));
  input.addEventListener('input', () => {
    renderStarring();
    try { sessionStorage.setItem(NAME_KEY, currentName()); } catch {}
  });
  $('#lang-toggle').addEventListener('click', () => {
    const next = state.lang === 'ko' ? 'en' : 'ko';
    try { localStorage.setItem(LANG_KEY, next); } catch {}
    setLang(next);
  });
  wireMenu();
  wireVideo();
  wireClips();
  $('.strip').addEventListener('scroll', renderCount, { passive: true });
  wireMark();
}

init();
