import json
hn=json.load(open('data/hackernews_2026-12-19.json'))
hn.sort(key=lambda s:(s.get('score') or 0), reverse=True)
open('/tmp/a_hn.txt','w').write("\n".join(f"{i}. {s['score']}/{s.get('descendants')} {s['title'][:95]}" for i,s in enumerate(hn[:26],1)))
g=json.load(open('data/github_trending_2026-12-19.json'))['repositories']
open('/tmp/b_gh.txt','w').write("\n".join(f"{i}. +{r['delta']} {r['stars']}s {str(r['language'])[:8]} {r['name'][:40]} :: {(r['description'] or '')[:60]}" for i,r in enumerate(g[:26],1)))
hf=json.load(open('data/hfpapers_2026-12-19.json'))
hf.sort(key=lambda x:-(x.get('upvotes') or 0))
open('/tmp/c_hf.txt','w').write("\n".join(f"+{p.get('upvotes')} {p['id']} {p['title'][:95]}" for p in hf[:18]))
ax=json.load(open('data/arxiv_2026-12-19.json'))
open('/tmp/d_ax.txt','w').write("\n".join(f"{p['id'].split('/')[-1].replace('v1','')} {p['title'][:105]}" for p in ax[:36]))
print("ok")
