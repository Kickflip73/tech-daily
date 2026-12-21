import json
d=json.load(open('data/hn_deep_2026-12-19.json'))
d.sort(key=lambda s:-(s.get('score') or 0))
out=[]
for s in d[:14]:
    out.append("### %s | %s | %sc | %s"%(s['score'],s['title'],s['descendants'],s.get('url')))
    for c in s.get('comments',[])[:6]:
        out.append("  * "+c['text'][:320].replace("\n"," "))
open('/tmp/top14.txt','w').write("\n".join(out))
print("ok",len(out))
