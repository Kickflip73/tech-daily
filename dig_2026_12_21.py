import json

def w(name, lines):
    open('/tmp/'+name,'w').write('\n'.join(lines))

# GN trending
t=json.load(open('data/github_trending_2026-12-21.json'))['repositories']
prev={r['name']:(r.get('delta'),r.get('stars')) for r in json.load(open('data/github_trending_2026-12-20.json'))['repositories']}
lines=[]
for r in sorted(t,key=lambda r:-(r.get('delta') or 0))[:30]:
    lines.append(f"{r.get('delta') or 0:+6d}|{r['stars']:7d}|{r['name']}|{(r.get('language') or '?')}|y={prev.get(r['name'],'NEW')}|{(r.get('description') or '')[:110]}")
w('d_gh.txt',lines)

# HN
cur=json.load(open('data/hackernews_2026-12-21.json'))
pid={s['id'] for s in json.load(open('data/hackernews_2026-12-20.json'))}
lines=[]
for s in sorted(cur,key=lambda x:-(x.get('score') or 0)):
    lines.append(f"{'N' if s['id'] not in pid else ' '}|{s.get('score',0)}|{s.get('descendants',0)}|{s['id']}|{s.get('title','')}|{s.get('url') or ''}")
w('d_hn.txt',lines)

# arxiv
a=json.load(open('data/arxiv_2026-12-21.json'))
lines=[]
for i,p in enumerate(a,1):
    lines.append(f"{i}|{p['id'].split('/')[-1]}|{p['published'][:10]}|{p['title']}")
w('d_arx.txt',lines)

# hf
h=json.load(open('data/hfpapers_2026-12-21.json'))
items=h if isinstance(h,list) else h.get('papers',[])
lines=[]
for i,p in enumerate(items,1):
    lines.append(f"{i}|{p.get('upvotes',p.get('votes'))}|{p.get('id')}|{p.get('title')}")
w('d_hf.txt',lines)
print('done', len(t), len(cur), len(a), len(items))
