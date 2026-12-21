import json, sys
d = json.load(open('data/readmes_2026-12-21.json'))
if isinstance(d, dict):
    items = d.items()
else:
    items = [(x.get('name'), x.get('readme', '')) for x in d]
for k, v in items:
    for w in sys.argv[1:]:
        if w.lower() in str(k).lower():
            print('=' * 60)
            print(k)
            print((v or '')[:1600])
            break
