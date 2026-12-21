import json,sys
d={e['id']:e for e in json.load(open('data/hn_deep_2026-12-21.json'))}
ids=[int(x) for x in sys.argv[1:]]
for i in ids:
    if i not in d: print('MISSING',i); continue
    e=d[i]
    print('=====',i,e['score'],e['title'],'|',e.get('url'))
    for c in e['comments'][:6]:
        print('--',c['by'],':',c['text'][:800].replace('\n',' '))
    print()
