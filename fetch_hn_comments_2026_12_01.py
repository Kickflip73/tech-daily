#!/usr/bin/env python3
"""Fetch HN comments via Algolia for key stories - 2026-12-01."""
import json, time, urllib.request, urllib.parse

queries = [
    ("nvdriver", "nvdriver"),
    ("anthropic cryptanalytic", "Cryptanalytic result from Anthropic"),
    ("weights as code", "Gemini 4 wrote the initial weights"),
    ("roc 0.1.0", "Roc version 0.1.0"),
    ("heretic weidmann", "Heretic found dead"),
    ("pace the frontier", "We Must Pace the Frontier"),
]

for tag, title in queries:
    try:
        q = urllib.parse.quote(title)
        url = f"https://hn.algolia.com/api/v1/search?query={q}&tags=story&hitsPerPage=2"
        req = urllib.request.Request(url, headers={"User-Agent": "tech-daily-bot/1.0"})
        with urllib.request.urlopen(req, timeout=15) as r:
            d = json.loads(r.read().decode())
        for hit in d.get("hits", [])[:1]:
            print("=" * 80)
            print("STORY:", hit.get("title"), "| points:", hit.get("points"), "| comments:", hit.get("num_comments"))
            print("URL:", hit.get("url"))
            sid = hit.get("objectID")
            # fetch top comments
            time.sleep(0.5)
            c_url = f"https://hn.algolia.com/api/v1/items/{sid}"
            req2 = urllib.request.Request(c_url, headers={"User-Agent": "tech-daily-bot/1.0"})
            with urllib.request.urlopen(req2, timeout=15) as r2:
                item = json.loads(r2.read().decode())
            children = item.get("children", [])[:40]
            count = 0
            for c in children:
                txt = (c.get("text") or "").replace("<p>", " ").replace("&#x27;", "'").replace("&quot;", '"')
                import re
                txt = re.sub(r"<[^>]+>", "", txt)
                if len(txt) > 80 and count < 5:
                    print(f"  [{c.get('author')}] {txt[:400]}")
                    count += 1
    except Exception as e:
        print(tag, "ERROR", e)
    time.sleep(0.5)
