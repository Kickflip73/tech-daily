import urllib.request, ssl, hashlib, os
ctx=ssl.create_default_context(); ctx.check_hostname=False; ctx.verify_mode=ssl.CERT_NONE
urls=[
 ("mistral","https://mistral.ai/news/mistral-5/"),
 ("anna","https://murugappan.com/long-live-annas-archive/"),
 ("rattle","https://raw.githubusercontent.com/anthropics/rattle/main/README.md"),
 ("nomodem","https://raw.githubusercontent.com/jonathanmuller/NoModem/main/README.md"),
 ("magnolia","https://blog.magnolia-ca.eu/hello/"),
 ("cockroach","https://www.cockroachlabs.com/blog/source-code-protection/"),
 ("redis","https://knoxcall.com/blog/article/redis-github-breach-package-signing-key"),
]
for n,u in urls:
    try:
        req=urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0"})
        with urllib.request.urlopen(req,timeout=40,context=ctx) as r:
            b=r.read()
        open(f"/tmp/{n}.html","wb").write(b)
        print(n,len(b))
    except Exception as e:
        print(n,"ERR",e)
