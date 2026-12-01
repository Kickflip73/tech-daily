#!/usr/bin/env python3
import json, time, urllib.request

repos = [
    "alesha-pro/llm.asm", "Reukix/Reloc", "gary23w/f-ck_data_brokers",
    "DeadInternetStudios/100x-engineer-skill", "EL4CTEO/fast-anything",
    "QuixiAI/nvdriver", "leanprover-community/riemann-hypothesis",
    "lsernau/grh-lean", "AFK-surf/xnulinux", "nexu-io/opengame",
    "zou172866/Antigravity-agy-dart", "INK-Q/agy-fast", "trustno1-coder/VIctory-NVIDIA",
]
for repo in repos:
    try:
        req = urllib.request.Request(f"https://api.github.com/repos/{repo}", headers={"User-Agent": "tech-daily-bot/1.0"})
        with urllib.request.urlopen(req, timeout=15) as r:
            d = json.loads(r.read().decode())
            print(d.get("full_name"), "|", d.get("stargazers_count"), "|", (d.get("description") or "")[:100])
    except Exception as e:
        print(repo, "ERROR", e)
    time.sleep(0.6)
