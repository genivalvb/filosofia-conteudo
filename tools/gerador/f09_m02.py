from f09_common import *
MOD="f09.m02"
u1=unit(MOD,1,"Universais: a pergunta de Porfírio e Boécio",2,
["Formular o problema dos universais.","Distinguir as três perguntas de Porfírio.","Explicar a solução de Boécio em linhas gerais."],
r"""
### O problema

Várias coisas são vermelhas. O que há de comum entre elas: uma coisa única (o universal) presente em muitas, um conceito na mente, ou só uma palavra?

### Porfírio e Boécio

Na introdução às *Categorias*, Porfírio deixa sem resposta três perguntas sobre gêneros e espécies: se existem por si ou só no pensamento; se, existindo, são corpóreos ou incorpóreos; e se estão separados das coisas sensíveis ou nelas. O comentário de Boécio propõe que o intelecto pode considerar separadamente o que existe nas coisas de modo inseparável.

Boécio avisa que expõe a solução aristotélica por comentar um texto ligado a Aristóteles, sem com isso decidir a favor dela contra a de Platão.

### Três famílias

- **Realismo**: há universais reais.
- **Conceitualismo**: o universal é um conceito.
- **Nominalismo**: só há particulares, e o geral está nos nomes ou nas semelhanças.
""",
[("universal","Universal","O que se predica de muitos."),
 ("abstracao","Abstração","Considerar separadamente o que existe junto.")],
"- Duas maçãs vermelhas: há uma vermelhidão em ambas, ou duas vermelhidões semelhantes?",
["A semelhança precisa de um universal para ser explicada?","O que Porfírio ganha ao não responder?"],
["ref.boecio.isagoge.1-10"],["ref.aristoteles.categorias.5"],"ref.sep.universais.sel",
[("O que é um universal?","O que se predica de muitos."),("Três respostas clássicas?","Realismo, conceitualismo e nominalismo.")],
"Leia o trecho do comentário de Boécio à Isagoge sobre as três perguntas.",
("SUMMARY","Mapear posições","- Escreva as três perguntas e a resposta de Boécio.\n- Dê um argumento a favor e um contra cada família.",["c04","c02"]),
[S("O problema dos universais pergunta:",["o que há de comum entre coisas do mesmo tipo","se o mundo sensível existe fora da mente","se o tempo passa do mesmo modo em toda parte","quantas categorias há nas línguas naturais"],"Trata do estatuto do que se predica de muitos."),
 S("Uma das perguntas que Porfírio deixa em aberto é se gêneros e espécies:",["existem por si ou só no pensamento","são mais numerosos que os indivíduos","foram criados por uma inteligência divina","mudam com o tempo como as coisas"],"Porfírio declara que não responderá ali.","c03","INTERPRETATION"),
 S("Para o nominalista, em sentido amplo, existem:",["apenas particulares","universais separados das coisas","ideias em um intelecto divino","só conceitos sem referência"],"O geral vem dos nomes ou das semelhanças.","c04","KNOWLEDGE"),
 V("Boécio propõe que o intelecto pode considerar separadamente o que existe junto nas coisas.",True,"A abstração permite pensar o comum sem separá-lo de fato.","c04","ARGUMENTATION"),
 S("Dizer que duas maçãs são «semelhantes em cor» levanta a questão:",["o que torna verdadeira essa semelhança","quantas cores uma maçã pode ter","se as cores são objetos físicos duros","se a semelhança é sempre uma ilusão"],"A semelhança pede uma explicação, que as teorias disputam.","c13","CRITICAL_ANALYSIS"),
 D("ARGUMENT_CONSTRUCTION","Qual das três famílias explica melhor a semelhança de cor? Justifique e responda a uma objeção.",["Posição escolhida.","Razão ligada ao exemplo.","Objeção respondida."],"rub.argumento",["c08","c13"])])
u2=unit(MOD,2,"Ockham: o universal como sinal",2,
["Explicar a tese de que o universal é um sinal.","Distinguir sinal mental e palavra falada.","Avaliar a economia como argumento."],
r"""
### A tese

Para Guilherme de Ockham, fora da mente só existem coisas **singulares**. O universal é um **sinal** que pode ser predicado de muitos: antes de tudo um conceito mental, secundariamente a palavra falada ou escrita que o expressa.

Ockham é geralmente classificado como nominalista; por situar o universal no conceito, também se fala em conceitualismo.

### Por que não um universal nas coisas

Se uma mesma natureza estivesse inteira em muitos indivíduos, destruir um deles destruiria o que está nos outros, ou a natureza teria de ser numericamente múltipla. Ockham conclui que não há tal entidade.

### Economia

A regra de não multiplicar entidades sem necessidade é frequentemente chamada «navalha de Ockham». A formulação popular com essas palavras não aparece literalmente nos textos dele.

### Objeção

Se não há natureza comum, o que justifica que o conceito se aplique a estes indivíduos e não a outros?
""",
[("sinal","Sinal (signum)","O que representa e pode ocupar o lugar de coisas numa proposição."),
 ("navalha","Navalha","Regra de não multiplicar entidades sem necessidade.")],
"- O conceito «cavalo» se predica de muitos cavalos sem que haja um cavalo-em-geral.",
["Basta a semelhança dos indivíduos para fundar o conceito?","Quando uma entidade a mais é necessária?"],
["ref.ockham.summa.1-14"],["ref.ockham.summa.1-63","ref.boecio.isagoge.1-10"],"ref.sep.universais.sel",
[("Onde há universais, para Ockham?","Só na mente e nos sinais."),("Que é um universal?","Um sinal predicável de muitos.")],
"Leia os capítulos 14 e 15 da primeira parte da Suma de lógica.",
("LOGIC_EXERCISE","Reconstruir a redução ao absurdo","- Formule o argumento contra o universal nas coisas como redução ao absurdo.",["c05","c08"]),
[S("Para Ockham, o universal é:",["um sinal predicável de muitos","uma coisa singular separada do mundo","a matéria comum de todos os indivíduos","uma ideia eterna fora de qualquer mente"],"O universal está no nível dos sinais."),
 S("A navalha recomenda:",["não postular entidades sem necessidade","preferir sempre a teoria mais antiga","negar tudo o que não é observável","aceitar só argumentos com duas premissas"],"É uma regra de economia, não prova de inexistência.","c04","ARGUMENTATION"),
 S("Ockham recusa o universal nas coisas argumentando que:",["ele teria de ser uno e múltiplo ao mesmo tempo","nenhuma coisa é semelhante a qualquer outra","a mente não consegue formar conceitos gerais","as palavras não significam coisa alguma"],"A natureza única em muitos gera contradição.","c05","ARGUMENTATION"),
 V("A fórmula popular «não multiplique entidades além da necessidade» não está literalmente, com essas palavras, nos textos de Ockham.",True,"A formulação é tradição posterior, embora a ideia esteja presente.","c03","INTERPRETATION"),
 S("A objeção mais forte ao conceitualismo desse tipo é:",["o que justifica que o conceito se aplique a certos indivíduos","por que há mais de uma língua no mundo","por que os sinais falados duram pouco","se os indivíduos podem ser numerados"],"Sem natureza comum, o critério de aplicação fica a explicar.","c13","CRITICAL_ANALYSIS"),
 D("ARGUMENT_CONSTRUCTION","Explique o que a economia teórica pode e o que não pode provar contra os universais.",["Distinção entre economia e prova.","Exemplo.","Limite declarado."],"rub.argumento",["c08","c13"])])
u3=unit(MOD,3,"Russell e Armstrong: realismo sobre universais",2,
["Explicar o argumento da relação.","Distinguir universais imanentes e transcendentes.","Comparar com o nominalismo."],
r"""
### Russell

No capítulo 9 de *Os problemas da filosofia*, Russell defende universais como qualidades e **relações**. Se tentarmos explicar a brancura pela semelhança com um particular branco, a própria **semelhança** terá de ser um universal.

### Armstrong

David Armstrong, contemporâneo, propõe um realismo **imanente**: os universais existem só quando instanciados, nas coisas, e quais há é questão que a ciência ajuda a responder, não a gramática.

### O contraste

- Russell admite universais que não estão em nenhum lugar ou tempo.
- Armstrong recusa universais não instanciados.

### Alcance

O realismo explica a semelhança e as leis; o custo é admitir entidades de um tipo especial.
""",
[("realismo-imanente","Realismo imanente","Universais só existem instanciados nas coisas."),
 ("instanciacao","Instanciação","A relação entre um particular e o universal que ele tem.")],
"- «A está ao norte de B» envolve uma relação que não é A, nem B.",
["A semelhança pode ser primitiva sem ser universal?","Um universal nunca instanciado é concebível?"],
["ref.russell.problemas.cap9","ref.armstrong.universals.sel"],[],"ref.sep.universais.sel",
[("Qual é o argumento de Russell?","A semelhança usada para evitar universais é ela mesma um universal."),("Realismo imanente?","Universais só quando instanciados.")],
"Leia o capítulo 9 de Os problemas da filosofia e, em Armstrong, os capítulos iniciais e o que trata do realismo imanente (conferir o sumário da edição).",
("COMPARISON","Comparar realismos","- Compare Russell e Armstrong sobre universais não instanciados.\n- Diga o que cada um ganha.",["c07","c08"]),
[S("O argumento da semelhança de Russell mostra que:",["evitar um universal pode exigir outro","nenhuma coisa se assemelha a outra","todos os universais são qualidades","a semelhança é sempre uma ilusão"],"A semelhança teria de ser um universal.","c05","ARGUMENTATION"),
 S("Segundo o realismo imanente, os universais:",["existem somente quando instanciados","existem apenas na mente de quem pensa","existem separados de todo particular","são nomes sem correlato nas coisas"],"Armstrong recusa universais não instanciados."),
 S("Russell, ao contrário de Armstrong, admite:",["universais fora do espaço e do tempo","que só existem indivíduos concretos","que relações são meras palavras","que a lógica depende da experiência"],"Russell atribui aos universais um modo de ser atemporal.","c03","INTERPRETATION"),
 V("Para Armstrong, a gramática, sozinha, decide quais universais existem.",False,"A investigação empírica ajuda a decidir, e não só a linguagem.","c04","ARGUMENTATION"),
 S("O principal custo do realismo é:",["admitir um tipo especial de entidade","negar que haja coisas semelhantes","não explicar nenhuma relação entre coisas","recusar qualquer contato com a ciência"],"Explica mais, mas com ontologia mais rica.","c13","CRITICAL_ANALYSIS"),
 D("AUTHOR_COMPARISON","Compare Ockham e Russell sobre a semelhança e diga qual explicação é mais econômica e por quê.",["Posições fiéis.","Critério de economia.","Conclusão justificada."],"rub.comparacao",["c07","c08"])])
module(2,"Universais e particulares","O problema do que é comum a muitos: Boécio, Ockham, Russell e Armstrong.",[u1,u2,u3])
