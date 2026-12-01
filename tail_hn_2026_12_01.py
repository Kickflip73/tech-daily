import json
with open('data/hackernews_2026-12-01.json') as f:
    hn = json.load(f)
hn_sorted = sorted(hn, key=lambda s: -(s.get('score') or 0))
for s in hn_sorted[30:45]:
    print(f"{s.get('score')} | c={s.get('descendants')} | {s.get('title')} | {s.get('url', '')[:90]}")
