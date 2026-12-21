import json,sys
d={e['id']:e for e in json.load(open('data/hn_deep_2026-12-21.json'))}
n=int(sys.argv[1]); out=[]
for a in sys.argv[2:]:
    i=int(a)
    if i not in d:
        out.append('MISS '+str(i)); continue
    e=d[i]
    out.append(f"### {e['title']} | {e['score']}/{e['descendants']} | {e.get('url')}")
    for c in e['comments'][:n]:
        out.append('* '+c['text'][:700].replace('\n',' '))
    out.append('')
open('/tmp/many.txt','w').write('\n'.join(out))
print('ok', len(out))
