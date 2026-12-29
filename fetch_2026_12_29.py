#!/usr/bin/env python3
"""Fetch all data for 2026-12-29 tech-daily report."""
import json, re, time, urllib.request, urllib.parse, ssl, xml.etree.ElementTree as ET
import datetime

DATE = "2026-12-29"
PREV_DATE = (datetime.date.fromisoformat(DATE) - datetime.timedelta(days=1)).isoformat()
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

# ---- 1. GitHub trending via search API + delta vs yesterday ----
prev = {}
try:
    _raw = json.load(open(f"{DATA}/github_trending_{PREV_DATE}.json"))
    _items = _raw if isinstance(_raw, list) else _raw.get("repositories", [])
    for r in _items:
        name = r.get("full_name") or r.get("name")
        stars = r.get("stargazers_count") or r.get("stars")
        if name and stars:
            prev[name] = stars
    print(f"prev snapshot loaded: {len(prev)}")
except Exception as e:
    print("no prev snapshot:", e)

queries = [
    "stars:>100 pushed:>2026-12-24",
    "language:python stars:>50 pushed:>2026-12-24",
    "language:typescript stars:>50 pushed:>2026-12-24",
    "language:rust stars:>50 pushed:>2026-12-24",
    "language:go stars:>50 pushed:>2026-12-24",
    "language:java stars:>50 pushed:>2026-12-24",
    "language:c++ stars:>50 pushed:>2026-12-24",
    "created:>2026-12-10 stars:>50",
]
seen = {}
for q in queries:
    url = f"https://api.github.com/search/repositories?q={urllib.parse.quote(q)}&sort=stars&order=desc&per_page=50"
    d = fetch_json(url)
    if not d:
        continue
    for it in d.get("items", []):
        name = it.get("full_name")
        if name and name not in seen:
            seen[name] = {
                "name": name,
                "language": it.get("language"),
                "stars": it.get("stargazers_count"),
                "description": it.get("description"),
                "url": it.get("html_url"),
                "created_at": it.get("created_at"),
                "pushed_at": it.get("pushed_at"),
            }
    print(f"github q={q[:40]} total so far {len(seen)}")
    time.sleep(2)

repos = []
for name, r in seen.items():
    delta = r["stars"] - prev[name] if name in prev else None
    r["delta"] = delta
    repos.append(r)
repos.sort(key=lambda r: (r["delta"] if r["delta"] is not None else -1), reverse=True)
with open(f"{DATA}/github_trending_{DATE}.json", "w") as f:
    json.dump({"repositories": repos}, f, indent=2, ensure_ascii=False)
print(f"github repos saved: {len(repos)}, matched delta: {sum(1 for r in repos if r['delta'] is not None)}")

# ---- 2. Hacker News top 45 ----
ids = fetch_json("https://hacker-news.firebaseio.com/v0/topstories.json")
hn = []
for sid in (ids or [])[:45]:
    s = fetch_json(f"https://hacker-news.firebaseio.com/v0/item/{sid}.json")
    if s:
        hn.append(s)
    time.sleep(0.04)
with open(f"{DATA}/hackernews_{DATE}.json", "w") as f:
    json.dump(hn, f, indent=2, ensure_ascii=False)
print(f"HN stories: {len(hn)}")

# ---- 3. arXiv cs latest 60 ----
xml = fetch_text("http://export.arxiv.org/api/query?search_query=cat:cs.*&sortBy=submittedDate&sortOrder=descending&max_results=60")
if xml:
    with open(f"{DATA}/arxiv_{DATE}.xml", "w") as f:
        f.write(xml)
    ns = {"atom": "http://www.w3.org/2005/Atom"}
    root = ET.fromstring(xml.encode())
    papers = []
    for e in root.findall("atom:entry", ns):
        t = e.find("atom:title", ns)
        s = e.find("atom:summary", ns)
        i = e.find("atom:id", ns)
        pub = e.find("atom:published", ns)
        papers.append({"title": t.text.strip().replace("\n", " ") if t is not None else "",
                       "summary": s.text.strip().replace("\n", " ")[:600] if s is not None else "",
                       "id": i.text if i is not None else "",
                       "published": pub.text if pub is not None else ""})
    with open(f"{DATA}/arxiv_{DATE}.json", "w") as f:
        json.dump(papers, f, indent=2, ensure_ascii=False)
    print(f"arXiv: {len(papers)}")

# ---- 4. HF daily papers ----
hf = fetch_json("https://huggingface.co/api/papers")
if hf:
    with open(f"{DATA}/hfpapers_{DATE}.json", "w") as f:
        json.dump(hf, f, indent=2, ensure_ascii=False)
    print(f"HF papers: {len(hf) if isinstance(hf, list) else '?'}")

print("PHASE1 DONE")
