import json
t = json.load(open('data/github_trending_2026-12-21.json'))['repositories']
rows = sorted(t, key=lambda r: -(r.get('delta') or 0))
kws = {
    'chip': ['chip', 'silicon', 'fpga', 'verilog', 'rtl', 'asic', 'gpu', 'cuda', 'semiconductor'],
    'crypto': ['crypto', 'bitcoin', 'ethereum', 'solana', 'web3', 'blockchain', 'defi', 'wallet', 'onchain', 'evm', 'nft'],
    'fin': ['trading', 'quant', 'finance', 'stock', 'ledger', 'invoice', 'payment', 'bank'],
    'space': ['satellite', 'space', 'orbit', 'rocket', 'launch'],
    'bio': ['bio', 'gene', 'protein', 'drug', 'medical', 'health', 'brain'],
    'game': ['game', 'emulator', 'console', 'xbox', 'nintendo', 'unity', 'godot'],
}
for k, v in kws.items():
    print('==', k)
    for r in rows[:220]:
        s = (r['name'] + ' ' + (r.get('description') or '')).lower()
        if any(w in s for w in v):
            print('  ', r.get('delta'), r['name'], '|', (r.get('description') or '')[:85])
