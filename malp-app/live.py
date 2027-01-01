#!/usr/bin/env python3
"""assets를 고친 뒤 돌린다. 바뀐 것이 있으면 live.json의 번호를 1 올린다. 커밋해서 올리면 폰의 앱이 스스로 받는다."""
import hashlib, json, pathlib
d = pathlib.Path(__file__).parent / 'assets'
p = d / 'live.json'
old = json.loads(p.read_text()) if p.exists() else {'v': 0, 'app': 4, 'files': {}}
files = {f.name: hashlib.sha256(f.read_bytes()).hexdigest() for f in sorted(d.iterdir()) if f.name != 'live.json'}
if files != old['files']:
    p.write_text(json.dumps({'v': old['v'] + 1, 'app': old['app'], 'files': files}, indent=1) + '\n')
print('v', json.loads(p.read_text())['v'], '바뀜' if files != old['files'] else '그대로')
