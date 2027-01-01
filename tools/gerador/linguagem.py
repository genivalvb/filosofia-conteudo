# Tira códigos internos dos textos que o estudante lê: critérios de aprovação, justificativas de
# pré-requisito e título de rubrica. Idempotente. Devolve (tipo, id) do que mudou.
import glob, json, os, re
from common import ROOT, dump

def load(rel):
    with open(os.path.join(ROOT, rel), encoding='utf-8') as f:
        return json.load(f)

def unit_titles():
    t = {}
    for p in glob.glob(f'{ROOT}/disciplines/*/modules/*.json'):
        for u in load(os.path.relpath(p, ROOT))['module']['units']:
            t[u['id'].split('unit.')[-1]] = u['title'].replace(' (com ensaio)', '').replace(' (ensaio)', '')
    return t

def limpar(s, titles):
    s = s.replace('Domínio (MASTERED)', 'Domínio').replace(' conforme ASSESSMENT_FRAMEWORK §6.2', '')
    s = re.sub(r' \((?:ADR-\d+|CURRICULUM[^)]*|ARGUMENT_CONSTRUCTION|ASSESSMENT_FRAMEWORK[^)]*)\)', '', s)
    s = s.replace(', ADR-021', '')
    # «(f02.m03.u03 e f02.m06.u06: regra)» vira «nas unidades “A” e “B” (regra)».
    def units(m):
        names = ['“%s”' % titles[c] for c in re.findall(r'f\d\d\.m\d\d\.u\d\d', m.group(1))]
        rest = m.group(2)
        where = ('na unidade ' if len(names) == 1 else 'nas unidades ') + ' e '.join(names)
        return f' {where}' + (f' ({rest.strip()})' if rest else '')
    s = re.sub(r' \(((?:f\d\d\.m\d\d\.u\d\d(?: e )?)+)(?::([^)]*))?\)', units, s)
    return s.replace('em F07', 'nesta disciplina')

def aplicar():
    titles, changed = unit_titles(), []
    for p in sorted(glob.glob(f'{ROOT}/disciplines/*/discipline.json')):
        rel = os.path.relpath(p, ROOT); d = load(rel); x = d['discipline']
        new = limpar(x['approvalCriteria'], titles)
        if new != x['approvalCriteria']:
            x['approvalCriteria'] = new; dump(rel, d); changed.append(('DISCIPLINE', x['id']))
    for rel, kind in (('curriculum.json', None), ('rubrics.json', 'RUBRIC')):
        d = load(rel); before = json.dumps(d)
        def walk(o):
            if isinstance(o, dict):
                for k, v in o.items():
                    if k in ('rationale', 'title') and isinstance(v, str):
                        n = limpar(v, titles)
                        if n != v:
                            o[k] = n
                            if kind: changed.append((kind, o['id']))
                    else: walk(v)
            elif isinstance(o, list):
                for v in o: walk(v)
        walk(d)
        if json.dumps(d) != before: dump(rel, d)
    return changed
