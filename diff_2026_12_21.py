import json
a=json.load(open('data/hfpapers_2026-12-20.json'))
b=json.load(open('data/hfpapers_2026-12-21.json'))
ia={p.get('id') for p in a}; ib={p.get('id') for p in b}
print('hf overlap', len(ia&ib),'of',len(ia),len(ib))
g=json.load(open('data/github_trending_2026-12-21.json'))['repositories']
print('gh repos', len(g), 'with delta', sum(1 for r in g if r.get('delta')), 'langs', len({r.get('language') for r in g if r.get('language')}))
