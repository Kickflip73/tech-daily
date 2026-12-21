import json
r=json.load(open('data/readmes_2026-12-19.json'))
print("KEYS:", " | ".join(r.keys()))
print()
for k in r:
    print("="*80); print(k); print(r[k][:900])
