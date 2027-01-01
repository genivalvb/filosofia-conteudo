# Pacote 3.13.0: melhoria pedagógica na F12, Filosofia da Religião (ADR-050 do app).
# Parte sempre das fontes do 3.12.0 (commit BASE), por isso pode rodar de novo. Uso: python tools/gerador/expansao_430.py
# Não muda gabarito, enunciado, atividade nem ID existente. Os textos ficam em exp430_a..b.py.
import json
import pathlib
import subprocess
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
sys.dont_write_bytecode = True
from exp430_base import UNITS, X  # noqa: E402
import exp430_a, exp430_b

REPO = pathlib.Path(__file__).resolve().parents[2]
BASE = 'a208143'
THEORY = {}
OPTIONS = {}
STATUS = 'APPROVED'  # só vale depois do parecer em reviews/EXPANSAO_F12_philosophy-reviewer.md


def load(rel):
    return json.loads(subprocess.run(['git', 'show', f'{BASE}:fontes/{rel}'], cwd=REPO, capture_output=True, check=True).stdout.decode('utf-8'))


def dump(rel, data):
    (REPO / 'fontes' / rel).write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8', newline='\n')


def main():
    changes = []

    def change(entity, kind, how, note):
        changes.append({"entityId": entity, "entityType": kind, "changeType": how, "note": note})

    prompts_total, done = 0, set()
    for mod in ('m01', 'm02', 'm03', 'm04', 'm05', 'm06'):
        rel = f'disciplines/F12/modules/{mod}.json'
        data = load(rel)
        for u in data['module']['units']:
            uid = u['id']
            spec = UNITS[uid]
            done.add(uid)
            if uid in THEORY:
                for old, new in THEORY[uid]:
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
    for name in ('m01', 'm02', 'm03', 'm04', 'm05', 'm06', 'final'):
        rel = f'assessments/F12/{name}.json'
        data = load(rel)
        for a in data['assessments']:
            for q in a['questions']:
                if q['id'] in left:
                    q['explanationMarkdown'] = left.pop(q['id'])
                    for o in q.get('options', []):
                        o['text'] = OPTIONS.get((q['id'], o['text']), o['text'])
                    change(q['id'], 'QUESTION', 'MODIFIED_EDITORIAL', 'Explicação com o motivo; enunciado e gabarito não mudam.')
        dump(rel, data)
    assert not left, list(left)

    summary = 'Melhoria pedagógica em Filosofia da Religião.'
    m = load('manifest.json')
    m.update(packageVersion='3.13.0', previousPackageVersion='3.12.0', createdAt='2027-01-02T06:00:00Z', maintainer='Melhoria pedagógica — repositório de conteúdo',
             releaseNotes=f'{summary} Casos iniciais, exemplos resolvidos, {prompts_total} perguntas de revisão e explicações mais completas em {len(X)} questões. Nenhuma atividade nova; gabaritos iguais.')
    dump('manifest.json', m)
    for c in changes:
        if c.get('entityId') in {k[0] for k in OPTIONS}:
            c['note'] = 'Explicação e uma alternativa corrigidas; enunciado e gabarito não mudam.'
    dump('changes/3.12.0-to-3.13.0.json', {"fileType": "changes", "fromPackageVersion": "3.12.0", "toPackageVersion": "3.13.0",
         "fromCurriculumVersion": m['curriculumVersion'], "toCurriculumVersion": m['curriculumVersion'], "summary": summary, "changes": changes})
    print(f'3.13.0: {len(UNITS)} unidades, {prompts_total} perguntas, {len(X)} explicações, {len(changes)} mudanças')


if __name__ == '__main__':
    main()
