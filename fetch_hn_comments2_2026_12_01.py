#!/usr/bin/env python3
"""Fetch more HN comment threads - 2026-12-01 round 2."""
import json, time, urllib.request, urllib.parse, re

queries = [
    ("tcp throttling", "Hidden TCP Throttling in the Linux Kernel"),
    ("doordash", "DoorDash reduced LLM search costs"),
    ("5090 transistors", "5090 has more transistors"),
    ("crowdgpt", "CrowdGPT"),
    ("alexnot", "AlexNot"),
    ("lemire paper signal", "Writing a paper is no longer a signal"),
]

for tag, title in queries:
    try:
        q = urllib.parse.quote(title)
        url = f"https://hn.algolia.com/api/v1/search?query={q}&tags=story&hitsPerPage=1"
        req = urllib.request.Request(url, headers={"User-Agent": "tech-daily-bot/1.0"})
        with urllib.request.urlopen(req, timeout=15) as r:
            d = json.loads(r.read().decode())
        for hit in d.get("hits", [])[:1]:
            print("=" * 80)
            print("STORY:", hit.get("title"), "| points:", hit.get("points"), "| comments:", hit.get("num_comments"))
            print("URL:", hit.get("url"))
            sid = hit.get("objectID")
            time.sleep(0.5)
            c_url = f"https://hn.algolia.com/api/v1/items/{sid}"
            req2 = urllib.request.Request(c_url, headers={"User-Agent": "tech-daily-bot/1.0"})
            with urllib.request.urlopen(req2, timeout=15) as r2:
                item = json.loads(r2.read().decode())
            children = item.get("children", [])[:40]
            count = 0
            for c in children:
                txt = (c.get("text") or "").replace("<p>", " ").replace("&#x27;", "'").replace("&quot;", '"')
                txt = re.sub(r"<[^>]+>", "", txt)
                if len(txt) > 80 and count < 4:
                    print(f"  [{c.get('author')}] {txt[:350]}")
                    count += 1
    except Exception as e:
        print(tag, "ERROR", e)
    time.sleep(0.5)
