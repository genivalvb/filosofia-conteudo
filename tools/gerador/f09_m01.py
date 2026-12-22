from f09_common import *
MOD="f09.m01"
u1=unit(MOD,1,"Aristóteles: categorias e substância",2,
["Distinguir substância dos demais modos de ser.","Explicar o que é substância primeira e segunda.","Avaliar uma objeção à primazia do indivíduo."],
r"""
### A pergunta

Metafísica começa com uma pergunta que parece simples: **o que há, e de que modos?** Nas *Categorias*, Aristóteles separa modos de dizer que correspondem a modos de ser: substância, quantidade, qualidade, relação, lugar, tempo e outros.

### Substância primeira e segunda

No capítulo 5, a **substância primeira** é o indivíduo (este homem, este cavalo). Ela não é dita de um sujeito nem existe em um sujeito. As espécies e os gêneros (homem, animal) são **substâncias segundas**: são ditas das primeiras.

A tese é que, se não houvesse substâncias primeiras, nada mais poderia existir, porque o resto é dito delas ou está nelas.

### O que isso exclui

A brancura existe **em** um sujeito: não há brancura sem algo branco. O indivíduo é o que subsiste através da mudança e pode receber contrários: a mesma pessoa é ora pálida, ora corada.

### Uma objeção

Pode-se perguntar se a matéria, que sustenta tudo, não teria mais direito ao título. A *Metafísica* (livro VII) reexamina a questão e dá um papel central à **forma**. Os intérpretes divergem sobre como conciliar os dois textos.
""",
[("substancia-primeira","Substância primeira","O indivíduo, que não é dito de um sujeito nem está em um sujeito."),
 ("categoria","Categoria","Um dos modos gerais de ser e de predicar.")],
"- «Sócrates é pálido»: a palidez está em Sócrates; Sócrates não está em coisa alguma desse modo.",
["Um número é uma substância? Por quê?","O que persiste quando alguém muda de opinião?"],
["ref.aristoteles.categorias.5"],["ref.aristoteles.metafisica.7-1-3"],"ref.sep.categorias.sel",
[("O que é substância primeira?","O indivíduo: não é dito de um sujeito nem está em um sujeito."),("Por que ela tem primazia?","O restante é dito dela ou existe nela.")],
"Leia o capítulo 5 das Categorias.",
("CONCEPT_STUDY","Classificar exemplos","- Classifique dez termos de um texto seu nas categorias.\n- Marque os dois casos em que você hesitou e diga por quê.",["c04","c08"]),
[S("Para Aristóteles, nas *Categorias*, a substância primeira é:",["o indivíduo, como este homem","a espécie, como o homem","a qualidade, como o branco","a matéria sem forma alguma"],"A primeira não é dita de um sujeito nem está em um sujeito."),
 S("Na frase «a brancura está na parede», a brancura:",["existe em um sujeito e não sem ele","é uma substância primeira","é a espécie da parede","existe separada de qualquer corpo"],"A qualidade depende de um sujeito que a tenha.","c03","INTERPRETATION"),
 S("Aristóteles sustenta a primazia do indivíduo porque:",["o restante é dito dele ou existe nele","ele é o único que pode ser pensado","ele nunca sofre mudança alguma","ele é mais geral que os gêneros"],"Sem indivíduos, não haveria de que dizer ou onde estar.","c04","ARGUMENTATION"),
 V("Segundo as *Categorias*, as espécies e os gêneros são substâncias primeiras.",False,"São substâncias segundas; primeiras são os indivíduos.","c04","ARGUMENTATION"),
 S("A objeção de que a matéria teria mais direito ao título de substância:",["aponta um problema reaberto na *Metafísica*","mostra que a teoria das categorias é sem sentido","foi formulada apenas por autores modernos","prova que não há indivíduos no mundo"],"O livro VII retoma a questão e dá papel à forma.","c13","CRITICAL_ANALYSIS"),
 D("ARGUMENT_CONSTRUCTION","Defenda ou rejeite a tese de que indivíduos têm primazia sobre espécies. Responda a uma objeção.",["Tese clara.","Razão ligada ao texto.","Objeção considerada."],"rub.argumento",["c08","c13"])])
u2=unit(MOD,2,"Avicena: essência e existência",2,
["Distinguir o que algo é do fato de existir.","Reconstruir o papel do necessário e do possível.","Comparar com Aristóteles."],
r"""
### A distinção

Avicena (Ibn Sina), na parte metafísica do *Livro da cura*, distingue a **essência** (o que algo é) da **existência** (que algo é). Posso compreender o que é um triângulo sem saber se existe algum desenhado.

### Necessário e possível

O que existe **necessariamente por si** não pode não existir. O **possível por si** pode existir ou não: se existe, é em virtude de uma causa. A cadeia de causas do possível remete, no argumento, a um ser necessário por si. A recusa de uma cadeia infinita de causas é desenvolvida mais adiante na obra.

### Alcance

A distinção marcou o debate posterior em árabe e em latim. Há discussão sobre se a existência é um **acréscimo** real à essência ou apenas uma distinção do pensamento. Averróis atribuiu a Avicena a primeira posição e a criticou, e essa leitura pesou na recepção latina; há intérpretes atuais que a contestam.

### Uma objeção

Quem afirma que a existência não é uma propriedade (como fará Kant) recusa que ela possa somar-se a uma essência.
""",
[("essencia-existencia","Essência e existência","Distinção entre o que algo é e o fato de que é."),
 ("necessario-por-si","Necessário por si","O que não pode não existir sem depender de outro.")],
"- Posso definir a fênix sem que exista fênix: a definição não garante a existência.",
["Existir é uma característica das coisas?","O argumento precisa de uma cadeia de causas? Por quê?"],
["ref.avicena.ilahiyyat.1-5"],["ref.aristoteles.metafisica.7-1-3"],"ref.sep.avicena-metafisica.sel",
[("O que distingue essência e existência?","O que algo é e o fato de que é."),("O possível por si existe por quê?","Em virtude de uma causa.")],
"Leia os capítulos 5 a 7 do livro I da Metafísica do Livro da cura.",
("LOGIC_EXERCISE","Reconstruir o argumento","- Escreva o argumento do possível ao necessário em premissas numeradas.\n- Indique a premissa mais disputável.",["c05","c08"]),
[S("Para Avicena, essência e existência:",["distinguem o que algo é de que algo é","são dois nomes para a mesma noção","valem apenas para objetos matemáticos","opõem a matéria à forma das coisas"],"A definição não informa, por si, se há o definido."),
 S("O que é «possível por si», se existe, existe:",["em virtude de alguma causa","por necessidade interna própria","sem nenhuma explicação disponível","apenas como conceito na mente"],"Por si ele poderia não existir, logo precisa de causa.","c04","ARGUMENTATION"),
 S("Compreender o que é uma fênix sem saber se há fênix ilustra:",["que definir não basta para provar existência","que toda essência existe em ato","que a fênix é necessária por si mesma","que a existência precede qualquer definição"],"A compreensão da essência não envolve a existência.","c03","INTERPRETATION"),
 V("Há debate histórico sobre se a existência é um acréscimo real à essência ou uma distinção do pensamento.",True,"A recepção árabe e latina discutiu o estatuto da distinção.","c04","KNOWLEDGE"),
 S("Quem sustenta que existir não é uma propriedade negaria que:",["a existência se some à essência como mais um atributo","as essências possam ser definidas","os seres possíveis tenham causas","haja distinção entre pensar e sentir"],"Se existir não é atributo, não há o que somar.","c13","CRITICAL_ANALYSIS"),
 D("ARGUMENT_CONSTRUCTION","Reconstrua o argumento do possível ao necessário e apresente uma objeção a uma de suas premissas.",["Premissas explícitas.","Ligação lógica.","Objeção a premissa identificada."],"rub.argumento",["c05","c13"])])
u3=unit(MOD,3,"Quine: o que há",2,
["Explicar o critério de compromisso ontológico.","Tratar o problema do não ser.","Avaliar os limites do critério."],
r"""
### Um enigma antigo

Como negar a existência de Pégaso sem, com isso, falar **de** Pégaso, como se houvesse algo a que o nome se refere?

### A resposta de Quine

Em *Sobre o que há*, Quine usa a análise de descrições de Russell: transforma o nome em predicado e parafraseia a frase com variáveis quantificadas. «Pégaso não existe» passa a dizer que nada pegasiza.

A regra resultante, resumida no lema «ser é ser o valor de uma variável», é um critério de **compromisso ontológico**: uma teoria se compromete com as entidades que precisam estar entre os valores de suas variáveis para que ela seja verdadeira.

### O que o critério não decide

Ele indica **a que** uma teoria se compromete, não **qual teoria** aceitar. Para isso Quine sugere razões como simplicidade e utilidade, como em ciência.

### Objeção

Há quem sustente que a paráfrase escolhe o resultado e que perguntas de existência não se esgotam na forma lógica das teorias.
""",
[("compromisso-ontologico","Compromisso ontológico","Entidades que os valores das variáveis de uma teoria precisam incluir."),
 ("paraphrase","Paráfrase","Reescrita que evita compromisso aparente com um nome.")],
"- «Há um número primo par»: quem afirma isso com os valores incluindo números compromete-se com números, salvo paráfrase.",
["Uma paráfrase bem-sucedida elimina a entidade?","Que entidades sua área de estudo exige?"],
["ref.quine.what.integral"],["ref.russell.problemas.cap9"],"ref.sep.compromisso.sel",
[("Qual é o critério de Quine?","Ser é ser o valor de uma variável."),("O que o critério não decide?","Qual teoria aceitar.")],
"Leia Sobre o que há inteiro.",
("LOGIC_EXERCISE","Parafrasear compromissos","- Escolha três afirmações de um texto e diga, para cada uma, com que entidades ele se compromete.\n- Tente uma paráfrase que reduza um compromisso.",["c04","c05"]),
[S("Para Quine, uma teoria se compromete com:",["o que deve estar entre os valores de suas variáveis","tudo o que seus nomes próprios mencionam","só o que se pode observar com os sentidos","apenas o que o senso comum admite"],"É o critério de compromisso ontológico."),
 S("A paráfrase de «Pégaso não existe» serve para:",["negar sem supor um objeto de que se fala","provar que Pégaso existe na mitologia","mostrar que nomes nunca têm referência","dispensar toda forma de quantificação"],"Ao eliminar o nome, não se precisa do objeto.","c05","ARGUMENTATION"),
 S("O critério de Quine diz:",["a que uma teoria se compromete, não qual aceitar","qual é a única teoria verdadeira do mundo","que a metafísica não tem nenhum sentido","que só há indivíduos materiais concretos"],"A escolha entre teorias depende de outras razões.","c03","INTERPRETATION"),
 V("Para Quine, a escolha entre teorias pode pesar razões como simplicidade e utilidade.",True,"Ele compara a escolha de ontologia à de uma teoria científica.","c04","KNOWLEDGE"),
 S("Uma objeção séria ao método é que:",["a escolha da paráfrase pode já decidir o resultado","variáveis não podem ser usadas em lógica","nomes próprios nunca ocorrem em frases","a ciência não usa quantificadores"],"A paráfrase não é neutra em relação ao que se quer evitar.","c13","CRITICAL_ANALYSIS"),
 D("ARGUMENT_CONSTRUCTION","Avalie o critério de compromisso ontológico com um exemplo seu e uma objeção.",["Critério enunciado.","Exemplo aplicado.","Objeção ponderada."],"rub.argumento",["c08","c13"])])
module(1,"Ser, substância e categorias","Do que há e de que modos: categorias, essência e existência, compromisso ontológico.",[u1,u2,u3])
