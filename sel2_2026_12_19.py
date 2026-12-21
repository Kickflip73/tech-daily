import json
d=json.load(open('data/hn_deep_2026-12-19.json'))
want=['CockroachDB','Libjpeg','GTA VI','Redis confirms','Contabo','British tax','Gmail','hardware project in Shenzhen','community in your city','Swarmholler','Immich']
for s in d:
    t=s.get('title') or ''
    if any(w in t for w in want):
        print("="*80); print(f"[{s['score']}] {t} ({s['descendants']}c)")
        for c in s['comments'][:7]:
            print(f"  - {c['by']}: {c['text'][:520]}")
