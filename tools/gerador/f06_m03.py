from f06_common import *
MOD="f06.m03"
u1=unit(MOD,1,"Sartre: existência, liberdade e responsabilidade",2,
["Explicar que a existência precede a essência.","Reconstruir a responsabilidade na escolha.","Avaliar a objeção de arbitrariedade."],
r"""### A conferência

Em *O existencialismo é um humanismo* (conferência de 1945, publicada em 1946), Sartre responde a críticas que acusavam o existencialismo de quietismo e de desespero. Na versão que chama de ateia, sustenta que, não havendo um artesão que conceba de antemão a natureza humana, **a existência precede a essência**: o homem primeiro existe e só depois se define pelo que faz.

### Responsabilidade e angústia

Se não há natureza nem valores dados, cada um é responsável pelo que se torna. E, ao escolher para si, propõe uma imagem do que o ser humano pode ser; daí a angústia de quem decide, como a de um chefe militar que envia homens ao combate. O **desamparo** é não ter a quem transferir a decisão.

### O exemplo do estudante

Um jovem hesita entre ficar com a mãe e partir para juntar-se às Forças Francesas Livres. Nenhuma moral geral decide por ele; o conselho que procura já depende de qual conselheiro escolheu.

### Objeções

Críticos perguntam se a tese não torna toda escolha igualmente boa. Sartre responde que há julgamentos possíveis, sobretudo sobre a **má-fé**, e que a liberdade escolhida implica querer a liberdade dos outros. A força desse passo é discutida: não é claro como ele se deduz. O próprio Sartre, mais tarde, deu peso maior às condições históricas.""",
[("existencia","Existência precede a essência","Não há natureza dada que defina o homem antes de sua ação."),
 ("desamparo","Desamparo","Não ter instância que decida em nosso lugar.")],
"Ao recusar-se a decidir pela vida de um amigo, alguém já decidiu não a assumir.",
["A liberdade exige valores?","Escolher por si é escolher por todos?"],
["ref.sartre.humanism.integral"],[],"ref.sep.e-sartre.sel",
[("Existência × essência?","Primeiro existir, depois definir-se."),("Desamparo?","Ninguém decide por mim.")],
"Leia a conferência inteira.",
("DEBATE","O estudante e sua escolha","- Reconstrua o dilema.\n- Argumente se alguma moral geral poderia decidi-lo e responda à melhor objeção.",["c08","c12"]),
[S("Dizer que a existência precede a essência é afirmar que:",["o homem se define por seus atos, não por uma natureza prévia","o corpo existe antes da alma","a matéria é a única realidade","todo ser tem um fim fixado pela natureza"],"É a tese da conferência.","c04","KNOWLEDGE"),
 S("O exemplo do jovem mostra que:",["nenhuma regra geral resolve sozinha o caso concreto","a resistência é sempre o dever maior","o dever familiar vence sempre","o conselheiro decide por quem consulta"],"A própria escolha do conselheiro já é escolha.","c04","INTERPRETATION"),
 V("Sartre admite que o conselho de outrem transfira a responsabilidade a quem o dá.",False,"A escolha do conselheiro já compromete quem consulta.","c04","ARGUMENTATION"),
 V("Na conferência, Sartre aceita que o existencialismo conduza ao quietismo.",False,"A conferência responde justamente a essa acusação.","c03","KNOWLEDGE"),
 S("Um ponto fraco discutido é:",["como passar de querer a própria liberdade à dos outros","a ausência de qualquer exemplo concreto","a negação de que alguém sinta angústia","a defesa do determinismo biológico"],"A dedução é contestada.","c13","CRITICAL_ANALYSIS"),
 D("ARGUMENT_CONSTRUCTION","Sem valores dados, toda escolha é igualmente boa? Argumente.",["Reconstrói a tese.","Apresenta o critério da má-fé ou o nega.","Objeção em termos justos.","Resposta."],"rub.argumento",["c08","c13"])],mins=(150,90))
u2=unit(MOD,2,"Sartre: a má-fé",3,
["Distinguir má-fé de mentira.","Analisar os exemplos do livro.","Confrontar a má-fé com o inconsciente freudiano."],
r"""### O paradoxo

A mentira supõe quem sabe a verdade e a esconde de outro. Na **má-fé**, quem engana e quem é enganado são a mesma consciência. Como é possível? Essa é a pergunta do capítulo de *O ser e o nada* (1943).

### Facticidade e transcendência

O ser humano é o que de fato é (seu corpo, seu passado, sua situação) e, ao mesmo tempo, o que pode projetar para além disso. A má-fé joga com a ambiguidade: ora se reduz à facticidade («sou assim»), ora foge dela como se não contasse.

### Os exemplos

O garçom cujos gestos são precisos demais representa o papel de garçom como se fosse coisa; a mulher num encontro, que deixa a mão na do acompanhante sem notar, adia a decisão que sua situação exige. Os exemplos foram discutidos: há quem os considere severos demais ou carregados de pressupostos sobre papéis de gênero.

### Contra o inconsciente

Sartre recusa explicar a má-fé por um inconsciente que censura, pois o censor teria de saber o que censura, e o problema reapareceria. Defensores da psicanálise respondem que a objeção simplifica a teoria freudiana. A questão fica aberta.

### Autenticidade

A obra não oferece um método de sinceridade: ser «sincero», querer coincidir com o que se é, pode ser outra forma de má-fé.""",
[("ma-fe","Má-fé","Fuga da liberdade em que a consciência se engana a si mesma."),
 ("facticidade","Facticidade","O que de fato se é: corpo, passado e situação.")],
"Quem diz «não posso, sou tímido» pode tratar um modo de agir como se fosse uma coisa.",
["Como alguém pode enganar a si mesmo?","A sinceridade pode ser fuga?"],
["ref.sartre.ser-nada.ma-fe"],[],"ref.sep.e-sartre.sel",
[("Má-fé × mentira?","Na má-fé, enganador e enganado coincidem."),("Facticidade?","O dado da situação.")],
"Leia o capítulo sobre a má-fé.",
("CONCEPT_STUDY","Uma análise de má-fé","- Descreva um caso próprio ou fictício.\n- Mostre o jogo entre facticidade e transcendência.",["c03","c12"]),
[S("A má-fé difere da mentira comum porque:",["quem engana e quem é enganado são a mesma consciência","não envolve nenhuma crença sobre si","só ocorre em contextos religiosos","é sempre descoberta por terceiros"],"É o paradoxo central.","c04","KNOWLEDGE"),
 S("O garçom é exemplo de:",["representar um papel como se fosse o próprio ser-coisa","alienação produzida apenas pelo salário","ignorância das regras do ofício","sinceridade que dispensa escolha"],"Ele joga a ser garçom.","c04","INTERPRETATION"),
 V("Querer coincidir inteiramente com o que se é pode ser também uma forma de má-fé.",True,"É a crítica da sinceridade.","c04","CRITICAL_ANALYSIS"),
 V("Sartre explica a má-fé pela ação de um censor inconsciente.",False,"Ele recusa essa explicação, pois o censor teria de saber o que censura.","c04","ARGUMENTATION"),
 S("Uma discussão sobre os exemplos é se:",["carregam pressupostos sobre papéis de gênero","foram tirados de Aristóteles","negam a existência da consciência","tratam apenas de animais"],"É uma crítica recorrente.","c13","CRITICAL_ANALYSIS"),
 D("TEXT_INTERPRETATION","Explique por que Sartre rejeita o inconsciente como solução e avalie o argumento.",["Reconstrói o problema do censor.","Localiza a passagem.","Apresenta a resposta psicanalítica possível.","Julga."],"rub.interpretacao",["c04","c08"])],mins=(150,90))
u3=unit(MOD,3,"Beauvoir: ambiguidade, liberdade e situação",3,
["Explicar a ambiguidade da condição humana.","Relacionar liberdade própria e liberdade alheia.","Analisar a ideia de que não se nasce mulher."],
r"""### A ambiguidade

*Por uma moral da ambiguidade* (1947) parte do fato de que somos ao mesmo tempo sujeito e coisa no mundo, finitos e abertos. A moral não suprime essa ambiguidade; assume-a. Contra a objeção de que sem valores dados não há moral, Beauvoir sustenta que a liberdade se quer a si mesma e, para isso, precisa querer a liberdade dos outros: ninguém se realiza sozinho.

### A situação

A liberdade não é a mesma em toda parte: há situações de opressão que fecham o futuro. Isso distingue Beauvoir de uma leitura em que a liberdade seria igualmente disponível a qualquer um.

### O segundo sexo

A introdução de *O segundo sexo* (1949) pergunta o que é uma mulher e mostra que o homem tem sido posto como o sujeito, e a mulher como o **Outro**. No início do volume II, o livro afirma que não se nasce mulher, mas torna-se: o que se chama «feminino» é produzido por situações históricas, instituições e educação, e não por um destino biológico.

### Debates

Leitoras posteriores discutiram a relação entre sexo e gênero na obra, o lugar do corpo e o quanto a análise toma como medida as experiências de mulheres europeias de certa classe. Butler, por exemplo, partiu da frase sobre tornar-se mulher para radicalizá-la.""",
[("ambiguidade","Ambiguidade","Ser ao mesmo tempo sujeito livre e coisa no mundo."),
 ("outro","O Outro","Posição atribuída à mulher em relação ao homem tomado como sujeito.")],
"Uma menina aprende o que dela se espera antes de poder escolher recusar.",
["Posso ser livre onde outros não são?","Que parte da diferença é produzida?"],
["ref.beauvoir.ambiguidade.1-2","ref.beauvoir.segundo-sexo.introducao"],[],"ref.sep.e-beauvoir.sel",
[("Ambiguidade?","Sujeito e coisa ao mesmo tempo."),("Tornar-se mulher?","Produção social do feminino.")],
"Leia as partes I e II de Por uma moral da ambiguidade e, na parte III, a seção sobre liberdade e libertação; depois a introdução do volume I e a abertura do primeiro capítulo do volume II de O segundo sexo.",
("COMPARISON","Beauvoir e Sartre sobre liberdade","- Compare o peso da situação em Beauvoir e na conferência de Sartre.\n- Indique semelhanças e divergência, com localizador.",["c07","c08"]),
[S("Em Beauvoir, querer a própria liberdade implica:",["querer também a liberdade dos outros","prescindir das condições materiais","aceitar o destino biológico","agir sem responder a ninguém"],"A liberdade é intersubjetiva.","c04","KNOWLEDGE"),
 S("«O Outro», na introdução, designa:",["a posição da mulher perante o homem tomado como sujeito","o desconhecido em geral","o adversário militar","o inconsciente individual"],"É a análise da assimetria.","c04","INTERPRETATION"),
 V("Para Beauvoir, a opressão pode fechar o futuro e limitar o exercício da liberdade.",True,"A liberdade é situada.","c04","ARGUMENTATION"),
 V("O segundo sexo sustenta que o feminino é um destino fixado pela biologia.",False,"Ela recusa o destino biológico.","c04","INTERPRETATION"),
 S("Um debate posterior diz respeito a:",["quanto a análise universaliza experiências particulares","se a obra foi escrita no século XVIII","se o texto nega toda liberdade","se o tema é a lógica formal"],"Críticas de classe e raça são discutidas.","c13","CRITICAL_ANALYSIS"),
 D("AUTHOR_COMPARISON","Compare a liberdade em Sartre (conferência) e em Beauvoir, com critério declarado.",["Pergunta comum.","Fidelidade a cada autor, com localizador.","Critério.","Limite da comparação."],"rub.comparacao",["c07","c13"])],mins=(240,90))
module(3,"Sartre e Beauvoir: liberdade, má-fé e situação","Liberdade, autoengano e situação.",[u1,u2,u3])
