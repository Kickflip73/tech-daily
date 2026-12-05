#!/usr/bin/env python3
"""Fetch key repo READMEs for 2026-12-05 report."""
import json, re, urllib.request, time

def fetch_text(url, timeout=45):
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "tech-daily-bot/1.0", "Accept": "application/vnd.github.raw+json"})
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.read().decode('utf-8', errors='replace')
        except Exception as e:
            print(f"ERR {url}: {e}")
            time.sleep(2)
    return ""

repos = [
    "wrong-nebula/forma",
    "EL4CTEO/fast-anything",
    "luka0x12/Lyra",
    "finiteloop/truss",
    "tyr0nsur/Darner",
    "MiniMax-AI/MiniMax-M4",
    "DEEIX-AI/cpui",
    "alesha-pro/llm.asm",
    "wesmar/wsa-next",
    "isaac-btw/AmericasLauncher",
    "Nwflower/Reims-Go",
    "baidu/Unlimited-SVG",
    "DeadInternetStudios/100x-engineer-skill",
    "sol1560/Captae",
    "NebuSec/ArtexPot",
    "mxhm11cr/WSM",
    "lobomfz/VIctory-xmem",
    "ReTerryDavis/ReVIctory",
    "gary23w/f-ck_data_brokers",
    "nexu-io/opengame",
    "a0fth0/darner-mirror",
]

out = {}
for r in repos:
    txt = fetch_text(f"https://api.github.com/repos/{r}/readme")
    if txt:
        txt = re.sub(r'<[^>]+>', '', txt)
        out[r] = txt[:6000]
    print(f"{r}: {len(txt)} chars")
    time.sleep(0.6)

with open("data/readmes_2026-12-05.json", "w") as f:
    json.dump(out, f, indent=1, ensure_ascii=False)
print("DONE")
