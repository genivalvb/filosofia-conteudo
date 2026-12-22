from f13_common import *
MOD="f13.m01"
u1=unit(MOD,1,"Hume e o problema da indução",2,
["Formular o problema da indução.","Distinguir relações de ideias e questões de fato.","Avaliar a resposta pelo hábito."],
r"""### A pergunta

Que razão temos para esperar que o futuro se pareça com o passado? Na *Investigação sobre o entendimento humano*, Hume distingue **relações de ideias**, cujo contrário implica contradição, e **questões de fato**, cujo contrário é concebível sem contradição. O que dizemos sobre o que ainda não observamos pertence ao segundo grupo.

### O dilema

As inferências da experiência não podem ser demonstrativas: é concebível que o pão que nutriu ontem não nutra amanhã. Tampouco podem ser justificadas por um raciocínio provável, pois todo raciocínio provável já supõe que o futuro se conforma ao passado, e usá-lo para provar essa suposição seria circular.

### O que Hume propõe

A inferência, segundo ele, procede do **costume** ou hábito: depois de ver repetidamente uma conjunção, a mente passa a esperar o segundo termo. O hábito explica a expectativa, mas não é uma prova.

### Alcance

Há discordância sobre o resultado. Uma leitura o apresenta como ceticismo sobre a indução; outra, como descrição naturalista do funcionamento da mente, que não pretende recomendar que abandonemos as previsões. A distinção entre explicar uma crença e justificá-la é o fio para avaliar ambas.

### Por que importa

As ciências generalizam a partir de casos observados. Se o problema não tem solução, a pergunta passa a ser o que mais, além da prova, pode tornar razoável confiar nelas.""",
[("questao-de-fato","Questão de fato","Afirmação cujo contrário é concebível sem contradição."),
 ("habito","Costume","Disposição a esperar o que acompanhou repetidamente o observado.")],
"Mil cisnes brancos não garantem, por dedução, que o próximo seja branco.",
["O hábito pode justificar algo?","O que muda se o problema não se resolve?"],
["ref.hume.investigacao.4-5"],[],"ref.sep.d-inducao.sel",
[("Por que o raciocínio provável não resolve?","Porque supõe o que se quer provar."),("O que Hume põe no lugar?","O costume.")],
"Leia as seções 4 e 5 da Investigação.",
("LOGIC_EXERCISE","O dilema em premissas","- Reconstrua o argumento do dilema em premissas numeradas.\n- Marque qual premissa você contestaria.",["c09","c04"]),
[S("Uma questão de fato é aquela cujo contrário:",["pode ser concebido sem contradição","implica contradição lógica","não pode sequer ser pensado","é sempre falso na experiência"],"Distinção com relações de ideias.","c04","KNOWLEDGE"),
 S("Usar o raciocínio provável para justificar a indução é inadequado porque:",["ele pressupõe a regularidade que se quer provar","ele não usa nenhuma premissa da experiência","ele é demonstrativo demais para os fatos","ele só se aplica a relações de ideias"],"Circularidade.","c10","ARGUMENTATION"),
 V("Para Hume, o costume explica a expectativa sem constituir uma demonstração.",True,"Explicar não é demonstrar.","c09","INTERPRETATION"),
 V("O fracasso de uma previsão seria, para Hume, uma contradição lógica.",False,"O contrário de uma questão de fato é concebível.","c04","KNOWLEDGE"),
 S("A disputa sobre a leitura de Hume opõe:",["ceticismo sobre a indução e descrição naturalista","empirismo e negação de toda experiência","teísmo e ateísmo sobre milagres","lógica silogística e lógica modal"],"É a controvérsia do texto.","c09","CRITICAL_ANALYSIS"),
 D("ARGUMENT_CONSTRUCTION","O hábito pode justificar previsões? Argumente.",["Reconstrói o dilema.","Distingue explicar de justificar.","Defende uma tese com argumento.","Responde a uma objeção."],"rub.argumento",["c09","c10"])],mins=(180,90))
u2=unit(MOD,2,"Respostas ao problema da indução",3,
["Explicar a resposta pragmática de Reichenbach.","Explicar a dissolução proposta por Strawson.","Comparar as duas estratégias."],
r"""### Duas estratégias

Depois de Hume, algumas respostas tentam justificar a indução de outro modo, outras negam que o pedido de justificação faça sentido.

### A justificação pragmática

Reichenbach, em *Experiência e previsão* (1938), não promete que a natureza seja uniforme. Argumenta que, **se** há um método capaz de encontrar a frequência limite dos acontecimentos, a indução o encontrará, por correções sucessivas. É uma aposta condicional: não há o que perder ao adotá-la. A objeção mais conhecida é que muitas outras regras, que diferem da indução simples no curto prazo, também convergem no limite; o argumento não escolhe entre elas.

### A dissolução

Strawson, em *Introdução à teoria lógica* (1952), sustenta que perguntar se a indução é razoável é como perguntar se a lei é legal. Proporcionar a confiança à evidência indutiva é parte do que **significa** ser razoável. Críticos respondem que isso descreve nosso vocabulário, mas não mostra que as regras sejam bem-sucedidas.

### Comparação

A primeira estratégia busca uma razão instrumental a favor da regra; a segunda contesta a forma da pergunta. Ambas deixam um resíduo que o estudante deve identificar, sem presumir que uma delas já venceu o debate.""",
[("pragmatica","Justificação pragmática","Argumento de que, se algum método funciona, a indução funciona."),
 ("dissolucao","Dissolução","Tese de que o pedido de justificação geral é mal formulado.")],
"Um pescador sem saber se há peixes lança a rede porque, se houver, só assim os apanhará.",
["Uma aposta pode justificar uma regra?","Razoável é sinônimo de bem-sucedido?"],
["ref.reichenbach.experience.inducao","ref.strawson.logical-theory.cap9"],["ref.hume.investigacao.4-5"],"ref.sep.d-inducao.sel",
[("Qual é a aposta de Reichenbach?","Se algum método encontra o limite, a indução encontra."),("Qual é a tese de Strawson?","Confiar na indução é parte de ser razoável.")],
"Leia o capítulo 9, parte II, de Strawson e as seções sobre indução de Reichenbach.",
("COMPARISON","Aposta e dissolução","- Compare as duas respostas quanto ao que prometem.\n- Aponte o resíduo de cada uma, com localizador.",["c09","c10"]),
[S("A justificação de Reichenbach é:",["condicional ao êxito de algum método","uma prova de que a natureza é uniforme","uma demonstração a priori da indução","uma rejeição de qualquer previsão"],"É uma aposta.","c04","KNOWLEDGE"),
 S("Uma objeção à aposta pragmática é que:",["outras regras também convergem no limite","ela exige uma prova de uniformidade","ela recusa o cálculo de frequências","ela pressupõe a existência de milagres"],"Ela não seleciona a regra.","c10","CRITICAL_ANALYSIS"),
 V("Strawson sustenta que a pergunta sobre a razoabilidade geral da indução é mal posta.",True,"Comparação com a legalidade da lei.","c09","INTERPRETATION"),
 V("Para Reichenbach, a aposta garante que a natureza é uniforme.",False,"Nada garante a uniformidade.","c04","ARGUMENTATION"),
 S("A crítica à dissolução pergunta:",["se o uso da palavra razoável garante o sucesso das regras","se a palavra razoável existe em inglês","se a lei pode ser declarada ilegal","se Hume escreveu sobre probabilidade"],"Descrever não é garantir.","c10","ARGUMENTATION"),
 D("AUTHOR_COMPARISON","Compare Reichenbach e Strawson sobre o que seria justificar a indução.",["Pergunta comum.","Fidelidade a cada autor.","Critério.","Limite da comparação."],"rub.comparacao",["c09","c10"])],mins=(180,90))
module(1,"O problema da indução","De Hume às respostas do século XX.",[u1,u2])
