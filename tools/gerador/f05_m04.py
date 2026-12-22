from f05_common import *
MOD="f05.m04"
u1=unit(MOD,1,"Frege: sentido e referência",2,
["Distinguir sentido e referência.","Resolver o enigma da identidade.","Avaliar os limites."],
r"""
### O enigma

«A estrela da manhã é a estrela da manhã» é trivial; «A estrela da manhã é a estrela da tarde» informa. Se os nomes só tivessem referência, não haveria diferença.

### A solução

Frege distingue **referência** (o objeto) e **sentido** (o modo de apresentação). A frase verdadeira tem como referência o verdadeiro; seu sentido é o **pensamento**.

### Alcance

Nomes sem referência (como num romance) têm sentido. A teoria foi discutida por Russell e, mais tarde, por Kripke, que negou que o sentido de um nome próprio equivalha a uma descrição e ligou a referência a uma cadeia histórica de usos.
""",
[("sentido","Sentido (Sinn)","O modo de apresentação do objeto."),
 ("referencia","Referência (Bedeutung)","O objeto designado.")],
"- «O autor de Dom Casmurro» e «o marido de Carolina»: modos diversos de chegar à mesma pessoa.",
["O sentido é privado ou público?","Que valor tem uma frase com nome vazio?"],
["ref.frege.sinn.integral"],["ref.frege.conceitografia.prefacio"],"ref.sep.c-frege.sel",
[("Sentido x referência?","Modo de apresentação x objeto."),("Referência de uma frase?","Seu valor de verdade.")],
"Leia o artigo inteiro.",
("LOGIC_EXERCISE","Analisar identidades","- Dê dois pares de identidade e explique a diferença informativa.",["c04","c05"]),
[S("Segundo Frege, o sentido é:",["o modo de apresentação do objeto","o objeto mesmo","o som da palavra","a imagem de quem fala"],"Difere da referência e da representação privada.","c04","KNOWLEDGE"),
 S("A identidade informativa explica-se porque os termos:",["diferem em sentido e coincidem em referência","diferem em referência","não têm sentido","são sinônimos exatos"],"Mesmo objeto, modos diferentes.","c05","ARGUMENTATION"),
 S("A referência de uma frase declarativa é:",["seu valor de verdade","seu número de palavras","o falante","a emoção"],"Frege trata o verdadeiro e o falso como objetos.","c04","INTERPRETATION"),
 V("Um nome sem referência pode ter sentido.",True,"É o caso dos nomes de ficção.","c04","ARGUMENTATION"),
 S("Kripke é lembrado por criticar:",["a ideia de que o nome tem sentido descritivo","a existência de objetos","o uso da lógica","o valor de verdade"],"Para Kripke, nomes são designadores rígidos; a referência se transmite por uma cadeia histórico-causal.","c13","CRITICAL_ANALYSIS"),
 D("ARGUMENT_CONSTRUCTION","O enigma da identidade exige postular o sentido? Argumente.",["Enigma.","Solução.","Alternativa."],"rub.argumento",["c05","c13"])])
u2=unit(MOD,2,"Russell: descrições definidas",2,
["Parafrasear uma descrição.","Resolver o caso do rei da França.","Comparar com Frege."],
r"""
### O caso

«O atual rei da França é careca.» Não há rei: a frase é falsa, ou sem valor?

### A análise

Em *Sobre a denotação* (1905), Russell mostra que descrições definidas não são nomes: a frase diz que **existe** um, **só um**, atual rei da França, **e** ele é careca. Como a primeira parte é falsa, a frase é falsa.

### Alcance

A distinção de escopos explica negações ambíguas. Strawson (1950) contestou, defendendo que a frase pode carecer de valor por falta de pressuposição.
""",
[("descricao","Descrição definida","Expressão do tipo «o tal e tal»."),
 ("escopo","Escopo","Alcance de um operador na frase.")],
"- «Não é o caso que o rei é careca» e «O rei não é careca» não dizem o mesmo.",
["A frase é falsa ou sem valor?","A análise respeita a fala comum?"],
["ref.russell.denoting.integral"],["ref.frege.sinn.integral"],"ref.sep.c-descricoes.sel",
[("Análise de «o rei é careca»?","Existe um único rei e é careca."),("Crítico célebre?","Strawson.")],
"Leia o artigo.",
("LOGIC_EXERCISE","Formalizar","- Formalize uma descrição definida e sua negação em dois escopos.",["c05","c04"]),
[S("Para Russell, «o atual rei da França é careca» é:",["falsa","verdadeira","sem sentido","uma ordem"],"A existência afirmada não se dá.","c04","KNOWLEDGE"),
 S("A paráfrase inclui:",["existência, unicidade e predicado","só o predicado","só o nome","uma causa"],"São três condições.","c05","ARGUMENTATION"),
 S("Strawson sustentou que a frase:",["pode não ter valor de verdade","é sempre verdadeira","é uma falácia","não é gramatical"],"Falha a pressuposição.","c13","CRITICAL_ANALYSIS"),
 V("Na análise de Russell, uma descrição definida funciona como nome próprio lógico.",False,"Ela se analisa em quantificadores.","c04","INTERPRETATION"),
 S("A distinção de escopos serve para:",["desambiguar a negação","contar palavras","negar a lógica","provar o rei"],"A negação pode incidir em partes diferentes.","c05","ARGUMENTATION"),
 D("AUTHOR_COMPARISON","Compare Russell e Strawson sobre a frase do rei.",["Posições.","Critério.","Juízo."],"rub.comparacao",["c07","c13"])])
u3=unit(MOD,3,"Wittgenstein: significado como uso",2,
["Explicar os jogos de linguagem.","Reconstruir o argumento da linguagem privada.","Avaliar interpretações."],
r"""
### Contra o quadro

As *Investigações filosóficas* (1953) criticam a ideia de que toda palavra nomeia um objeto. O significado, para muitos casos, é o **uso** na linguagem (§ 43), em **jogos de linguagem** ligados a formas de vida.

### Linguagem privada

Nos §§ 243 e seguintes, pergunta se poderia haver linguagem compreensível só para quem sente. Sem critério de correção, não haveria diferença entre acertar e parecer acertar.

### Debate

Há divergência sobre o que o argumento prova, desde a leitura de Kripke sobre seguir regras até leituras que a recusam.

### Ferramentas e semelhanças

O § 11 compara as palavras a ferramentas de uma caixa: a aparência uniforme esconde funções diferentes. O texto também fala em **semelhanças de família** para conceitos sem uma essência comum, como «jogo», nos parágrafos seguintes aos indicados para leitura sobre o uso.
""",
[("jogo-linguagem","Jogo de linguagem","Uso da linguagem ligado a uma atividade."),
 ("linguagem-privada","Linguagem privada","Linguagem só compreensível a um sujeito, discutida e recusada no texto.")],
"- «Tijolo!» num canteiro de obras é uma ordem completa: o sentido está na prática.",
["Toda palavra tem uso ou objeto?","Sensações escapam à linguagem pública?"],
["ref.wittgenstein.investigacoes.1-43","ref.wittgenstein.investigacoes.243-275"],["ref.wittgenstein.tractatus.2-4"],"ref.sep.c-wittgenstein.sel",
[("§ 43?","Significado como uso em muitos casos."),("Linguagem privada?","Sem critério de correção.")],
"Leia os §§ 1–43 e 243–275.",
("COMPARISON","Comparar com o Tractatus","- Compare a teoria figurativa com o uso.",["c07","c02"]),
[S("O § 43 liga o significado, em muitos casos, a:",["o uso na linguagem","o objeto nomeado","a imagem mental","o som"],"A ressalva «em muitos casos» é do texto.","c04","INTERPRETATION"),
 S("Jogo de linguagem designa:",["uso ligado a uma atividade","uma brincadeira infantil","uma lista de sinônimos","uma lei"],"A palavra vale dentro da prática.","c04","KNOWLEDGE"),
 S("Sem critério de correção, na linguagem privada:",["acertar e parecer acertar não se distinguem","tudo é falso","não há sensações","não há corpo"],"É o núcleo do argumento.","c05","ARGUMENTATION"),
 V("Nos §§ 243 e seguintes, Wittgenstein nega que as pessoas tenham sensações.",False,"O que se discute é a possibilidade de uma linguagem só compreensível a quem sente.","c04","INTERPRETATION"),
 S("A analogia das ferramentas (§ 11) mostra que:",["as palavras têm funções diversas, apesar da aparência uniforme", "x1", "x2", "x3"],"A aparência igual das palavras esconde usos diferentes.","c04","INTERPRETATION"),
 D("ARGUMENT_CONSTRUCTION","Sensações podem ter linguagem privada? Reconstrua e avalie.",["Argumento.","Avaliação.","Objeção."],"rub.argumento",["c05","c13"])])
u4=unit(MOD,4,"Peirce e Dewey: pragmatismo",2,
["Enunciar a máxima pragmática.","Ligar democracia e educação.","Comparar com o empirismo."],
r"""
### Máxima

Em *Como tornar claras as nossas ideias* (1878), Peirce propõe que o sentido de um conceito está nos **efeitos práticos** concebíveis que lhe atribuímos ao seu objeto.

### Dewey

Em *Democracia e educação* (1916), cap. 7, a democracia é mais que governo: é um **modo de vida associada**, de experiência comunicada e partilhada.

### Debate

O pragmatismo foi acusado de confundir verdade com utilidade; Peirce não reduz a verdade à conveniência de cada um.
""",
[("maxima-pragmatica","Máxima pragmática","Clareza pelos efeitos práticos concebíveis."),
 ("vida-associada","Vida associada","Democracia como experiência partilhada.")],
"- Dizer que algo é duro significa que não será riscado por muitas coisas.",
["Conceito sem efeito prático é vazio?","Democracia é um procedimento ou um modo de vida?"],
["ref.peirce.clear.integral","ref.dewey.democracy.7"],["ref.james.pragmatism.6"],"ref.sep.c-pragmatismo.sel",
[("Máxima pragmática?","Efeitos práticos concebíveis."),("Democracia para Dewey?","Modo de vida associada.")],
"Leia o artigo de Peirce e o capítulo 7 de Dewey.",
("COMPARISON","Aplicar a máxima","- Aplique a máxima a dois conceitos e diga o resultado.",["c04","c07"]),
[S("A máxima de Peirce liga o sentido a:",["efeitos práticos concebíveis","emoções do falante","autoridade da tradição","número de sílabas"],"Clarear ideias é traçar consequências.","c04","KNOWLEDGE"),
 S("Para Dewey, a democracia é:",["um modo de vida associada","apenas o voto periódico","a regra de um partido","ausência de escola"],"É experiência partilhada.","c04","INTERPRETATION"),
 S("Uma acusação ao pragmatismo é a de:",["confundir verdade e utilidade","negar a experiência","recusar a lógica","proibir o debate"],"A crítica tem respostas no próprio pragmatismo.","c13","CRITICAL_ANALYSIS"),
 V("Para Peirce, a verdade é a opinião destinada a ser por fim aceita por todos os que investigam.",True,"A formulação está no artigo de 1878.","c04","KNOWLEDGE"),
 S("No cap. 7, um critério de Dewey para avaliar uma sociedade é:",["quantos interesses são partilhados e quão livre é o trato com outros grupos", "x1", "x2", "x3"],"São os dois critérios do capítulo.","c04","INTERPRETATION"),
 D("ARGUMENT_CONSTRUCTION","Conceitos sem consequências práticas têm sentido? Argumente.",["Máxima.","Tese.","Objeção."],"rub.argumento",["c07","c13"])])
u5=unit(MOD,5,"Quine: os dois dogmas",2,
["Explicar a crítica à distinção analítico-sintético.","Descrever o holismo.","Avaliar as respostas."],
r"""
### Os dogmas

Em *Dois dogmas do empirismo* (1951), Quine ataca a distinção nítida entre verdades **analíticas** e **sintéticas** e o **reducionismo**, a ideia de que cada enunciado significativo se traduz em termos de experiência.

### Holismo

Nossos enunciados sobre o mundo enfrentam a experiência **como um corpo** e não um a um. Nenhum é imune à revisão.

### Debate

Grice e Strawson responderam que a distinção continua a ter uso, mesmo sem definição estrita.
""",
[("holismo","Holismo","As crenças se testam em conjunto."),
 ("analitico","Analítico e sintético","Distinção entre verdade por significado e por fatos, criticada por Quine.")],
"- Um resultado inesperado pode ser absorvido revendo uma hipótese auxiliar.",
["Há verdades imunes à experiência?","A lógica pode ser revista?"],
["ref.quine.dogmas.integral"],["ref.kant.crp.estetica"],"ref.sep.c-analitico.sel",
[("Dois dogmas?","Analítico-sintético e reducionismo."),("Holismo?","Enunciados são testados em conjunto.")],
"Leia o artigo.",
("LOGIC_EXERCISE","Reconstruir o holismo","- Formule um argumento contra testar uma frase isolada.",["c05","c13"]),
[S("Um dos dogmas atacados é:",["a distinção analítico-sintético","a lei do terceiro excluído","a existência de Deus","a vontade livre"],"É o primeiro alvo.","c04","KNOWLEDGE"),
 S("Segundo o holismo, a experiência confronta:",["o conjunto das crenças","cada frase sozinha","só a lógica","só os nomes"],"O teste é coletivo.","c05","ARGUMENTATION"),
 S("Grice e Strawson responderam que:",["a distinção ainda tem uso","não há linguagem","o holismo é impossível","toda frase é analítica"],"A falta de definição não a elimina.","c13","CRITICAL_ANALYSIS"),
 V("Para Quine, há enunciados imunes a qualquer revisão.",False,"Nenhum é imune.","c04","INTERPRETATION"),
 S("O reducionismo é a ideia de que:",["cada enunciado se traduz em experiência","a matemática é falsa","só há enunciados morais","a ciência não usa linguagem"],"É o segundo dogma.","c04","KNOWLEDGE"),
 D("ARGUMENT_CONSTRUCTION","A distinção analítico-sintético sobrevive? Argumente.",["Crítica.","Tese.","Resposta."],"rub.argumento",["c07","c13"])])
module(4,"Filosofia analítica, virada linguística e pragmatismo","Frege, Russell, Wittgenstein, Peirce, Dewey e Quine.",[u1,u2,u3,u4,u5])
