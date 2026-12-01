import json
with open('data/github_trending_2026-12-01.json') as f:
    repos = json.load(f)

# Count spam patterns: description contains "Free ... Windows" / "Download Free" / generic template
spam, legit = [], []
import re
for r in repos:
    d = (r.get("description") or "")
    name = r.get("full_name", "")
    is_spam = False
    if re.search(r"(Download Free|Portable Studio|Setup Studio)", d):
        is_spam = True
    # SEO keyword stuffing pattern: name repeated
    first = d.split(",")[0] if d else ""
    if first and first.strip() in d and d.count(first.strip()) >= 2:
        is_spam = True
    if is_spam:
        spam.append(r)
    else:
        legit.append(r)

print("Total:", len(repos), "Spam-suspected:", len(spam), "Legit:", len(legit))
print()
print("=== LEGIT repos sorted by stars ===")
legit_sorted = sorted(legit, key=lambda r: -(r.get("stargazers_count") or 0))
for r in legit_sorted[:100]:
    delta = None
    if r.get("prev_stars") is not None and r.get("stargazers_count") is not None:
        delta = r["stargazers_count"] - r["prev_stars"]
    ds = f"+{delta}" if delta is not None else "NEW"
    print(f"{r.get('stargazers_count')} | {ds} | {r.get('full_name')} | {(r.get('description') or '')[:95]}")
