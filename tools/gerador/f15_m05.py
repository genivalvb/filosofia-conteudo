from f15_common import *
MOD="f15.m05"
u1=unit(MOD,1,"Ensaio final: projeto e primeira versão",3,
["Definir o projeto de ensaio de síntese.","Integrar ao menos duas disciplinas.","Entregar a primeira versão."],
r"""### O ensaio de síntese

O ensaio final reúne o que o curso formou. Escolha um problema que atravesse ao menos **duas disciplinas**, de preferência de eixos diferentes, e uma pergunta que você possa defender em cerca de 3.000 a 4.000 palavras.

### O projeto

Antes de escrever, registre: pergunta e tese provisória; fontes primárias (ao menos duas tradições, se o problema permitir) e secundárias; plano; a melhor objeção prevista; o que seria um fracasso. O projeto é um compromisso revisável, não uma camisa de força.

### A primeira versão

Escreva o argumento inteiro antes de polir. Uma primeira versão imperfeita que chega ao fim vale mais que uma introdução perfeita. Marque o que falta com colchetes e siga. Não invente referência para preencher lacunas; deixe a lacuna visível.

### O que se avalia

Avalia-se o raciocínio, o uso das fontes e a capacidade de considerar objeções, nunca a concordância com uma posição.""",
[("sintese","Ensaio de síntese","Texto que integra o que se aprendeu num problema."),
 ("projeto","Projeto de ensaio","Pergunta, tese provisória, fontes, plano e objeção.")],
"Liberdade e responsabilidade podem reunir ética, metafísica e filosofia política.",
["Que problema atravessa o que você estudou?","O que seria falhar?"],
["ref.eco.tese.fontes","ref.booth.craft.perguntas"],["ref.platao.fedro.264c"],None,
[("Quantas disciplinas o ensaio integra?","Ao menos duas."),("O que fazer com uma lacuna de referência?","Deixá-la visível; nunca inventar.")],
"Releia suas fichas e os trechos indicados de Eco e Booth.",
("ESSAY","Projeto e versão 1","- Escreva o projeto (pergunta, tese, fontes, plano, objeção).\n- Escreva a versão 1, de 3.000 a 4.000 palavras, e registre no caderno com a data.",["c14","c15"]),
[S("O ensaio de síntese deve integrar:",["ao menos duas disciplinas do curso","apenas um autor e uma única obra lida","somente a disciplina de lógica formal","nenhuma leitura anterior do curso"],"Requisito.","c14","ARGUMENTATION"),
 V("A primeira versão deve preencher as lacunas com referências plausíveis, a conferir depois.",False,"Lacunas ficam visíveis; referência não se inventa.","c15","ARGUMENTATION"),
 S("O projeto de ensaio é:",["um compromisso que pode ser revisto","um texto definitivo que não se altera","uma lista de citações sem pergunta","um resumo de todo o curso em uma página"],"Projeto.","c11","INTERPRETATION"),
 S("Antes de polir, convém:",["escrever o argumento inteiro até o fim","aperfeiçoar a introdução por várias semanas","trocar de tema a cada parágrafo escrito","reunir citações sem tese em vista"],"Método.","c13","CRITICAL_ANALYSIS"),
 D("SHORT_ANSWER","Apresente o seu projeto em até 300 palavras.",["Pergunta e tese.","Fontes.","Plano.","Objeção prevista."],"rub.interpretacao",["c11","c15"]),
 D("ARGUMENT_CONSTRUCTION","Reconstrua o argumento central da sua versão 1 em premissas e conclusão.",["Premissas.","Conclusão.","Ligação entre elas.","Premissa a reforçar."],"rub.argumento",["c05","c12"]),
 D("ESSAY","Escreva a introdução da sua versão 1, com problema, tese e plano.",["Problema preciso.", "Tese provisória.", "Plano."],"rub.ensaio-geral",["c14","c15"])],mins=(480,600))
u2=unit(MOD,2,"Ensaio final: três revisões e versão definitiva",3,
["Realizar ao menos três revisões registradas.","Incorporar objeções e leitura externa quando houver.","Entregar a versão final e avaliá-la."],
r"""### Três revisões

Cada revisão tem um **foco** e uma nota: 1) argumento e estrutura (o esboço reverso; a tese ainda se sustenta?); 2) objeções e fontes (a melhor objeção está bem feita? as citações conferem?); 3) linguagem e coerência (clareza, repetições, referências).

### O registro

Para cada revisão, guarde a versão numerada no caderno e escreva o que mudou e por quê. Três retoques de ortografia não são três revisões.

### Leitura externa

Recomenda-se que alguém leia e reconstrua a sua tese antes de opinar. Essa leitura é recomendada e não obrigatória. Uma opinião contrária não obriga a mudar a tese, mas obriga a responder ou a registrar por que não se responde.

### Entrega

A versão final traz pergunta, tese, argumento, objeção, resposta, limites e referências com localizador. Aplique a rubrica de ensaio com evidências e escreva uma nota sobre o que você ainda não sabe: ela é parte de um pensamento independente e fundamentado.""",
[("revisao-focada","Revisão com foco","Cada passagem examina um aspecto e registra mudanças."),
 ("versao-final","Versão final","Texto completo com referências e limites declarados.")],
"A segunda revisão descobre que uma citação não diz o que se atribuiu a ela.",
["O que mudou em cada versão?","O que você ainda não sabe?"],
["ref.weston.rulebook.ensaio","ref.orwell.politics.integral"],["ref.haytham.doubts.prefacio"],None,
[("Quais os focos das três revisões?","Argumento; objeções e fontes; linguagem."),("Retocar ortografia conta como revisão?","Não.")],
"Releia os textos sobre revisão e clareza.",
("REFLECTION","Nota sobre o que aprendi a escrever","- Escreva uma nota sobre o que mudou na sua maneira de argumentar.",["c15","c12"]),
[S("Segundo a unidade, três retoques de ortografia:",["não contam como três revisões","bastam para cumprir o requisito","substituem a resposta às objeções","dispensam o registro no caderno"],"Regra.","c14","ARGUMENTATION"),
 V("Uma opinião externa contrária obriga a mudar a tese do ensaio.",False,"Obriga a responder ou registrar por que não.","c12","ARGUMENTATION"),
 S("O foco da segunda revisão é:",["objeções e conferência das fontes","apenas a capa e a formatação do arquivo","a escolha de um novo tema para o ensaio","a contagem de palavras de cada parágrafo"],"Roteiro.","c14","INTERPRETATION"),
 S("Uma nota sobre o que ainda não se sabe:",["faz parte de um pensamento fundamentado","é sinal de que o ensaio deve ser recusado","substitui a conclusão e a tese declarada","é proibida em textos acadêmicos sérios"],"Entrega.","c15","CRITICAL_ANALYSIS"),
 D("SHORT_ANSWER","Descreva o que mudou entre a versão 1 e a versão final e por quê.",["Três revisões registradas.","Mudanças de argumento.","Razão de cada uma.","Limite restante."],"rub.interpretacao",["c14","c15"]),
 D("ESSAY","Ensaio final de síntese (3.000 a 4.000 palavras, versão após três revisões): defenda uma tese sobre o seu problema, integrando ao menos duas disciplinas, com localizadores, a melhor objeção e resposta.",["Problema e tese precisos.","Argumento com fontes e localizadores.","Integra ao menos duas disciplinas.","Melhor objeção em termos justos e resposta.","Declara limites; não apoia a conclusão em autoridade."],"rub.ensaio-geral",["c14","c15"]),
 D("ESSAY","Escreva a nota final sobre o que o ensaio ainda não resolve e por quê.",["Limite identificado.", "Razão do limite.", "Caminho para investigar."],"rub.ensaio-geral",["c14","c15"])],mins=(240,600))
# Três revisões registradas como tarefas próprias (ASSESSMENT_FRAMEWORK: >= 3 revisões).
uid="f15.m05.u02"
tasks=u2[0]["tasks"]; aval=tasks.pop()
base_n=len(tasks)
for i,(tit,txt) in enumerate((("Revisão 1: argumento e estrutura","- Faça o esboço reverso da versão 1 e revise argumento e estrutura.\n- Registre a versão 2 no caderno e anote o que mudou e por quê."),
    ("Revisão 2: objeções e fontes","- Fortaleça a melhor objeção, responda e confira cada citação e localizador.\n- Registre a versão 3 no caderno e anote o que mudou e por quê."),
    ("Revisão 3: linguagem e coerência","- Revise clareza, repetições e referências; se houver leitura externa, responda a ela.\n- Registre a versão final no caderno e anote o que mudou e por quê.")),1):
    n=base_n+i
    tasks.append(T(uid,n,"REFLECTION",tit,"Uma das três revisões obrigatórias do ensaio final.","Revisar com foco e registrar.",txt,300,["ref.weston.rulebook.ensaio"],"Versão registrada no caderno com nota de mudanças.","Versão revisada.",["c14","c15"],RS("NOTE"),pre(uid,1 if i==1 else base_n+i-1,"Pressupõe a etapa anterior.")))
aval["id"]=f"task.{uid}.t{base_n+4:02d}"; aval["sequence"]=base_n+4; tasks.append(aval)
module(5,"Ensaio final de síntese","Projeto, três revisões e versão definitiva.",[u1,u2])
