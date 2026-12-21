import json
d=json.load(open('data/hn_deep_2026-12-19.json'))
keys=["Redis confirms","GTA VI","immich","license","LICENCE","British tax","Shenzhen","Libjpeg","Muse Glimmer","Gemma 4","peer review","Bongo","APL","WPA2"]
for s in d:
    t=(s.get('title') or '')
    if not any(k.lower() in t.lower() for k in keys): continue
    print("="*90)
    print(f"[{s.get('score')}] {t}  ({s.get('descendants')} c)  {s.get('url')}")
    for c in s.get('comments',[])[:10]:
        print(f"  - {c['by']}: {c['text'][:900]}")
