import json,sys
d=json.load(open('data/hn_deep_2026-12-19.json'))
key=sys.argv[1] if len(sys.argv)>1 else ''
lim=int(sys.argv[2]) if len(sys.argv)>2 else 3000
for s in d:
    if key and key.lower() not in (s.get('title') or '').lower(): continue
    print("="*90)
    print(f"[{s.get('score')}] {s.get('title')}  ({s.get('descendants')} c)  {s.get('url')}")
    for c in s.get('comments',[])[:12]:
        print(f"  - {c['by']}: {c['text'][:lim]}")
