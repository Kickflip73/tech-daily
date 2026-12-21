import json
d = json.load(open('data/arxiv_2026-12-21.json'))
for i, p in enumerate(d, 1):
    print(f"{i}|{p['id'].split('/')[-1]}|{p['title']}")
