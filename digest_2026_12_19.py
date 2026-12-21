import json
hn=json.load(open('data/hackernews_2026-12-19.json'))
hn.sort(key=lambda s:-(s.get('score') or 0))
L=[]
L.append("== HN ==")
for i,s in enumerate(hn[:26],1):
    L.append(f"{i:2d} {s.get('score')} c{s.get('descendants')} | {s.get('title')[:105]}")
g=json.load(open('data/github_trending_2026-12-19.json'))['repositories']
L.append("== GH ==")
for r in g[:30]:
    L.append(f"{r['delta']} {r['stars']} {str(r['language'])[:9]} {r['name']} | {(r['description'] or '')[:62]}")
hf=json.load(open('data/hfpapers_2026-12-19.json'))
hf.sort(key=lambda x:-(x.get('upvotes') or 0))
L.append("== HF ==")
for p in hf[:20]:
    L.append(f"{p.get('upvotes')} {p['id']} {p['title'][:95]}")
ax=json.load(open('data/arxiv_2026-12-19.json'))
L.append("== AX ==")
for p in ax[:50]:
    L.append(p['id'].split('/')[-1].replace('v1','')+" "+p['title'][:105])
open('/tmp/digest.txt','w').write("\n".join(L))
print("lines",len(L))
