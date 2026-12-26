# Acabamento do piloto da F01: tira códigos internos dos critérios de aprovação (pacote 2.0.1).
# Roda depois de figuras_f01.py, que gera a 2.0.0.
import json, os
from common import ROOT, dump

FROM, TO = '2.0.0', '2.0.1'

def load(rel):
    with open(os.path.join(ROOT, rel), encoding='utf-8') as f:
        return json.load(f)

d = load('disciplines/F01/discipline.json')
d['discipline']['approvalCriteria'] = ('Domínio de todas as unidades e aprovação na avaliação final da disciplina '
    '(objetiva, mínimo de 70%). Não há ensaio nesta disciplina; as questões discursivas curtas das unidades, '
    'corrigidas por rubrica na autoavaliação, integram as avaliações das unidades e, portanto, o domínio.')
dump('disciplines/F01/discipline.json', d)

m = load('manifest.json')
m.update(packageVersion=TO, previousPackageVersion=FROM, createdAt='2026-12-26T02:00:00Z',
         releaseNotes=m['releaseNotes'].split(' Critérios de aprovação')[0] + ' Critérios de aprovação da Introdução à Filosofia em linguagem comum.')
dump('manifest.json', m)
dump(f'changes/{FROM}-to-{TO}.json', {"fileType": "changes", "fromPackageVersion": FROM, "toPackageVersion": TO,
    "fromCurriculumVersion": m['curriculumVersion'], "toCurriculumVersion": m['curriculumVersion'],
    "summary": "Critérios de aprovação da Introdução à Filosofia reescritos em linguagem comum.",
    "changes": [{"entityId": d['discipline']['id'], "entityType": "DISCIPLINE", "changeType": "MODIFIED_EDITORIAL",
                 "note": "Só a redação dos critérios de aprovação."}]})
