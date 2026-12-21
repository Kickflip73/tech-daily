import json,sys
d={e['id']:e for e in json.load(open('data/hn_deep_2026-12-21.json'))}
id=int(sys.argv[1]); n=int(sys.argv[2]) if len(sys.argv)>2 else 10
e=d[id]
print('=====',e['title'],e['score'],e['descendants'],e.get('url'))
for c in e['comments'][:n]:
    print('--',c['by'],':',c['text'][:700].replace('\n',' '))
