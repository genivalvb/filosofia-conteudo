# Estruturas compartilhadas pelos textos da expansão da F15 (pacote 3.16.0).
HIPOTESE = 'Antes de seguir, escreva uma hipótese em uma ou duas frases. Ela não vale nota e pode mudar. No fim do texto você volta a ela.'

UNITS = {}
X = {}


def unit(uid, title, case, question, example_title, example, back_title, back, prompts):
    """uid curto, como 'm01.u01'."""
    full = f'unit.f15.{uid}'
    assert full not in UNITS, full
    UNITS[full] = dict(
        open=f'### Antes de ler: {title}\n\n*Caso criado para este curso.* {case}\n\n**Pergunta da unidade:** {question}\n\n{HIPOTESE}',
        close=f'### Exemplo resolvido: {example_title}\n\n*Exemplo criado para este curso.* {example}\n\n### De volta {back_title}\n\nReleia a sua hipótese. {back} Diga o que você manteria e o que mudaria, e por quê.',
        prompts=prompts)


def x(prefix, items):
    for number, text in items:
        qid = f'q.f15.{prefix}.{number}'
        assert qid not in X, qid
        X[qid] = text
