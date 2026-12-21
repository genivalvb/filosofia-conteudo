from f10_common import *
MOD="f10.m01"
u1=unit(MOD,1,"Virtude, hábito e meio-termo",2,
["Distinguir virtude moral de capacidade natural.","Explicar o papel do hábito e da escolha.","Aplicar a noção de meio-termo sem reduzi-la a moderação."],
r"""
### Tornar-se bom

Aristóteles (estudado em F02) sustenta que as virtudes morais não nascem prontas: **adquirem-se pelo hábito**, como quem aprende um instrumento tocando. Fazer atos justos vem antes de ser justo, mas o ato virtuoso só é plenamente tal quando feito por quem sabe o que faz, o escolhe por ele mesmo e o faz de modo firme.

### Meio-termo

A virtude é uma **disposição de escolher** que consiste num meio-termo relativo a nós, determinado pela razão como o determinaria o homem prudente. Coragem fica entre covardia e temeridade.

### O que o meio não é

Não é média aritmética nem «um pouco de cada coisa»: é sentir e agir **quando, em relação a quem e como se deve**. Há ações, como o assassinato, que não admitem meio.
""",
[("habito","Habituação","Aquisição de disposições pela repetição de atos."),
 ("meio-termo","Meio-termo","O adequado às circunstâncias entre excesso e falta, fixado pela razão prática.")],
"- Diante de um perigo, o que é coragem para um salva-vidas treinado pode ser temeridade para quem não sabe nadar.",
["Quem ainda não é justo pode fazer atos justos?","O critério do homem prudente é circular?"],
["ref.aristoteles.etica-nicomaco.2-virtude"],["ref.aristoteles.etica.1-2"],"ref.sep.virtudes.sel",
[("Como se adquirem as virtudes morais?","Pelo hábito."),("O que é o meio-termo?","O adequado, fixado pela razão prática.")],
"Leia, no livro II, os capítulos indicados.",
("LOGIC_EXERCISE","Reconstruir o argumento do hábito","- Escreva premissas e conclusão do argumento de que a virtude não é por natureza.",["c05","c08"]),
[S("Para Aristóteles, a virtude moral:",["adquire-se pelo hábito de agir de certo modo","nasce completa em cada pessoa","é um conhecimento teórico apenas","é um sentimento passageiro"],"Livro II, 1: tornamo-nos justos praticando atos justos.","c08"),
 S("O meio-termo da virtude é:",["relativo a nós e às circunstâncias, fixado pela razão","a média aritmética entre dois extremos","sempre a ação menos intensa","o que a maioria faz"],"Livro II, 6: não é o meio da coisa, mas o relativo a nós.","c08","INTERPRETATION"),
 V("Para Aristóteles, toda ação, inclusive o assassinato, admite um meio virtuoso.",False,"Há ações e paixões cujo nome já implica o mal (II, 6).","c08","INTERPRETATION"),
 S("«Para ser justo é preciso agir justamente; para agir justamente é preciso ser justo.» Aristóteles desfaz o círculo:",["distinguindo fazer um ato justo de fazê-lo como o faz a pessoa justa","negando que existam atos justos","dizendo que a justiça é inata","recusando o hábito"],"II, 4: o ato pode ser justo antes de o agente ter a disposição firme.","c05","ARGUMENTATION")])
u2=unit(MOD,2,"Sabedoria prática e amizade",2,
["Distinguir sabedoria prática de ciência e de técnica.","Explicar a relação entre prudência e virtude.","Distinguir os três tipos de amizade."],
r"""
### Phronesis

A **sabedoria prática** (*phronēsis*) é a disposição de deliberar bem sobre o que é bom para a vida em geral. Não é ciência (o particular e o contingente contam) nem técnica (o fim não é um produto separado da ação). Exige experiência.

### Unidade

Sem prudência, a disposição natural pode errar; sem virtude, a esperteza serve a qualquer fim. Por isso Aristóteles liga as duas.

### Amizade

Há amizades por **utilidade**, por **prazer** e pela **virtude**; só a última quer o bem do amigo por ele mesmo e é estável, embora rara.
""",
[("phronesis","Sabedoria prática","Capacidade de deliberar bem sobre o agir em situações particulares."),
 ("amizade-virtude","Amizade segundo a virtude","Querer o bem do outro por ele mesmo, entre pessoas boas.")],
"- Saber o que é generosidade não diz, sozinho, quanto e a quem dar hoje.",
["É possível ser prudente e mau?","Amizades úteis são falsas amizades?"],
["ref.aristoteles.etica-nicomaco.6-phronesis","ref.aristoteles.etica-nicomaco.8-amizade"],[],"ref.sep.virtudes.sel",
[("O que distingue prudência de ciência?","Trata do particular e do contingente, para agir."),("Quais são os três tipos de amizade?","Utilidade, prazer e virtude.")],
"Leia os capítulos indicados dos livros VI e VIII.",
("COMPARISON","Comparar três amizades","- Compare os três tipos quanto ao que se ama e à duração.",["c08","c07"]),
[S("A sabedoria prática difere da técnica porque:",["o seu fim é o próprio agir bem, não um produto separado","dispensa experiência","trata só de objetos eternos","é igual à esperteza"],"VI, 5: a boa ação é ela mesma o fim.","c08","INTERPRETATION"),
 S("A esperteza sem virtude é insuficiente porque:",["pode alcançar com eficiência fins maus","nunca alcança fim algum","é uma ciência teórica","é involuntária"],"VI, 12: a habilidade é louvável se o alvo é nobre.","c08","ARGUMENTATION"),
 V("Na amizade por utilidade, o amigo é querido por si mesmo.",False,"É querido pelo proveito que traz (VIII, 3).","c08"),
 S("Um jovem pode ser excelente matemático, mas raramente prudente, porque:",["a prudência exige experiência dos particulares","a matemática é inútil","a prudência é inata aos velhos","o jovem não delibera nunca"],"VI, 8: o particular se conhece pela experiência.","c08","ARGUMENTATION")])
u3=unit(MOD,3,"O retorno das virtudes: Anscombe e Hursthouse",2,
["Reconstruir a crítica de Anscombe.","Expor o critério de ação correta de Hursthouse.","Avaliar a objeção de que a ética das virtudes não guia a ação."],
r"""
### Anscombe

Em 1958, Anscombe sustenta que não é proveitoso fazer filosofia moral sem antes dispor de uma **filosofia da psicologia** adequada. Sustenta também que «dever» e «obrigação», no sentido especificamente moral, são resíduo de uma concepção de **lei divina** e deveriam ser abandonados, se isso for psicologicamente possível. Daí o interesse por noções como as de virtude e justiça.

### Hursthouse

Propõe: uma ação é correta se é o que uma pessoa **virtuosa** faria, agindo segundo o seu caráter, nas circunstâncias. As virtudes e os vícios fornecem **regras** («seja honesto», «não seja cruel»). Em dilemas trágicos, mesmo a pessoa virtuosa, escolhendo como deve, pode sair da situação com pesar, sem que se possa dizer simplesmente que a ação foi boa.

### Objeção

«Não sei o que faria o virtuoso.» A resposta é que outras teorias também exigem juízo; discute-se se isso basta.
""",
[("critica-anscombe","Crítica ao dever sem legislador","A noção moderna de obrigação dependeria de uma lei sem quem a dê."),
 ("pessoa-virtuosa","Pessoa virtuosa","Referência para a ação correta na ética das virtudes contemporânea.")],
"- Dizer «seja leal e honesto» já orienta quando um amigo pede que você minta por ele, embora não resolva tudo.",
["A crítica de Anscombe atinge Kant?","Uma ética sem fórmula pode guiar?"],
["ref.anscombe.modern.integral","ref.hursthouse.virtue.1-3"],["ref.aristoteles.etica-nicomaco.2-virtude"],"ref.sep.virtudes.sel",
[("Que diagnóstico Anscombe faz?","O «dever moral» perdeu a base que lhe dava sentido."),("Qual o critério de Hursthouse?","O que faria a pessoa virtuosa nas circunstâncias.")],
"Leia o artigo de Anscombe e os capítulos indicados de Hursthouse.",
("DEBATE","Debater a orientação da ação","- Formule a objeção da falta de guia e uma resposta, com um caso.",["c12","c08"]),
[S("O argumento de Anscombe sobre «obrigação moral» é que o conceito:",["depende de uma ideia de lei que muitos já não sustentam","é claro e não precisa de análise","foi criado por Aristóteles","é idêntico a utilidade"],"Anscombe liga o sentido especial de «dever» a uma concepção legalista da ética.","c08","INTERPRETATION"),
 S("Para Hursthouse, uma ação é correta quando:",["é o que a pessoa virtuosa faria, conforme o seu caráter, nas circunstâncias","maximiza a soma do prazer","pode ser universalizada","é a que o agente deseja"],"Critério proposto no capítulo sobre ação correta.","c08"),
 V("Hursthouse sustenta que as virtudes e os vícios não podem gerar regra alguma.",False,"Cada virtude e vício gera prescrições, como «seja honesto».","c13","INTERPRETATION"),
 S("Quem responde «as outras teorias também exigem juízo para aplicar regras»:",["rebate a objeção em parte, sem provar que o critério basta","mostra que a objeção é autocontraditória","prova o utilitarismo","abandona as virtudes"],"A resposta reduz a assimetria entre teorias, mas não fecha a questão.","c13","CRITICAL_ANALYSIS")],mins=(240,75))
u4=unit(MOD,4,"A ética do cuidado",2,
["Apresentar a crítica de Gilligan a um modelo de desenvolvimento moral.","Caracterizar as perspectivas da justiça e do cuidado.","Examinar os limites da distinção."],
r"""
### Uma voz diferente

Gilligan contesta leituras que punham respostas centradas em relações e responsabilidade **abaixo** de respostas centradas em direitos e regras. Descreve uma **perspectiva do cuidado**, que atende a necessidades concretas e à preservação de vínculos, ao lado de uma perspectiva da **justiça**.

### Cautelas

A autora liga a voz do cuidado sobretudo a mulheres em sua amostra, mas afirma que ela se distingue pelo tema, não pelo sexo. Os dados e o método foram criticados. A ética do cuidado posterior é um debate filosófico próprio.

### Pergunta

Cuidado complementa a justiça ou oferece outro fundamento?
""",
[("cuidado","Perspectiva do cuidado","Atenção a necessidades e relações concretas."),
 ("justica-imparcial","Perspectiva da justiça","Direitos e regras aplicados com imparcialidade.")],
"- Diante de um colega em crise, perguntar «o que a regra permite?» e «do que ele precisa de nós?» leva a passos diferentes.",
["O cuidado pode ser injusto?","A distinção reforça estereótipos?"],
["ref.gilligan.voice.1-2"],[],"ref.sep.cuidado.sel",
[("Que duas perspectivas se distinguem?","Justiça e cuidado."),("Que cautela a autora põe sobre o sexo?","A voz se define pelo tema, não pelo sexo.")],
"Leia a introdução e os dois primeiros capítulos.",
("REFLECTION","Analisar um caso pelas duas perspectivas","- Descreva um caso sem identificar pessoas e analise-o pelas duas.",["c08","c13"]),
[S("Gilligan contesta leituras que:",["tratavam respostas voltadas a relações como estágio inferior","recusavam toda regra","negavam o desenvolvimento moral","defendiam o cuidado acima de tudo"],"Cap. 1: o critério adotado rebaixava um modo de pensar.","c08","INTERPRETATION"),
 V("A autora afirma que a voz do cuidado se define exclusivamente pelo sexo de quem fala.",False,"Ela diz distingui-la pelo tema e não pelo gênero.","c13","INTERPRETATION"),
 S("A perspectiva do cuidado dá peso principal a:",["necessidades concretas e à manutenção de relações","cálculo da soma de prazeres","universalização de máximas","o acaso"],"É o foco que a distingue da linguagem de direitos.","c04"),
 D("AUTHOR_COMPARISON","Compare a ética das virtudes (Aristóteles ou Hursthouse) com a perspectiva do cuidado: o que cada uma pergunta diante de um caso, onde convergem, onde divergem e um limite da comparação.",
   ["Expõe a ética das virtudes com fidelidade.","Expõe o cuidado com fidelidade.","Compara num caso.","Indica um limite."],"rub.comparacao",["c08","c07"],("INTELLECTUAL_PRODUCTION","CRITICAL_ANALYSIS"))],mins=(180,75))

module(1,"Ética das virtudes","Virtude e hábito, sabedoria prática, o retorno das virtudes e o cuidado.",[u1,u2,u3,u4])
