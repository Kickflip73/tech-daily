import json,sys
d=json.load(open('data/hn_deep_2026-12-19.json'))
keys=sys.argv[1].split("|")
for s in d:
    t=(s.get('title') or '')
    if any(k.lower() in t.lower() for k in keys):
        print("="*80)
        print(f"[{s['score']}] {t} ({s['descendants']}c)")
        for c in s.get('comments',[])[:6]:
            print(f"  - {c['by']}: {c['text'][:700].replace(chr(10),' ')}")
