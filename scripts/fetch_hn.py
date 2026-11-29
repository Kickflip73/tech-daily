#!/usr/bin/env python3
"""Fetch top HN stories via Algolia API."""
import json, urllib.request, datetime, time

today = datetime.date.today().isoformat()
stories = []
for page in range(0, 3):
    url = f"https://hn.algolia.com/api/v1/search?tags=front_page&hitsPerPage=50&page={page}"
    with urllib.request.urlopen(url, timeout=60) as r:
        data = json.load(r)
    for h in data.get("hits", []):
        stories.append({
            "title": h.get("title") or "",
            "url": h.get("url") or f"https://news.ycombinator.com/item?id={h['objectID']}",
            "points": h.get("points") or 0,
            "comments": h.get("num_comments") or 0,
            "created_at": h.get("created_at", "")[:16],
        })

# also last-24h top
url2 = "https://hn.algolia.com/api/v1/search_by_date?tags=(story)&numericFilters=points>50,created_at_i>" + str(int(time.time()) - 86400) + "&hitsPerPage=50"
with urllib.request.urlopen(url2, timeout=60) as r:
    data = json.load(r)
for h in data.get("hits", []):
    if not any(s["title"] == (h.get("title") or "") for s in stories):
        stories.append({
            "title": h.get("title") or "",
            "url": h.get("url") or f"https://news.ycombinator.com/item?id={h['objectID']}",
            "points": h.get("points") or 0,
            "comments": h.get("comments") or (h.get("num_comments") or 0),
            "created_at": h.get("created_at", "")[:16],
        })

stories.sort(key=lambda s: -s["points"])
stories = stories[:60]
with open("hn_news_raw.json", "w") as f:
    json.dump({"date": today, "stories": stories}, f, ensure_ascii=False, indent=1)
print(f"OK: {len(stories)} stories")
for s in stories[:35]:
    print(f"{s['points']:>5}pt {s['comments']:>4}c  {s['title'][:100]}  | {s['url'][:80]}")
