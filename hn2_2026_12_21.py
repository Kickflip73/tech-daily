import json, urllib.request, re, sys

def get(i):
    with urllib.request.urlopen(f'https://hacker-news.firebaseio.com/v0/item/{i}.json', timeout=20) as r:
        return json.load(r)

def clean(t):
    t = re.sub(r'<[^>]+>', ' ', t or '')
    for a, b in [('&#x27;', "'"), ('&quot;', '"'), ('&gt;', '>'), ('&lt;', '<'), ('&amp;', '&')]:
        t = t.replace(a, b)
    return re.sub(r'\s+', ' ', t)

for sid in sys.argv[1:]:
    it = get(sid)
    print('=' * 70)
    print(sid, it.get('title'), it.get('score'), it.get('descendants'), it.get('url'))
    kids = it.get('kids', [])[:14]
    for k in kids:
        c = get(k)
        if c and not c.get('deleted'):
            print(f"  [{c.get('by')}] {clean(c.get('text'))[:380]}")
