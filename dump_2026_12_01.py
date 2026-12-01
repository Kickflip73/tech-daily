#!/usr/bin/env python3
"""Dump today's data for analysis: 2026-12-01."""
import json
import re

D = "data"

print("=" * 30, "HN TOP 30", "=" * 30)
with open(f"{D}/hackernews_2026-12-01.json") as f:
    hn = json.load(f)
hn_sorted = sorted(hn, key=lambda s: -(s.get("score") or 0))
for s in hn_sorted[:30]:
    print(f"{s.get('score')} | c={s.get('descendants')} | {s.get('title')} | {s.get('url', '')[:100]}")

print()
print("=" * 30, "GITHUB TRENDING TOP 80", "=" * 30)
with open(f"{D}/github_trending_2026-12-01.json") as f:
    repos = json.load(f)
print("Total:", len(repos))
for r in repos[:80]:
    delta = None
    if r.get("prev_stars") is not None and r.get("stargazers_count") is not None:
        # prev snapshot was 11-28; delta is 3-day cumulative
        delta = r["stargazers_count"] - r["prev_stars"]
    ds = f"+{delta}(3d)" if delta is not None else "NEW"
    print(f"{r.get('stargazers_count')} | {ds} | {r.get('full_name')} | {(r.get('description') or '')[:110]} | {r.get('language')}")

print()
print("=" * 30, "HF PAPERS TOP 25", "=" * 30)
with open(f"{D}/hfpapers_2026-12-01.json") as f:
    papers = json.load(f)
for p in papers[:25]:
    pa = p.get("paper", {})
    title = pa.get("title", "?")
    pid = pa.get("id", "?")
    up = p.get("paper", {}).get("upvotes") or p.get("upvotes") or 0
    print(f"up={up} | {title} | id={pid}")

print()
print("=" * 30, "ARXIV RECENT 40", "=" * 30)
with open(f"{D}/arxiv_2026-12-01.xml") as f:
    xml = f.read()
entries = re.findall(r"<entry>(.*?)</entry>", xml, re.S)
print("Total entries:", len(entries))
for e in entries[:40]:
    t = re.search(r"<title>(.*?)</title>", e, re.S)
    pub = re.search(r"<published>(.*?)</published>", e)
    sid = re.search(r"<id>(.*?)</id>", e)
    title = re.sub(r"\s+", " ", t.group(1)).strip() if t else "?"
    print(f"{pub.group(1)[:10] if pub else '?'} | {title[:110]} | {sid.group(1).split('/abs/')[-1] if sid else ''}")
