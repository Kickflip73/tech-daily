import re,html,sys
t=open(sys.argv[1],encoding='utf-8',errors='replace').read()
t=re.sub(r'<script.*?</script>|<style.*?</style>','',t,flags=re.S)
t=re.sub(r'<[^>]+>',' ',t); t=html.unescape(re.sub(r'\s+',' ',t))
for kw in sys.argv[2:]:
    for m in list(re.finditer(kw,t))[:2]:
        print('>>>',kw,':',t[max(0,m.start()-250):m.start()+450].strip()[:700]); print()
