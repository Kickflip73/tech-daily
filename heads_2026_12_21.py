import re
t = open('reports/2026-12-20.md').read()
print('len', len(t))
for m in re.finditer(r'^#{1,3} .*$', t, re.M):
    print(m.start(), m.group(0)[:90])
