# Monta fontes/genealogy.json (schemaVersion 3, pacote 3.0.0) e o changes/ do salto. Roda depois de lotes.py.
import glob, json, os, runpy
from common import ROOT, dump

REPO = os.path.dirname(ROOT)
# Só vira APPROVED depois do parecer da banca (reviews/RIO_PILOTO_philosophy-reviewer.md).
APPROVED = True
data = runpy.run_path(os.path.join(REPO, 'tools/lotes/rio_antiga_medieval.py'))

refs = {}
for f in glob.glob(f'{ROOT}/bibliography/*.json') + glob.glob(f'{ROOT}/bibliography.json'):
    with open(f, encoding='utf-8') as h:
        refs.update({r['id']: r for r in json.load(h).get('references', [])})

status = 'APPROVED' if APPROVED else 'DRAFT'
thinkers = [
    {"id": f"thinker.{slug}", "sequence": i, "reviewStatus": status, "name": name, "kind": kind, "sortYear": year, "dateText": date,
     "dateCertainty": certainty, "region": region, "tradition": tradition, "summaryMarkdown": summary,
     "unitIds": [f"unit.{u}" for u in units], "bookIds": sorted({refs[f"ref.{r}"]['bookId'] for r in works}), "neutralityChecked": APPROVED}
    for i, (slug, name, kind, year, date, certainty, region, tradition, units, works, summary) in enumerate(data['THINKERS'], 1)
]
relations = []
for i, (slug, src, dst, kind, attestation, ref, units, note) in enumerate(data['RELATIONS'], 1):
    ids = [f"ref.{x}" for x in ref.split()]
    assert all(x in refs for x in ids), ref
    r = {"id": f"rel.{slug}", "sequence": i, "reviewStatus": status, "fromId": f"thinker.{src}", "toId": f"thinker.{dst}", "type": kind,
         "noteMarkdown": note, "referenceIds": ids, "unitIds": [f"unit.{u}" for u in units], "neutralityChecked": APPROVED}
    if attestation: r["attestation"] = attestation
    relations.append(r)
routes = [{"id": f"route.{slug}", "sequence": i, "reviewStatus": status, "title": title, "questionMarkdown": question,
           "relationIds": [f"rel.{x}" for x in steps]} for i, (slug, title, question, steps) in enumerate(data['ROUTES'], 1)]
dump('genealogy.json', {"fileType": "genealogy", "thinkers": thinkers, "relations": relations, "routes": routes})

with open(f'{ROOT}/manifest.json', encoding='utf-8') as h:
    m = json.load(h)
summary = 'Rio da filosofia: autores, ligações e fios de Filosofia Antiga e Medieval (piloto).'
m.update(schemaVersion=3, packageVersion='3.0.0', previousPackageVersion='2.9.0', minAppVersionCode=3,
         createdAt='2026-12-26T18:00:00Z', releaseNotes=summary + ' Nenhuma atividade muda.')
dump('manifest.json', m)
changes = [{"entityId": x['id'], "entityType": t, "changeType": "ADDED", "note": n}
           for items, t, n in ((thinkers, 'THINKER', 'Autor novo.'), (relations, 'RELATION', 'Ligação nova.'), (routes, 'ROUTE', 'Fio novo.'))
           for x in items]
dump('changes/2.9.0-to-3.0.0.json', {"fileType": "changes", "fromPackageVersion": "2.9.0", "toPackageVersion": "3.0.0",
     "fromCurriculumVersion": m['curriculumVersion'], "toCurriculumVersion": m['curriculumVersion'], "summary": summary, "changes": changes})
print(f"rio: {len(thinkers)} autores, {len(relations)} ligações, {len(routes)} fios ({status})")
