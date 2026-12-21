import json
t=json.load(open('data/github_trending_2026-12-21.json'))['repositories']
y={r['name']:(r.get('delta'),r.get('stars')) for r in json.load(open('data/github_trending_2026-12-20.json'))['repositories']}
rows=sorted(t,key=lambda r:-(r.get('delta') or 0))[:40]
out=[]
for r in rows:
    n=r['name']
    out.append(f"{r.get('delta') or 0:+6d} {r['stars']:7d} {n[:40]:40s} {(r.get('language') or '?')[:9]:9s} y={y.get(n,'NEW')}")
open('/tmp/gh21.txt','w').write('\n'.join(out))
print('ok')
