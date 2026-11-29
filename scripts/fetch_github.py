#!/usr/bin/env python3
"""Fetch GitHub Trending repos (created recently, sorted by stars)."""
import json, urllib.request, sys, datetime

today = datetime.date.today().isoformat()
cutoff = (datetime.date.today() - datetime.timedelta(days=15)).isoformat()

url = f"https://api.github.com/search/repositories?q=created:%3E{cutoff}&sort=stars&order=desc&per_page=100"
req = urllib.request.Request(url, headers={
    "Accept": "application/vnd.github+json",
    "User-Agent": "jarvis-tech-daily",
})
with urllib.request.urlopen(req, timeout=60) as r:
    data = json.load(r)

repos = []
for it in data.get("items", [])[:100]:
    repos.append({
        "full_name": it["full_name"],
        "html_url": it["html_url"],
        "description": it.get("description") or "",
        "stars": it["stargazers_count"],
        "language": it.get("language") or "",
        "created_at": it["created_at"][:10],
        "forks": it["forks_count"],
    })

with open("github_trending_raw.json", "w") as f:
    json.dump({"date": today, "repos": repos}, f, ensure_ascii=False, indent=1)
print(f"OK: {len(repos)} repos saved (cutoff {cutoff})")
for r in repos[:30]:
    print(f"{r['stars']:>7}  {r['full_name']:<45} {r['language'][:12]:<12} {r['description'][:110]}")
