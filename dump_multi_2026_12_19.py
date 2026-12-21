import json
d=json.load(open('data/hn_deep_2026-12-19.json'))
keys=["Hacker News community in your city","Torrent Swarm Triage","Contabo","Open-source ~30 MB Go","Gmail \"Send as\"","Lies, Damned Lies","IP address retention","GPT"]
for s in d:
    t=(s.get('title') or '')
    if not any(k.lower() in t.lower() for k in keys): continue
    print("="*90)
    print(f"[{s.get('score')}] {t}  ({s.get('descendants')} c)  {s.get('url')}")
    for c in s.get('comments',[])[:10]:
        print(f"  - {c['by']}: {c['text'][:900]}")
