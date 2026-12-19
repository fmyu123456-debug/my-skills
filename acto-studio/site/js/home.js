import { t, pickLang, applyI18n, loadDict, LANG_KEY } from './i18n.js';
import { normalizeName } from './order-logic.js';

const NAME_KEY = 'acto.childName';
const state = { lang: 'ko', dict: {}, refs: [], line: 'hero' };
const $ = (s) => document.querySelector(s);

function currentName() { return normalizeName($('#child-name').value); }

function renderTitles() {
  const name = currentName();
  $('#hero-title').textContent = name ? t(state.dict, 'hero.titleNamed', { name }) : t(state.dict, 'hero.titleDefault');
  $('#final-title').textContent = name ? t(state.dict, 'final.titleNamed', { name }) : t(state.dict, 'final.titleDefault');
  document.querySelectorAll('.js-order-link').forEach((a) => {
    a.href = name ? `order.html?name=${encodeURIComponent(name)}` : 'order.html';
  });
}

function renderCards() {
  const ul = $('#cards');
  ul.innerHTML = '';
  const name = currentName();
  for (const r of state.refs) {
    const li = document.createElement('li');
    li.className = 'card';
    li.dataset.line = r.line;
    li.hidden = r.line !== state.line;
    const href = `order.html?ref=${r.id}${name ? `&name=${encodeURIComponent(name)}` : ''}`;
    const media = r.video
      ? `<video muted playsinline loop preload="none" poster="${r.poster}" src="${r.video}"></video>`
      : `<img src="${r.poster}" alt="" loading="lazy">`;
    li.innerHTML = `<a href="${href}"><div class="frame">${media}</div><h3></h3><span class="pick"></span></a>`;
    li.querySelector('h3').textContent = t(state.dict, r.titleKey);
    li.querySelector('.pick').textContent = t(state.dict, 'gallery.pick');
    ul.append(li);
  }
  watchVideos();
}

let observer;
function watchVideos() {
  observer?.disconnect();
  if (!('IntersectionObserver' in window)) return;
  observer = new IntersectionObserver((entries) => {
    for (const e of entries) {
      const v = e.target;
      if (e.isIntersecting) v.play().catch(() => {}); else v.pause();
    }
  }, { threshold: 0.5 });
  document.querySelectorAll('.card video').forEach((v) => observer.observe(v));
}

function selectLine(line) {
  state.line = line;
  document.querySelectorAll('.tab').forEach((b) => b.setAttribute('aria-selected', String(b.dataset.tab === line)));
  document.querySelectorAll('.card').forEach((c) => { c.hidden = c.dataset.line !== line; });
}

async function setLang(lang) {
  state.lang = lang;
  state.dict = await loadDict(lang);
  document.documentElement.lang = lang;
  document.title = t(state.dict, 'meta.title');
  applyI18n(document, state.dict);
  renderTitles();
  renderCards();
}

async function init() {
  let saved = null;
  try { saved = localStorage.getItem(LANG_KEY); } catch {}
  const input = $('#child-name');
  try { input.value = sessionStorage.getItem(NAME_KEY) || ''; } catch {}
  state.refs = await (await fetch('data/references.json')).json();
  await setLang(pickLang(navigator.language, saved));

  input.addEventListener('input', () => {
    renderTitles();
    renderCards();
    try { sessionStorage.setItem(NAME_KEY, currentName()); } catch {}
  });
  $('#lang-toggle').addEventListener('click', () => {
    const next = state.lang === 'ko' ? 'en' : 'ko';
    try { localStorage.setItem(LANG_KEY, next); } catch {}
    setLang(next);
  });
  document.querySelectorAll('.tab').forEach((b) => b.addEventListener('click', () => selectLine(b.dataset.tab)));
}

init();
