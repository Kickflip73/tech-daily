import json, time, urllib.request, urllib.parse, ssl
ctx = ssl.create_default_context(); ctx.check_hostname = False; ctx.verify_mode = ssl.CERT_NONE
D = '/root/.openclaw/workspace/tech-daily/data'

def fetch_json(url, timeout=30):
    for _ in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=timeout, context=ctx) as resp:
                return json.loads(resp.read().decode())
        except Exception as e:
            print('ERR', url[:70], e)
            time.sleep(3)
    return None

prev = {}
for r in json.load(open(f"{D}/github_trending_2026-12-19.json"))['repositories']:
    n = r.get('name'); s = r.get('stars')
    if n and s: prev[n] = s

cur = json.load(open(f"{D}/github_trending_2026-12-20.json"))
repos = {r['name']: r for r in cur['repositories']}

queries = [
    "language:go stars:>50 pushed:>2026-12-17",
    "language:java stars:>50 pushed:>2026-12-17",
    "language:c++ stars:>50 pushed:>2026-12-17",
    "created:>2026-12-02 stars:>50",
]
for q in queries:
    url = f"https://api.github.com/search/repositories?q={urllib.parse.quote(q)}&sort=stars&order=desc&per_page=50"
    d = fetch_json(url)
    if not d:
        continue
    for it in d.get('items', []):
        name = it.get('full_name')
        if not name or name in repos:
            continue
        repos[name] = {
            "name": name, "language": it.get("language"), "stars": it.get("stargazers_count"),
            "description": it.get("description"), "url": it.get("html_url"),
            "created_at": it.get("created_at"), "pushed_at": it.get("pushed_at"),
            "delta": it.get("stargazers_count") - prev[name] if name in prev else None,
        }
    print(q[:40], len(repos))
    time.sleep(3)

lst = sorted(repos.values(), key=lambda r: (r.get('delta') if r.get('delta') is not None else -1), reverse=True)
json.dump({"repositories": lst}, open(f"{D}/github_trending_2026-12-20.json", "w"), indent=2, ensure_ascii=False)
print('total', len(lst), 'delta', sum(1 for r in lst if r.get('delta') is not None))
for r in lst[:45]:
    print(r.get('delta'), r['name'], r.get('language'), '|', (r.get('description') or '')[:80])
