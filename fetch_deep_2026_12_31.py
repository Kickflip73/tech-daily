#!/usr/bin/env python3
"""Deep-dive: HN top-thread comments for 2026-12-31."""
import json, re, ssl, urllib.request, time
from concurrent.futures import ThreadPoolExecutor, as_completed

DATE = "2026-12-31"
DATA = "/root/.openclaw/workspace/tech-daily/data"
ctx = ssl.create_default_context(); ctx.check_hostname = False; ctx.verify_mode = ssl.CERT_NONE

def fetch_json(url, timeout=15):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=timeout, context=ctx) as resp:
            return json.loads(resp.read().decode())
    except Exception:
        return None

def dehtml(t):
    t = re.sub(r"<[^>]+>", " ", t or "")
    for a, b in [("&#x27;", "'"), ("&quot;", '"'), ("&gt;", ">"), ("&lt;", "<"), ("&amp;", "&"), ("&#x2F;", "/")]:
        t = t.replace(a, b)
    return re.sub(r"\s+", " ", t).strip()

hn = [s for s in json.load(open(f"{DATA}/hackernews_{DATE}.json")) if s]
hn.sort(key=lambda s: -s.get("score", 0))
targets = [s for s in hn if s.get("score", 0) >= 40]
print(f"deep targets: {len(targets)}")

out = []
def load_story(s):
    it = fetch_json(f"https://hacker-news.firebaseio.com/v0/item/{s['id']}.json")
    kids = (it or {}).get("kids", [])[:12]
    cs = []
    with ThreadPoolExecutor(max_workers=10) as ex:
        futs = {ex.submit(fetch_json, f"https://hacker-news.firebaseio.com/v0/item/{k}.json"): k for k in kids}
        for f in as_completed(futs, timeout=60):
            try:
                c = f.result()
            except Exception:
                continue
            if c and c.get("text"):
                cs.append({"by": c.get("by"), "text": dehtml(c["text"])[:1800]})
    return {"id": s["id"], "title": s.get("title"), "score": s.get("score"),
            "descendants": s.get("descendants"), "url": s.get("url"), "comments": cs}

with ThreadPoolExecutor(max_workers=4) as ex:
    futs = [ex.submit(load_story, s) for s in targets]
    for f in as_completed(futs, timeout=300):
        try:
            out.append(f.result())
        except Exception:
            continue

out.sort(key=lambda x: -(x.get("score") or 0))
json.dump(out, open(f"{DATA}/hn_deep_{DATE}.json", "w"), indent=2, ensure_ascii=False)
print(f"HN deep done: {len(out)} threads")
