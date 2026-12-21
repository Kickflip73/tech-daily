import json,sys
d={e['id']:e for e in json.load(open('data/hn_deep_2026-12-21.json'))}
print(list(d.keys()))
