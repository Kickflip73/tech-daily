#!/usr/bin/env python3
"""Fast deep-dive: HN comments + READMEs for 2026-12-25 (threaded)."""
import json, re, ssl, urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed

DATE = "2026-12-25"
DATA = "/root/.openclaw/workspace/tech-daily/data"

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

def fetch_json(url, timeout=12):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=timeout, context=ctx) as resp:
            return json.loads(resp.read().decode())
    except Exception:
        return None

def fetch_text(url, timeout=12):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=timeout, context=ctx) as resp:
            return resp.read().decode(errors="replace")
    except Exception:
        return None

def dehtml(t):
    t = re.sub(r"<[^>]+>", " ", t or "")
    for a, b in [("&#x27;", "'"), ("&quot;", '"'), ("&gt;", ">"), ("&lt;", "<"), ("&amp;", "&"), ("&#x2F;", "/")]:
        t = t.replace(a, b)
    return re.sub(r"\s+", " ", t).strip()

# ---- 1. HN deep comments ----
hn = json.load(open(f"{DATA}/hackernews_{DATE}.json"))
targets = [s for s in hn if s.get("score", 0) >= 80]
print(f"deep targets: {len(targets)}")

items = {}
def load_story(s):
    it = fetch_json(f"https://hacker-news.firebaseio.com/v0/item/{s['id']}.json")
    kids = (it or {}).get("kids", [])[:14]
    cs = []
    with ThreadPoolExecutor(max_workers=10) as ex:
        futs = {ex.submit(fetch_json, f"https://hacker-news.firebaseio.com/v0/item/{k}.json"): k for k in kids}
        for f in as_completed(futs, timeout=40):
            try:
                c = f.result()
            except Exception:
                continue
            if c and c.get("text"):
                cs.append({"by": c.get("by"), "text": dehtml(c["text"])[:1800]})
    return s, cs

out = []
with ThreadPoolExecutor(max_workers=4) as ex:
    futs = [ex.submit(load_story, s) for s in targets]
    for f in as_completed(futs, timeout=180):
        try:
            s, cs = f.result()
        except Exception:
            continue
        out.append({"id": s["id"], "title": s.get("title"), "score": s.get("score"),
                    "descendants": s.get("descendants"), "url": s.get("url"), "comments": cs})
        print(f"deep: {s.get('title','')[:55]} ({len(cs)}c)")

out.sort(key=lambda x: -(x.get("score") or 0))
json.dump(out, open(f"{DATA}/hn_deep_{DATE}.json", "w"), indent=2, ensure_ascii=False)
print(f"HN deep done: {len(out)}")

# ---- 2. READMEs ----
gt = json.load(open(f"{DATA}/github_trending_{DATE}.json"))
repos = [r for r in gt["repositories"] if r.get("delta") is not None and r["delta"] > 150][:20]

def load_readme(r):
    n = r["name"]
    for br in ("main", "master"):
        t = fetch_text(f"https://raw.githubusercontent.com/{n}/{br}/README.md")
        if t and "<!DOCTYPE" not in t[:200] and not t.strip().startswith("404"):
            return n, t[:10000]
    return n, None

readmes = {}
with ThreadPoolExecutor(max_workers=5) as ex:
    futs = [ex.submit(load_readme, r) for r in repos]
    for f in as_completed(futs, timeout=120):
        try:
            n, t = f.result()
        except Exception:
            continue
        if t:
            readmes[n] = t
            print(f"README ok: {n}")
        else:
            print(f"README miss: {n}")

json.dump(readmes, open(f"{DATA}/readmes_{DATE}.json", "w"), indent=2, ensure_ascii=False)
print(f"readmes: {len(readmes)}")
print("PHASE2 DONE")
