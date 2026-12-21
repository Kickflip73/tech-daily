import json

out = []
out.append('### GH TOP30')
t = json.load(open('data/github_trending_2026-12-21.json'))['repositories']
y = {r['name']: (r.get('delta'), r.get('stars')) for r in json.load(open('data/github_trending_2026-12-20.json'))['repositories']}
for r in sorted(t, key=lambda r: -(r.get('delta') or 0))[:30]:
    n = r['name']
    out.append(f"{r.get('delta') or 0:+6d} {r['stars']:7d} {n} | {r.get('language') or '-'} | y={y.get(n,'NEW')} | {(r.get('description') or '')[:100]}")

out.append('### HN TOP20')
cur = json.load(open('data/hackernews_2026-12-21.json'))
pid = {s['id'] for s in json.load(open('data/hackernews_2026-12-20.json'))}
for s in sorted(cur, key=lambda x: -(x.get('score') or 0))[:20]:
    out.append(f"{'N' if s['id'] not in pid else ' '} {s.get('score',0)}/{s.get('descendants',0)} {s['id']} | {s.get('title','')[:95]} | {s.get('url') or ''}")

out.append('### ARXIV 1-40')
a = json.load(open('data/arxiv_2026-12-21.json'))
for i, p in enumerate(a[:40], 1):
    out.append(f"{i}. {p['id'].split('/')[-1]} | {p['title'][:110]}")

out.append('### HF TOP 20')
h = json.load(open('data/hfpapers_2026-12-21.json'))
items = h if isinstance(h, list) else h.get('papers', [])
for i, p in enumerate(items[:20], 1):
    out.append(f"{i}. up={p.get('upvotes', p.get('votes'))} | {p.get('id')} | {p.get('title','')[:100]}")

open('/tmp/FINAL_DIG.txt', 'w').write('\n'.join(out))
print('written')
