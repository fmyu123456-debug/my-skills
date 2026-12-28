#!/usr/bin/env python3
"""썸네일을 poster_local로 만든 것으로 바꾸고 페이지를 다시 만든다. 사용: fin.py OUTDIR "페이지 제목" [id 순서 콤마]"""
import json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import kit
o, title = sys.argv[1:3]; s = json.load(open(o + '.spec.json')); s['page_title'] = title
if len(sys.argv) > 3:
    d = {p['id']: p for p in s['posts']}; s['posts'] = [d[i] for i in sys.argv[3].split(',')]
for p in s['posts']:
    f = f"{kit.S}/cv/out/{p['id']}.jpg"
    if os.path.exists(f): p['pieces'][0] = {'img': f}
    else: print('썸네일 없음', p['id'])
json.dump(s, open(o + '.spec.json', 'w'), ensure_ascii=False, indent=0)
subprocess.run(['python3', kit.R + '/scripts/batch_page.py', o + '.spec.json', o], check=True)
