import json
D="data"
hf=json.load(open(f'{D}/hfpapers_2026-12-19.json'))
hf=sorted(hf,key=lambda x:-(x.get('upvotes') or 0))
print("=== HF PAPERS TOP 30 ===")
for p in hf[:30]:
    print(f"{p.get('upvotes')} | {p['id']} | {p['title']}")
    print(f"    {(p.get('summary') or '')[:230]}")
print("\n=== ARXIV TOP by title ===")
ax=json.load(open(f'{D}/arxiv_2026-12-19.json'))
for p in ax[:60]:
    print("*", p['title'][:130])
