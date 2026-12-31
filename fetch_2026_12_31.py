#!/usr/bin/env python3
"""Fetch tech data sources for 2026-12-31 (HN / arXiv / GitHub / HF papers)."""
import json, os, re, time, urllib.request, urllib.parse, ssl, xml.etree.ElementTree as ET
from datetime import date, timedelta

DATE = "2026-12-31"
DATA_DIR = "/root/.openclaw/workspace/tech-daily/data"
os.makedirs(DATA_DIR, exist_ok=True)

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

def fetch_json(url, timeout=30):
    for attempt in range(2):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "tech-daily-bot/1.0"})
            with urllib.request.urlopen(req, timeout=timeout, context=ctx) as resp:
                return json.loads(resp.read().decode())
        except Exception as e:
            print(f"ERR {url[:60]} ({attempt+1}): {e}");  time.sleep(2)
    return None

def fetch_text(url, timeout=90):
    for attempt in range(2):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "tech-daily-bot/1.0"})
            with urllib.request.urlopen(req, timeout=timeout, context=ctx) as resp:
                return resp.read().decode(errors="replace")
        except Exception as e:
            print(f"ERR {url[:60]} ({attempt+1}): {e}");  time.sleep(2)
    return None

# 1. Hacker News
print("=== Hacker News ===")
hn_ids = fetch_json("https://hacker-news.firebaseio.com/v0/topstories.json")
hn_stories = []
if hn_ids:
    for sid in hn_ids[:60]:
        s = fetch_json(f"https://hacker-news.firebaseio.com/v0/item/{sid}.json")
        if s and s.get("type") == "story" and (s.get("score") or 0) >= 5:
            hn_stories.append(s)
        time.sleep(0.03)
    hn_stories.sort(key=lambda s: -(s.get("score") or 0))
    json.dump(hn_stories, open(f"{DATA_DIR}/hackernews_{DATE}.json", "w"), indent=2, ensure_ascii=False)
    print(f"HN: {len(hn_stories)} stories")
    for s in hn_stories[:30]:
        print(f'{s["score"]:>5}/{s.get("descendants",0):>4}  {s["title"][:100]}')
else:
    print("HN FAILED")
    json.dump([], open(f"{DATA_DIR}/hackernews_{DATE}.json", "w"))

# 2. arXiv
print("=== arXiv ===")
y2 = date.today().strftime("%y%m%d")
y1 = (date.today() - timedelta(days=3)).strftime("%y%m%d")
cats = ["cat:cs.AI", "cat:cs.CL", "cat:cs.LG", "cat:cs.CR", "cat:cs.PL", "cat:cs.RO"]
q = f"(submittedDate:[{y1}010000 TO {y2}235959]) AND ({' OR '.join(cats)})"
ax_url = "https://export.arxiv.org/api/query?" + urllib.parse.urlencode(
    {"search_query": q, "start": 0, "max_results": 80, "sortBy": "submittedDate", "sortOrder": "descending"})
ax_xml = fetch_text(ax_url, timeout=120)
arxiv_papers = []
if ax_xml:
    ns = {"a": "http://www.w3.org/2005/Atom"}
    try:
        root = ET.fromstring(ax_xml)
        for e in root.findall("a:entry", ns):
            arxiv_papers.append({
                "id": (e.findtext("a:id", "", ns) or "").strip(),
                "title": re.sub(r"\s+", " ", e.findtext("a:title", "", ns) or "").strip(),
                "summary": re.sub(r"\s+", " ", e.findtext("a:summary", "", ns) or "").strip()[:600],
                "published": (e.findtext("a:published", "", ns) or ""),
            })
    except Exception as ex:
        print("arxiv parse ERR:", ex)
    json.dump(arxiv_papers, open(f"{DATA_DIR}/arxiv_{DATE}.json", "w"), indent=2, ensure_ascii=False)
    print(f"arXiv: {len(arxiv_papers)}; pubdates={sorted({p['published'][:10] for p in arxiv_papers})}")
else:
    print("arXiv FAILED");  json.dump([], open(f"{DATA_DIR}/arxiv_{DATE}.json", "w"))

# 3. GitHub: daily-query window (created:>2026-12-15) UNION legacy top-120 from 12-30 snapshot
print("=== GitHub Trending ===")
gh, seen = [], set()
for page in range(1, 5):
    u = f"https://api.github.com/search/repositories?q=created:%3E2026-12-15&sort=stars&order=desc&per_page=100&page={page}"
    d = fetch_json(u)
    if not d or "items" not in d:
        print(f"GH page {page} empty");  break
    for r in d["items"]:
        if r["full_name"] not in seen:
            seen.add(r["full_name"])
            gh.append({"name": r["full_name"], "url": r["html_url"],
                       "description": r.get("description") or "", "stars": r["stargazers_count"],
                       "language": r.get("language") or "", "created_at": r["created_at"],
                       "pushed_at": r.get("pushed_at") or "", "forks": r["forks_count"]})
    time.sleep(1.5)
print("daily-query repos:", len(gh))

prev, meta30 = {}, {}
try:
    g30 = json.load(open(f"{DATA_DIR}/github_trending_2026-12-30.json"))["repositories"]
    prev = {r["name"]: r["stars"] for r in g30}
    meta30 = {r["name"]: r for r in g30}
    legacy = sorted(g30, key=lambda r: -r["stars"])[:120]
except Exception as e:
    print("prev snapshot load ERR:", e);  legacy = []
fetched = 0
for r in legacy:
    n = r["name"]
    if n in seen:
        continue
    d = fetch_json(f"https://api.github.com/repos/{n}")
    if not d:
        continue
    fetched += 1
    seen.add(n)
    gh.append({"name": n, "url": d["html_url"], "description": d.get("description") or "",
               "stars": d["stargazers_count"], "language": d.get("language") or "",
               "created_at": d["created_at"], "pushed_at": d.get("pushed_at") or "", "forks": d["forks_count"]})
    time.sleep(0.12)
print("legacy repos fetched:", fetched)

for r in gh:
    r["delta"] = r["stars"] - prev[r["name"]] if r["name"] in prev else None
gh.sort(key=lambda r: -(r["stars"]))
json.dump({"date": DATE, "repositories": gh, "note": "daily-query window created:>2026-12-15 + legacy top-120 from 12-30"},
          open(f"{DATA_DIR}/github_trending_{DATE}.json", "w"), indent=2, ensure_ascii=False)
matched = sum(1 for r in gh if r["delta"] is not None)
print(f"TOTAL GH: {len(gh)} repos, delta matched {matched} vs 12-30")
for r in gh[:35]:
    print(f'{r["stars"]:>7} {str(r["delta"]):>7} {r["name"]:<45} {str(r["language"])[:10]:<10} {(r["description"] or "")[:70]}')
neg = [r for r in gh if (r["delta"] or 0) < 0]
print("NEG:", ", ".join(f'{r["name"]}({r["delta"]})' for r in neg[:30]))

# 4. HuggingFace Daily Papers
print("=== HF Papers ===")
hf = fetch_json("https://huggingface.co/api/daily_papers")
if hf:
    slim = [{"id": p["paper"]["id"], "title": p["paper"]["title"],
             "upvotes": p["paper"].get("upvotes", 0),
             "summary": (p["paper"].get("summary") or "")[:600],
             "publishedAt": p["paper"].get("publishedAt"),
             "githubRepo": p["paper"].get("githubRepo"),
             "ai_summary": p.get("ai_summary") or ""} for p in hf]
    slim.sort(key=lambda p: -p["upvotes"])
    json.dump(slim, open(f"{DATA_DIR}/hfpapers_{DATE}.json", "w"), indent=2, ensure_ascii=False)
    print(f"HF: {len(slim)} papers, top: " + " | ".join(f'{p["upvotes"]}:{p["title"][:40]}' for p in slim[:8]))
else:
    print("HF FAILED");  json.dump([], open(f"{DATA_DIR}/hfpapers_{DATE}.json", "w"))

print("FETCH DONE")
PYEOF
