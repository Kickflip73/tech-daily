import re
t=open('/tmp/top14.txt').read()
parts=t.split('### ')
for p in parts[1:]:
    print('### '+p[:1200])
    print('...')
