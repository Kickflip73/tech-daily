import json, sys
d = {p['id'].split('/')[-1].split('v')[0]: p for p in json.load(open('data/arxiv_2026-12-21.json'))}
for aid in sys.argv[1:]:
    p = d.get(aid)
    if not p:
        print('MISSING', aid); continue
    print('=' * 70)
    print(aid, '|', p['title'])
    print(p['summary'].replace('\n', ' ')[:1500])
