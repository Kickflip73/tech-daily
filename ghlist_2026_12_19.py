import json
g=json.load(open('data/github_trending_2026-12-19.json'))['repositories']
for i,r in enumerate(g[:55],1):
    print(f"{i:2d} d{r['delta']} s{r['stars']} {str(r['language'])[:10]:10} {r['name']} :: {(r['description'] or '')[:85]}")
print("---- HF ----")
hf=json.load(open('data/hfpapers_2026-12-19.json'))
hf.sort(key=lambda x:-(x.get('upvotes') or 0))
for i,p in enumerate(hf[:25],1):
    print(f"{i:2d} +{p.get('upvotes')} {p['id']} {p['title'][:100]}")
print("---- ARXIV ----")
ax=json.load(open('data/arxiv_2026-12-19.json'))
for p in ax:
    print(p['id'].split('/')[-1].replace('v1',''), "|", p['title'][:115])
