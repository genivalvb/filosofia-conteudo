# Marca VERIFIED as referências cujo localizador foi conferido em texto aberto e confirmado pela banca (verificacao.json).
import json, glob
from common import ROOT, dump
import os
L=json.load(open('/home/user/gen/verificacao.json'))
seen=set()
for f in glob.glob(ROOT+'/bibliography/*.json'):
    d=json.load(open(f))
    for r in d['references']:
        v=L.get(r['id'])
        if not v: continue
        seen.add(r['id'])
        r['verification']={"status":"VERIFIED","method":"outro","checkedAt":"2026-12-22",
            "source":f"Texto aberto em tradução inglesa ({v['title']}): {v['url']}. Confere obra, autor e localizador; não confere edição brasileira.",
            "checkedBy":"autor do lote (extração do trecho) e philosophy-reviewer (confirmação), ver reviews/verificacao/"}
    dump(os.path.relpath(f,ROOT),d)
assert seen==set(L), set(L)-seen
