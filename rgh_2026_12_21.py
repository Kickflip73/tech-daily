import json
t = json.load(open('data/github_trending_2026-12-21.json'))['repositories']
y = {r['name']: (r.get('delta'), r.get('stars')) for r in json.load(open('data/github_trending_2026-12-20.json'))['repositories']}
L = []
top = sorted(t, key=lambda r: -(r.get('delta') or 0))[:26]
for r in top:
    n = r['name']
    L.append(f"{r.get('delta') or 0:+6d} {r['stars']:7d} {n[:38]:38s} {(r.get('language') or '-')[:9]:9s} y={y.get(n, 'NEW')}")
L.append('--- NEW in top26 ---')
for r in top:
    if r['name'] not in y:
        L.append(r['name'] + ' | ' + (r.get('description') or '')[:110])
L.append('--- DROPPED from yesterday top20 ---')
names = {r['name'] for r in top}
for n, (d, s) in sorted(y.items(), key=lambda kv: -(kv[1][0] or 0))[:20]:
    if n not in names:
        L.append(f"{d:+6d} {s:7d} {n}")
open('/tmp/R_gh.txt', 'w').write('\n'.join(L))
print('ok')
