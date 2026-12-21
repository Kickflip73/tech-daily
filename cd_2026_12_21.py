import json, re, sys
d = json.load(open('data/hn_deep_2026-12-21.json'))
want = sys.argv[1:] or ['50976255','50972208','50980867','50952276','50979897','50974454','50975635','50945257','50929628','50982994']
by = {str(x['id']): x for x in d}
for wid in want:
    it = by.get(wid)
    if not it:
        print('MISSING', wid); continue
    print('='*70)
    print(wid, it['title'], it['score'], it['descendants'], it.get('url'))
    for c in it['comments']:
        t = re.sub(r'<[^>]+>', ' ', c.get('text',''))
        t = re.sub(r'&#x27;', "'", t); t = re.sub(r'&quot;', '"', t)
        t = re.sub(r'&gt;', '>', t); t = re.sub(r'&lt;', '<', t); t = re.sub(r'&amp;', '&', t)
        t = re.sub(r'\s+', ' ', t)
        print(f"  [{c.get('by')}] {t[:420]}")
