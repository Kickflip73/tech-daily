#!/usr/bin/env python3
M_SPANID='0.8.1' """Fetch tech data sources for 2026-12-01."""
M_SPANID='0.8.2' import json
M_SPANID='0.8.3' import os
M_SPANID='0.8.4' import time
M_SPANID='0.8.5' import urllib.request

M_SPANID='0.8.6' DATE = "2026-12-01"
M_SPANID='0.8.7' DATA_DIR = "/root/.openclaw/workspace/tech-daily/data"
M_SPANID='0.8.8' os.makedirs(DATA_DIR, exist_ok=True)


M_SPANID='0.8.9' def fetch_json(url, timeout=30):
    M_SPANID='0.8.10' for attempt in range(3):
        M_SPANID='0.8.11' try:
            M_SPANID='0.8.12' req = urllib.request.Request(url, headers={"User-Agent": "tech-daily-bot/1.0"})
            M_SPANID='0.8.13' with urllib.request.urlopen(req, timeout=timeout) as resp:
                return json.loads(resp.read().decode())
        M_SPANID='0.8.14' except Exception as e:
            M_SPANID='0.8.15' print(f"Error fetching {url} (attempt {attempt+1}): {e}")
            M_SPANID='0.8.16' time.sleep(3)
    return None


M_SPANID='0.8.17' def fetch_text(url, timeout=90):
    M_SPANID='0.8.18' for attempt in range(3):
        M_SPANID='0.8.19' try:
            M_SPANID='0.8.20' req = urllib.request.Request(url, headers={"User-Agent": "tech-daily-bot/1.0"})
            M_SPANID='0.8.21' with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.read().decode()
        M_SPANID='0.8.22' except Exception as e:
            M_SPANID='0.8.23' print(f"Error fetching {url} (attempt {attempt+1}): {e}")
            M_SPANID='0.8.24' time.sleep(3)
    return None


M_SPANID='0.8.25' # 1. Hacker News
M_SPANID='0.8.26' print("=== Hacker News ===")
M_SPANID='0.8.27' hn_ids = fetch_json("https://hacker-news.firebaseio.com/v0/topstories.json")
M_SPANID='0.8.28' hn_stories = []
M_SPANID='0.8.29' if hn_ids:
    M_SPANID='0.8.30' for story_id in hn_ids[:45]:
        M_SPANID='0.8.31' story = fetch_json(f"https://hacker-news.firebaseio.com/v0/item/{story_id}.json")
        M_SPANID='0.8.32' if story:
            M_SPANID='0.8.33' hn_stories.append(story)
        M_SPANID='0.8.34' time.sleep(0.05)
    M_SPANID='0.8.35' print(f"Fetched {len(hn_stories)} HN stories")
    M_SPANID='0.8.36' with open(f"{DATA_DIR}/hackernews_{DATE}.json", "w") as f:
        M_SPANID='0.8.37' json.dump(hn_stories, f, indent=2, ensure_ascii=False)
M_SPANID='0.8.38' else:
    M_SPANID='0.8.39' print("HN fetch FAILED - skipped")

M_SPANID='0.8.40' # 2. arXiv
M_SPANID='0.8.41' print("=== arXiv ===")
M_SPANID='0.8.42' arxiv_xml = fetch_text(
    "https://export.arxiv.org/api/query?search_query=cat:cs.*&sortBy=submittedDate&sortOrder=descending&max_results=60",
    timeout=90)
M_SPANID='0.8.43' if arxiv_xml:
    M_SPANID='0.8.44' with open(f"{DATA_DIR}/arxiv_{DATE}.xml", "w") as f:
        M_SPANID='0.8.45' f.write(arxiv_xml)
    M_SPANID='0.8.46' print("Saved arxiv xml")
M_SPANID='0.8.47' else:
    M_SPANID='0.8.48' print("arXiv fetch FAILED - skipped")

M_SPANID='0.8.49' # 3. GitHub Trending (Search API - repos created since 2026-11-17, sorted by stars)
M_SPANID='0.8.50' print("=== GitHub Trending ===")
M_SPANID='0.8.51' gh_repos = []
M_SPANID='0.8.52' seen = set()
M_SPANID='0.8.53' for page in range(1, 4):
    M_SPANID='0.8.54' url = (
        "https://api.github.com/search/repositories?q=created:%3E2026-11-17"
        "&sort=stars&order=desc&per_page=100&page=" + str(page)
    )
    M_SPANID='0.8.55' data = fetch_json(url)
    M_SPANID='0.8.56' if data and "items" in data:
        M_SPANID='0.8.57' for r in data["items"]:
            M_SPANID='0.8.58' if r["full_name"] not in seen:
                M_SPANID='0.8.59' seen.add(r["full_name"])
                M_SPANID='0.8.60' gh_repos.append(r)
    M_SPANID='0.8.61' else:
        M_SPANID='0.8.62' print(f"Page {page} returned no items")
    M_SPANID='0.8.63' time.sleep(1.5)
M_SPANID='0.8.64' print(f"Fetched {len(gh_repos)} unique GitHub repos")

M_SPANID='0.8.65' prev = {}
M_SPANID='0.8.66' prev_file = f"{DATA_DIR}/github_trending_2026-11-30.json"
M_SPANID='0.8.67' if os.path.exists(prev_file):
    M_SPANID='0.8.68' print(f"Using previous snapshot: {prev_file}")
    M_SPANID='0.8.69' with open(prev_file) as f:
        M_SPANID='0.8.70' try:
            M_SPANID='0.8.71' for r in json.load(f):
                M_SPANID='0.8.72' prev[r.get("full_name", "")] = r
        M_SPANID='0.8.73' except Exception as e:
            M_SPANID='0.8.74' print(f"Error loading prev file: {e}")
M_SPANID='0.8.75' else:
    M_SPANID='0.8.76' print("WARN: no 11-30 snapshot found, no delta")

M_SPANID='0.8.77' repos_out = []
M_SPANID='0.8.78' for r in gh_repos:
    M_SPANID='0.8.79' fn = r.get("full_name", "")
    M_SPANID='0.8.80' prev_star = prev.get(fn, {}).get("stargazers_count")
    M_SPANID='0.8.81' repos_out.append({
        "full_name": fn,
        "stargazers_count": r.get("stargazers_count"),
        "prev_stars": prev_star,
        "language": r.get("language"),
        "description": r.get("description"),
        "created_at": r.get("created_at"),
        "url": r.get("html_url"),
    })

M_SPANID='0.8.82' with open(f"{DATA_DIR}/github_trending_{DATE}.json", "w") as f:
    M_SPANID='0.8.83' json.dump(repos_out, f, indent=2, ensure_ascii=False)
M_SPANID='0.8.84' matched = sum(1 for r in repos_out if r["prev_stars"] is not None)
M_SPANID='0.8.85' print(f"Saved {len(repos_out)} repos (delta computed for {matched} vs prev)")

M_SPANID='0.8.86' # 4. HuggingFace Daily Papers
M_SPANID='0.8.87' print("=== HuggingFace Papers ===")
M_SPANID='0.8.88' hf = fetch_json("https://huggingface.co/api/daily_papers?limit=50")
M_SPANID='0.8.89' if hf:
    M_SPANID='0.8.90' with open(f"{DATA_DIR}/hfpapers_{DATE}.json", "w") as f:
        M_SPANID='0.8.91' json.dump(hf, f, indent=2, ensure_ascii=False)
    M_SPANID='0.8.92' print(f"Fetched {len(hf)} HF papers")
M_SPANID='0.8.93' else:
    M_SPANID='0.8.94' print("HF papers fetch FAILED - skipped")

M_SPANID='0.8.95' print("DONE")
M_SPANID='0.8.96' EOF
M_SPANID='0.8.97' python3 run_2026_12_01.py
