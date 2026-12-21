import re,html,sys
f=sys.argv[1]; n=int(sys.argv[2]) if len(sys.argv)>2 else 1500
t=open(f,encoding='utf-8',errors='replace').read()
t=re.sub(r'<script.*?</script>|<style.*?</style>','',t,flags=re.S)
t=re.sub(r'<[^>]+>',' ',t); t=html.unescape(re.sub(r'\s+',' ',t))
print(len(t)); print(t[:n])
