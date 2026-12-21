import json
d = json.load(open('/root/.openclaw/workspace/tech-daily/data/readmes2_2026-12-20.json'))
t = d.get('anthropics/rattle', '')
open('/tmp/rattle.txt', 'w').write(t)
print(len(t))
