# Enriquecimento dos lotes F02–F15 (figuras e narrativas), no padrão do piloto da F01.
# Roda depois de acabamento_f01.py. Cada lote sobe uma versão menor do pacote e gera o seu changes/.
# Dados em tools/lotes/loteN.py (diagramas e narrativas) e loteN_acervos.json (imagens licenciadas).
import json, os, runpy, subprocess, tempfile
from common import ROOT, dump
import linguagem

REPO = os.path.dirname(ROOT)
LOTS = [(1, '2.0.1', '2.1.0', '2026-12-26T03:00:00Z', 'Filosofia Antiga e Medieval'),
        (2, '2.1.0', '2.2.0', '2026-12-26T04:00:00Z', 'Filosofia Moderna, Filosofia Contemporânea e Existencialismo'),
        (3, '2.2.0', '2.3.0', '2026-12-26T05:00:00Z', 'Lógica, Epistemologia e Metafísica'),
        (4, '2.3.0', '2.4.0', '2026-12-26T06:00:00Z', 'Ética, Filosofia Política e Filosofia da Religião'),
        (5, '2.4.0', '2.5.0', '2026-12-26T07:00:00Z', 'Filosofia da Ciência, Pensamento Crítico e Produção Filosófica'),
        (6, '2.5.0', '2.6.0', '2026-12-26T08:00:00Z', 'Filosofia Antiga e Medieval (imagens de acervo)'),
        (7, '2.6.0', '2.7.0', '2026-12-26T11:00:00Z', 'Filosofia Medieval, Contemporânea e Existencialismo (imagens de acervo)'),
        (8, '2.7.0', '2.8.0', '2026-12-26T14:00:00Z', 'Filosofia Moderna (imagem de acervo) e correção de uma nota'),
        (9, '2.8.0', '2.9.0', '2026-12-26T15:00:00Z', 'Filosofia Moderna (frontispício de Bacon em resolução maior, com a origem)')]
# Situação definida pela banca de cada lote (reviews/LOTE<n>_philosophy-reviewer.md).
STATUS = {1: ('APPROVED', True), 2: ('APPROVED', True), 3: ('APPROVED', True), 4: ('APPROVED', True), 5: ('APPROVED', True), 6: ('APPROVED', True), 7: ('APPROVED', True), 8: ('APPROVED', True), 9: ('APPROVED', True)}

def load(rel):
    with open(os.path.join(ROOT, rel), encoding='utf-8') as f:
        return json.load(f)

def webp_size(path):
    b = open(path, 'rb').read(30)
    kind = b[12:16]
    if kind == b'VP8 ':
        return [int.from_bytes(b[26:28], 'little') & 0x3fff, int.from_bytes(b[28:30], 'little') & 0x3fff]
    if kind == b'VP8L':
        n = int.from_bytes(b[21:25], 'little')
        return [(n & 0x3fff) + 1, ((n >> 14) & 0x3fff) + 1]
    return [int.from_bytes(b[24:27], 'little') + 1, int.from_bytes(b[27:30], 'little') + 1]

def media(unit, name):
    return f"media/{unit[:3].upper()}/{name}.webp"

def enrich(number, src, dst, date, label, extra):
    data = runpy.run_path(f'{REPO}/tools/lotes/lote{number}.py')
    status, neutral = STATUS[number]
    figures, narratives = {}, {}

    missing = [d for d in data['DIAGRAMS'] if not os.path.exists(os.path.join(ROOT, media(d[0], d[1])))]
    for d in missing:
        folder = os.path.join(ROOT, os.path.dirname(media(d[0], d[1])))
        os.makedirs(folder, exist_ok=True)
        with tempfile.NamedTemporaryFile('w', suffix='.json', delete=False) as f:
            json.dump([dict(d[6], name=d[1])], f)
        subprocess.run(['node', f'{REPO}/tools/diagramas/lotes.js', f.name, folder], check=True)

    for unit, name, heading, caption, alt, long, _ in data['DIAGRAMS']:
        figures.setdefault(unit, []).append({"id": f"fig.{unit[:3]}.{unit[4:].replace('.', '')}.{name}", "reviewStatus": status,
            "kind": "DIAGRAM", "file": media(unit, name), "placement": {"section": "THEORY", "afterHeading": heading},
            "captionMarkdown": caption, "altText": alt, "longDescriptionMarkdown": long,
            "credit": {"creator": "Curso Filosofia — Jornada do Pensamento", "title": "Diagrama: " + heading, "date": "2026"},
            "license": {"code": "COURSE_ORIGINAL", "basis": "Diagrama desenhado para o curso (tools/diagramas/lotes.js)."}})

    path = f'{REPO}/tools/lotes/lote{number}_acervos.json'
    for x in json.load(open(path, encoding='utf-8')) if os.path.exists(path) else []:
        unit = x['unit']
        figures.setdefault(unit, []).append({"id": f"fig.{unit[:3]}.{unit[4:].replace('.', '')}.{x['slug']}", "reviewStatus": status,
            "kind": x['kind'], "file": media(unit, x['file']), "placement": {"section": "THEORY", "afterHeading": x['heading']},
            "captionMarkdown": x['caption'], "altText": x['alt'], "contextNote": x['note'], "credit": x['credit'],
            "source": {"page": x['page'], "checkedAt": x['checkedAt'], "originalSha256": x['orig']},
            "license": {"code": x['code'], "basis": x['basis'], "modifications": x['mods']}})

    for unit, slug, heading, kind, title, body, concepts, question, ref, note in data['NARRATIVES']:
        n = {"id": f"narr.{unit[:3]}.{unit[4:].replace('.', '')}.{slug}", "reviewStatus": status,
             "placement": {"section": "THEORY", "afterHeading": heading}, "kind": kind, "title": title, "bodyMarkdown": body,
             "origin": "SOURCED" if ref else "ORIGINAL", "conceptIds": [f"concept.{unit[:3]}.{c}" for c in concepts],
             "questionMarkdown": question, "neutralityChecked": neutral}
        if ref: n["referenceId"] = ref
        if note: n["attributionNote"] = note
        narratives.setdefault(unit, []).append(n)

    for code, refs in data.get('REFERENCES', {}).items():
        bib = load(f'bibliography/{code}.json')
        have = {r['id'] for r in bib['references']}
        bib['references'] += [r for r in refs if r['id'] not in have]
        dump(f'bibliography/{code}.json', bib)

    changes, used = [], set()
    fixes = data.get('FIXES', {})
    codes = sorted({u[:3].upper() for u in [*figures, *narratives]} | {i.split('.')[1].upper() for i in fixes})
    for code in codes:
        for name in sorted(os.listdir(f'{ROOT}/disciplines/{code}/modules')):
            rel = f'disciplines/{code}/modules/{name}'
            d = load(rel)
            for u in d['module']['units']:
                key = u['id'].split('unit.')[-1]
                used.add(key)
                old_f, old_n = [], []
                if data.get('MERGE'):
                    new = {x['id'] for x in figures.get(key, []) + narratives.get(key, [])}
                    old_f = [x for x in u.get('figures', []) if x['id'] not in new]
                    old_n = [x for x in u.get('narratives', []) if x['id'] not in new]
                if data.get('MERGE') and key not in figures and key not in narratives:
                    for x in old_f + old_n:
                        x.update(fixes.get(x['id'], {}))
                    continue
                u['figures'] = old_f + [dict(f, sequence=i, width=webp_size(os.path.join(ROOT, f['file']))[0],
                                             height=webp_size(os.path.join(ROOT, f['file']))[1])
                                        for i, f in enumerate(figures.get(key, []), len(old_f) + 1)]
                u['narratives'] = old_n + [dict(n, sequence=i) for i, n in enumerate(narratives.get(key, []), len(old_n) + 1)]
                for x in u['figures'] + u['narratives']:
                    x.update(fixes.get(x['id'], {}))
                u.setdefault('externalLinks', [])
            dump(rel, d)
    assert not (set(figures) | set(narratives)) - used, sorted((set(figures) | set(narratives)) - used)
    for items, etype, note in ((figures, 'FIGURE', 'Figura nova.'), (narratives, 'NARRATIVE', 'Narrativa nova.')):
        for unit in sorted(items):
            changes += [{"entityId": x['id'], "entityType": etype, "changeType": "ADDED", "note": note} for x in items[unit]]
    changes += [{"entityId": r['id'], "entityType": "REFERENCE", "changeType": "ADDED", "note": "Referência nova."}
                for refs in data.get('REFERENCES', {}).values() for r in refs]
    changes += [{"entityId": i, "entityType": "FIGURE", "changeType": "MODIFIED_EDITORIAL", "note": data.get('FIX_NOTE', 'Correção de texto.')}
                for i in fixes]
    changes += [{"entityId": i, "entityType": t, "changeType": "MODIFIED_EDITORIAL", "note": "Redação em linguagem comum."} for t, i in extra]

    m = load('manifest.json')
    summary = f'Figuras e narrativas em {label}.'
    m.update(packageVersion=dst, previousPackageVersion=src, createdAt=date, releaseNotes=summary + ' Nenhuma atividade muda.')
    dump('manifest.json', m)
    dump(f'changes/{src}-to-{dst}.json', {"fileType": "changes", "fromPackageVersion": src, "toPackageVersion": dst,
        "fromCurriculumVersion": m['curriculumVersion'], "toCurriculumVersion": m['curriculumVersion'],
        "summary": summary, "changes": changes})
    print(f"lote {number}: {sum(map(len, figures.values()))} figuras, {sum(map(len, narratives.values()))} narrativas")

# linguagem.aplicar() é idempotente; a lista do que mudou é fixa para o changes/ sair igual a cada execução.
linguagem.aplicar()
LANGUAGE = [('DISCIPLINE', f'disc.f{i:02d}') for i in range(2, 16)] + [('RUBRIC', 'rub.ensaio-geral')]
for lot in LOTS:
    enrich(*lot, extra=LANGUAGE if lot[0] == 1 else [])
