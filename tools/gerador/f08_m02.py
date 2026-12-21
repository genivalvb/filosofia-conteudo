from f08_common import *
MOD="f08.m02"
u1=unit(MOD,1,"O ceticismo pirrônico",2,
["Descrever o caminho cético até a suspensão.","Reconstruir um dos modos.","Avaliar a objeção de que não se pode viver sem crenças."],
r"""
### Uma atitude

Para Sexto Empírico, o cético **continua investigando**. Opõe a cada argumento um argumento de igual força (equipolência), chega à **suspensão do juízo** (*epochē*) e a ela se segue a tranquilidade.

### Os modos

Os **modos** de Agripa resumem estratégias: divergência, regresso ao infinito, relatividade, hipótese e reciprocidade. Quem oferece uma razão precisa de outra; parar por decreto é hipótese; voltar ao começo é círculo.

### Viver

O pirrônico diz seguir as aparências, a natureza, os costumes e as artes, sem afirmar que as coisas são por natureza assim ou assado. Discute-se se isso dispensa toda crença.
""",
[("epoche","Suspensão do juízo","Não afirmar nem negar diante de razões equipolentes."),
 ("trilema-agripa","Regresso, hipótese e círculo","Três maneiras de uma justificação falhar.")],
"- «Por que confia no mapa?» «Porque o editor é sério.» «E por que confia no editor?» O regresso começa.",
["Suspender o juízo é também uma posição?","O cético pode argumentar sem crer nas premissas?"],
["ref.sexto.hp.1"],[],"ref.sep.ceticismo.sel",
[("O que se segue à equipolência?","A suspensão do juízo."),("Que três falhas o regresso põe?","Infinito, hipótese arbitrária e círculo.")],
"Leia, no livro I das Hipotiposes, a definição do ceticismo, os modos de Agripa e a resposta sobre como o cético vive.",
("LOGIC_EXERCISE","Aplicar o regresso","- Escolha uma crença sua e conduza três passos de «por quê», indicando onde caem infinito, hipótese ou círculo.",["c05","c09"]),
[S("O ceticismo de Sexto caracteriza-se por:",["suspender o juízo e continuar investigando","afirmar que nada pode ser conhecido","aceitar a opinião da maioria como certa","negar as aparências"],"HP I.","c09","KNOWLEDGE"),
 S("«A porque B; B porque C; C porque A.» Isso cai no modo da:",["reciprocidade (círculo)","hipótese","divergência","relatividade"],"Modos de Agripa.","c05","ARGUMENTATION"),
 V("Para o pirrônico, seguir as aparências na vida prática não exige afirmar como as coisas são por natureza.",True,"Critério de ação.","c09","INTERPRETATION"),
 S("Dizer «sei que nada se sabe» seria, para essa posição:",["um dogma que o cético evita afirmar","a sua tese central","uma conclusão demonstrada","um dos modos"],"Diferença entre ceticismo e dogmatismo negativo.","c13","CRITICAL_ANALYSIS")])
u2=unit(MOD,2,"A dúvida cartesiana e o desafio externo",2,
["Reconstruir os argumentos do sonho e do engano.","Formular o argumento cético contemporâneo.","Identificar o princípio de fechamento."],
r"""
### A primeira meditação

Descartes (F04) usa a dúvida como método: os sentidos enganam às vezes; não há marcas certas que distingam vigília e sonho; um enganador poderoso poderia fazer-me errar até no que parece evidente.

### A forma atual

Uma versão contemporânea: (1) não sei que não sou um cérebro numa cuba estimulado artificialmente; (2) sei que ter mãos implica não ser um cérebro numa cuba; (3) se sei que tenho mãos e sei dessa implicação, sei que não sou tal cérebro; logo (4) não sei que tenho mãos.

### O fechamento

A premissa 3 usa o **fechamento** do conhecimento sob implicação conhecida. Respostas podem negar a premissa 1, negar o fechamento (premissa 3) ou dizer que o padrão de «saber» muda com o contexto.
""",
[("duvida-metodica","Dúvida metódica","Suspender o que admite a menor razão de dúvida, para achar fundamento."),
 ("fechamento","Fechamento epistêmico","Se sei que p e sei que p implica q, então sei que q (formulações mais cuidadosas exigem que q seja inferido competentemente de p).")],
"- Quem sabe que há uma zebra no cercado sabe que não é uma mula pintada? (caso usado na literatura sobre o fechamento).",
["Qual premissa do argumento você examinaria primeiro?","A dúvida metódica é o mesmo que o ceticismo?"],
["ref.descartes.meditacoes.m1"],["ref.sexto.hp.1"],"ref.sep.ceticismo.sel",
[("Para que Descartes duvida?","Para encontrar um fundamento firme."),("Que diz o fechamento?","O conhecimento se transmite por implicação conhecida.")],
"Leia a Meditação Primeira.",
("LOGIC_EXERCISE","Avaliar o argumento cético","- Verifique a validade do argumento e diga qual premissa recusaria e a que custo.",["c05","c09"]),
[S("A dúvida de Descartes difere do pirronismo porque:",["é um passo de método em busca de fundamento","pretende permanecer na suspensão","recusa qualquer argumento","aceita os sentidos como certos"],"Finalidade.","c09","INTERPRETATION"),
 S("O argumento da cuba, na forma dada, é:",["válido, e a disputa recai sobre as premissas","inválido, porque a conclusão fala de mãos e a premissa 1 não","uma indução","uma definição de verdade"],"Modus tollens com fechamento.","c05","ARGUMENTATION"),
 V("Negar o princípio de fechamento é uma das respostas possíveis ao argumento cético.",True,"Dretske e outros seguiram essa via.","c13","CRITICAL_ANALYSIS"),
 S("O argumento do sonho atinge primeiro:",["a confiança em que percebo agora o que parece estar diante de mim","as verdades de aritmética","a existência do próprio pensamento","a validade do silogismo"],"Med. I.","c03")])
u3=unit(MOD,3,"Hume e o problema da indução",2,
["Reconstruir o argumento sobre a inferência a partir da experiência.","Explicar o papel do hábito.","Examinar respostas."],
r"""
### A pergunta

Que razão temos para esperar que o não observado se pareça com o observado? Hume distingue raciocínios sobre **relações de ideias** e sobre **questões de fato**.

### O argumento

Nenhuma demonstração obriga o curso da natureza a continuar igual, pois o contrário é concebível. E um argumento a partir da experiência já **supõe** a semelhança entre futuro e passado: apelar a ele para justificá-la é andar em círculo.

### O hábito

Quem nos leva a inferir é o **costume**. Isso descreve o que fazemos; discute-se se Hume conclui que não temos razão alguma ou redefine o que é ser razoável.

### Ligação

A lógica indutiva foi tratada em F07; aqui pergunta-se o que a justificaria.
""",
[("inducao-problema","Problema da indução","Dificuldade de justificar a passagem do observado ao não observado."),
 ("costume","Costume","Hábito que leva a mente a esperar a conjunção repetida.")],
"- «O método funcionou até hoje, logo funcionará»: a justificação usa o próprio método.",
["A probabilidade resolve o problema?","Descrever um hábito é justificar uma crença?"],
["ref.hume.investigacao.4-5"],[],"ref.sep.inducao.sel",
[("Por que não há demonstração?","O contrário é concebível."),("O que move a inferência?","O costume.")],
"Leia as seções IV e V da Investigação.",
("LOGIC_EXERCISE","Reconstruir o dilema","- Escreva o dilema (demonstração ou experiência) e uma resposta possível a cada ramo.",["c05","c13"]),
[S("Justificar a indução pelo seu sucesso passado é problemático porque:",["usa a própria indução","o passado não existe","o sucesso é demonstrativo","Hume nega que algo tenha funcionado"],"Circularidade.","c05","ARGUMENTATION"),
 V("Para Hume, a passagem do observado ao não observado é demonstrativa.",False,"O contrário é concebível.","c09"),
 S("Dizer que o costume é o grande guia da vida humana:",["explica como inferimos, sem fornecer demonstração","prova que o futuro repete o passado","nega que as pessoas façam inferências","transforma hábito em relação de ideias"],"Seção V.","c03"),
 S("Uma leitura debatida de Hume pergunta se ele:",["é um cético sobre toda razoabilidade ou redefine o que é crer razoavelmente","aceitava que a indução é demonstrativa","julgava que o costume é uma relação de ideias","pretendia que deixássemos de inferir"],"Controvérsia interpretativa.","c13","CRITICAL_ANALYSIS")])
u4=unit(MOD,4,"Moore e Wittgenstein: o que não se põe em dúvida",2,
["Reconstruir a prova de Moore.","Explicar a imagem das dobradiças.","Comparar as duas respostas ao cético."],
r"""
### Moore

Moore ergue uma mão e depois a outra: «aqui está uma mão, e aqui outra»; logo, existem coisas exteriores. Sustenta que as premissas são **conhecidas**, ainda que não possa demonstrá-las, e que a conclusão se segue.

### Wittgenstein

Em *Da certeza*, sugere que dizer «sei que isto é uma mão» é estranho: certas proposições funcionam como **dobradiças** sobre as quais giram a dúvida e a investigação. Duvidar de tudo não seria sequer duvidar.

### Comparar

Moore responde ao cético afirmando conhecimento; Wittgenstein desloca a questão: essas certezas não são objeto de justificação. A interpretação das dobradiças é muito debatida.
""",
[("prova-moore","Prova de Moore","Do conhecimento de coisas particulares à existência do mundo exterior."),
 ("dobradicas","Proposições-dobradiça","Certezas que estão na base do jogo de duvidar e justificar.")],
"- Para conferir se um documento é falso, preciso não duvidar, no mesmo ato, de que sei ler.",
["A prova de Moore é circular?","Uma certeza sem justificação é arbitrária?"],
["ref.moore.proof.final","ref.wittgenstein.certeza.dobradicas"],[],"ref.sep.ceticismo.sel",
[("Qual é a prova de Moore?","Há duas mãos; logo há coisas exteriores."),("O que é uma dobradiça?","Uma certeza sobre a qual giram as dúvidas.")],
"Leia a parte final da conferência de Moore e os parágrafos indicados de Da certeza.",
("COMPARISON","Comparar duas respostas ao cético","- Compare Moore e Wittgenstein quanto ao estatuto de «aqui está uma mão».",["c07","c09"]),
[S("Moore sustenta que as premissas da sua prova:",["são conhecidas, mesmo sem demonstração","são hipóteses duvidosas","foram demonstradas pela física","não implicam a conclusão"],"Final da conferência.","c09","INTERPRETATION"),
 S("A imagem das dobradiças indica que:",["a dúvida só faz sentido apoiada em certezas que não põe em questão ali","toda crença deve ser demonstrada antes de agir","nada pode ser dito sobre mãos","a lógica é falsa"],"§§ 341–343.","c04"),
 V("Para Wittgenstein, é possível duvidar de tudo ao mesmo tempo sem perder o sentido da dúvida.",False,"A dúvida supõe certeza.","c05","CRITICAL_ANALYSIS"),
 D("TEXT_INTERPRETATION","Explique a estratégia de Moore e a de Wittgenstein e diga qual responde melhor ao argumento cético, considerando uma objeção.",
   ["Expõe a prova de Moore.","Expõe a ideia das dobradiças com cautela interpretativa.","Relaciona ambas ao argumento cético.","Considera uma objeção."],"rub.interpretacao",["c09","c07"])])
module(2,"Ceticismo antigo e moderno","Pirronismo, dúvida cartesiana, indução e as respostas de Moore e Wittgenstein.",[u1,u2,u3,u4])
