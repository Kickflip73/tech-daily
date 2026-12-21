import json,sys
d=json.load(open('data/hn_deep_2026-12-19.json'))
k=sys.argv[1]
n=int(sys.argv[2]) if len(sys.argv)>2 else 5
l=int(sys.argv[3]) if len(sys.argv)>3 else 420
for s in d:
    if k.lower() in (s.get('title') or '').lower():
        print("###",s['title'],s['score'],s['descendants'],s.get('url'))
        for c in s['comments'][:n]:
            print("-",c['by'],":",c['text'][:l])
        print()
