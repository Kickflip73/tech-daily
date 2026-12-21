import urllib.request,ssl
ctx=ssl.create_default_context();ctx.check_hostname=False;ctx.verify_mode=ssl.CERT_NONE
for n,u in [("anna","https://murugappan.com/long-live-annas-archive/"),
            ("ator","https://project-elyx.github.io/ATor/"),
            ("redis","https://knoxcall.com/blog/article/redis-github-breach-package-signing-key"),
            ("magnolia","https://blog.magnolia-ca.eu/hello/"),
            ("cockroach","https://www.cockroachlabs.com/blog/source-code-protection/")]:
    try:
        req=urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0"})
        b=urllib.request.urlopen(req,timeout=30,context=ctx).read()
        open(f"/tmp/{n}.html","wb").write(b);print(n,len(b))
    except Exception as e: print(n,"ERR",e)
