import json
t=json.load(open('data/github_trending_2026-12-21.json'))['repositories']
y={r['name']:(r.get('delta'),r.get('stars')) for r in json.load(open('data/github_trending_2026-12-20.json'))['repositories']}
lines=[]
for r in sorted(t,key=lambda r:-(r.get('delta') or 0))[:32]:
    n=r['name']
    lines.append(f"{r.get('delta') or 0:+6d} {r['stars']:7d} {n:42s} {(r.get('language') or '?')[:10]:10s} y={y.get(n,'NEW')} | {(r.get('description') or '')[:80]}")
print('\n'.join(lines))
