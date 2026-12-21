import json
hn=json.load(open('data/hackernews_2026-12-19.json'))
hn.sort(key=lambda s:(s.get('score') or 0), reverse=True)
L=[]
for i,s in enumerate(hn[:30],1):
    L.append(f"{i}. {s.get('score')}p/{s.get('descendants')}c {s.get('title')[:78]}")
open('/tmp/hn_short.txt','w').write("\n".join(L))

g=json.load(open('data/github_trending_2026-12-19.json'))['repositories']
G=[]
for i,r in enumerate(g[:24],1):
    G.append(f"{i}. +{r['delta']} {r['stars']}s {str(r['language'])[:8]} {r['name'][:34]} :: {(r['description'] or '')[:52]}")
open('/tmp/gh_short.txt','w').write("\n".join(G))

hf=json.load(open('data/hfpapers_2026-12-19.json'))
hf.sort(key=lambda x:-(x.get('upvotes') or 0))
H=[]
for p in hf[:16]:
    H.append(f"+{p.get('upvotes')} {p['id']} {p['title'][:88]}")
open('/tmp/hf_short.txt','w').write("\n".join(H))

ax=json.load(open('data/arxiv_2026-12-19.json'))
A=[f"{p['id'].split('/')[-1].replace('v1','')} {p['title'][:95]}" for p in ax[:34]]
open('/tmp/ax_short.txt','w').write("\n".join(A))
print("done")
