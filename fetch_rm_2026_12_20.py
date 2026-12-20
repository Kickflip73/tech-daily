import json, re, ssl, time, urllib.request
ctx = ssl.create_default_context(); ctx.check_hostname = False; ctx.verify_mode = ssl.CERT_NONE
D = '/root/.openclaw/workspace/tech-daily/data'
names = ['anthropics/rattle', 'walidboulanouar/freefall', 'jonathanmuller/NoModem', 'azakhary/humanoit',
         'skuza-oss/vodka', 'tiann/iDroid', 'ACE-Music/ACE-Music-V1-Flash', 'lymvista/DeskDive',
         'BaaRai/ARTEX', 'Niko1221/Strata', 'yetone/magpie', 'mattpocock/skills', 'stablyai/orca',
         'morluto/rea', 'doorlessai/explainer-video']
out = {}
for n in names:
    for br in ('main', 'master'):
        u = f'https://raw.githubusercontent.com/{n}/{br}/README.md'
        try:
            req = urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'})
            t = urllib.request.urlopen(req, timeout=25, context=ctx).read().decode('utf-8', 'replace')
            out[n] = t[:4000]
            print('OK', n, len(t))
            break
        except Exception as e:
            print('miss', n, br)
    time.sleep(0.5)
json.dump(out, open(f'{D}/readmes2_2026-12-20.json', 'w'), ensure_ascii=False, indent=1)
