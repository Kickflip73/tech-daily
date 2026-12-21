import json
cur=json.load(open('data/hackernews_2026-12-21.json'))
prev={s['id'] for s in json.load(open('data/hackernews_2026-12-20.json'))}
rows=sorted(cur,key=lambda x:-(x.get('score') or 0))
for s in rows:
    tag='N' if s['id'] not in prev else ' '
    print(f"{tag} {s.get('score',0):4d}/{s.get('descendants',0):4d} {s['id']} {s.get('title','')[:90]}")
