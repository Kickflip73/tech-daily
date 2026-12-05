#!/usr/bin/env python3
"""Fetch HN top story comments for 2026-12-05 report."""
import json, urllib.request, time, re

def fetch_json(url, timeout=30):
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "tech-daily-bot/1.0"})
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return json.loads(resp.read().decode())
        except Exception as e:
            print(f"ERR {url}: {e}")
            time.sleep(2)
    return None

def get_comments(item_id, depth=0, out=None, max_comments=12):
    if out is None: out = []
    if depth > 2 or len(out) >= max_comments: return out
    item = fetch_json(f"https://hacker-news.firebaseio.com/v0/item/{item_id}.json")
    if not item or not item.get("kids"): return out
    for kid in item["kids"][:5]:
        if len(out) >= max_comments: break
        c = fetch_json(f"https://hacker-news.firebaseio.com/v0/item/{kid}.json")
        if c and c.get("text"):
            text = re.sub(r'<[^>]+>', ' ', c["text"])
            text = re.sub(r'\s+', ' ', text).strip()
            out.append({"by": c.get("by"), "text": text[:900]})
        time.sleep(0.03)
        get_comments(kid, depth+1, out, max_comments)
    return out

targets = {
    "ecc_nsa_50762585": 50762585,      # AI rediscover crypto attack
    "p256_broken_50767100": 50767100,  # Schneier P-256 broken
    "actor_os_50758542": 50758542,     # OS no threads actor model
    "intellectual_debt_50757517": 50757517,
    "banks_ssn_50759957": 50759957,
    "thunderbird_50764602": 50764602,
    "gotpqc_50759568": 50759568,
    "emudhra_50758376": 50758376,
    "vibe_coding_50763084": 50763084,
    "weavon_50762625": 50762625,
}

out = {}
for name, tid in targets.items():
    item = fetch_json(f"https://hacker-news.firebaseio.com/v0/item/{tid}.json")
    if not item: continue
    comments = get_comments(tid, max_comments=10)
    out[name] = {"title": item.get("title"), "score": item.get("score"), "url": item.get("url"), "comments": comments}
    print(f"{name}: {len(comments)} comments")
    time.sleep(0.4)

with open("data/hn_comments_2026-12-05.json", "w") as f:
    json.dump(out, f, indent=1, ensure_ascii=False)
print("DONE")
