#!/usr/bin/env node
// 160+ 블로그 "오늘 쓸 이슈" 찾기
// 쓰는 법: node today_issues.js [YYYY-MM-DD]   (날짜 없으면 오늘, 한국 시간)
// 하는 일: ① 구글 인기 검색어(한국) ② 실시간 뉴스 순위(signal.bz) ③ 앞으로 14일 절기·기념일·명절
//         → 사주·MBTI 글로 바꿀 수 있는 것만 골라 "글감 후보"로 보여 줌. 사건·사고·정치·죽음은 뺌.
// 절기 계산은 manseryeok 패키지(npm i manseryeok)가 있으면 씀. 없으면 아래 고정 표를 씀.
const https = require('https');
const day = process.argv[2] ? new Date(process.argv[2] + 'T09:00:00+09:00') : new Date();
const kst = d => new Date(d.getTime() + 9 * 3600e3).toISOString().slice(0, 10);
const today = kst(day);
const dec = s => s.replace(/&apos;/g, "'").replace(/&quot;/g, '"').replace(/&amp;/g, '&').replace(/&lt;/g, '<').replace(/&gt;/g, '>');

function get(url) {
  return new Promise(res => {
    const r = https.get(url, { headers: { 'User-Agent': 'Mozilla/5.0' }, timeout: 15000 }, s => {
      let b = ''; s.on('data', c => b += c); s.on('end', () => res(b));
    });
    r.on('error', () => res('')); r.on('timeout', () => { r.destroy(); res(''); });
  });
}

// 쓰면 안 되는 이슈 (사건·사고·정치·죽음·범죄·재난·혐오)
const BAN = /살인|사망|숨진|숨져|별세|부고|사고|화재|추락|폭행|구속|체포|기소|재판|선고|혐의|성범죄|마약|자살|극단|참사|지진|태풍|폭발|테러|전쟁|탄핵|대통령|국회|선거|여당|야당|정당|의원|장관|검찰|경찰|대법원|북한|미사일|파업|논란|갑질|학폭|불륜|이혼|열애설|도박|음주운전|락스|흉기|실종|감금/;
// 사주·MBTI로 이어 붙이기 좋은 이슈
const GOOD = /데뷔|컴백|생일|결혼|열애|공개|드라마|영화|예능|시상식|가요대전|연기대상|MBTI|운세|사주|궁합|타로|크리스마스|연말|새해|신년|설날|추석|수능|합격|취업|월급|보너스|연봉|이사|여행|다이어트|연애|소개팅|커플|솔로|발렌타인|화이트데이|빼빼로/;

const FIXED = [ // 매년 같은 날 (월-일, 이름, 글감)
  ['01-01', '신정', '새해 첫날 일간별 다짐·2027 신년운세 총정리'],
  ['02-14', '발렌타인데이', 'MBTI×사주 연애 궁합, 고백 성공 일간'],
  ['03-14', '화이트데이', '일간별 연애 스타일, 답장 늦는 MBTI'],
  ['04-14', '블랙데이', '솔로 탈출 운 좋은 일간·MBTI'],
  ['05-05', '어린이날', '우리 아이 일간·MBTI로 보는 성격'],
  ['05-08', '어버이날', '부모님 일간별 선물 고르기'],
  ['05-15', '스승의 날', '일간별 잘 맞는 선생님·공부법'],
  ['10-31', '할로윈', '일간별 사주냥이 할로윈 코스튬'],
  ['11-11', '빼빼로데이', '고백하기 좋은 일간·MBTI'],
  ['12-24', '크리스마스 이브', '크리스마스 연애운·일간별 선물'],
  ['12-25', '크리스마스', '사주냥이 크리스마스 배경화면·연말 운세'],
  ['12-31', '연말(마지막 날)', '올해 정리·내년 일간별 키워드'],
];
const LUNAR = [ // 음력 명절 (음력 월, 일, 이름, 글감)
  [1, 1, '설날', '설날 가족 궁합·띠 말고 일간으로 보는 새해운'],
  [1, 15, '정월대보름', '보름달 소원 잘 이뤄지는 일간'],
  [8, 15, '추석', '추석 가족 궁합·명절 스트레스 MBTI'],
];
const TERM_TIP = {
  '입춘': '사주에서 새해가 시작되는 날! 띠가 바뀌는 기준 — "1월생은 띠가 다르다" 글',
  '동지': '팥죽·가장 긴 밤 — 일간별 겨울 컨디션·연말 마무리운',
  '소한': '가장 추운 때 — 추위 많이 타는 일간',
  '대한': '겨울 끝 — 입춘 전 정리할 일',
  '춘분': '낮밤 같은 날 — 균형 잡힌 일간 vs 치우친 일간',
  '하지': '가장 긴 낮 — 불(火) 일간 전성기',
  '추분': '가을 시작 — 금(金) 일간 기운',
  '입하': '여름 시작 — 화(火) 기운', '입추': '가을 시작 — 금(金) 기운', '입동': '겨울 시작 — 수(水) 기운',
};

async function main() {
  console.log(`\n=== 160+ 블로그 오늘의 글감 (${today}) ===\n`);
  // ① 앞으로 14일 달력
  const until = new Date(day.getTime() + 14 * 864e5), ev = [];
  const y = +today.slice(0, 4);
  for (const yy of [y, y + 1]) {
    for (const [md, n, tip] of FIXED) ev.push([`${yy}-${md}`, n, tip]);
    try {
      const m = require(require.resolve('manseryeok', { paths: [process.cwd(), __dirname] }));
      for (const t of m.getSolarTermsOfYear(yy)) ev.push([kst(new Date(t.date)), t.name + '(절기)', TERM_TIP[t.name] || `${t.name} — 계절 기운과 일간`]);
      for (const [lm, ld, n, tip] of LUNAR) { const s = m.lunarToSolar(yy, lm, ld, false); ev.push([`${s.year}-${String(s.month).padStart(2, '0')}-${String(s.day).padStart(2, '0')}`, n, tip]); }
    } catch (e) { if (yy === y) console.log('(절기·음력 계산은 npm i manseryeok 후 가능)'); }
  }
  console.log('① 앞으로 14일 달력 (글은 3~7일 전에 미리 올리기)');
  ev.filter(([d]) => d >= today && d <= kst(until)).sort().forEach(([d, n, tip]) => console.log(`  ${d}  ${n}  → ${tip}`));

  // ② 구글 인기 검색어
  const g = await get('https://trends.google.com/trending/rss?geo=KR');
  const items = [...g.matchAll(/<item>([\s\S]*?)<\/item>/g)].map(x => {
    const t = dec((x[1].match(/<title>([^<]*)/) || [])[1] || ''), tr = (x[1].match(/<ht:approx_traffic>([^<]*)/) || [])[1] || '';
    const news = [...x[1].matchAll(/<ht:news_item_title>([^<]*)/g)].map(n => dec(n[1])).join(' / ');
    return { t, tr, news };
  });
  console.log('\n② 구글 인기 검색어 (한국)');
  items.forEach(i => {
    const all = i.t + ' ' + i.news, mark = BAN.test(all) ? '❌ 쓰지 말 것' : GOOD.test(all) ? '⭐ 글감 좋음' : '△ 확인 필요';
    console.log(`  ${mark}  ${i.t} (${i.tr})  ${i.news.slice(0, 70)}`);
  });

  // ③ 실시간 뉴스 순위
  const s = await get('https://api.signal.bz/news/realtime');
  try {
    const j = JSON.parse(s);
    console.log('\n③ 실시간 뉴스 순위 (signal.bz)');
    (j.top10 || []).forEach(r => console.log(`  ${BAN.test(r.keyword) ? '❌' : GOOD.test(r.keyword) ? '⭐' : '△'} ${r.rank}. ${r.keyword}`));
  } catch (e) { console.log('\n③ 실시간 뉴스 순위: 못 가져옴'); }

  console.log('\n규칙: ❌는 절대 쓰지 않는다. ⭐·△ 중 연예인이면 "공개된 생일·MBTI"가 있을 때만 사주냥이 풀이 글로. 이슈 글은 하루 1편까지.');
}
main();
