#!/usr/bin/env python3
import json
repos = json.load(open("data/github_trending_2026-12-08.json"))
repos2 = [r for r in repos if r["prev_stars"] is not None]
repos2.sort(key=lambda r: r["stargazers_count"] - r["prev_stars"], reverse=True)
print("=== TOP MOVERS (delta) ===")
for r in repos2[:30]:
    d = r["stargazers_count"] - r["prev_stars"]
    print(f"+{d:>5}  total {r['stargazers_count']:>6}  [{r['language']}]  {r['full_name']}  :: {(r['description'] or '')[:110]}")
print()
print("=== NEW ENTRIES (no prev) ===")
for r in [x for x in repos if x["prev_stars"] is None][:20]:
    print(f"total {r['stargazers_count']:>6}  [{r['language']}]  {r['full_name']}  created {r['created_at'][:10]}  :: {(r['description'] or '')[:110]}")
