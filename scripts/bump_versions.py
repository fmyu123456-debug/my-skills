#!/usr/bin/env python3
"""마지막 커밋 이후 바뀐 플러그인의 버전을 한 단계(가운데 숫자) 올린다. 이미 올렸으면 건너뛴다.
사용법: python3 scripts/bump_versions.py   (저장소 루트에서)"""
import json, re, subprocess, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def sh(*a): return subprocess.check_output(a, cwd=ROOT).decode()
changed = set(sh('git', 'diff', '--name-only', 'HEAD').split()) | set(sh('git', 'ls-files', '--others', '--exclude-standard').split())
plugs = sorted({f.split('/')[1] for f in changed if f.startswith('plugins/') and '/skills/' in f})
def bump(v): a, b, c = map(int, v.split('.')); return f'{a}.{b + 1}.0'
mpath = os.path.join(ROOT, '.claude-plugin/marketplace.json')
head = json.loads(sh('git', 'show', 'HEAD:.claude-plugin/marketplace.json'))
oldv = {p['name']: p.get('version') for p in head['plugins']}
m = json.load(open(mpath, encoding='utf-8'))
for e in m['plugins']:
    if e['name'] in plugs and e.get('version') == oldv.get(e['name']):
        e['version'] = bump(e['version'])
        pj = os.path.join(ROOT, 'plugins', e['name'], '.claude-plugin', 'plugin.json')
        if os.path.exists(pj):
            s = open(pj, encoding='utf-8').read()
            s = re.sub(r'("version":\s*")[\d.]+"', lambda mm: mm.group(1) + e['version'] + '"', s, count=1)
            open(pj, 'w', encoding='utf-8').write(s)
        print(e['name'], '→', e['version'])
json.dump(m, open(mpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
