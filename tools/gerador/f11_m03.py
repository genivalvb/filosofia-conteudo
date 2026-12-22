from f11_common import *
MOD="f11.m03"
u1=unit(MOD,1,"Liberalismo: Mill e Berlin",2,
["Enunciar o princípio do dano.","Distinguir liberdade negativa e positiva.","Avaliar os limites."],
r"""
### O princípio do dano

No capítulo 1 de *Sobre a liberdade*, Mill defende que o poder só pode ser exercido contra a vontade de um membro da comunidade civilizada para **evitar dano a outros**; o bem próprio não basta. Mill restringe o princípio a adultos e, em passagem muito criticada, a povos que ele considera «maduros», justificando o despotismo sobre os demais, desde que o fim seja o aperfeiçoamento deles e os meios o alcancem.

### Berlin

Em *Dois conceitos de liberdade*, Berlin distingue a liberdade **negativa** (ausência de interferência) da **positiva** (ser senhor de si). Teme que a segunda autorize coerção em nome de um eu verdadeiro. Há quem responda, como Charles Taylor (1979), que a liberdade envolve a capacidade de realizar fins próprios, e não só a falta de obstáculos, e que o risco de abuso não refuta a ideia.
""",
[("principio-dano","Princípio do dano","Só o dano a outros justifica coerção."),
 ("liberdade-negativa","Liberdade negativa","Ausência de interferência alheia.")],
"- Alguém pratica um esporte arriscado sozinho: para Mill, o risco próprio não autoriza proibir.",
["O que conta como dano?","A liberdade positiva leva à tirania?"],
["ref.mill.liberty.1","ref.berlin.concepts.integral"],["ref.rousseau.contrato.1-2"],"ref.sep.liberalismo.sel",
[("Princípio do dano?","Coerção só para evitar dano a outros."),("Liberdade negativa?","Ausência de interferência.")],
"Leia o capítulo 1 de Sobre a liberdade e a conferência de Berlin.",
("DEBATE","Aplicar o princípio","- Escolha um caso de risco a si mesmo e defenda as duas posições.",["c13","c12"]),
[S("O princípio do dano permite coagir um adulto:",["para evitar dano a outros","para seu próprio bem moral","quando a maioria desaprova","se o costume o proíbe"],"O bem do próprio agente não basta.","c04","KNOWLEDGE"),
 S("Berlin distingue a liberdade negativa como:",["ausência de interferência","participação em assembleia","domínio dos desejos","posse de bens"],"É a pergunta sobre quanto o outro me deixa agir.","c04","KNOWLEDGE"),
 S("O temor de Berlin quanto à liberdade positiva é que:",["ela autorize coerção em nome de um eu verdadeiro","ela proíba qualquer lei","ela negue que existam pessoas","ela seja idêntica à negativa"],"Alguém pode impor o que o «eu superior» quereria.","c13","CRITICAL_ANALYSIS"),
 V("Mill aplica o princípio do dano sem nenhuma exceção a todos os povos.",False,"Ele exclui os povos que julga não maduros, o que é criticado.","c13","CRITICAL_ANALYSIS"),
 S("A dificuldade central do princípio é:",["determinar o que conta como dano","saber se há governos","definir o que é uma palavra","provar que há liberdade"],"Ofensas, externalidades e riscos disputam o conceito.","c05","ARGUMENTATION"),
 D("ARGUMENT_CONSTRUCTION","O princípio do dano justifica proibir algum risco a si mesmo? Argumente.",["Princípio.","Caso.","Objeção."],"rub.argumento",["c08","c12"])])
u2=unit(MOD,2,"Burke: prudência e herança",2,
["Apresentar a crítica à revolução.","Explicar o papel dos preconceitos e costumes.","Avaliar a posição."],
r"""
### A crítica

Nas *Reflexões sobre a Revolução em França* (1790), Burke critica a reconstrução do Estado a partir de **princípios abstratos**. Direitos e liberdades são herdados e amadurecem no tempo; a sociedade é uma parceria entre mortos, vivos e os que hão de nascer.

### Prudência

Reformar é preferível a destruir: as instituições guardam um saber que nenhum indivíduo tem. Burke, um whig, passou a ser lido depois como referência do conservadorismo.

### Debate

Seu contemporâneo Thomas Paine e Mary Wollstonecraft responderam. A objeção clássica é que o que se herda também inclui injustiças.
""",
[("prudencia","Prudência","Juízo ligado às circunstâncias e à experiência."),
 ("tradicao","Herança política","Direitos como patrimônio recebido.")],
"- Um bairro que funciona por acordos informais pode piorar se um projeto «racional» os apaga.",
["O costume tem valor de evidência?","Como distinguir herança de privilégio?"],
["ref.burke.reflections.sel"],["ref.wollstonecraft.rights-of-men.sel"],"ref.sep.conservadorismo.sel",
[("Que recusa Burke?","Reconstruir o Estado sobre abstrações."),("A sociedade é parceria entre quem?","Mortos, vivos e futuros.")],
"Leia os trechos indicados das Reflexões.",
("REFLECTION","Testar a prudência","- Pense numa reforma e diga o que o critério de Burke pediria e o que deixaria sem resposta.",["c08","c13"]),
[S("Burke critica sobretudo:",["a reconstrução do Estado a partir de abstrações","qualquer mudança em qualquer lei","a existência do Parlamento","toda forma de propriedade"],"Ele admite reformar, não recomeçar do zero.","c04","INTERPRETATION"),
 S("A sociedade, para Burke, é parceria entre:",["mortos, vivos e os que nascerão","indivíduos que hoje votam","o rei e os ministros","os ricos e os pobres"],"A continuidade é parte do argumento.","c04","KNOWLEDGE"),
 S("A razão para preferir a reforma é que:",["as instituições guardam saber acumulado","o futuro é sempre pior que o passado","não há erro em instituições antigas","a razão individual é impossível"],"Há conhecimento disperso nos costumes.","c05","ARGUMENTATION"),
 V("Burke foi contestado por contemporâneos, entre eles Wollstonecraft.",True,"A resposta dela é uma das primeiras.","c02","KNOWLEDGE"),
 S("Uma objeção à prudência é que:",["a herança pode incluir injustiças","não existem tradições","a experiência nunca ensina","a revolução não pode acontecer"],"Conservar também conserva males.","c13","CRITICAL_ANALYSIS"),
 D("ARGUMENT_CONSTRUCTION","Quando o costume é razão para conservar? Argumente.",["Critério.","Exemplo.","Objeção."],"rub.argumento",["c08","c13"])])
u3=unit(MOD,3,"Socialismo: Marx",2,
["Apresentar a luta de classes no Manifesto.","Explicar os princípios de distribuição de Gotha.","Avaliar objeções."],
r"""
### Manifesto

Marx e Engels (1848) descrevem a história das sociedades como história de **lutas de classes** e veem no capitalismo uma força que transforma o mundo e gera quem o supere.

### Gotha

Na *Crítica do programa de Gotha*, Marx distingue uma fase em que se distribui segundo o trabalho e uma superior: **de cada um segundo suas capacidades, a cada um segundo suas necessidades**.

### Debate

Há leitores que veem em Marx uma teoria normativa da justiça e outros que negam; a experiência dos regimes do século XX é tema de controvérsia sobre o que se segue dos textos.

Críticos, como Mises e Hayek em relação ao planejamento, objetam que sem preços falta informação para alocar recursos, e outros temem o enfraquecimento de incentivos; defensores respondem que a fórmula supõe abundância e outra relação com o trabalho, e há socialismos que mantêm mercados.
""",
[("classe","Classe","Posição definida pela relação com os meios de produção."),
 ("necessidades","Princípio das necessidades","Distribuição segundo o que cada um precisa.")],
"- Dois trabalhadores com famílias de tamanhos diferentes recebem salário igual: o critério de necessidades pergunta outra coisa.",
["Distribuir segundo trabalho é justo?","O que seria necessidade?"],
["ref.marx.manifesto.1-2","ref.marx.gotha.1"],["ref.rousseau.desigualdade.1-2"],"ref.sep.socialismo.sel",
[("Fórmula de Gotha?","A cada um segundo suas necessidades, na fase superior."),("Fio do Manifesto?","Luta de classes.")],
"Leia as seções I e II do Manifesto e a parte I da Crítica de Gotha.",
("COMPARISON","Comparar critérios","- Compare distribuição por trabalho e por necessidade num caso concreto.",["c07","c08"]),
[S("O Manifesto descreve a história como:",["história de lutas de classes","progresso contínuo da virtude","sucessão de reis e dinastias","obra de grandes indivíduos"],"É a tese de abertura da primeira seção.","c04","KNOWLEDGE"),
 S("Na fase superior descrita em Gotha, distribui-se segundo:",["as necessidades","o nascimento","o mérito militar","a propriedade herdada"],"«A cada um segundo suas necessidades».","c04","KNOWLEDGE"),
 S("Na fase inicial, a distribuição segue:",["a contribuição de trabalho","a vontade do governante","o sorteio entre cidadãos","o preço de mercado livre"],"Marx considera esse critério ainda desigual.","c04","INTERPRETATION"),
 V("É consenso entre intérpretes que Marx tem uma teoria normativa da justiça.",False,"Há disputa sobre isso.","c13","CRITICAL_ANALYSIS"),
 S("Uma objeção ao princípio das necessidades é:",["como determinar necessidades sem arbitrariedade","não existem pessoas com necessidades","o trabalho não produz nada","só há um tipo de bem"],"Sem critério, a distribuição fica indeterminada.","c13","CRITICAL_ANALYSIS"),
 D("ARGUMENT_CONSTRUCTION","Qual critério de distribuição é mais defensável? Justifique e responda a uma objeção.",["Critérios.","Escolha.","Objeção."],"rub.argumento",["c08","c12"])])
u4=unit(MOD,4,"Republicanismo: Pettit",3,
["Explicar a liberdade como não dominação.","Distinguir da não interferência.","Avaliar implicações."],
r"""
### A ideia

Pettit (1997) propõe entender a liberdade como **não dominação**: não estar sujeito à capacidade de alguém interferir arbitrariamente.

### Diferença

Um escravo com senhor bondoso pode não sofrer interferência, mas continua dominado. E uma lei que interfere pode não dominar se for controlada pelos afetados.

### Debate

Críticos perguntam se isso é distinto da liberdade negativa bem entendida ou se cria exigências muito fortes ao Estado.
""",
[("nao-dominacao","Não dominação","Ausência de capacidade arbitrária de interferência."),
 ("arbitrariedade","Interferência arbitrária","Sem controle pelos interesses e ideias dos afetados.")],
"- Um empregado que só não é demitido porque o chefe está de bom humor está dominado, mesmo trabalhando em paz.",
["Toda dependência é dominação?","Que controles evitam a arbitrariedade?"],
["ref.pettit.republicanism.1-2"],["ref.berlin.concepts.integral"],"ref.sep.republicanismo.sel",
[("Que é não dominação?","Não estar sujeito a interferência arbitrária possível."),("Exemplo do senhor bondoso?","Sem interferência, mas dominado.")],
"Leia os capítulos 1 e 2 de Republicanismo.",
("LOGIC_EXERCISE","Construir um contraexemplo","- Crie um caso de dominação sem interferência e um de interferência sem dominação.",["c05","c13"]),
[S("O caso do senhor bondoso mostra:",["dominação sem interferência","liberdade total","interferência sem poder","ausência de relação social"],"A sujeição está na capacidade, não no ato.","c05","ARGUMENTATION"),
 S("Uma lei pode interferir sem dominar quando:",["é controlada pelos afetados","é secreta e imprevisível","depende só do humor do chefe","não pode ser contestada"],"A arbitrariedade é o critério.","c04","INTERPRETATION"),
 S("A liberdade republicana difere da liberdade negativa de Berlin por:",["olhar para a capacidade de interferir, não só o ato","negar que haja leis","recusar o conceito de cidadão","ignorar relações de poder"],"O foco muda do que acontece para o que pode acontecer.","c07","ARGUMENTATION"),
 V("Há críticos que perguntam se a não dominação se distingue da liberdade negativa bem entendida.",True,"É um ponto de debate.","c13","CRITICAL_ANALYSIS"),
 S("Uma implicação exigente do ideal é que:",["o Estado deve limitar poderes privados arbitrários","o Estado deve abolir toda regra","ninguém pode ter empregado","a lei não pode existir"],"A dominação privada também conta.","c08","CRITICAL_ANALYSIS"),
 D("ARGUMENT_CONSTRUCTION","A não dominação é melhor conceito de liberdade que a não interferência? Argumente.",["Distinção.","Tese.","Objeção."],"rub.argumento",["c08","c12"])])
module(3,"Liberalismo, conservadorismo, socialismo e republicanismo","Quatro respostas sobre liberdade, herança, distribuição e dominação.",[u1,u2,u3,u4])
