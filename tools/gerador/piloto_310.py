# Pacote 3.1.0: piloto de melhoria pedagógica no módulo 1 da F01 (ADR-050 do app, lote A).
# Parte sempre das fontes do 3.0.1 (commit BASE), por isso pode rodar de novo. Uso: python tools/gerador/piloto_310.py
# Não muda gabarito, enunciado, atividade exigida nem ID existente.
import json
import pathlib
import subprocess

REPO = pathlib.Path(__file__).resolve().parents[2]
BASE = '28843d3'
STATUS = 'APPROVED'  # banca de 2027-01-01: reviews/PILOTO_PEDAGOGICO_F01_philosophy-reviewer.md


def load(rel):
    return json.loads(subprocess.run(['git', 'show', f'{BASE}:fontes/{rel}'], cwd=REPO, capture_output=True, check=True).stdout.decode('utf-8'))


def dump(rel, data):
    (REPO / 'fontes' / rel).write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8', newline='\n')


U1, U2, U3 = (f'unit.f01.m01.u0{n}' for n in (1, 2, 3))

# ---------------------------------------------------------------- teoria: trechos novos e onde entram
OPEN = {
    U1: """### Antes de ler: a multa da meia-noite

*Caso criado para este curso.* O regulamento de um prédio proíbe barulho depois das 22 horas e prevê multa, sem exceções. À meia-noite, Clara ouve o vizinho cair e grita por socorro até alguém chamar a ambulância. No dia seguinte, recebe a multa. O síndico diz: «Está no regulamento, logo é justa». Davi, outro morador, responde: «Que está no regulamento, eu concordo. Que é justa, não sei».

**Pergunta da unidade:** o que falta saber para decidir se a multa é justa, e onde se procura isso?

Antes de seguir, escreva uma hipótese em uma ou duas frases. Ela não vale nota e pode mudar. No fim do texto você volta a ela.""",
    U2: """### Antes de ler: a certeza de Otávio

*Caso criado para este curso.* Otávio é um engenheiro excelente. No almoço, explica aos colegas, com a mesma segurança com que calcula uma viga, como se deve educar um filho. Marina pergunta: «O que é uma boa educação?». Ele diz que é ensinar a obedecer; em seguida, que é ensinar a pensar por conta própria. Marina pergunta o que fazer quando as duas coisas se chocam. Otávio se cala, sem resposta.

**Pergunta da unidade:** Otávio saiu da conversa sabendo menos, ou sabendo algo que não sabia?

Antes de seguir, escreva uma hipótese em uma ou duas frases. Ela não vale nota e pode mudar. No fim do texto você volta a ela.""",
    U3: """### Antes de ler: três respostas à mesa

*Caso criado para este curso.* Inês conta à família que quer estudar filosofia. O tio pergunta: «E isso serve para quê?». Inês responde: «Talvez não sirva do jeito que você está pensando, e nem por isso vale menos». A avó, que deixou a escola aos dez anos para trabalhar, comenta: «A mim, ninguém perguntou se eu queria estudar».

**Pergunta da unidade:** o tio, Inês e a avó estão discutindo a mesma coisa?

Antes de seguir, escreva uma hipótese em uma ou duas frases. Ela não vale nota e pode mudar. No fim do texto você volta a ela.""",
}

# (âncora existente, texto que entra antes dela)
BEFORE = {
    U1: [("### Um cuidado", """### Uma analogia e o seu limite

Perguntar pelo critério de justiça se parece com perguntar se uma régua está certa, em vez de medir mais uma vez. A analogia ajuda a ver por que mais dados, sozinhos, não bastam: repetir a medida com a mesma régua não diz se a régua é boa.

Ela para de funcionar num ponto importante. Para conferir uma régua, existe um padrão combinado. Para conferir um critério de justiça, não há um padrão que todos aceitem: o próprio padrão faz parte do que se discute.

### Exemplo resolvido: «está no regulamento, logo é justa»

*Exemplo criado para este curso.* Vamos examinar a frase do síndico, um passo de cada vez, dizendo por que cada passo é dado.

1. **Achar a conclusão.** É «a multa é justa». Começamos por ela porque é o que o síndico quer estabelecer.
2. **Achar a razão dada.** É «a multa está no regulamento». Essa parte se confere lendo um texto: é uma pergunta de autoridade, e a resposta é sim.
3. **Procurar o salto.** A razão fala do que o regulamento *prevê*; a conclusão fala do que é *justo*. Para passar de uma à outra falta uma frase que o síndico não disse: «toda multa prevista no regulamento é justa». Ele poderia defender algo mais fraco, como «em geral, as multas previstas são justas», mas então teria de mostrar que este caso não é uma exceção.
4. **Testar a frase que faltava.** O caso de Clara é uma objeção: a regra foi feita para proteger o sossego e acabou punindo um pedido de socorro. Quem defende o síndico pode responder que uma regra igual para todos evita favores, e que isso também faz parte da justiça. A discussão agora é sobre o que é justo, e reler o regulamento não a resolve.
5. **Concluir só o que as razões permitem.** Do regulamento se segue que a multa é *regular*. Que ela seja *justa* só se segue *dessa razão* se aceitarmos a frase do passo 3, que precisa ser defendida. Pode haver outras razões. Repare no que **não** ficou provado: o exame não mostrou que a multa é injusta. Mostrou que a razão dada não basta.

Nos passos 2 e 3, você separou uma pergunta de autoridade de uma pergunta conceitual. É isso que fará em «Classificar perguntas», com o diagrama desta unidade como apoio. Em «Registrar uma pergunta que espanta», o trabalho é todo seu.""")],
    U2: [("### Por que isso importa para um curso", """### Exemplo resolvido: o medo da morte em passos

Ainda na defesa, Sócrates examina o medo da morte (29a–b). Veja o roteiro aplicado a esse trecho, com a razão de cada passo.

1. **Conclusão primeiro.** Temer a morte é julgar saber o que não se sabe. Ela vem primeiro porque é o que as outras frases devem sustentar.
2. **Razões numeradas.** (1) Ninguém sabe o que é a morte, nem se ela não seria, para o ser humano, o maior de todos os bens. (2) Quem teme a morte age como se soubesse que ela é o maior dos males.
3. **A conclusão se segue?** Sim, se aceitamos que agir como se soubesse, sem saber, já é julgar saber. Esse elo fica quase escondido, e vale escrevê-lo.
4. **Onde alguém poderia discordar.** Na razão 2: pode-se temer algo justamente por não saber como é. Se for assim, o argumento atinge quem trata a morte como um mal certo, mas não todo medo da morte.

Se a objeção for aceita, a conclusão precisa ser restringida: o argumento continua valendo para quem trata a morte como um mal certo. Em «Reconstruir o raciocínio do oráculo», você recebe os passos e procura o conteúdo no texto; lá eles seguem a ordem do relato, e a conclusão aparece no fim. Comece por ela, se ajudar. Em «Examinar uma convicção própria», as perguntas e as respostas são suas.""")],
    U3: [("### Sor Juana: quem pode pensar", """Como toda analogia, a do encanamento ajuda até certo ponto. Ela ajuda a ver que algo pode ser indispensável e passar despercebido. Deixa de ajudar quando se pergunta o que é um bom conserto: o encanador sabe de antemão o que é um cano funcionando, mas, com um conceito como liberdade, o que conta como funcionar bem é parte da disputa.""")],
}

CLOSE = {
    U1: """### De volta à multa

Releia a sua hipótese. Ela procurava a resposta no regulamento, nos fatos daquela noite ou num critério do que é justo? Diga o que você manteria e o que mudaria, e por quê. Manter a hipótese é um bom resultado, se agora você tem uma razão melhor para ela.""",
    U2: """### De volta a Otávio

Releia a sua hipótese. Compare Otávio com os artesãos da *Apologia*: o que ele sabe de fato e o que presumia saber? Há também o que examinar em Marina: as perguntas dela buscavam entender ou apenas vencer? Diga o que você manteria na hipótese e o que mudaria, e por quê.""",
    U3: """### Exemplo resolvido: um argumento com objeção e resposta

*Exemplo criado para este curso, sobre outro assunto.* A tese é «vale a pena guardar fotografias de família».

1. **Tese.** Dita numa frase que alguém poderia negar. Uma tese que ninguém discute dispensaria este exercício.
2. **Razões numeradas.** (1) O que mantém vivo o vínculo com quem já não está por perto tem valor, mesmo sem uso prático. (2) Fotografias de família fazem isso.
3. **Objeção mais forte.** «Quase ninguém revê essas fotografias; o que ninguém vê não mantém vínculo algum.» É forte porque atinge a razão 2, da qual a tese depende. «Fotografias ocupam espaço» seria mais fraca: aponta um custo, mas não atinge nenhuma das razões.
4. **Resposta.** Conceder o que a objeção tem de certo e ver o que sobra: fotografias que ninguém revê não cumprem esse papel.
5. **Tese ajustada.** «Vale a pena guardar as fotografias que alguém da família costuma rever ou mostrar.» Ela diz menos do que a primeira, mas está mais bem defendida.

Há outras respostas possíveis: negar que as fotografias fiquem esquecidas, ou mostrar que elas valem por outra razão. Em «Argumentar sobre a utilidade da filosofia», a tese, a objeção e a resposta são suas.

### De volta à mesa

Releia a sua hipótese. Qual dos três, o tio, Inês ou a avó, está mais perto de Russell? E de Sor Juana? Quem à mesa falaria como Midgley, ou falta alguém? Diga o que você manteria na hipótese e o que mudaria, e por quê.""",
}

PROMPTS = {
    U1: [
        ('05', 'Explique, com suas palavras, por que consultar a lei esclarece uma parte da pergunta «esta punição é justa?», mas não a encerra.',
         'A lei responde a uma pergunta de autoridade: o que está previsto. Se o previsto é justo é uma pergunta conceitual, porque a própria lei pode ser posta em questão. Uma boa explicação separa as duas e não conclui que a lei é irrelevante nem que é injusta.'),
        ('06', 'Espanto e aporia envolvem perplexidade. O que só a aporia exige? Dê um exemplo de perplexidade que não chega a ser aporia.',
         'No sentido usado neste curso, a aporia é um impasse: as razões que temos levam a conclusões em conflito. O espanto pode vir antes, diante de algo que não se compreende. Exemplo: admirar-se ao ouvir pela primeira vez o próprio eco, sem ter ainda explicações que se choquem. Aristóteles usa as duas ideias bem próximas (982b17–18).'),
        ('07', 'Caso novo: a regra de uma escola proíbe qualquer atraso, e uma aluna perde a prova por ter parado para ajudar uma pessoa ferida. A regra é justa? Responda com uma tese, uma razão, uma objeção e uma réplica.',
         'Mais de uma posição serve. A favor: regra sem exceções trata todos do mesmo modo. Contra: tratar igual situações muito diferentes pode ser injusto. Confira se a tese cabe numa frase, se a razão a sustenta sem só repetir a regra, se a objeção atinge essa razão e se a réplica responde a ela ou ajusta a tese.'),
    ],
    U2: [
        ('05', 'Qual é a diferença entre *élenchos* e aporia, e como um pode levar à outra?',
         '*Élenchos* é um procedimento: testar uma opinião com perguntas até ver se ela se sustenta ao lado das outras opiniões da pessoa. Aporia é uma situação: o impasse entre razões em conflito. Em vários diálogos de Platão, o exame termina em aporia, mas também se chega a um impasse sem ser interrogado por ninguém.'),
        ('06', 'Explique a um colega por que, neste curso, «Sócrates afirma» deve ser lido como «o Sócrates da *Apologia* afirma».',
         'Sócrates não deixou escritos, e a *Apologia* é obra de Platão. Essa leitura diz de onde vem a afirmação sem decidir quanto ela corresponde ao Sócrates histórico, que é questão debatida. Ela não diz que o texto seja falso.'),
    ],
    U3: [
        ('04', 'A ignorância reconhecida de Sócrates e o valor da incerteza em Russell parecem dizer o mesmo. O que cada uma descreve ou defende?',
         'A primeira é uma atitude da pessoa: não julgar saber o que não sabe (*Apologia* 21d). A segunda é uma tese sobre a filosofia: ela vale em grande parte porque suas perguntas sem resposta certa livram do preconceito e ampliam o que se julga possível. Dá para ter a atitude sem aceitar a tese.'),
        ('05', 'Escolha Russell, Midgley ou Sor Juana. Diga, em uma frase cada, a tese, uma razão, a objeção mais forte que você conhece e uma réplica.',
         'Exemplo com Midgley. Tese: a filosofia é útil como manutenção dos conceitos. Razão: conceitos confusos causam conflitos que atingem a todos. Objeção: a imagem não diz como saber se um conserto foi bom. Réplica: isso limita a imagem, mas não mostra que o trabalho seja dispensável. Outras escolhas servem; confira se a objeção atinge a razão e se a réplica responde a ela.'),
    ],
}

EXPLANATIONS = {
    'q.f01.m01.u01.010': 'A palavra une *phílos* (amigo) e *sophía* (sabedoria). Quem ama e procura a sabedoria não se apresenta como quem já a tem. Não confunda com recusá-la: o filósofo reconhece que ela lhe falta e por isso a busca.',
    'q.f01.m01.u01.011': 'Na leitura apresentada na unidade, o espanto em Platão é o estado de quem chega a uma aporia, um impasse entre as próprias opiniões. A ideia de um primeiro passo rumo ao conhecimento das causas é a ênfase que essa leitura atribui a Aristóteles. O contraste não deve ser exagerado, pois ele também liga o espanto à aporia.',
    'q.f01.m01.u01.012': 'A lei informa qual é a pena prevista, mas ainda se pode perguntar se essa lei é justa. O equívoco comum é tratar como pergunta de autoridade uma pergunta conceitual. Isso não torna a lei irrelevante: ela esclarece uma parte do caso.',
    'q.f01.m01.u01.013': 'Platão e Aristóteles defendem a tese, e isso mostra que ela foi defendida, não que vale para toda filosofia. Outras tradições, que você verá no módulo 4, formulam de outro modo o começo do pensar. Chamá-la de tese não é dizer que é falsa.',
    'q.f01.m01.u01.014': 'Alguém pergunta: e se a lei for injusta? O caso reabre a discussão num nível mais fundo. O equívoco é tomar como óbvio que «prevista em lei» e «justa» significam o mesmo: há quem defenda isso, mas é uma tese que precisa de razões. O caso também não prova que toda lei seja injusta.',
    'q.f01.m01.u02.008': 'A *Apologia* é uma obra de Platão que se apresenta como a defesa de Sócrates, e Sócrates não deixou escritos. Não ser transcrição não quer dizer que seja pura invenção: quanto ela reproduz do que foi dito é uma questão debatida, o problema socrático.',
    'q.f01.m01.u02.009': 'Em 21d, a vantagem de Sócrates é não julgar saber o que não sabe. O equívoco comum é ler «mais sábio» como «sabe mais coisas»: na *Apologia*, ele diz que a sabedoria humana vale pouco ou nada diante da divina (23a).',
    'q.f01.m01.u02.010': 'O exame (*élenchos*) parte das respostas da própria pessoa e mostra que elas não se sustentam juntas. Não é transmitir uma doutrina nem persuadir com belos discursos: o que se descobre é que é preciso pensar melhor.',
    'q.f01.m01.u02.011': 'Escrever primeiro a conclusão permite perguntar, a cada frase, se ela é mesmo uma razão para aquilo. As objeções e a opinião de quem lê vêm depois: antes de avaliar um raciocínio, é preciso saber o que ele quer estabelecer.',
    'q.f01.m01.u03.009': 'Para Midgley, a filosofia é útil como manutenção dos conceitos que sustentam a vida comum, à maneira dos canos de um edifício. Ela não nega que haja problemas conceituais, pois são eles que tornam o trabalho necessário, nem põe a filosofia no lugar das ciências.',
    'q.f01.m01.u03.010': 'Para Russell, as perguntas sem resposta certa livram da «tirania do costume» e ampliam o que se julga possível. O equívoco é procurar o valor da filosofia nas respostas seguras: ele admite que ela tem poucas e contesta que só elas tenham valor.',
    'q.f01.m01.u03.011': 'Enquanto a rede de conceitos funciona, ninguém pensa nela, como acontece com os canos. Passar despercebido pode ser sinal de que o trabalho deu certo. O equívoco é concluir «ninguém nota, logo não serve».',
    'q.f01.m01.u03.012': 'A *Resposta* de Sor Juana leva a perguntar quem é admitido a estudar e a pensar, antes de perguntar para que serve a filosofia. Ela escreve a partir da situação das mulheres. Esse ponto não responde se a filosofia é útil: mostra uma pergunta que a discussão sobre utilidade costuma esquecer.',
}

# (texto existente, texto novo)
REPLACE = {
    U3: [('Midgley não diz como saber se um «conserto» conceitual foi bom', 'Midgley, como vimos, não dá o critério de um bom «conserto»')],
}

UNIT_NOTE = {
    U1: 'Caso inicial com hipótese, analogia da régua e seu limite, exemplo resolvido e três perguntas de revisão.',
    U2: 'Caso inicial com hipótese, exemplo resolvido sobre 29a–b e duas perguntas de revisão.',
    U3: 'Caso inicial com hipótese, limite da analogia do encanamento, exemplo resolvido e duas perguntas de revisão.',
}

TASK_TEXT = {
    'task.f01.m01.u01.t02': ('- Classifique cada uma como empírica, de autoridade ou conceitual, com uma frase de justificativa.',
                             '- Classifique cada uma como empírica, de autoridade ou conceitual, com uma frase de justificativa. Se hesitar, use o diagrama da unidade: dados resolveriam? Um texto com autoridade resolveria? Ou é preciso discutir o sentido de um conceito e os seus critérios?'),
}

FIGURE = {
    "id": "fig.f01.m01u01.tres-tipos-de-pergunta",
    "sequence": 2,
    "reviewStatus": STATUS,
    "kind": "DIAGRAM",
    "file": "media/F01/tres-tipos-de-pergunta.webp",
    "width": 900,
    "height": 0,
    "placement": {"section": "THEORY", "afterHeading": "O que torna uma pergunta filosófica"},
    "captionMarkdown": "Três tipos de pergunta e o que resolve cada um. Uma pergunta real pode misturar os três.",
    "altText": "Três caixas em coluna: pergunta empírica, resolvida com dados; pergunta de autoridade, resolvida com um texto que tem autoridade; pergunta conceitual, que pede critérios e razões. Cada uma traz um exemplo sobre punição.",
    "longDescriptionMarkdown": "Sob o título «O que resolve a pergunta?», o diagrama compara três tipos de pergunta sobre o mesmo tema, a punição:\n\n- **Empírica**: resolve-se com dados. Exemplo: «Quantos foram condenados?»\n- **De autoridade**: resolve-se com um texto que tem autoridade naquele contexto. Exemplo: «Que pena a lei prevê?»\n- **Conceitual**: pede critérios e razões. Exemplo: «O que torna justa uma punição?»\n\nEmbaixo, um lembrete: uma pergunta real pode misturar os três tipos; separe as partes.",
    "credit": {"creator": "Curso Filosofia — Jornada do Pensamento", "title": "Três tipos de pergunta", "date": "2027"},
    "license": {"code": "COURSE_ORIGINAL", "basis": "Diagrama desenhado para o curso (tools/diagramas/tres-tipos-de-pergunta.svg)."},
}


def main():
    changes = []

    def change(entity, kind, how, note):
        changes.append({"entityId": entity, "entityType": kind, "changeType": how, "note": note})

    rel = 'disciplines/F01/modules/m01.json'
    data = load(rel)
    for u in data['module']['units']:
        uid = u['id']
        text = u['theoryMarkdown']
        for anchor, extra in BEFORE[uid]:
            assert text.count(anchor) == 1, anchor
            text = text.replace(anchor, f'{extra}\n\n{anchor}')
        for old, new in REPLACE.get(uid, []):
            assert text.count(old) == 1, old
            text = text.replace(old, new)
        u['theoryMarkdown'] = f'{OPEN[uid]}\n\n{text}\n\n{CLOSE[uid]}'
        for n, prompt, hint in PROMPTS[uid]:
            u['reviewPrompts'].append({"id": f"rp.{uid[5:]}.{n}", "promptMarkdown": prompt, "answerHintMarkdown": hint})
            change(f"rp.{uid[5:]}.{n}", 'REVIEW_PROMPT', 'ADDED', 'Pergunta de revisão nova.')
        change(uid, 'UNIT', 'MODIFIED_EDITORIAL', UNIT_NOTE[uid])
        for t in u['tasks']:
            if t['id'] in TASK_TEXT:
                old, new = TASK_TEXT[t['id']]
                assert t['instructionsMarkdown'].count(old) == 1
                t['instructionsMarkdown'] = t['instructionsMarkdown'].replace(old, new)
                change(t['id'], 'TASK', 'MODIFIED_EDITORIAL', 'Dica para usar o diagrama; o que se pede não muda.')
    from PIL import Image
    FIGURE['width'], FIGURE['height'] = Image.open(REPO / 'fontes' / FIGURE['file']).size
    data['module']['units'][0]['figures'].append(FIGURE)
    change(FIGURE['id'], 'FIGURE', 'ADDED', 'Diagrama próprio dos três tipos de pergunta.')
    dump(rel, data)

    rel = 'assessments/F01/m01.json'
    data = load(rel)
    left = dict(EXPLANATIONS)
    for a in data['assessments']:
        for q in a['questions']:
            if q['id'] in left:
                q['explanationMarkdown'] = left.pop(q['id'])
                change(q['id'], 'QUESTION', 'MODIFIED_EDITORIAL', 'Explicação com o motivo e o equívoco provável; enunciado e gabarito não mudam.')
    assert not left, left
    dump(rel, data)

    summary = 'Piloto de melhoria pedagógica no módulo 1 de Introdução à Filosofia.'
    m = load('manifest.json')
    m.update(packageVersion='3.1.0', previousPackageVersion='3.0.1', createdAt='2027-01-01T15:00:00Z', maintainer='Piloto de melhoria pedagógica — repositório de conteúdo',
             releaseNotes=summary + ' Casos iniciais, exemplos resolvidos, um diagrama, sete perguntas de revisão e explicações mais completas em treze questões. Nenhuma atividade nova; gabaritos iguais.')
    dump('manifest.json', m)
    dump('changes/3.0.1-to-3.1.0.json', {"fileType": "changes", "fromPackageVersion": "3.0.1", "toPackageVersion": "3.1.0",
         "fromCurriculumVersion": m['curriculumVersion'], "toCurriculumVersion": m['curriculumVersion'], "summary": summary, "changes": changes})
    print(f'3.1.0: {len(changes)} mudanças ({STATUS})')


if __name__ == '__main__':
    main()
