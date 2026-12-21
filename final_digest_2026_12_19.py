import json
L=[]
hn=json.load(open('data/hackernews_2026-12-19.json'))
hn.sort(key=lambda s:(s.get('score') or 0), reverse=True)
L.append("##HN")
for i,s in enumerate(hn,1):
    L.append(f"{i}.{s.get('score')}/{s.get('descendants')} {s.get('title')}")
    L.append(f"   {(s.get('url') or '')[:100]}")
g=json.load(open('data/github_trending_2026-12-19.json'))['repositories']
L.append("##GH")
for i,r in enumerate(g[:30],1):
    L.append(f"{i}.+{r['delta']} {r['stars']}s {str(r['language'])[:9]} {r['name']} :: {(r['description'] or '')[:70]}")
hf=json.load(open('data/hfpapers_2026-12-19.json'))
hf.sort(key=lambda x:-(x.get('upvotes') or 0))
L.append("##HF")
for p in hf[:18]:
    L.append(f"+{p.get('upvotes')} {p['id']} {p['title']}")
ax=json.load(open('data/arxiv_2026-12-19.json'))
L.append("##AX")
for p in ax[:40]:
    L.append(p['id'].split('/')[-1].replace('v1','')+" "+p['title'])
open('/tmp/fd.txt','w').write("\n".join(L))
print(len("\n".join(L)))
