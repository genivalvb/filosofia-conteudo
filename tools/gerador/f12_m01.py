from f12_common import *
MOD="f12.m01"
u1=unit(MOD,1,"Fé e razão",2,
["Distinguir verdades de razão e de fé em Tomás.","Explicar a posição de Averróis sobre filosofia e lei.","Comparar as duas sem identificá-las."],
r"""### A questão

Pode a razão examinar o que uma tradição religiosa afirma? As respostas clássicas variam entre opor, separar e harmonizar. Estudamos duas harmonizações medievais, com cuidado para não confundi-las.

### Tomás de Aquino

Na *Suma contra os gentios* (livro I, cap. 3), Tomás distingue duas ordens de verdades sobre Deus: algumas a razão pode alcançar, como sua existência; outras a excedem, como a Trindade. A fé não contradiz a razão, e argumentos que pretendam refutar a fé podem ser respondidos, embora as verdades que a excedem não possam ser demonstradas.

### Averróis

No *Tratado decisivo*, Ibn Rushd sustenta que a lei religiosa islâmica **obriga** quem é capaz a estudar filosofia, entendida como exame demonstrativo dos existentes. Havendo conflito aparente entre a demonstração e o texto, este deve ser interpretado alegoricamente, por quem tem a competência. Distingue ainda modos de convencer: demonstrativo, dialético e retórico.

### Comparação e limite

Os dois rejeitam que a verdade se divida em duas contrárias. A atribuição a Averróis de uma «dupla verdade» é uma leitura posterior, associada a controvérsias latinas, que o próprio texto não sustenta. As tradições diferem quanto a quem pode interpretar e a que conta como demonstração.""",
[("fe-razao","Fé e razão","Relação entre o que se crê por revelação e o que se prova."),
 ("interpretacao","Interpretação alegórica","Leitura não literal quando a demonstração o exige.")],
"Um estudante de filosofia pergunta se pode questionar uma doutrina sem trair sua fé.",
["Há verdades inacessíveis à razão?","Quem pode interpretar um texto sagrado?"],
["ref.tomas.scg.1-3","ref.averroes.fasl.integral"],[],"ref.sep.r-fe-razao.sel",
[("Que verdades a razão pode alcançar, segundo Tomás?","Algumas sobre Deus, como sua existência."),("O que Averróis faz diante de conflito aparente?","Interpreta o texto alegoricamente.")],
"Leia o livro I, capítulos 3 a 8, da Suma contra os gentios e o Tratado decisivo.",
("COMPARISON","Duas harmonizações","- Compare quem interpreta e o que conta como prova em cada autor, com localizador.\n- Diga o que a comparação não autoriza.",["c10","c08"]),
[S("Para Tomás, a Trindade é exemplo de verdade que:",["excede a razão, sem contradizê-la","a razão demonstra por si mesma","contradiz a razão, mas deve ser crida","não tem qualquer relação com a fé"],"SCG I, 3.","c04","KNOWLEDGE"),
 S("No Tratado decisivo, o estudo filosófico é apresentado como:",["obrigatório para quem tem capacidade de fazê-lo","proibido a todos os fiéis sem exceção","opcional, sem relação alguma com a lei","reservado apenas aos governantes"],"Tese do Fasl.","c04","INTERPRETATION"),
 V("Averróis defende que duas verdades contrárias podem valer ao mesmo tempo.",False,"Ele recusa a contradição entre lei e demonstração.","c10","INTERPRETATION"),
 V("Os dois autores negam que uma demonstração correta possa contradizer a verdade revelada.",True,"SCG I, 7; Tratado decisivo: a verdade não contradiz a verdade.","c08","ARGUMENTATION"),
 S("A expressão «dupla verdade», aplicada a Averróis, é:",["uma leitura posterior que seu texto não sustenta","o título do próprio Tratado decisivo","uma tese expressa na Suma contra os gentios","um conceito aristotélico sem polêmica"],"Cuidado historiográfico.","c13","CRITICAL_ANALYSIS"),
 D("AUTHOR_COMPARISON","Compare Tomás e Averróis sobre os limites da razão em matéria religiosa.",["Explica as duas ordens de verdade em Tomás.","Explica a interpretação em Averróis.","Declara o critério de comparação.","Indica um limite."],"rub.comparacao",["c08","c10"])],mins=(180,90))
u2=unit(MOD,2,"O que é religião?",2,
["Comparar definições de religião.","Explicar a definição de Durkheim.","Avaliar o alcance de uma definição experiencial."],
r"""### Definir

Antes de discutir se uma religião é verdadeira, convém saber do que se fala. Uma definição muito estreita exclui práticas que chamamos religiosas; uma muito ampla inclui quase tudo.

### James

Em *As variedades da experiência religiosa* (conferência II), William James diz que, para seu estudo, religião são os sentimentos, atos e experiências de indivíduos em sua solidão, na medida em que se compreendem em relação ao que consideram divino. É uma escolha declarada de ponto de vista, não uma negação das instituições.

### Durkheim

Em *As formas elementares da vida religiosa* (1912), Durkheim define religião como um sistema solidário de crenças e práticas relativas a coisas **sagradas**, separadas e interditas, que une numa mesma comunidade moral, chamada Igreja, todos os que a elas aderem. Sua definição não exige a ideia de um deus, o que permite incluir formas como o budismo antigo, na leitura de Durkheim, hoje debatida.

### Avaliação

As duas perspectivas, individual e social, iluminam coisas diferentes. Críticas posteriores apontam que o conceito moderno de religião tem uma história europeia e pode distorcer outras tradições. A pergunta de definição é filosófica: o que se ganha e o que se perde com cada fronteira.""",
[("sagrado","Sagrado","O separado e interdito, na definição de Durkheim."),
 ("experiencia-individual","Ponto de vista de James","Experiências individuais em relação ao divino.")],
"Um ritual de torcida tem cantos e interditos; é religião?",
["Religião exige um deus?","Quem define o que conta como religioso?"],
["ref.james.varieties.2","ref.durkheim.formas.1-1"],[],"ref.sep.r-experiencia.sel",
[("Religião, para James, parte de quê?","Experiências individuais em relação ao divino."),("Durkheim exige um deus?","Não.")],
"Leia a conferência II de James e a introdução e o capítulo 1 do livro I de Durkheim.",
("CONCEPT_STUDY","Testar definições","- Aplique as duas definições a um caso difícil.\n- Proponha uma correção e justifique.",["c10","c03"]),
[S("A definição de Durkheim centra-se em:",["crenças e práticas relativas ao sagrado que unem uma comunidade","a crença obrigatória num deus pessoal e criador de tudo","experiências privadas sem qualquer dimensão coletiva","a demonstração racional da existência do divino"],"Livro I, cap. 1.","c04","KNOWLEDGE"),
 S("James delimita seu estudo à religião como:",["experiência individual em relação ao que se toma por divino","organização eclesiástica e seu direito interno","sistema de dogmas demonstrados pela razão","conjunto de mitos de uma nação"],"Conferência II.","c04","INTERPRETATION"),
 V("A definição de Durkheim permite incluir tradições sem deus pessoal.",True,"Ele o observa.","c10","INTERPRETATION"),
 V("James nega que existam instituições religiosas.",False,"Apenas recorta o objeto do estudo.","c13","CRITICAL_ANALYSIS"),
 S("Uma crítica posterior ao conceito de religião é que:",["ele tem história europeia e pode distorcer outras tradições","ele é tão preciso que dispensa qualquer exemplo concreto","foi inventado por Durkheim sem nenhum uso anterior","serve só para as religiões do Oriente antigo"],"Debate conceitual.","c10","CRITICAL_ANALYSIS"),
 D("ARGUMENT_CONSTRUCTION","Qual definição de religião você defenderia? Argumente.",["Expõe as duas definições.","Testa com um caso.","Tese.","Objeção e resposta."],"rub.argumento",["c08","c10"])],mins=(180,90))
module(1,"Fé, razão e o que é religião","Relações entre fé e razão; definir religião.",[u1,u2])
