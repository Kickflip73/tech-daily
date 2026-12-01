import json
with open('data/github_trending_2026-12-01.json') as f:
    repos = json.load(f)
for r in repos[80:180]:
    delta = None
    if r.get("prev_stars") is not None and r.get("stargazers_count") is not None:
        delta = r["stargazers_count"] - r["prev_stars"]
    ds = f"+{delta}(3d)" if delta is not None else "NEW"
    print(f"{r.get('stargazers_count')} | {ds} | {r.get('full_name')} | {(r.get('description') or '')[:100]}")
