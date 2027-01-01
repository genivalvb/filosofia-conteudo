# Pacote 3.3.0: melhoria pedagógica na F02, Filosofia Antiga (ADR-050 do app).
# Parte sempre das fontes do 3.2.0 (commit BASE), por isso pode rodar de novo. Uso: python tools/gerador/expansao_330.py
# Não muda gabarito, enunciado, atividade nem ID existente. Os textos ficam em exp330_a..d.py.
import json
import pathlib
import subprocess
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
sys.dont_write_bytecode = True
from exp330_base import UNITS, X  # noqa: E402
import exp330_a, exp330_b, exp330_c, exp330_d  # noqa: E402,F401

REPO = pathlib.Path(__file__).resolve().parents[2]
BASE = '35ba7b4'
# defeito anterior apontado pela banca: nota de edição visível ao aluno
THEORY = {'unit.f02.m04.u05': ('ao que se encontra «em sentido último» (verificar o termo exato na edição)', 'à afirmação de que ali não se encontra pessoa alguma')}
STATUS = 'APPROVED'  # só vale depois do parecer em reviews/EXPANSAO_F02_philosophy-reviewer.md


def load(rel):
    return json.loads(subprocess.run(['git', 'show', f'{BASE}:fontes/{rel}'], cwd=REPO, capture_output=True, check=True).stdout.decode('utf-8'))


def dump(rel, data):
    (REPO / 'fontes' / rel).write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8', newline='\n')


def main():
    changes = []

    def change(entity, kind, how, note):
        changes.append({"entityId": entity, "entityType": kind, "changeType": how, "note": note})

    prompts_total, done = 0, set()
    for mod in ('m01', 'm02', 'm03', 'm04', 'm05', 'm06', 'm07'):
        rel = f'disciplines/F02/modules/{mod}.json'
        data = load(rel)
        for u in data['module']['units']:
            uid = u['id']
            spec = UNITS[uid]
            done.add(uid)
            if uid in THEORY:
                old, new = THEORY[uid]
                assert u['theoryMarkdown'].count(old) == 1, old
                u['theoryMarkdown'] = u['theoryMarkdown'].replace(old, new)
            u['theoryMarkdown'] = f"{spec['open']}\n\n{u['theoryMarkdown']}\n\n{spec['close']}"
            first = len(u['reviewPrompts']) + 1
            for i, (prompt, hint) in enumerate(spec['prompts']):
                pid = f"rp.{uid[5:]}.{first + i:02d}"
                u['reviewPrompts'].append({"id": pid, "promptMarkdown": prompt, "answerHintMarkdown": hint})
                change(pid, 'REVIEW_PROMPT', 'ADDED', 'Pergunta de revisão nova.')
                prompts_total += 1
            change(uid, 'UNIT', 'MODIFIED_EDITORIAL', 'Caso inicial com hipótese, exemplo resolvido e duas perguntas de revisão.')
        dump(rel, data)
    assert done == set(UNITS), set(UNITS) - done

    left = dict(X)
    for name in ('m01', 'm02', 'm03', 'm04', 'm05', 'm06', 'm07', 'final'):
        rel = f'assessments/F02/{name}.json'
        data = load(rel)
        for a in data['assessments']:
            for q in a['questions']:
                if q['id'] in left:
                    q['explanationMarkdown'] = left.pop(q['id'])
                    change(q['id'], 'QUESTION', 'MODIFIED_EDITORIAL', 'Explicação com o motivo; enunciado e gabarito não mudam.')
        dump(rel, data)
    assert not left, list(left)

    summary = 'Melhoria pedagógica em Filosofia Antiga.'
    m = load('manifest.json')
    m.update(packageVersion='3.3.0', previousPackageVersion='3.2.0', createdAt='2027-01-01T20:00:00Z', maintainer='Melhoria pedagógica — repositório de conteúdo',
             releaseNotes=f'{summary} Casos iniciais, exemplos resolvidos, {prompts_total} perguntas de revisão e explicações mais completas em {len(X)} questões. Nenhuma atividade nova; gabaritos iguais.')
    dump('manifest.json', m)
    dump('changes/3.2.0-to-3.3.0.json', {"fileType": "changes", "fromPackageVersion": "3.2.0", "toPackageVersion": "3.3.0",
         "fromCurriculumVersion": m['curriculumVersion'], "toCurriculumVersion": m['curriculumVersion'], "summary": summary, "changes": changes})
    print(f'3.3.0: {len(UNITS)} unidades, {prompts_total} perguntas, {len(X)} explicações, {len(changes)} mudanças')


if __name__ == '__main__':
    main()
