import json
D="data"
hn=json.load(open(f'{D}/hackernews_2026-12-19.json'))
hn.sort(key=lambda s:-(s.get('score') or 0))
print("=== HN TOP 45 ===")
for s in hn:
    print(f"{(s.get('score') or 0):5d} c{(s.get('descendants') or 0):5d} | {s.get('title')} | {(s.get('url') or '')[:90]}")

gt=json.load(open(f'{D}/github_trending_2026-12-19.json'))['repositories']
print("\n=== GITHUB TOP 40 by delta ===")
for r in gt[:40]:
    d=r['delta']
    print(f"{str(d):>7} {r['stars']:>8} {str(r['language'])[:12]:12} {r['name']} | {(r['description'] or '')[:80]}")
