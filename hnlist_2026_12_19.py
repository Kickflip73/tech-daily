import json
hn=json.load(open('data/hackernews_2026-12-19.json'))
hn.sort(key=lambda s:(s.get('score') or 0), reverse=True)
for i,s in enumerate(hn,1):
    print(f"{i:2d} {s.get('score')} c{s.get('descendants')} | {s.get('title')}")
    print(f"     {(s.get('url') or '')[:110]}")
