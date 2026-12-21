import json
cur=json.load(open('data/hackernews_2026-12-21.json'))
prev={s['id'] for s in json.load(open('data/hackernews_2026-12-20.json'))}
rows=sorted(cur,key=lambda x:-(x.get('score') or 0))
out=[]
for s in rows:
    tag='N' if s['id'] not in prev else ' '
    out.append(f"{tag} {s.get('score',0):4d}/{s.get('descendants',0):4d} {s['id']} {s.get('title','')[:85]}")
open('/tmp/hn21.txt','w').write('\n'.join(out[:24]))
print(len(out))
