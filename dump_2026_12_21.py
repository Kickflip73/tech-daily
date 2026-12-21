import json
cur=json.load(open('data/hackernews_2026-12-21.json'))
prev={s['id'] for s in json.load(open('data/hackernews_2026-12-20.json'))}
lines=[]
for s in sorted(cur,key=lambda x:-(x.get('score') or 0))[:28]:
    tag='N' if s['id'] not in prev else ' '
    lines.append(f"{tag}{s.get('score',0)}/{s.get('descendants',0)} {s['id']} {s.get('title','')[:80]}")
print('\n'.join(lines))
