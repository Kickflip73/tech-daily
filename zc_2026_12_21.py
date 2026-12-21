import re,glob
files=sorted(glob.glob('reports/2026-12-*.md'))
for f in files:
    t=open(f).read()
    m=re.search(r'## 🔟 区块链 / Web3(.*?)\n## ', t, re.S)
    seg=m.group(1) if m else ''
    zero = ('零信号' in seg) or ('结构性空白' in seg) or ('无有效信号' in seg) or ('持续空白' in seg)
    print(f, 'ZERO' if zero else 'signals', len(seg))
