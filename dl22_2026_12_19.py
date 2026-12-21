import urllib.request,ssl
ctx=ssl.create_default_context();ctx.check_hostname=False;ctx.verify_mode=ssl.CERT_NONE
items=[("magnolia","https://blog.magnolia-ca.eu/hello/"),
       ("anna","https://murugappan.com/long-live-annas-archive/"),
       ("cockroach","https://www.cockroachlabs.com/blog/source-code-protection/"),
       ("redis","https://knoxcall.com/blog/article/redis-github-breach-package-signing-key"),
       ("bundestag","https://www.bundestag.de/dokumente/textarchiv/2026/kw51-de-ip-adressspeicherung-1245328")]
for n,u in items:
    try:
        req=urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120 Safari/537.36"})
        b=urllib.request.urlopen(req,timeout=35,context=ctx).read()
        open("/tmp/%s.html"%n,"wb").write(b); print(n,len(b))
    except Exception as e: print(n,"ERR",repr(e)[:120])
