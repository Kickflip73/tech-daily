import json
from collections import Counter
for f in ['arxiv_2026-12-21.json','arxiv_2026-12-20.json']:
    d=json.load(open('data/'+f))
    c=Counter(p['published'][:10] for p in d)
    print(f, c)
