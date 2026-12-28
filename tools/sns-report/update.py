"""SNS 통계자 갱신: python3 -I update.py <출력 폴더>
base[날짜] = 그날 0시의 블로그 전체 방문자(전체 - 오늘). 두 날의 차이가 하루 방문자다."""
import subprocess, re, json, html, sys, os, datetime as D
from email.utils import parsedate_to_datetime as P
from collections import Counter
here = os.path.dirname(os.path.abspath(__file__)); H = here + '/history.json'
K = D.timezone(D.timedelta(hours=9)); now = D.datetime.now(K); today = now.date()
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/140 Safari/537.36'
def g(u, ua='Mozilla/5.0 (iPhone)'):
    return subprocess.run(['curl', '-sfL', '-m', '30', '--retry', '3', '-A', ua, '-H', 'Accept-Language: ko', u], capture_output=True, text=True, check=True).stdout
num = lambda s: int(s.replace(',', ''))
h = json.load(open(H)); CH = 'UC5B6n7AWMEJ8JNAWHhsxK9A'
days = [today - D.timedelta(i) for i in range(13, -1, -1)]
o = {'at': now.strftime('%Y-%m-%d %H:%M'), 'days': [d.strftime('%m-%d') for d in days], 'blog': {}, 'yt': []}
for b in ['dolmoa_', 'fmyu23', '160malp']:
    s = g('https://m.blog.naver.com/' + b); f = lambda k: int(re.search('"%s":([0-9]+)' % k, s)[1])
    ds = [P(x.strip()).astimezone(K).date() for e in g(f'https://rss.blog.naver.com/{b}.xml').split('<item>')[1:] for x in re.findall('<pubDate>(.*?)</pubDate>', e)]
    c = Counter(ds); last = max(ds)
    o['blog'][b] = dict(day=f('dayVisitorCount'), total=f('totalVisitorCount'), sub=f('subscriberCount'), posts=f('postCount'), per=[c[d] for d in days], lastday=str(last), gap=(today - last).days)
for e in g('https://www.youtube.com/feeds/videos.xml?channel_id=' + CH).split('<entry>')[1:]:
    p = D.datetime.fromisoformat(re.search('<published>(.*?)<', e)[1]).astimezone(K); v = int(re.search(r'views="(\d+)', e)[1])
    o['yt'].append([p.strftime('%m-%d'), v, round(v / max(1, (now - p).total_seconds() / 86400)), re.search('<yt:videoId>(.*?)<', e)[1], html.unescape(re.search('<title>(.*?)<', e)[1])])
s = g('https://www.youtube.com/@monsterpark_busan/about', UA)
t = lambda k: num(re.search('"%s":"[^"0-9]*([0-9,]+)' % k, s)[1])
o['ch'] = dict(views=t('viewCountText'), subs=t('subscriberCountText'), videos=t('videoCountText'))
h['base'].setdefault(str(today), {b: v['total'] - v['day'] for b, v in o['blog'].items()})
if now.hour < 3: h['yt'].setdefault(str(today), o['ch']['views'])
B = h['base']; hist = []
for d in sorted(B):
    nx = str(D.date.fromisoformat(d) + D.timedelta(1))
    if nx in B: hist.append({'date': d, 'v': {b: B[nx][b] - B[d][b] for b in B[d]}})
o['hist'] = hist[-14:]; y = str(today - D.timedelta(1)); m = {x['date']: x['v'] for x in hist}
o['yday'] = {'date': y, 'v': m[y], 'prev': m.get(str(today - D.timedelta(2)))} if y in m else None
o['ytday'] = h['yt'][str(today)] - h['yt'][y] if str(today) in h['yt'] and y in h['yt'] else None
# channels.json 은 vidIQ 로 읽은 값(Claude 가 매일 밤 채운다). 못 읽은 날은 지난 값이 그대로 남는다.
ig = json.load(open(here + '/channels.json')); hi = h.setdefault('ig', {})
hi[ig['date']] = {a: {x[0]: x[1] for x in v} for a, v in ig['reels'].items()}
pv = hi.get(str(D.date.fromisoformat(ig['date']) - D.timedelta(1)), {})
ig['gain'] = {a: sum(n - pv[a][c] for c, n in v.items() if c in pv[a]) if a in pv else None for a, v in hi[ig['date']].items()}
o['ig'] = ig
json.dump(h, open(H, 'w'), indent=1)
os.makedirs(sys.argv[1], exist_ok=True)
open(sys.argv[1] + '/index.html', 'w').write(open(here + '/template.html').read().replace('/*DATA*/', json.dumps(o, ensure_ascii=False).replace('<', '\\u003c')))
print(json.dumps({k: o[k] for k in ('at', 'yday', 'ytday', 'ch', 'blog')}, ensure_ascii=False, indent=1))
