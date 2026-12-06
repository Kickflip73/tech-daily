#!/usr/bin/env python3
import json, urllib.request
repos = ["wrong-nebula/forma","seeARMS/keystone","sfumato-ai/tela","sybil-solutions/skill-distill","3kh0/portal-2","rokartur/vsrustium","hyscaler/HyScribe","nexu-io/opengame","tshadofr/Leila","lobomfz/VIctory-xmem","beautifulrem/tdl-next","openai/mcpfs","microtun/microtun-boot","OpenSSH/openssh-portable"]
out={}
for r in repos:
    for br in ["HEAD","main","master"]:
        try:
            req = urllib.request.Request(f"https://raw.githubusercontent.com/{r}/{br}/README.md", headers={"User-Agent":"tech-daily/1.0"})
            txt = urllib.request.urlopen(req, timeout=25).read().decode('utf-8','ignore')
            if txt.strip():
                out[r]=txt[:7000]; break
        except Exception:
            pass
json.dump(out, open('/mnt/openclaw/.openclaw/workspace/tech-daily/data/readmes_2026-12-06.json','w'))
print('saved', len(out))
