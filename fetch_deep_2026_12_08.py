#!/usr/bin/env python3
"""Deep-dive: HN comments + READMEs + HF papers for 2026-12-08."""
import json, time, urllib.request, os

DATA = "data"
DATE = "2026-12-08"

def fetch_json(url, timeout=30):
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "tech-daily-bot/1.0"})
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return json.loads(resp.read().decode())
        except Exception as e:
            print(f"ERR {url} ({e})")
            time.sleep(2)
    return None

def fetch_text(url, timeout=60):
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "tech-daily-bot/1.0"})
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.read().decode(errors="replace")
        except Exception as e:
            print(f"ERR {url} ({e})")
            time.sleep(2)
    return None

# 1. HN top story details + comments via Algolia
hn = json.load(open(f"{DATA}/hackernews_{DATE}.json"))
# pick notable stories
targets = []
for s in hn:
    t = s.get("title", "")
    if s.get("score", 0) >= 200 or any(k in t for k in ["vibecoding", "P-256", "DoorDash", "TeamViewer", "Lean", "software is free", "Tokio", "Android 17", "multiplication", "TCP ports"]):
        targets.append(s)

out = []
for s in targets[:14]:
    time.sleep(0.3)
    item = fetch_json(f"https://hacker-news.firebaseio.com/v0/item/{s['id']}.json")
    if not item:
        continue
    kids = item.get("kids", [])[:8]
    comments = []
    for k in kids:
        time.sleep(0.05)
        c = fetch_json(f"https://hacker-news.firebaseio.com/v0/item/{k}.json")
        if c and c.get("text"):
            import re
            txt = re.sub(r"<[^>]+>", " ", c["text"])
            comments.append({"by": c.get("by"), "text": txt[:1200]})
    out.append({"id": s["id"], "title": s.get("title"), "score": s.get("score"),
                "descendants": s.get("descendants"), "url": s.get("url"), "comments": comments})
    print(f"got {s.get('title','')[:60]} ({len(comments)} comments)")

json.dump(out, open(f"{DATA}/hn_deep_{DATE}.json", "w"), indent=2, ensure_ascii=False)

# 2. READMEs for key repos
repos = ["HKUDS/Game-Anything", "wrong-nebula/sculta", "larpcity/larp",
         "MiniMax-AI/MFlashKV", "openai/mcpfs", "zhojyu/nedo", "NebuSec/ArtexPot",
         "datawhalechina/how-agentic", "google-deepmind/formal-papers", "xikhar/pixelcore"]
readmes = {}
for r in repos:
    txt = fetch_text(f"https://raw.githubusercontent.com/{r}/main/README.md")
    if not txt or "<!DOCTYPE" in txt[:100] or "404" in txt[:20]:
        txt = fetch_text(f"https://raw.githubusercontent.com/{r}/master/README.md")
    if txt:
        readmes[r] = txt[:8000]
        print(f"README ok: {r} ({len(txt)} chars)")
    else:
        print(f"README miss: {r}")
    time.sleep(0.5)
json.dump(readmes, open(f"{DATA}/readmes_{DATE}.json", "w"), indent=2, ensure_ascii=False)

# 3. HF papers summary
hf = json.load(open(f"{DATA}/hfpapers_{DATE}.json"))
lines = []
for p in hf:
    pp = p.get("paper", {})
    lines.append({"id": pp.get("id"), "title": pp.get("title"), "likes": pp.get("likes"),
                  "summary": (pp.get("summary") or "")[:600],
                  "authors": [a.get("name") for a in (pp.get("authors") or [])[:4]],
                  "upvotes": p.get("paper", {}).get("upvotes")})
json.dump(lines, open(f"{DATA}/hf_summary_{DATE}.json", "w"), indent=2, ensure_ascii=False)
print("HF papers summarized:", len(lines))
print("DONE")
