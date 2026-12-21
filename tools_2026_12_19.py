import json
hn=json.load(open('data/hackernews_2026-12-19.json'))
hn.sort(key=lambda s:-(s.get('score') or 0))
out=[]
out.append("=== HN TOP 45 ===")
for s in hn:
    out.append(f"{(s.get('score') or 0):5d} c{(s.get('descendants') or 0):5d} | {s.get('title')} | {(s.get('url') or '')[:80]}")

gt=json.load(open('data/github_trending_2026-12-19.json'))['repositories']
out.append("\n=== GITHUB TOP 45 by delta ===")
for r in gt[:45]:
    out.append(f"{str(r['delta']):>7} {r['stars']:>8} {str(r['language'])[:11]:11} {r['name']} | {(r['description'] or '')[:75]}")

hf=json.load(open('data/hfpapers_2026-12-19.json'))
hf=sorted(hf,key=lambda x:-(x.get('upvotes') or 0))
out.append("\n=== HF TOP 25 ===")
for p in hf[:25]:
    out.append(f"{p.get('upvotes')} | {p['id']} | {p['title']}")
    out.append(f"    {(p.get('summary') or '')[:200]}")

ax=json.load(open('data/arxiv_2026-12-19.json'))
out.append("\n=== ARXIV 60 ===")
for p in ax:
    out.append("* "+p['title'][:120])

open('/tmp/out_all.txt','w').write("\n".join(out))
print("ok")
