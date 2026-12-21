import json
out = []
hn = json.load(open('data/hackernews_2026-12-21.json'))
out.append('### HN (%d)' % len(hn))
for s in sorted(hn, key=lambda x: -(x.get('score') or 0)):
    out.append('%s/%s %s | %s' % (s['score'], s['descendants'], s['id'], s['title']))
out.append('\n### GH (%d)' % len(json.load(open('data/github_trending_2026-12-21.json'))['repositories']))
gh = json.load(open('data/github_trending_2026-12-21.json'))['repositories']
for r in sorted(gh, key=lambda r: -(r.get('delta') or 0))[:70]:
    out.append('+%s | %s | %s | %s | %s' % (r.get('delta'), r['stars'], r['name'], r.get('language'), (r.get('description') or '')[:120]))
out.append('\n### HF')
for p in json.load(open('data/hfpapers_2026-12-21.json'))[:30]:
    out.append('%s %s | %s' % (p.get('upvotes'), p.get('id'), p.get('title')))
open('/tmp/compact21.txt', 'w').write('\n'.join(out))
print('ok', len(out))
