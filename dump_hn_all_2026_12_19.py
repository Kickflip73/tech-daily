import json
d=json.load(open('data/hn_deep_2026-12-19.json'))
out=[]
for s in d[:12]:
    out.append("="*88)
    out.append(f"[{s.get('score')}] {s.get('title')} ({s.get('descendants')}c) {s.get('url')}")
    for c in s.get('comments',[])[:10]:
        out.append(f"  - {c['by']}: {c['text'][:1000]}")
open('/tmp/deep_top12.txt','w').write("\n".join(out))
print(len("\n".join(out)))
