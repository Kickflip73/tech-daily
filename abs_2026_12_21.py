import json,sys
d=json.load(open('data/arxiv_2026-12-21.json'))
want=sys.argv[1:]
for p in d:
    pid=p['id'].split('/')[-1].split('v')[0]
    if pid in want:
        print('=====',pid,p['title'])
        print(p['summary'][:900])
        print()
