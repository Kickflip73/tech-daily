import json,sys
d={e['id']:e for e in json.load(open('data/hn_deep_2026-12-21.json'))}
i=int(sys.argv[1]); n=int(sys.argv[2]) if len(sys.argv)>2 else 6
e=d[i]
out=[f"### {e['title']} | {e['score']}/{e['descendants']} | {e.get('url')}"]
for c in e['comments'][:n]:
    out.append('* '+c['text'][:700].replace('\n',' '))
open('/tmp/one.txt','w').write('\n'.join(out))
print('ok')
