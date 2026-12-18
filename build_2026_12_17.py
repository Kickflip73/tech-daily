#!/usr/bin/env python3
M_SPANID='0.29.1' """Build tech-daily report for 2026-12-17."""
M_SPANID='0.29.2' import json, os

M_SPANID='0.29.3' DATE = "2026-12-17"
M_SPANID='0.29.4' DATA = "data"

M_SPANID='0.29.5' # Load all data
M_SPANID='0.29.6' gt = json.load(open(f"{DATA}/github_trending_{DATE}.json"))["repositories"]
M_SPANID='0.29.7' hn = json.load(open(f"{DATA}/hackernews_{DATE}.json"))
M_SPANID='0.29.8' hnd = json.load(open(f"{DATA}/hn_deep_{DATE}.json"))
M_SPANID='0.29.9' arxiv = json.load(open(f"{DATA}/arxiv_{DATE}.json"))
M_SPANID='0.29.10' hfp = json.load(open(f"{DATA}/hfpapers_{DATE}.json"))
M_SPANID='0.29.11' readmes = json.load(open(f"{DATA}/readmes_{DATE}.json"))

M_SPANID='0.29.12' # Sort HN by score, merge deep comments
M_SPANID='0.29.13' hn_sorted = sorted(hnd, key=lambda x: -(x.get("score") or 0))

M_SPANID='0.29.14' # GitHub top movers
M_SPANID='0.29.15' gt_movers = sorted([r for r in gt if r.get("delta") is not None], key=lambda r: -r["delta"])[:50]

M_SPANID='0.29.16' # HF top papers
M_SPANID='0.29.17' hfp_sorted = sorted(hfp, key=lambda x: -(x.get("upvotes") or 0))[:25]

M_SPANID='0.29.18' print(f"GitHub repos: {len(gt)}, movers: {len(gt_movers)}")
M_SPANID='0.29.19' print(f"HN stories: {len(hn)}, deep: {len(hnd)}")
M_SPANID='0.29.20' print(f"ArXiv papers: {len(arxiv)}")
M_SPANID='0.29.21' print(f"HF papers: {len(hfp)}")
M_SPANID='0.29.22' print(f"Readmes: {len(readmes)}")
M_SPANID='0.29.23' print(f"HN TOP 5:")
M_SPANID='0.29.24' for s in hn_sorted[:5]:
    M_SPANID='0.29.25' print(f"  {s['score']} | {s['title']}")

M_SPANID='0.29.26' # Export summary for report generation
M_SPANID='0.29.27' summary = {
    "date": DATE,
    "github_count": len(gt),
    "hn_count": len(hn),
    "arxiv_count": len(arxiv),
    "hf_count": len(hfp),
}
M_SPANID='0.29.28' with open(f"{DATA}/summary_{DATE}.json", "w") as f:
    M_SPANID='0.29.29' json.dump(summary, f)
M_SPANID='0.29.30' PYEOF
M_SPANID='0.29.31' python3 build_2026_12_17.py
