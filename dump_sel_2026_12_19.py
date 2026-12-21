import json, sys, re
d=json.load(open('data/hn_deep_2026-12-19.json'))
keys=sys.argv[1].split("|")
for s in d:
    t=(s.get('title') or '')
    if not any(k.lower() in t.lower() for k in keys): continue
    print("="*88)
    print(f"[{s.get('score')}] {t} ({s.get('descendants')}c) {s.get('url')}")
    for c in s.get('comments',[])[:12]:
        print(f"  - {c['by']}: {c['text'][:1100]}")
