import json,sys
d={e['id']:e for e in json.load(open('data/hn_deep_2026-12-21.json'))}
n=int(sys.argv[1])
for a in sys.argv[2:]:
    i=int(a)
    if i not in d: print('MISS',i); continue
    e=d[i]
    print('#####',i,e['score'],e['descendants'],e['title'],'|',e.get('url'))
    for c in e['comments'][:n]:
        print('*',c['text'][:450].replace('\n',' '))
    print()
