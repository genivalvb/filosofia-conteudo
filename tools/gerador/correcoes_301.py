# Pacote 3.0.1: três narrativas corrigidas depois de conferidas na fonte. Roda depois de rio.py.
# Os textos estão em tools/lotes/; aqui só o estado de revisão, o manifest e o changes/.
import json

ROOT = '/home/user/filosofia-conteudo/fontes'
STATUS = 'APPROVED'  # banca de 2026-12-26: reviews/PARABOLAS_philosophy-reviewer.md

FIXES = {
    'narr.f09.m03u04.o-teletransporte': ('MODIFIED_SUBSTANTIVE', 'A segunda versão do caso passa a ser a de Parfit: o original não é destruído, mas tem poucos dias de vida.'),
    'narr.f10.m06u02.o-violinista': ('MODIFIED_EDITORIAL', 'Posição dos dois na cama conforme Thomson (costas com costas).'),
    'narr.f15.m04u02.o-eclesiastes-reescrito': ('MODIFIED_EDITORIAL', 'Paródia de Orwell: "mas que" no lugar de "e que".'),
}


def load(rel):
    with open(f'{ROOT}/{rel}', encoding='utf-8') as h:
        return json.load(h)


def dump(rel, data):
    with open(f'{ROOT}/{rel}', 'w', encoding='utf-8') as h:
        json.dump(data, h, ensure_ascii=False, indent=2)
        h.write('\n')


found = set()
for rel in ('disciplines/F09/modules/m03.json', 'disciplines/F10/modules/m06.json', 'disciplines/F15/modules/m04.json'):
    d = load(rel)
    for u in d['module']['units']:
        for n in u.get('narratives', []):
            if n['id'] in FIXES:
                n['reviewStatus'] = STATUS
                found.add(n['id'])
    dump(rel, d)
assert found == set(FIXES), sorted(set(FIXES) - found)

m = load('manifest.json')
summary = 'Três narrativas corrigidas depois de conferidas na fonte.'
m.update(packageVersion='3.0.1', previousPackageVersion='3.0.0', createdAt='2026-12-26T20:00:00Z',
         releaseNotes=summary + ' Nenhuma atividade muda.')
dump('manifest.json', m)
dump('changes/3.0.0-to-3.0.1.json', {"fileType": "changes", "fromPackageVersion": "3.0.0", "toPackageVersion": "3.0.1",
     "fromCurriculumVersion": m['curriculumVersion'], "toCurriculumVersion": m['curriculumVersion'], "summary": summary,
     "changes": [{"entityId": i, "entityType": "NARRATIVE", "changeType": t, "note": n} for i, (t, n) in FIXES.items()]})
print(f"3.0.1: {len(FIXES)} narrativas corrigidas ({STATUS})")
