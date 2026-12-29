// 번호 자동 저장: 구글 캘린더의 예약·주문·체험단 일정에 적힌 번호를 구글 주소록에 넣습니다.
// 예약 받는 스크립트와는 따로 돌아서, 이게 멈춰도 예약은 그대로 됩니다.
// 저장 이름
//   몬스터파크.이름.예약한프로그램.방문날짜
//   플랜테.이름.간추린물건.주문날짜
//   체험단.이름.블로그명이나인스타명

const EVERY = 10;      // 몇 분마다 확인할지 (5, 10, 15, 30 중 하나)
const BACK = 30;       // 며칠 전 일정부터 볼지
const AHEAD = 400;     // 며칠 뒤 일정까지 볼지
const ONCE = 80;       // 한 번에 저장하는 최대 인원 (남으면 다음 번에 이어서)

// 처음 한 번만 실행하세요
function 시작하기() {
  멈추기();
  ScriptApp.newTrigger('번호저장').timeBased().everyMinutes(EVERY).create();
  번호저장();
  console.log('켜졌습니다. 이제 ' + EVERY + '분마다 새 번호를 저장합니다.');
}

function 멈추기() {
  ScriptApp.getProjectTriggers().forEach(function (t) {
    if (t.getHandlerFunction() === '번호저장') ScriptApp.deleteTrigger(t);
  });
}

function 번호저장() {
  if (typeof People === 'undefined') throw new Error('왼쪽 서비스 + 에서 People API를 먼저 추가해 주세요');
  const lock = LockService.getScriptLock();
  if (!lock.tryLock(1000)) return;
  try {
    const now = Date.now(), DAY = 864e5, want = new Map();
    CalendarApp.getDefaultCalendar().getEvents(new Date(now - BACK * DAY), new Date(now + AHEAD * DAY)).forEach(function (ev) {
      const p = read({
        s: ev.getTitle(), desc: ev.getDescription(),
        day: ymd(ev.isAllDayEvent() ? ev.getAllDayStartDate() : ev.getStartTime()), made: ymd(ev.getDateCreated())
      });
      const at = ev.getDateCreated().getTime();
      if (p && (!want.has(p.tel) || want.get(p.tel).at <= at)) want.set(p.tel, { name: p.name, at: at }); // 같은 번호는 가장 최근 신청 하나만
    });

    // 전에 처리한 번호는 건너뜁니다. off = 원래 있던 연락처이거나 직접 고치거나 지운 것이라 손대지 않음
    const store = PropertiesService.getScriptProperties(), done = store.getProperties();
    const todo = [...want].filter(function (x) { const d = done[x[0]] && JSON.parse(done[x[0]]); return !d || (!d.off && d.name !== x[1].name); });
    if (!todo.length) return;

    const book = contacts();
    let added = 0, renamed = 0;
    todo.slice(0, ONCE).forEach(function (x) {
      const tel = x[0], name = x[1].name, d = done[tel] && JSON.parse(done[tel]);
      const keep = function (o) { store.setProperty(tel, JSON.stringify(o)); };
      if (!d) {
        if (book.tels.has(tel)) return keep({ off: 1 });
        const c = People.People.createContact({ names: [{ givenName: name }], phoneNumbers: [{ value: tel, type: 'mobile' }] });
        keep({ name: name, id: c.resourceName });
        added++;
      } else {
        const c = book.ids.get(d.id);
        if (!c || !c.names || (c.names[0].unstructuredName || c.names[0].displayName) !== d.name) return keep({ off: 1 });
        People.People.updateContact({ etag: c.etag, metadata: c.metadata, names: [{ givenName: name }] }, d.id, { updatePersonFields: 'names' });
        keep({ name: name, id: d.id });
        renamed++;
      }
      Utilities.sleep(700); // 구글 사용량 제한에 걸리지 않게
    });
    console.log('새로 저장 ' + added + '명, 이름 갱신 ' + renamed + '명');
  } finally { lock.releaseLock(); }
}

// 지금 주소록에 있는 번호와 연락처
function contacts() {
  const tels = new Set(), ids = new Map();
  let token;
  do {
    const r = People.People.Connections.list('people/me', { personFields: 'names,phoneNumbers,metadata', pageSize: 1000, pageToken: token });
    (r.connections || []).forEach(function (c) {
      ids.set(c.resourceName, c);
      (c.phoneNumbers || []).forEach(function (n) { tels.add(digits(n.value)); });
    });
    token = r.nextPageToken;
  } while (token);
  return { tels: tels, ids: ids };
}

/* ---------- 일정 읽기: 일정 도감의 '연락처에 저장' 단추와 같은 규칙 ---------- */
function digits(t) { return String(t || '').replace(/\D/g, '').replace(/^82(?=1)/, '0'); }
function ymd(d) { return Utilities.formatDate(d, 'Asia/Seoul', 'yyyy-MM-dd'); }
function kday(k) { return Number(k.slice(5, 7)) + '월' + Number(k.slice(8)) + '일'; }
function dots(t) { return t.replace(/\./g, ' ').trim(); }
function parts(t) { return t.split(/\s*[+,/]\s*/); }
function plain(s) {
  if (!/<[a-z/]/i.test(s)) return s;
  return s.replace(/<br\s*\/?>|<\/(p|li|div)>/gi, '\n').replace(/<[^>]*>/g, '').replace(/&nbsp;/g, ' ').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/&amp;/g, '&');
}
function field(d, k) {
  return ((d.match(new RegExp('^[ \\t]*[-•·]?[ \\t]*(?:' + k + ')[ \\t]*[::][ \\t]*(.*)$', 'm')) || [])[1] || '').trim();
}
function sizeOf(t) {
  return (t.replace(/(\d{2})\s*[x×*]\s*(\d{2})\s*[x×*]\s*(\d{2})/gi, '$1$2$3').match(/(?<!\d)([2-9]\d){3}(?!\d)/) || [])[0] || '';
}

function read(e) {
  const m = (e.s || '').match(/^\s*\[([^\]]+)\]\s*(.*)$/), tag = m ? m[1] : '', title = m && m[2] || e.s || '';
  const kind = tag === '손님' ? 'mon' : tag === '체험단' || /체험단/.test(title) ? 'rev' : /^몬스터파크/.test(tag) ? 'mon' : /^플랜테/.test(tag) ? 'pla' : '';
  if (!kind) return null;
  const d = plain(e.desc || '').trim(), tel = digits((d.match(/(?<!\d)01\d[- ]?\d{3,4}[- ]?\d{4}(?!\d)/) || [])[0]);
  if (!tel) return null;
  const head = title.replace(/\s*·.*$/, '');
  let a;
  if (kind === 'rev') {
    a = ['체험단', dots(field(d, '성함|이름') || head.replace(/\s*(?:체험단|\(|\s-\s|\d+\s*명).*$/, '')), sns(d)];
  } else if (kind === 'mon') {
    a = ['몬스터파크', head.replace(/\s*\d+\s*명$/, ''), title.replace(/^[^·]*·\s*/, '').replace(/\s*\d+\s*개/g, '').replace(/\s*\+\s*/g, '+'), kday(e.day)].map(dots);
  } else {
    const w = field(d, '작품|상품|상품명|주문상품|주문한 작품'), bits = title.split(/\s*·\s*/), size = field(d, '사이즈|크기');
    const name = field(d, '이름|성함|주문자|받는 ?분|수취인|고객명') || (w || bits.length > 2 ? bits[0] : (title.match(/([가-힣]{2,4})\s*님/) || [])[1] || '');
    const work = w ? w + (size && !w.includes(size) && !sizeOf(w) ? ' ' + size : '') : bits.length > 2 ? bits[1] : name ? title.replace(name, '').replace(/^\s*님/, '').replace(/^[\s·]+/, '') : title;
    a = ['플랜테', (name || head).replace(/\s*\d+\s*명$/, ''), brief(work || title), kday(orderDay(d, title) || e.made || e.day)].map(dots);
  }
  return { tel: tel, name: a.filter(Boolean).join('.') };
}

const SHORT = [[/올인원/, '올인원'], [/포레스트/, '포레스트'], [/풀\s*세트/, '풀세트'], [/사이드\s*스크린/, '사이드스크린'], [/백\s*스크린/, '백스크린'], [/레오파드/, '레오파드'], [/사육장/, '사육장'], [/스튜디오/, '스튜디오'], [/행거/, '행거'], [/사다리/, '사다리'], [/트리/, '크레트리'], [/펠트/, '펠트지'], [/말피/, '말피리움']];
function brief(t) {
  const l = parts(t).filter(function (x) { return x.trim(); });
  const a = l.find(function (x) { return SHORT.slice(0, 8).some(function (s) { return s[0].test(x); }); }) || l[0] || '';
  const n = SHORT.find(function (s) { return s[0].test(a); });
  return (n ? n[1] + sizeOf(a) : a.replace(/\s*\d+\s*개/g, '').trim().slice(0, 10)) + (l.length > 1 ? ' 외' + (l.length - 1) : '');
}

// 주문일이 적혀 있으면 그 날짜, 없으면 주문번호 앞 8자리
function orderDay(d, title) {
  const no = (d.match(/주문\s*(?:번호)?\s*[::]?\s*(\d{8,20})/) || title.match(/(?<!\d)(\d{14,20})(?!\d)/) || [])[1] || '';
  const list = [field(d, '주문일|주문날짜|주문 날짜|주문일자').match(/(20\d\d)\D{0,3}(\d{1,2})\D{0,3}(\d{1,2})/), no.match(/^(20\d\d)(\d\d)(\d\d)/)];
  for (const x of list) {
    if (!x) continue;
    const k = [x[1], x[2].padStart(2, '0'), x[3].padStart(2, '0')].join('-'), t = new Date(k + 'T00:00:00Z');
    if (!isNaN(t) && t.toISOString().slice(0, 10) === k) return k;
  }
  return '';
}

function sns(d) {
  const v = field(d, '블로그 ?/ ?인스타|블로그|인스타그램|인스타') || (d.match(/(?:블로그|인스타(?:그램)?)[ ]+(?!체험|클립|DM)([^,\n]+)/) || [])[1] || '';
  const u = v.match(/(?:blog\.naver\.com|instagram\.com|tistory\.com)\/(?:PostList\.\w+\?blogId=)?([\w.-]+)/i) || v.match(/https?:\/\/([\w-]+)\.tistory/i);
  return (u ? u[1] : v.replace(/^(?:네이버\s*)?(?:블로그|인스타(?:그램)?)\s*[::]?\s*/, '').split(/\s*[,/]\s*/)[0].replace(/^@/, '')).trim().slice(0, 30);
}
