#!/usr/bin/env python3
import json, re, time, urllib.request

def fj(url, timeout=30):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "tech-daily-bot/1.0"})
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return json.loads(r.read().decode())
    except Exception as e:
        print("ERR", e); return None

hn = json.load(open("data/hackernews_2026-12-08.json"))
want = ["Tokio", "multiplication", "Poincar", "collective moderation", "UTF-8 Automaton"]
out = []
for s in hn:
    if any(w in s.get("title", "") for w in want):
        item = fj(f"https://hacker-news.firebaseio.com/v0/item/{s['id']}.json")
        comments = []
        for k in item.get("kids", [])[:6]:
            time.sleep(0.05)
            c = fj(f"https://hacker-news.firebaseio.com/v0/item/{k}.json")
            if c and c.get("text"):
                comments.append({"by": c.get("by"), "text": re.sub(r"<[^>]+>", " ", c["text"])[:1000]})
        out.append({"title": s.get("title"), "score": s.get("score"), "descendants": s.get("descendants"),
                    "url": s.get("url"), "comments": comments})
        print("ok", s.get("title")[:60])
json.dump(out, open("data/hn_deep2_2026-12-08.json", "w"), indent=2, ensure_ascii=False)
