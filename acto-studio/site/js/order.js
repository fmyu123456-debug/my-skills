import { t, pickLang, applyI18n, loadDict, LANG_KEY } from './i18n.js';
import { validateOrder, normalizeName, makeOrderId, findBannedTerms } from './order-logic.js';
import { toJpegDataUrl } from './photo.js';
import { ORDER_ENDPOINT } from './config.js';

const DRAFT_KEY = 'acto.draft';
const $ = (s) => document.querySelector(s);
const state = { lang: 'ko', dict: {}, refs: [], photos: [], sending: false, orderId: null };
const TEXT_FIELDS = ['child-name', 'story', 'parent-name', 'phone', 'instagram', 'birthday'];
const CHECKS = { promo: 'consent-promo', alimtalk: 'consent-alimtalk' };

// ---------- draft (everything but photos survives a reload or a dropped connection)
function saveDraft() {
  const d = { ref: selectedRef(), orderId: state.orderId };
  for (const [k, id] of Object.entries(CHECKS)) d[k] = $(`#${id}`).checked;
  for (const id of TEXT_FIELDS) d[id] = $(`#${id}`).value;
  try { sessionStorage.setItem(DRAFT_KEY, JSON.stringify(d)); } catch {}
}
function loadDraft() {
  try { return JSON.parse(sessionStorage.getItem(DRAFT_KEY) || '{}'); } catch { return {}; }
}

// ---------- scenes
const selectedRef = () => document.querySelector('.ref input:checked')?.value || '';
function renderRefs(pre) {
  for (const ul of document.querySelectorAll('.reflist')) {
    ul.innerHTML = '';
    for (const r of state.refs.filter((x) => x.line === ul.dataset.line)) {
      const li = document.createElement('li');
      li.className = 'ref';
      li.innerHTML = '<input type="radio" name="ref"><div class="frame"><img alt="" loading="lazy"></div><p></p>';
      const input = li.querySelector('input');
      input.value = r.id;
      input.checked = r.id === pre;
      input.setAttribute('aria-label', t(state.dict, r.titleKey));
      li.querySelector('img').src = r.poster;
      li.querySelector('p').textContent = t(state.dict, r.titleKey);
      ul.append(li);
    }
  }
}

// ---------- photos
function renderThumbs() {
  const ul = $('.thumbs');
  ul.innerHTML = '';
  state.photos.forEach((p, i) => {
    const li = document.createElement('li');
    li.innerHTML = '<img alt=""><button type="button">×</button>';
    li.querySelector('img').src = p.dataUrl;
    const b = li.querySelector('button');
    b.setAttribute('aria-label', t(state.dict, 'order.removePhoto'));
    b.addEventListener('click', () => { state.photos.splice(i, 1); renderThumbs(); });
    ul.append(li);
  });
}
async function addPhotos(files) {
  const msg = $('#photo-msg');
  msg.textContent = '';
  let failed = 0, over = 0;
  for (const f of files) {
    if (state.photos.length >= 5) { over++; continue; }
    try {
      state.photos.push({ name: f.name.replace(/\.\w+$/, '') + '.jpg', type: 'image/jpeg', dataUrl: await toJpegDataUrl(f) });
    } catch { failed++; }
  }
  const notes = [];
  if (failed) notes.push(t(state.dict, 'err.photoDecode'));
  if (over) notes.push(t(state.dict, 'err.photosMax'));
  msg.textContent = notes.join(' ');
  renderThumbs();
}

// ---------- story
function updateStory() {
  const v = $('#story').value;
  $('#story-count').textContent = String([...v].length);
  $('#ip-note').hidden = findBannedTerms(v).length === 0;
}

// ---------- submit
function collect() {
  return {
    orderId: state.orderId,
    lang: state.lang,
    line: state.refs.find((r) => r.id === selectedRef())?.line || '',
    childName: normalizeName($('#child-name').value),
    referenceId: selectedRef(),
    story: $('#story').value.trim(),
    birthday: $('#birthday').value,
    consentRequired: $('#consent-required').checked,
    consentGuardian: $('#consent-guardian').checked,
    consentReview: $('#consent-review').checked,
    consentPromo: $('#consent-promo').checked,
    consentAlimtalk: $('#consent-alimtalk').checked,
    contact: { name: $('#parent-name').value.trim(), phone: $('#phone').value.trim(), instagram: $('#instagram').value.trim() },
    photos: state.photos.map(({ name, dataUrl }) => ({ name, dataUrl })),
  };
}
function validate(body) {
  const { errors } = validateOrder({ ...body, photos: state.photos });
  if (!body.contact.name) errors.push('err.parentName');
  if (!/^0\d{8,10}$/.test(body.contact.phone.replace(/[\s-]/g, ''))) errors.push('err.phone');
  return errors;
}
function showErrors(keys) {
  const ul = $('#errors');
  ul.innerHTML = '';
  for (const k of keys) { const li = document.createElement('li'); li.textContent = t(state.dict, k); ul.append(li); }
}
async function send() {
  if (state.sending) return;
  const body = collect();
  const errors = validate(body);
  if (!ORDER_ENDPOINT) errors.push('err.notReady');
  showErrors(errors);
  if (errors.length) return;
  state.sending = true;
  $('#submit').disabled = true;
  $('#retry').hidden = true;
  $('#submit').textContent = t(state.dict, 'order.sending');
  try {
    const res = await fetch(ORDER_ENDPOINT, { method: 'POST', headers: { 'Content-Type': 'text/plain;charset=utf-8' }, body: JSON.stringify(body) });
    const data = await res.json().catch(() => ({}));
    if (!res.ok || !data.ok) throw new Error('server');
    $('#form').hidden = true;
    $('#done-id').textContent = data.orderId || body.orderId;
    $('#done').hidden = false;
    try { sessionStorage.removeItem(DRAFT_KEY); } catch {}
    scrollTo({ top: 0 });
  } catch {
    showErrors(['err.network']);
    $('#retry').hidden = false;
  } finally {
    state.sending = false;
    $('#submit').disabled = false;
    $('#submit').textContent = t(state.dict, 'order.submit');
  }
}

async function setLang(lang) {
  state.lang = lang;
  state.dict = await loadDict(lang);
  document.documentElement.lang = lang;
  document.title = t(state.dict, 'order.title');
  const keep = selectedRef();
  applyI18n(document, state.dict);
  renderRefs(keep);
  renderThumbs();
}

async function init() {
  let saved = null;
  try { saved = localStorage.getItem(LANG_KEY); } catch {}
  const q = new URLSearchParams(location.search);
  const draft = loadDraft();
  state.orderId = draft.orderId || makeOrderId(new Date());
  state.refs = await fetch('data/references.json').then((r) => r.json());
  await setLang(pickLang(navigator.language, saved));
  renderRefs(q.get('ref') || draft.ref || '');
  for (const id of TEXT_FIELDS) if (draft[id]) $(`#${id}`).value = draft[id];
  if (q.get('name') && !draft['child-name']) $('#child-name').value = q.get('name').slice(0, 20);
  for (const [k, id] of Object.entries(CHECKS)) $(`#${id}`).checked = !!draft[k];
  updateStory();
  saveDraft();

  $('#form').addEventListener('input', saveDraft);
  $('#form').addEventListener('change', saveDraft);
  $('#story').addEventListener('input', updateStory);
  $('#photos').addEventListener('change', async (e) => { await addPhotos([...e.target.files]); e.target.value = ''; });
  $('#form').addEventListener('submit', (e) => { e.preventDefault(); send(); });
  $('#retry').addEventListener('click', send);
  $('#lang-toggle').addEventListener('click', () => {
    const next = state.lang === 'ko' ? 'en' : 'ko';
    try { localStorage.setItem(LANG_KEY, next); } catch {}
    setLang(next);
  });
}

init();
