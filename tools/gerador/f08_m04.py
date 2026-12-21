from f08_common import *
MOD="f08.m04"
u1=unit(MOD,1,"O problema de Gettier",2,
["Enunciar a análise tripartite.","Reconstruir um caso de Gettier.","Identificar o papel da sorte."],
r"""
### A análise

S sabe que p se: p é verdadeira, S crê que p, e S está justificado em crer. Gettier (1963) argumenta que as três condições **não bastam**.

### Os casos

Smith tem boas razões para crer que Jones conseguirá o emprego e que Jones tem dez moedas no bolso; infere que **quem conseguirá o emprego tem dez moedas no bolso**. Na verdade, quem consegue é Smith, que, sem saber, também tem dez moedas. A conclusão é verdadeira e justificada, mas não parece conhecida.

### O que o caso supõe

Que se pode ter justificação para uma falsidade e que a justificação se transmite pela dedução. A verdade chega por **sorte**.
""",
[("analise-tripartite","Análise tripartite","Crença verdadeira justificada como definição de conhecimento."),
 ("caso-gettier","Caso de Gettier","Crença verdadeira e justificada que acerta por sorte.")],
"- Um relógio parado marca a hora certa duas vezes por dia; quem olha nesse instante acerta (exemplo associado a Russell).",
["Qual das premissas de Gettier se poderia recusar?","Acertar por sorte é compatível com saber?"],
["ref.gettier.jtb.integral"],["ref.platao.teeteto.200-210"],"ref.sep.conhecimento.sel",
[("Quais são as três condições?","Verdade, crença, justificação."),("O que os casos mostram?","Que não são suficientes.")],
"Leia o artigo de Gettier.",
("LOGIC_EXERCISE","Construir um caso novo","- Invente um caso com a mesma estrutura e mostre onde entra a sorte.",["c05","c13"]),
[S("Os casos de Gettier pretendem mostrar que as três condições:",["não são suficientes para o conhecimento","não são necessárias, nenhuma delas","são contraditórias","valem só para a matemática"],"Alvo do artigo.","c09","KNOWLEDGE"),
 S("No caso das moedas, a crença de Smith é verdadeira porque:",["o próprio Smith, contratado, tem dez moedas, o que ele ignora","Jones foi contratado","Smith contou as próprias moedas","ninguém foi contratado"],"Estrutura do caso.","c03"),
 S("Gettier precisa supor que:",["é possível estar justificado em crer uma falsidade","toda justificação é infalível","a dedução nunca transmite justificação","conhecimento não implica verdade"],"Pressupostos.","c05","ARGUMENTATION"),
 V("Exigir justificação infalível bloquearia os casos, ao preço de deixar quase nada contando como conhecimento.",True,"Custo da saída.","c13","CRITICAL_ANALYSIS")])
u2=unit(MOD,2,"A teoria causal",2,
["Expor a condição causal de Goldman.","Aplicá-la a percepção e memória.","Examinar os celeiros falsos."],
r"""
### A proposta

Goldman (1967) sugere que, para saber empiricamente que p, o **fato** de p deve estar ligado à crença por uma cadeia causal apropriada: percepção, memória ou inferência que reconstrói a cadeia.

### Alcance

Isso explica vários casos em que a verdade não tem relação com a crença. Não se aplica de modo óbvio à matemática.

### Celeiros falsos

Numa região cheia de fachadas de celeiro, alguém vê o único celeiro real. A causa é a certa, mas parece sorte. O caso, atribuído a Carl Ginet e discutido por Goldman em 1976, sugere exigir capacidade de **discriminar** alternativas relevantes.
""",
[("condicao-causal","Condição causal","O fato conhecido deve causar, de modo apropriado, a crença."),
 ("alternativas-relevantes","Alternativas relevantes","Saber exige excluir as possibilidades de erro pertinentes na situação.")],
"- Vejo o vaso porque há um vaso; se há um holograma na frente de um vaso escondido, a cadeia falha.",
["O que torna uma cadeia «apropriada»?","O ambiente pode tirar o conhecimento de quem vê certo?"],
["ref.goldman.causal.integral","ref.goldman.discrimination.integral"],["ref.gettier.jtb.integral"],"ref.sep.conhecimento.sel",
[("Que condição Goldman acrescenta ou substitui?","A ligação causal apropriada."),("Que desafio trazem os celeiros?","Causa certa e acerto por sorte.")],
"Leia o artigo de 1967 e, no de 1976, o caso dos celeiros e a discussão das alternativas relevantes.",
("LOGIC_EXERCISE","Aplicar a condição","- Aplique a condição a um caso de Gettier e ao dos celeiros.",["c05","c09"]),
[S("A teoria causal exige que:",["o fato de p esteja causalmente ligado à crença de modo apropriado","a crença seja infalível","o sujeito conheça a teoria","p seja uma verdade matemática"],"Goldman 1967.","c09","KNOWLEDGE"),
 S("O caso dos celeiros falsos é um problema porque:",["há ligação causal correta e, ainda assim, o acerto parece sorte","não há celeiro nenhum","o sujeito não vê nada","a crença é falsa"],"Ambiente enganoso.","c05","ARGUMENTATION"),
 V("A condição causal se aplica sem dificuldade a verdades matemáticas.",False,"Entidades abstratas não causam do modo usual.","c13","CRITICAL_ANALYSIS"),
 S("Falar em alternativas relevantes permite dizer que:",["para saber é preciso excluir erros pertinentes na situação, não todos os imagináveis","só se sabe excluindo toda possibilidade lógica","o contexto nunca importa","ver basta sempre"],"Desdobramento.","c04","INTERPRETATION")])
u3=unit(MOD,3,"Rastrear a verdade: Nozick",2,
["Enunciar as condições contrafactuais.","Aplicá-las a casos.","Entender o preço: a negação do fechamento."],
r"""
### Condições

Além de crença verdadeira, Nozick pede: se p fosse falsa, S **não** creria que p (**sensibilidade**); e, se p continuasse verdadeira em circunstâncias próximas, S continuaria a crer (**aderência**). O método de formação da crença também conta.

### Contra o cético

Sei que tenho mãos: se não tivesse (por um acidente comum), não creria que tenho. Mas não sei que não sou um cérebro numa cuba: se fosse, continuaria crendo que não sou.

### Preço

Logo, o conhecimento **não é fechado** sob implicação conhecida. Muitos tomam isso como razão para recusar a análise.
""",
[("sensibilidade","Sensibilidade","Se p fosse falsa, não se creria que p."),
 ("aderencia","Aderência","Nas circunstâncias próximas em que p é verdadeira, continua-se a crer.")],
"- Um alarme sensível não toca quando não há fumaça; um que toca sempre acerta por acaso quando há.",
["Vale a pena abandonar o fechamento para responder ao cético?","O que são circunstâncias «próximas»?"],
["ref.nozick.explanations.conhecimento"],["ref.moore.proof.final"],"ref.sep.ceticismo.sel",
[("O que é sensibilidade?","Se fosse falso, não se creria."),("Que princípio Nozick recusa?","O fechamento.")],
"Leia a parte sobre conhecimento do capítulo 3.",
("LOGIC_EXERCISE","Testar as condições","- Aplique sensibilidade e aderência a três crenças suas.",["c05","c09"]),
[S("A crença de que não sou um cérebro numa cuba falha na sensibilidade porque:",["se eu fosse um, ainda creria que não sou","é falsa","não é uma crença","é demonstrável"],"Nozick.","c05","ARGUMENTATION"),
 S("A consequência que Nozick aceita é:",["o conhecimento não é fechado sob implicação conhecida","não sei que tenho mãos","a verdade é coerência","toda crença é sensível"],"Preço da análise.","c09","INTERPRETATION"),
 V("A condição de aderência trata do que se creria se p fosse falsa.",False,"Isso é a sensibilidade.","c04"),
 S("Recusar a análise por negar o fechamento supõe que:",["o fechamento é mais plausível do que a análise proposta","toda análise é circular","o cético tem de estar certo","não há deduções"],"Balanço de plausibilidades.","c13","CRITICAL_ANALYSIS")])
u4=unit(MOD,4,"Gettier é inescapável? Ensaio sobre o ceticismo",3,
["Reconstruir o argumento de Zagzebski.","Avaliar respostas ao problema.","Escrever um ensaio sobre o ceticismo e a possibilidade do conhecimento."],
r"""
### A receita

Zagzebski (1994) argumenta que, enquanto a condição acrescentada à crença verdadeira **não garantir** a verdade, é possível montar um contraexemplo: tome-se uma crença que a satisfaça e seja falsa por má sorte; depois, acrescente-se boa sorte que a torne verdadeira.

### Saídas

Exigir garantia (e arriscar o ceticismo); admitir que algum acerto com sorte é conhecimento; ou desistir de definir e tratar o conhecimento como noção primitiva (via defendida por Williamson, não estudada aqui).

### O ensaio

Entre 1.000 e 1.500 palavras, sobre o ceticismo e a possibilidade do conhecimento. Qualquer posição é aceita; avaliam-se a reconstrução dos argumentos e a resposta a objeções.
""",
[("dupla-sorte","Dupla sorte","Má sorte seguida de boa sorte na receita dos contraexemplos."),
 ("garantia","Condição que garante a verdade","Saída que bloqueia os casos ao exigir mais da crença.")],
"- Um diagnóstico bem fundado erra por um exame trocado, mas o paciente tem, por outra razão, a doença diagnosticada.",
["Que saída lhe parece menos custosa?","Definir é necessário para compreender?"],
["ref.zagzebski.gettier.integral"],["ref.gettier.jtb.integral","ref.sexto.hp.1","ref.descartes.meditacoes.m1"],"ref.sep.conhecimento.sel",
[("Qual é a receita de Zagzebski?","Má sorte e depois boa sorte."),("Que custo tem exigir garantia?","Aproximar-se do ceticismo.")],
"Leia o artigo de Zagzebski.",
("ESSAY","Ensaio: o ceticismo e a possibilidade do conhecimento","- Escreva um ensaio de 1.000 a 1.500 palavras, com tese, argumentos, objeção forte e resposta, citando ao menos duas leituras da disciplina.",["c09","c13","c05"]),
[S("Para Zagzebski, contraexemplos podem ser construídos sempre que:",["a condição acrescentada não garante a verdade","a crença é matemática","o sujeito não tem crenças","não há sorte alguma"],"Tese do artigo.","c09","INTERPRETATION"),
 S("A receita combina:",["um azar que falsearia a crença e uma sorte que a torna verdadeira","duas demonstrações","duas crenças falsas sem relação","um testemunho e um cálculo"],"Dupla sorte.","c05","ARGUMENTATION"),
 V("Exigir que a justificação garanta a verdade não tem consequência para a extensão do conhecimento.",False,"Restringe muito o que se sabe.","c13","CRITICAL_ANALYSIS"),
 D("ESSAY","Sobre o ceticismo e a possibilidade do conhecimento: escreva o ensaio de 1.000 a 1.500 palavras.",
   ["Enuncia uma tese clara.","Reconstrói ao menos um argumento cético com fidelidade.","Apresenta e responde uma objeção forte.","Usa as leituras sem as deturpar."],"rub.ensaio-geral",["c09","c13","c05"],("INTELLECTUAL_PRODUCTION",))],mins=(120,240),genre="")
module(4,"Gettier e respostas","Gettier, teoria causal, rastreamento da verdade, Zagzebski e o ensaio sobre o ceticismo.",[u1,u2,u3,u4])
