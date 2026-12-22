from f13_common import *
MOD="f13.m05"
u1=unit(MOD,1,"Realismo e empirismo construtivo",2,
["Formular o argumento do milagre.","Explicar o empirismo construtivo.","Avaliar a distinção observável e inobservável."],
r"""### A disputa

O **realismo científico** sustenta, em linhas gerais, que teorias bem-sucedidas são aproximadamente verdadeiras, inclusive no que dizem sobre entidades inobserváveis. O antirrealismo nega que o êxito autorize tanto.

### O milagre

Um argumento associado a Putnam diz que o realismo é a única filosofia que não faz do êxito da ciência um milagre. É uma inferência à melhor explicação aplicada à própria ciência.

### Van Fraassen

Em *A imagem científica* (1980), van Fraassen propõe o **empirismo construtivo**: a ciência visa teorias **empiricamente adequadas**, isto é, verdadeiras quanto ao que é observável; aceitar uma teoria envolve crer nisso, não em tudo o que ela afirma. Ao argumento do milagre responde com uma analogia darwiniana: teorias que sobrevivem são as que foram bem-sucedidas, sem que isso exija que sejam verdadeiras.

### O ponto difícil

A fronteira entre observável e inobservável é contestada: o que se vê ao microscópio conta? O autor responde que a observabilidade é relativa a nós enquanto organismos, e a objeção é que a escolha dessa medida precisa de razões.""",
[("realismo","Realismo científico","Tese de que o êxito das teorias indica verdade aproximada."),
 ("adequacao","Adequação empírica","Verdade quanto ao que é observável.")],
"Um modelo prevê bem sem que se saiba se suas partes internas existem.",
["O êxito exige verdade?","Onde termina o observável?"],
["ref.vanfraassen.image.cap2","ref.putnam.mathematics.cap4"],[],"ref.sep.d-realismo.sel",
[("O que afirma o argumento do milagre?","Que o êxito seria milagre sem verdade aproximada."),("O que é adequação empírica?","Verdade sobre o observável.")],
"Leia o capítulo 2 de van Fraassen e o trecho de Putnam sobre o êxito da ciência.",
("DEBATE","O êxito é um milagre?","- Defenda o argumento e sua crítica com as melhores razões.\n- Diga o que decidiria a questão para você.",["c09","c10"]),
[S("O argumento do milagre sustenta que:",["sem verdade aproximada, o êxito científico seria inexplicável","toda teoria antiga era verdadeira","a ciência não precisa de explicações","o observável é ilusório"],"Inferência à melhor explicação.","c04","INTERPRETATION"),
 S("Aceitar uma teoria, para van Fraassen, envolve crer que ela é:",["empiricamente adequada","verdadeira em todos os aspectos","falsa mas útil","certa por demonstração"],"Empirismo construtivo.","c04","KNOWLEDGE"),
 V("A réplica darwiniana dispensa que teorias bem-sucedidas sejam verdadeiras.",True,"Seleção de teorias.","c10","ARGUMENTATION"),
 V("Para o empirismo construtivo, as afirmações sobre inobserváveis não têm valor de verdade.",False,"Têm; aceitar a teoria não exige crer nelas.","c09","INTERPRETATION"),
 S("A principal dificuldade da distinção observável e inobservável é:",["justificar a escolha da medida de observação","a inexistência de instrumentos","o fato de ninguém observar nada","a falta de teorias físicas"],"Fronteira contestada.","c10","CRITICAL_ANALYSIS"),
 D("ARGUMENT_CONSTRUCTION","O êxito da ciência apoia o realismo? Argumente.",["Reconstrói o argumento.","Expõe a réplica.","Tese.","Limite."],"rub.argumento",["c09","c10"])],mins=(180,90))
u2=unit(MOD,2,"Contra o realismo convergente e o realismo das entidades",3,
["Reconstruir a indução pessimista de Laudan.","Explicar o realismo de entidades de Hacking.","Escrever um ensaio sobre realismo."],
r"""### A indução pessimista

Laudan, em *Uma refutação do realismo convergente* (1981), examina teorias do passado que foram bem-sucedidas e cujos termos centrais, como o éter luminífero, não se referiam a nada, segundo a ciência posterior. Se o êxito coexistiu com falsidade profunda, não é seguro inferir verdade do êxito.

### Respostas

Realistas respondem de modo seletivo: apenas as **partes** da teoria que contribuem para o êxito sobrevivem nas sucessoras; a tarefa é então identificá-las sem usar a teoria posterior como juiz.

### Hacking

Em *Representar e intervir* (1983), Hacking desloca a atenção da teoria para a experimentação. Quando manipulamos entidades como elétrons para produzir outros efeitos, temos razões para crer nelas, mesmo com dúvidas sobre as teorias. A fórmula «se você pode borrifá-los, são reais» resume o ponto.

### Limites

Críticos dizem que manipular exige alguma teoria sobre o que se manipula, e que o critério não se aplica à cosmologia, em que não intervimos. A posição não dispensa a crítica do que se infere da manipulação.""",
[("pessimista","Indução pessimista","Argumento, da história das teorias, contra inferir verdade do êxito."),
 ("entidades","Realismo de entidades","Crença justificada em entidades que se manipulam.")],
"Uma teoria errada sobre a natureza da luz ainda fez previsões notáveis.",
["O passado dos erros prevê erros atuais?","Manipular é conhecer?"],
["ref.laudan.confutation.integral","ref.hacking.representing.exp"],["ref.vanfraassen.image.cap2"],"ref.sep.d-realismo.sel",
[("Qual é o argumento de Laudan?","Êxito passado com termos sem referência."),("Que razão Hacking dá para crer em elétrons?","Podemos manipulá-los.")],
"Leia o artigo de Laudan e, de Hacking, o capítulo 16 e o que dele precisar na parte B.",
("ESSAY","Ensaio sobre realismo","- Releia van Fraassen, Laudan e Hacking.\n- Escreva um ensaio de 1.000 a 1.500 palavras defendendo uma posição sobre o realismo, com localizadores, objeção e resposta.",["c14","c09"]),
[S("A indução pessimista parte de:",["teorias bem-sucedidas cujos termos centrais não referiam","teorias que nunca tiveram êxito algum","experimentos sem teoria","definições matemáticas"],"Argumento de Laudan.","c04","INTERPRETATION"),
 S("A resposta realista seletiva sustenta que:",["as partes responsáveis pelo êxito sobrevivem","toda teoria antiga era verdadeira","o êxito é irrelevante","só as partes não testadas sobrevivem"],"Realismo seletivo.","c10","ARGUMENTATION"),
 V("Para Hacking, manipular uma entidade dá razão para crer nela.",True,"Intervenção.","c04","KNOWLEDGE"),
 V("O realismo de entidades exige crer em todas as teorias sobre a entidade manipulada.",False,"Pode haver dúvida teórica.","c09","INTERPRETATION"),
 S("Uma limitação apontada é que o critério de manipulação:",["não alcança domínios em que não se intervém","vale apenas para a matemática","nega a existência de elétrons","dispensa experimentos"],"Cosmologia.","c10","CRITICAL_ANALYSIS"),
 D("ESSAY","Ensaio (1.000 a 1.500 palavras): o êxito da ciência justifica o realismo? Reconstrua o argumento do milagre e a objeção de Laudan com localizador, defenda uma tese, apresente a melhor objeção e responda.",["Reconstrói o argumento do milagre com localizador.","Reconstrói a indução pessimista.","Declara tese e critério.","Melhor objeção.","Resposta e limite."],"rub.ensaio-geral",["c14","c09"])],mins=(210,180))
module(5,"Realismo e antirrealismo científicos","Milagre, adequação empírica, indução pessimista e entidades.",[u1,u2])
