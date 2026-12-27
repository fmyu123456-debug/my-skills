// 몬스터파크 예약 → 구글 캘린더 자동 저장 + 예약 기록 시트
// 손님 페이지(book)와 체험단 페이지에서 신청하면 대표님 기본 캘린더에 일정이 생겨요.
// 같은 시간에 겹치는 인원이 CAP명을 넘으면 접수하지 않습니다.

const CAP = 8;          // 같은 시간 최대 인원 (바꾸려면 이 숫자만 고치고 새 버전으로 배포)
const GAP = 10;         // 수업 뒤 정리 시간(분). 1시간 수업이면 1시간 10분
const OPEN = 600, CLOSE = 1201; // 신청받는 시작 시간(분). 600 = 10시, 1201 = 20시까지 고를 수 있음
const STEP = 10;        // 자리 계산 칸(분)

// 처음 '재고' 탭을 만들 때 넣는 숫자. 만든 뒤에는 '몬스터파크 예약 기록' 시트의 '재고' 탭에서 고칩니다.
// names = 이 재고를 쓰는 수업, left = 남은 개수('' 이면 제한 없음)
const STOCK = [
  { row: '이상해씨 (트리·화분 공용)', names: ['이상해씨 크리스마스 트리', '이상해씨 화분'], left: 2 },
  { row: '이브이 스노우돔', names: ['이브이 스노우돔'], left: 2 },
  { row: '팽도리 스노우돔', names: ['팽도리 스노우돔'], left: 3 },
  { row: '포켓몬 크리스마스 리스', names: ['포켓몬 크리스마스 리스'], left: 3 },
  { row: '메타몽 섬', names: ['메타몽 섬'], left: 2 },
  { row: '포켓몬 테라리움', names: ['포켓몬 테라리움'], left: 4 },
  { row: '나만의 포켓몬 카드', names: ['나만의 포켓몬 카드'], left: 0 },
  { row: '피카츄 무드등', names: ['피카츄 무드등'], left: 5 },
  { row: '포켓몬카드 압화', names: ['포켓몬카드 압화'], left: '' },
  { row: '이끼만보', names: ['이끼만보'], left: '' }
];

function doPost(e) {
  let ask = null, who = null, my = null, mark = null, order = null;
  try { const q = JSON.parse(e.postData.contents); ask = q.board; who = q.staff; my = q.mine; mark = q.mark; order = q.order; } catch (err) { /* 아래에서 예약으로 처리 */ }
  if (who !== undefined && who !== null && order) return out(orderMark(String(who), order));
  if (who !== undefined && who !== null) return out(mark ? visit(String(who), mark) : staff(String(who)));
  if (ask !== undefined && ask !== null) return out(board(String(ask)));

  if (my !== undefined && my !== null) return out(mine(my));

  const lock = LockService.getScriptLock();
  if (!lock.tryLock(20000)) return out({ ok: false, error: '접수가 몰려 있어요' });
  try {
    const d = JSON.parse(e.postData.contents);
    if (d.hp) return out({ ok: true }); // 스팸 막기

    const type = d.type === '체험단' ? '체험단' : '손님';
    const name = cut(d.name, 40), tel = cut(d.tel, 20), cls = cut(d.cls, 200);
    const date = String(d.date || ''), time = String(d.time || '');
    if (!name || !tel || !cls || !/^\d{4}-\d{2}-\d{2}$/.test(date) || !/^\d{2}:\d{2}$/.test(time)) {
      return out({ ok: false, error: '빠진 칸이 있어요' });
    }
    const at = Number(time.slice(0, 2)) * 60 + Number(time.slice(3));
    if (at < OPEN || at >= CLOSE) return out({ ok: false, error: '신청받지 않는 시간이에요' });
    const mins = Math.min(Math.max(Number(d.mins) || 60, 10), 240);
    const count = Number(d.people);
    if (!Number.isInteger(count) || count < 1) return out({ ok: false, error: '인원을 확인해 주세요' });
    const ppl = count + '명';
    const sns = cut(d.sns, 60), memo = cut(d.memo, 300);

    const start = new Date(date + 'T' + time + ':00+09:00');
    const end = new Date(start.getTime() + mins * 60000);
    const until = new Date(end.getTime() + GAP * 60000); // 캘린더에는 수업 시간만 적고, 자리 계산에만 정리 시간을 더합니다
    const left = CAP - peak(guests(start, until), start.getTime(), until.getTime());
    if (count > left) return out({ ok: false, code: 'full', left: Math.max(0, left), cap: CAP });
    const pools = stock(), need = order(String(d.cls), pools);
    const short = need.filter(function (n) { return n.pool.left !== null && n.qty > n.pool.left; })[0];
    if (short) return out({ ok: false, code: 'stock', name: short.pool.row, left: short.pool.left });
    const title = '[' + type + '] ' + name + ' ' + ppl + ' · ' + cls;
    const desc = [
      '수업: ' + cls,
      '성함: ' + name,
      '인원: ' + ppl,
      '전화번호: ' + tel,
      sns ? '블로그/인스타: ' + sns : '',
      memo ? '요청사항: ' + memo : '',
      '신청: 몬스터파크 ' + type + ' 페이지'
    ].filter(String).join('\n');

    const ev = CalendarApp.getDefaultCalendar().createEvent(title, start, end, {
      description: desc,
      location: '몬스터파크 (부산 부산진구 양정)'
    });
    need.forEach(function (n) { if (n.pool.left !== null) n.pool.cell.setValue(n.pool.left - n.qty); });
    ev.setColor(type === '체험단' ? CalendarApp.EventColor.YELLOW : CalendarApp.EventColor.GREEN);

    sheet().appendRow([new Date(), type, date, time, mins, cls, name, ppl, tel, sns, memo, ev.getId()].map(safe));
    SpreadsheetApp.flush();
    return out({ ok: true });
  } catch (err) {
    return out({ ok: false, error: String(err) });
  } finally {
    lock.releaseLock();
  }
}

// '재고' 탭을 읽습니다. 없으면 만듭니다. (잠금을 잡은 상태에서 부릅니다)
function stock() {
  const ss = sheet().getParent();
  let sh = ss.getSheetByName('재고');
  if (!sh) {
    sh = ss.insertSheet('재고', ss.getSheets().length);
    sh.getRange(1, 1, STOCK.length + 1, 2).setValues([['수업 (이름은 바꾸지 마세요)', '남은 재고 (비우면 제한 없음)']]
      .concat(STOCK.map(function (p) { return [p.row, p.left]; })));
    sh.setFrozenRows(1);
  }
  const rows = sh.getDataRange().getValues();
  return STOCK.map(function (p) {
    const i = rows.findIndex(function (r) { return String(r[0]).trim() === p.row; });
    const v = i < 0 ? '' : String(rows[i][1]).trim();
    return { row: p.row, names: p.names, left: v === '' ? null : Math.max(0, Math.floor(Number(v)) || 0), cell: i < 0 ? null : sh.getRange(i + 1, 2) };
  });
}

// "포켓몬 테라리움 2개 + 메타몽 섬 1개" → 재고별 필요한 개수
function order(cls, pools) {
  return pools.map(function (p) {
    let qty = 0;
    cls.split('+').forEach(function (part) {
      if (!p.names.some(function (n) { return part.trim().indexOf(n) === 0; })) return;
      const m = part.match(/(\d+)\s*개\s*$/);
      qty += m ? Math.max(1, Number(m[1])) : 1;
    });
    return { pool: p, qty: qty };
  }).filter(function (n) { return n.qty > 0; });
}

// 겹치는 시간 중 가장 붐비는 순간의 인원
function peak(list, from, to) {
  const points = [from].concat(list.map(function (g) { return g.s; }).filter(function (t) { return t > from && t < to; }));
  return Math.max.apply(null, points.map(function (t) {
    return list.reduce(function (n, g) { return g.s <= t && t < g.e ? n + g.n : n; }, 0);
  }));
}

// 캘린더에서 수업 일정만 골라 인원을 셉니다. 제목과 시간이 똑같은 중복 일정은 한 번만 셉니다.
function guests(from, to) {
  const seen = {};
  return CalendarApp.getDefaultCalendar().getEvents(new Date(from.getTime() - GAP * 60000), to).map(function (ev) {
    const title = ev.getTitle(), s = ev.getStartTime().getTime();
    const key = title + '|' + s;
    if (ev.isAllDayEvent() || seen[key]) return null;
    seen[key] = true;
    return { s: s, e: ev.getEndTime().getTime() + GAP * 60000, n: headcount(title) };
  }).filter(function (g) { return g && g.n > 0; });
}

function headcount(title) {
  const m = title.match(/^\s*\[(손님|체험단|몬스터파크)\]/);
  if (!m) return 0;
  const n = title.match(/(\d+)\s*명/);
  if (n) return Number(n[1]);
  // 직접 적은 [몬스터파크] 일정은 체험단·손님·예약이라고 적힌 것만 1명으로 봅니다.
  return m[1] !== '몬스터파크' || /체험단|손님|예약/.test(title) ? 1 : 0;
}

// 앞으로 61일의 10분 칸별(정리 시간 포함) 인원 숫자만 돌려줍니다. 이름·전화번호는 내보내지 않습니다.
function busy() {
  const DAY = 86400000, MIN = 60000;
  const today = Utilities.formatDate(new Date(), 'Asia/Seoul', 'yyyy-MM-dd');
  const from = new Date(today + 'T00:00:00+09:00').getTime();
  const list = guests(new Date(from), new Date(from + 61 * DAY));
  const res = {};
  for (let i = 0; i < 61; i++) {
    const day = from + i * DAY;
    const todays = list.filter(function (g) { return g.s < day + DAY && g.e > day; });
    if (!todays.length) continue;
    const row = {};
    for (let m = 0; m < 1440; m += STEP) {
      const n = peak(todays, day + m * MIN, day + (m + STEP) * MIN);
      if (n) row[m] = n;
    }
    res[Utilities.formatDate(new Date(day), 'Asia/Seoul', 'yyyy-MM-dd')] = row;
  }
  return res;
}

// 공유용 일정표(사이트 /board). '공유' 탭 B1에 적힌 비밀번호가 맞을 때만 몬스터파크 일정을 돌려줍니다.
// B1을 비우면 공유가 꺼집니다. 전화번호·블로그 주소·개인 일정은 내보내지 않습니다.
function board(key) {
  const cache = CacheService.getScriptCache();
  const miss = Number(cache.get('board-miss')) || 0;
  if (miss >= 30) return { ok: false, code: 'locked' }; // 비밀번호 마구 넣어 보기 막기 (10분)
  try {
    const sh = sheet().getParent().getSheetByName('공유');
    const pass = sh ? String(sh.getRange(1, 2).getValue()).trim() : '';
    if (pass.length < 6) return { ok: false, code: 'off' };
    if (key.trim() !== pass) {
      cache.put('board-miss', String(miss + 1), 600);
      return { ok: false, code: 'key' };
    }
    const saved = cache.get('board');
    if (saved) return JSON.parse(saved);

    // 지난달 1일부터 석 달 뒤 말일까지
    const ym = Utilities.formatDate(new Date(), 'Asia/Seoul', 'yyyy-MM').split('-').map(Number);
    const first = function (n) { return new Date(Date.UTC(ym[0], ym[1] - 1 + n, 1) - 9 * 3600000); };
    const from = first(-1), to = first(4);
    const hide = function (t) { return String(t).replace(/(\+?82[-.\s]?)?0?1\d[-.\s]*\d{3,4}[-.\s]*\d{4}/g, '(번호 숨김)'); };
    const list = CalendarApp.getDefaultCalendar().getEvents(from, to).filter(function (ev) {
      return /^\s*\[(손님|체험단|몬스터파크)\]/.test(ev.getTitle());
    }).map(function (ev) {
      const memo = (ev.getDescription() || '').match(/요청사항: ([\s\S]*?)(?=\n(?:신청|방문확인): |$)/);
      const day = ev.isAllDayEvent();
      return { t: hide(ev.getTitle()), a: (day ? ev.getAllDayStartDate() : ev.getStartTime()).getTime(), b: (day ? ev.getAllDayEndDate() : ev.getEndTime()).getTime(),
        d: day, c: ev.getDateCreated().getTime(), m: memo ? hide(memo[1].replace(/<[^>]+>/g, ' ')).trim() : '' };
    });
    const res = { ok: true, from: from.getTime(), to: to.getTime(), at: Date.now(), list: list };
    try { cache.put('board', JSON.stringify(res), 60); } catch (err) { /* 너무 길면 저장하지 않음 */ }
    return res;
  } catch (err) { return { ok: false, code: 'error' }; }
}

// 손님이 직접 보는 '내 예약 확인'. 성함과 전화번호가 둘 다 맞는 앞으로의 예약만, 날짜·시간·수업·인원만 돌려줍니다.
function mine(q) {
  const flat = function (t) { return String(t == null ? '' : t).replace(/\s/g, '').toLowerCase(); };
  const name = flat(q.name).slice(0, 40), tel = String(q.tel || '').replace(/\D/g, '');
  if (!name || !/^0\d{8,10}$/.test(tel)) return { ok: false, code: 'input' };
  const cache = CacheService.getScriptCache(), slot = 'mine-' + tel;
  const miss = Number(cache.get(slot)) || 0;
  if (miss >= 8) return { ok: false, code: 'locked' }; // 남의 번호에 이름을 마구 넣어 보기 막기 (10분)
  try {
    const day = function (t, f) { return Utilities.formatDate(t, 'Asia/Seoul', f); };
    const from = new Date(day(new Date(), 'yyyy-MM-dd') + 'T00:00:00+09:00'), seen = {};
    const list = CalendarApp.getDefaultCalendar().getEvents(from, new Date(from.getTime() + 120 * 86400000)).map(function (ev) {
      const title = ev.getTitle(), kind = title.match(/^\s*\[(손님|체험단|몬스터파크)\]/);
      if (!kind || ev.isAllDayEvent()) return null;
      const text = (ev.getDescription() || '').replace(/<br\s*\/?>|<\/(p|li|div)>/gi, '\n').replace(/<[^>]+>/g, '').replace(/&nbsp;/g, ' ');
      const line = function (k) { const m = text.match(new RegExp('(?:^|\\n)[ \\t]*' + k + '[ \\t]*:[ \\t]*([^\\n]*)')); return m ? m[1].trim() : ''; };
      if (line('전화번호').replace(/\D/g, '') !== tel || flat(line('성함')) !== name) return null;
      const s = ev.getStartTime(), key = s.getTime() + '|' + title;
      if (seen[key]) return null;
      seen[key] = true;
      return { a: s.getTime(), date: day(s, 'yyyy-MM-dd'), time: day(s, 'HH:mm'), end: day(ev.getEndTime(), 'HH:mm'), cls: line('수업'), people: line('인원') };
    }).filter(Boolean).sort(function (x, y) { return x.a - y.a; });
    if (!list.length) { cache.put(slot, String(miss + 1), 600); return { ok: false, code: 'none' }; }
    return { ok: true, list: list };
  } catch (err) { return { ok: false, code: 'error' }; }
}

// 직원용 할 일(사이트 /staff/). '공유' 탭 B3 = 플랜테갤러리 직원 열쇠, B4 = 몬스터파크 직원 열쇠. 비우면 꺼집니다.
// 캘린더의 "[할일] 플랜테갤러리" / "[할일] 몬스터파크" 종일 일정에서 오늘과 내일 것을 읽고,
// 그 브랜드의 오늘부터 90일 일정을 같이 돌려줍니다. 금액은 내보내지 않습니다.
// 플랜테 주문은 직원이 발송과 재발송을 할 수 있게 성함·전화번호·주소·송장번호까지 돌려줍니다 (대표 지시 2026-12-28). 몬스터파크는 번호를 숨깁니다.
function staff(key) {
  const cache = CacheService.getScriptCache();
  const miss = Number(cache.get('staff-miss')) || 0;
  if (miss >= 30) return { ok: false, code: 'locked' };
  try {
    const sh = sheet().getParent().getSheetByName('공유');
    const keys = [3, 4].map(function (n) { return sh ? String(sh.getRange(n, 2).getValue()).trim() : ''; });
    const n = keys.findIndex(function (k) { return k.length >= 6 && k === key.trim(); });
    if (n < 0) { cache.put('staff-miss', String(miss + 1), 600); return { ok: false, code: 'key' }; }
    const brand = ['플랜테갤러리', '몬스터파크'][n];
    const saved = cache.get('staff-' + n);
    if (saved) return JSON.parse(saved);
    const DAY = 86400000, name = function (t) { return Utilities.formatDate(new Date(t), 'Asia/Seoul', 'yyyy-MM-dd'); };
    const from = new Date(name(Date.now()) + 'T00:00:00+09:00').getTime();
    const evs = CalendarApp.getDefaultCalendar().getEvents(new Date(from), new Date(from + 2 * DAY)).filter(function (ev) {
      return ev.isAllDayEvent() && ev.getTitle().replace(/\s/g, '').indexOf('[할일]' + brand.slice(0, 3)) === 0;
    });
    const days = [from, from + DAY].map(function (t) {
      const text = evs.filter(function (ev) { return name(ev.getAllDayStartDate().getTime()) === name(t); }).map(function (ev) {
        return (ev.getDescription() || '').replace(/<br\s*\/?>|<\/(p|li|div)>/gi, '\n').replace(/<[^>]+>/g, '').replace(/&nbsp;/g, ' ').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/&amp;/g, '&');
      }).join('\n');
      return { day: name(t), list: text.split('\n').map(function (x) { return x.trim(); }).filter(Boolean) };
    });
    const hide = function (t) {
      return String(t).replace(/<br\s*\/?>/gi, ' ').replace(/<[^>]+>/g, ' ').replace(/(\+?82[-.\s]?)?0?1\d[-.\s]*\d{3,4}[-.\s]*\d{4}/g, '(번호 숨김)').replace(/\d[\d,.]*\s*만?\s*원(?!데이)/g, '').trim();
    };
    const list = CalendarApp.getDefaultCalendar().getEvents(new Date(from), new Date(from + 90 * DAY)).filter(function (ev) {
      return (n ? /^\s*\[(손님|체험단|몬스터파크)\]/ : /^\s*\[플랜테/).test(ev.getTitle());
    }).map(function (ev) {
      const text = (ev.getDescription() || '').replace(/<br\s*\/?>|<\/(p|li|div)>/gi, '\n'), day = ev.isAllDayEvent();
      const memo = (text.match(/(?:^|\n)요청사항: ([\s\S]*?)(?=\n(?:신청|발송기한|메모|방문확인): |$)/) || [])[1], more = n ? '' : (text.match(/(?:^|\n)추가상품: ([^\n]*)/) || [])[1];
      const full = function () { // 플랜테 주문 설명 전체에서 금액 줄만 뺀다
        return untag(text).split('\n').filter(function (x) { return !/^\s*[-•·]?\s*(상품 ?금액|상품가|배송 ?비|택배비|합계|총액|총 ?금액|결제 ?금액)\s*[::]/.test(x); }).join('\n').trim();
      };
      const seen = text.match(/(?:^|\n)[ \t]*방문확인:[ \t]*(안 )?왔어요/);
      return { t: hide(ev.getTitle()), a: (day ? ev.getAllDayStartDate() : ev.getStartTime()).getTime(), b: (day ? ev.getAllDayEndDate() : ev.getEndTime()).getTime(), d: day,
        id: !n || !day ? ev.getId() : '', v: seen ? (seen[1] ? 2 : 1) : 0,
        m: !n ? full() : [more && more.trim() !== '없음' ? '추가상품: ' + hide(more) : '', memo ? '요청사항: ' + hide(memo) : ''].filter(Boolean).join('\n') };
    });
    const res = { ok: true, brand: brand, days: days, list: list, at: Date.now() };
    try { cache.put('staff-' + n, JSON.stringify(res), 30); } catch (err) { /* 너무 길면 저장하지 않음 */ }
    return res;
  } catch (err) { return { ok: false, code: 'error' }; }
}

function untag(t) {
  return String(t).replace(/<br\s*\/?>|<\/(p|li|div)>/gi, '\n').replace(/<[^>]+>/g, '').replace(/&nbsp;/g, ' ').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/&amp;/g, '&');
}

// 플랜테 직원이 누른 제작중/제작완료, 컴플레인, 재발송. 플랜테 직원 열쇠로, 지난 30일부터 앞으로 90일까지의 플랜테 주문에만 적습니다.
// k: 제작상태(제작중·제작완료·빈칸), 컴플레인(내용, 빈칸이면 지우기), 재발송(day 날짜에 0원짜리 일정을 새로 만듦)
function orderMark(key, o) {
  const cache = CacheService.getScriptCache(), k = String(o.k || ''), DAY = 86400000;
  const v = String(o.v == null ? '' : o.v).replace(/[\s<>]+/g, ' ').trim().slice(0, 400), day = String(o.day || '');
  const miss = Number(cache.get('staff-miss')) || 0;
  if (miss >= 30) return { ok: false, code: 'locked' };
  if (['제작상태', '컴플레인', '재발송'].indexOf(k) < 0 || (k === '제작상태' && ['', '제작중', '제작완료'].indexOf(v) < 0)) return { ok: false, code: 'input' };
  const lock = LockService.getScriptLock();
  if (!lock.tryLock(20000)) return { ok: false, code: 'busy' };
  try {
    const sh = sheet().getParent().getSheetByName('공유');
    const pass = sh ? String(sh.getRange(3, 2).getValue()).trim() : '';
    if (pass.length < 6 || pass !== key.trim()) { cache.put('staff-miss', String(miss + 1), 600); return { ok: false, code: 'key' }; }
    const cal = CalendarApp.getDefaultCalendar(), ev = cal.getEventById(String(o.id || ''));
    if (!ev || !/^\s*\[플랜테/.test(ev.getTitle())) return { ok: false, code: 'none' };
    const ymd = function (t) { return Utilities.formatDate(t, 'Asia/Seoul', 'yyyy-MM-dd'); };
    const today = new Date(ymd(new Date()) + 'T00:00:00+09:00').getTime(), at = (ev.isAllDayEvent() ? ev.getAllDayStartDate() : ev.getStartTime()).getTime();
    if (at < today - 30 * DAY || at >= today + 90 * DAY) return { ok: false, code: 'day' };
    const old = ev.getDescription() || '';
    if (k === '재발송') {
      const t = /^\d{4}-\d\d-\d\d$/.test(day) ? new Date(day + 'T00:00:00+09:00') : null;
      if (!t || isNaN(t) || t.getTime() < today || t.getTime() >= today + 90 * DAY) return { ok: false, code: 'input' };
      const text = untag(old), title = ev.getTitle().replace(/^\s*\[[^\]]*\]\s*/, '').replace(/^재발송\s*·\s*/, '');
      const line = function (n) { const m = text.match(new RegExp('(?:^|\\n)[ \\t]*(?:' + n + ')[ \\t]*[::][ \\t]*([^\\n]*)')); return m ? m[1].trim() : ''; };
      const no = (text.match(/주문\s*(?:번호)?\s*[::]?\s*(\d{8,20})/) || [])[1];
      const desc = [['이름', line('이름|성함')], ['전화번호', line('전화번호|연락처|휴대폰')], ['작품', line('작품') || title], ['레이아웃', line('레이아웃')], ['추가상품', line('추가상품') || '없음'], ['상품금액', '0원'], ['배송비', '0원'],
        ['주소', line('주소')], ['요청사항', line('요청사항|배송 ?메시지|배송 ?메모')], ['처음 주문', (no ? 'No. ' + no + ', ' : '') + ymd(new Date(at)) + ' 발송'], ['재발송 이유', v]]
        .filter(function (x) { return x[1]; }).map(function (x) { return x.join(': '); }).join('\n');
      const made = cal.createAllDayEvent('[플랜테갤러리] 재발송 · ' + title, t, { description: desc });
      made.setColor(CalendarApp.EventColor.RED);
    } else {
      const rest = old.replace(new RegExp('(?:\\r?\\n|<br\\s*\\/?>)?[ \\t]*' + k + ':[^\\n<]*', 'g'), '');
      ev.setDescription(v ? rest + (rest ? (/<[a-z]/i.test(rest) ? '<br>' : '\n') : '') + k + ': ' + v : rest);
    }
    cache.remove('staff-0');
    return { ok: true };
  } catch (err) { return { ok: false, code: 'error' }; } finally { lock.releaseLock(); }
}

// 몬스터파크 직원이 누른 '왔어요 / 안 왔어요'를 캘린더 일정 설명에 한 줄로 적습니다. v: 1 왔어요, 2 안 왔어요, 0 지우기
// 몬스터파크 직원 열쇠로, 지난 7일부터 오늘까지의 수업 일정에만 적을 수 있습니다.
function visit(key, mark) {
  const cache = CacheService.getScriptCache(), v = Number(mark.v);
  const miss = Number(cache.get('staff-miss')) || 0;
  if (miss >= 30) return { ok: false, code: 'locked' };
  if ([0, 1, 2].indexOf(v) < 0) return { ok: false, code: 'input' };
  const lock = LockService.getScriptLock();
  if (!lock.tryLock(20000)) return { ok: false, code: 'busy' };
  try {
    const sh = sheet().getParent().getSheetByName('공유');
    const pass = sh ? String(sh.getRange(4, 2).getValue()).trim() : '';
    if (pass.length < 6 || pass !== key.trim()) { cache.put('staff-miss', String(miss + 1), 600); return { ok: false, code: 'key' }; }
    const ev = CalendarApp.getDefaultCalendar().getEventById(String(mark.id || ''));
    const today = new Date(Utilities.formatDate(new Date(), 'Asia/Seoul', 'yyyy-MM-dd') + 'T00:00:00+09:00').getTime(), DAY = 86400000;
    if (!ev || ev.isAllDayEvent() || !/^\s*\[(손님|체험단|몬스터파크)\]/.test(ev.getTitle())) return { ok: false, code: 'none' };
    const at = ev.getStartTime().getTime();
    if (at < today - 7 * DAY || at >= today + DAY) return { ok: false, code: 'day' };
    const old = (ev.getDescription() || '').replace(/(?:\r?\n|<br\s*\/?>)?[ \t]*방문확인:[ \t]*(안 )?왔어요/g, '');
    const line = ['', '방문확인: 왔어요', '방문확인: 안 왔어요'][v];
    ev.setDescription(line ? old + (old ? (/<[a-z]/i.test(old) ? '<br>' : '\n') : '') + line : old);
    cache.remove('staff-1');
    cache.remove('board');
    return { ok: true, v: v };
  } catch (err) { return { ok: false, code: 'error' }; } finally { lock.releaseLock(); }
}

function doGet(e) {
  if (e && e.parameter && e.parameter.slots) {
    const lock = LockService.getScriptLock();
    try {
      if (!lock.tryLock(20000)) throw new Error('busy');
      const left = stock().map(function (p) { return { names: p.names, left: p.left }; });
      SpreadsheetApp.flush();
      lock.releaseLock();
      return out({ ok: true, stock: left, cap: CAP, gap: GAP, step: STEP, open: OPEN, close: CLOSE, busy: busy() });
    } catch (err) { lock.releaseLock(); return out({ ok: false, error: '자리 확인 실패' }); }
  }
  return out({ ok: true, msg: '몬스터파크 예약 연결됨' });
}

// 처음 한 번 실행해서 권한 허용 + 예약 기록 시트 만들기
function 처음실행() {
  CalendarApp.getDefaultCalendar();
  const ss = SpreadsheetApp.openById(sheet().getParent().getId());
  Logger.log('예약 기록 시트: ' + ss.getUrl());
}

function sheet() {
  const p = PropertiesService.getScriptProperties();
  let ss = null;
  const id = p.getProperty('SHEET_ID');
  if (id) { try { ss = SpreadsheetApp.openById(id); } catch (e) { ss = null; } }
  if (!ss) {
    ss = SpreadsheetApp.create('몬스터파크 예약 기록');
    p.setProperty('SHEET_ID', ss.getId());
    const sh = ss.getSheets()[0];
    sh.appendRow(['신청 시각', '구분', '날짜', '시간', '분', '수업', '성함', '인원', '전화번호', '블로그/인스타', '요청사항', '캘린더 일정 ID']);
    sh.setFrozenRows(1);
  }
  return ss.getSheets()[0];
}

function cut(v, n) { return String(v == null ? '' : v).trim().slice(0, n); }
function safe(v) { return typeof v === 'string' && /^[=+\-@]/.test(v) ? "'" + v : v; }
function out(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }