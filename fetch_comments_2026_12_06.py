#!/usr/bin/env python3
import json, urllib.request, urllib.parse, re

def get(u):
    req = urllib.request.Request(u, headers={"User-Agent": "tech-daily/1.0"})
    return json.loads(urllib.request.urlopen(req, timeout=30).read())

queries = {
    "openssh": "OpenSSH switch default key type",
    "cooked": "P-256 is probably cooked",
    "dot": "OpenAI Dot made a discovery",
    "eslint": "rewrite ESLint in Rust",
    "vibe": "Mistral Vibe coding agent",
    "play": "Google Play Integrity locks out",
    "attention": "Your Attention Costs",
}
out = {}
for k, q in queries.items():
    try:
        r = get("https://hn.algolia.com/api/v1/search?" + urllib.parse.urlencode({"query": q, "tags": "story", "hitsPerPage": 2}))
        for h in r["hits"]:
            sid = h.get("objectID")
            if not sid:
                continue
            tree = get(f"https://hn.algolia.com/api/v1/items/{sid}")
            acc = []

            def walk(c, depth=0):
                for ch in c.get("children", [])[:6]:
                    t = (ch.get("text") or "").replace("<p>", "\n")
                    t = re.sub("<[^>]+>", "", t)
                    if ch.get("author") and t.strip() and depth <= 3:
                        acc.append((ch.get("author"), t[:600], depth))
                    if len(acc) < 14:
                        walk(ch, depth + 1)

            walk(tree)
            out[k] = {"title": tree.get("title"), "points": tree.get("points"), "comments": acc[:14]}
            break
    except Exception as e:
        out[k] = {"error": str(e)}

json.dump(out, open("/mnt/openclaw/.openclaw/workspace/tech-daily/data/hn_comments_2026-12-06.json", "w"), ensure_ascii=False, indent=1)
print("done", {k: (len(v.get("comments", [])) if isinstance(v, dict) else v) for k, v in out.items()})
