import json
a = {p['id']: p for p in json.load(open('data/hfpapers_2026-12-20.json'))}
b = json.load(open('data/hfpapers_2026-12-21.json'))
rows = []
for p in b:
    pid = p.get('id'); up = p.get('upvotes', 0); old = a.get(pid, {}).get('upvotes')
    rows.append((up - (old or 0), old, up, pid, p.get('title', '')[:70]))
print('--- rising ---')
for d, o, u, pid, t in sorted(rows, reverse=True)[:14]:
    print(f"{d:+4d} {o}->{u} {pid} {t}")
print('--- falling ---')
for d, o, u, pid, t in sorted(rows)[:6]:
    print(f"{d:+4d} {o}->{u} {pid} {t}")
