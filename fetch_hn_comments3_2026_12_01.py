#!/usr/bin/env python3
"""Fetch remaining HN threads - 2026-12-01 round 3."""
import json, time, urllib.request, urllib.parse, re

queries = [
    ("usbg2shell", "Usb2shell"),
    ("mythos govcloud", "Mythos in GovCloud"),
    ("netflix glownet", "Netflix Turns Low-Fidelity Media"),
    ("people must remain in control", "People must remain in control"),
    ("behritng", "Behringer shuts down"),
    ("ba wifi", "British Airways"),
    ("waffle house", "Waffle House cooling"),
    ("rust allocators", "state of Rust allocators"),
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
                if len(txt) > 80 and count < 3:
                    print(f"  [{c.get('author')}] {txt[:300]}")
                    count += 1
    except Exception as e:
        print(tag, "ERROR", e)
    time.sleep(0.5)
