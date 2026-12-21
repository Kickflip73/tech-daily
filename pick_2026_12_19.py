import json,sys
d=json.load(open('data/hn_deep_2026-12-19.json'))
kws=sys.argv[1].split("|")
out=[]
for s in d:
    if any(k.lower() in (s.get('title') or '').lower() for k in kws):
        out.append("="*80)
        out.append("[%s] %s (%sc) %s"%(s['score'],s['title'],s['descendants'],s.get('url')))
        for c in s.get('comments',[])[:9]:
            out.append("  - %s: %s"%(c['by'],c['text'][:600].replace("\n"," ")))
open('/tmp/pick.txt','w').write("\n".join(out))
print(len("\n".join(out)))
