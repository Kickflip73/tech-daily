#!/usr/bin/env python3
"""Fetch arxiv cs.AI/cs.LG/cs.CL new submissions + HuggingFace daily papers."""
import json, urllib.request, urllib.parse, datetime, re

today = datetime.date.today().isoformat()
out = {}

# --- arxiv: recent cs.* submissions ---
y2 = datetime.date.today().strftime("%y%m%d")
y1 = (datetime.date.today() - datetime.timedelta(days=3)).strftime("%y%m%d")
cats = ["cat:cs.AI", "cat:cs.CL", "cat:cs.LG", "cat:cs.CR", "cat:cs.PL", "cat:cs.RO"]
q = f"(submittedDate:[{y1}010000 TO {y2}235959]) AND ({' OR '.join(cats)})"
url = "http://export.arxiv.org/api/query?" + urllib.parse.urlencode({
    "search_query": q, "start": 0, "max_results": 60, "sortBy": "submittedDate", "sortOrder": "descending"
})
ns = {"a": "http://www.w3.org/2005/Atom"}
try:
    import xml.etree.ElementTree as ET
    with urllib.request.urlopen(url, timeout=90) as r:
        xml_text = r.read()
    root = ET.fromstring(xml_text)
    papers = []
    for e in root.findall("a:entry", ns):
        title = re.sub(r"\s+", " ", (e.findtext("a:title", "", ns) or "")).strip()
        summary = re.sub(r"\s+", " ", (e.findtext("a:summary", "", ns) or "")).strip()[:400]
        link = (e.findtext("a:id", "", ns) or "")
        papers.append({"title": title, "url": link, "summary": summary})
    out["arxiv"] = papers
    print(f"arxiv: {len(papers)} papers")
    for p in papers[:15]:
        print("  -", p["title"][:110])
except Exception as ex:
    print("arxiv FAIL:", ex)
    out["arxiv"] = []

# --- HuggingFace papers ---
try:
    with urllib.request.urlopen("https://huggingface.co/api/daily_papers", timeout=60) as r:
        hfp = json.load(r)
    hfp_sorted = sorted(hfp, key=lambda x: -x.get("paper", {}).get("upvotes", 0))[:40]
    out["hf"] = [{"title": p["paper"]["title"], "upvotes": p["paper"].get("upvotes", 0),
                  "url": f"https://huggingface.co/papers/{p['paper']['id']}",
                  "summary": (p["paper"].get("summary") or "")[:400]} for p in hfp_sorted]
    print(f"hf: {len(out['hf'])} papers")
    for p in out["hf"][:20]:
        print(f"  {p['upvotes']:>4}↑ {p['title'][:100]}")
except Exception as ex:
    print("hf FAIL:", ex)
    out["hf"] = []

with open("papers_raw.json", "w") as f:
    json.dump({"date": today, **out}, f, ensure_ascii=False, indent=1)
print("saved papers_raw.json")
