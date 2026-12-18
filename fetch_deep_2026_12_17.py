#!/usr/bin/env python3
"""Deep-dive: HN comments + READMEs for 2026-12-17."""
import json, re, time, urllib.request, ssl

DATE = "2026-12-17"
DATA = "/root/.openclaw/workspace/tech-daily/data"

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

def fetch_json(url, timeout=30):
    for _ in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=timeout, context=ctx) as resp:
                return json.loads(resp.read().decode())
        except Exception as e:
            print(f"ERR {url[:80]}: {e}")
            time.sleep(2)
    return None

def fetch_text(url, timeout=60):
    for _ in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=timeout, context=ctx) as resp:
                return resp.read().decode(errors="replace")
        except Exception as e:
            print(f"ERR {url[:80]}: {e}")
            time.sleep(2)
    return None

# ---- 1. HN deep comments for notable stories ----
hn = json.load(open(f"{DATA}/hackernews_{DATE}.json"))
out = []
for s in hn:
    if s.get("score", 0) < 60:
        continue
    item = fetch_json(f"https://hacker-news.firebaseio.com/v0/item/{s['id']}.json")
    if not item:
        continue
    comments = []
    for k in item.get("kids", [])[:12]:
        time.sleep(0.04)
        c = fetch_json(f"https://hacker-news.firebaseio.com/v0/item/{k}.json")
        if c and c.get("text"):
            txt = re.sub(r"<[^>]+>", " ", c["text"])
            txt = txt.replace("&#x27;", "'").replace("&quot;", '"').replace("&gt;", ">").replace("&lt;", "<").replace("&amp;", "&")
            comments.append({"by": c.get("by"), "text": re.sub(r"\s+", " ", txt)[:1500]})
    out.append({"id": s["id"], "title": s.get("title"), "score": s.get("score"),
                "descendants": s.get("descendants"), "url": s.get("url"), "comments": comments})
    print(f"deep: {s.get('title','')[:60]} ({len(comments)} comments)")
    time.sleep(0.2)
json.dump(out, open(f"{DATA}/hn_deep_{DATE}.json", "w"), indent=2, ensure_ascii=False)
print(f"HN deep: {len(out)} stories")

# ---- 2. READMEs for top delta repos ----
gt = json.load(open(f"{DATA}/github_trending_{DATE}.json"))
repos = [r for r in gt["repositories"] if r.get("delta") is not None and r["delta"] > 80][:16]
readmes = {}
for r in repos:
    name = r["name"]
    txt = fetch_text(f"https://raw.githubusercontent.com/{name}/main/README.md")
    if not txt or "<!DOCTYPE" in txt[:100] or txt.strip().startswith("404"):
        txt = fetch_text(f"https://raw.githubusercontent.com/{name}/master/README.md")
    if txt and "<!DOCTYPE" not in txt[:100]:
        readmes[name] = txt[:9000]
        print(f"README ok: {name}")
    else:
        print(f"README miss: {name}")
    time.sleep(0.4)
json.dump(readmes, open(f"{DATA}/readmes_{DATE}.json", "w"), indent=2, ensure_ascii=False)
print(f"readmes: {len(readmes)}")
print("PHASE2 DONE")
