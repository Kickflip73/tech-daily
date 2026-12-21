import json,re
d=json.load(open('data/hn_deep_2026-12-21.json'))
pat=re.compile(r'chip|semiconductor|Nvidia|TSMC|silicon|ASIC|GPU|wafer|fab\b', re.I)
for e in d:
    hits=[c for c in e['comments'] if pat.search(c['text'])]
    if hits:
        print('==',e['id'],e['score'],e['title'][:70],'hits',len(hits))
