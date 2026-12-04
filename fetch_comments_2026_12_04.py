#!/usr/bin/env python3
"""Fetch top HN comment excerpts for selected stories, 2026-12-04 (v2, id-based)."""
import json
import re
import time
import urllib.request

DATA = "/root/.openclaw/workspace/tech-daily/data"
DATE = "2026-12-04"

# match by title keyword
KEYWORDS = [
    ("nsa.gov", 8),
    ("wireguard", 8),
    ("cobol", 5),
    ("cloudflare", 6),
    ("misa77", 5),
    ("far behind", 6),
    ("minimax", 6),
    ("rex is now", 5),
    ("redmond", 5),
    ("ebpf", 5),
    ("wormhole", 4),
    ("thoughts into qwen", 5),
    ("deepseek", 4),
    ("prelude", 4),
    ("nixos", 4),
]


def fetch_json(url, timeout=20):
    for _ in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "tech-daily-bot/1.0"})
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return json.loads(resp.read().decode())
        except Exception:
            time.sleep(2)
    return None


def strip_html(s):
    s = re.sub(r"<[^>]+>", " ", s or "")
    s = re.sub(r"&#x27;|&#39;", "'", s)
    s = re.sub(r"&quot;", '"', s)
    s = re.sub(r"&gt;", ">", s)
    s = re.sub(r"&amp;", "&", s)
    return re.sub(r"\s+", " ", s).strip()


stories = json.load(open(f"{DATA}/hackernews_{DATE}.json"))
sel = []
used = set()
for kw, n in KEYWORDS:
    for s in stories:
        hay = (s.get("title", "") + " " + (s.get("url") or "")).lower()
        if kw in hay and s["id"] not in used:
            sel.append((s, n))
            used.add(s["id"])
            break

for s, n in sel:
    kids = s.get("kids", [])[:n]
    out = []
    for kid in kids:
        c = fetch_json(f"https://hacker-news.firebaseio.com/v0/item/{kid}.json")
        if c and c.get("text"):
            out.append({"author": c.get("by"), "score": c.get("score", 0), "text": strip_html(c.get("text", ""))[:900]})
        time.sleep(0.05)
    with open(f"{DATA}/hn_comments_{DATE}_{s['id']}.json", "w") as f:
        json.dump({"title": s.get("title"), "score": s.get("score"), "comments": out}, f, ensure_ascii=False, indent=1)
    print(f"{s['id']}: {len(out)} comments | {s.get('title','')[:60]}")
print("DONE")
