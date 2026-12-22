from f12_common import *
MOD="f12.m03"
u1=unit(MOD,1,"O problema do mal: formulações e respostas clássicas",2,
["Distinguir problema lógico e evidencial.","Reconstruir a crítica de Filão.","Explicar a resposta de Leibniz."],
r"""### A formulação

Se Deus é onipotente, sabe tudo e é bom, por que há mal? Mackie (1955) argumenta que as teses «Deus é onipotente», «Deus é bom» e «o mal existe» são **inconsistentes**, desde que se admitam certas regras sobre o que um ser bom e poderoso faria.

### Hume

Nas partes X e XI dos *Diálogos*, Filão recorda a extensão do sofrimento e sustenta que, mesmo que a compatibilidade fosse possível, o mundo não **serve de prova** para um autor bom. Essa versão é **evidencial**: não diz que é contraditório, e sim que o mal pesa contra.

### Leibniz

Na *Teodiceia*, Leibniz sustenta que Deus escolheu o **melhor dos mundos possíveis**, o que inclui bens que dependem de males permitidos. A objeção mais conhecida, popularizada por Voltaire no *Cândido* (1759), é a de que a tese parece justificar o injustificável; vale observar que Leibniz não diz que cada mal seja bom.

### Critério

Para examinar uma resposta, pergunte: ela explica a compatibilidade lógica, ou diminui a força da evidência? São tarefas diferentes, e uma resposta pode cumprir uma sem cumprir a outra.""",
[("problema-logico","Problema lógico","Alegação de inconsistência entre atributos divinos e mal."),
 ("problema-evidencial","Problema evidencial","Alegação de que o mal pesa como evidência contra.")],
"Um desastre leva alguém a perguntar se o mundo pode ter um autor bom.",
["O mal contradiz ou apenas pesa?","Um melhor mundo possível justifica o sofrimento?"],
["ref.mackie.evil.integral","ref.hume.dialogos.10-11","ref.leibniz.teodiceia.prefacio-1"],[],"ref.sep.r-mal.sel",
[("O que afirma o problema lógico?","Que há inconsistência."),("O que acrescenta o problema evidencial?","Que o mal pesa contra, sem contradição.")],
"Leia Mackie, as partes X e XI dos Diálogos e o prefácio e os §§ 1–10 da parte I da Teodiceia.",
("LOGIC_EXERCISE","A inconsistência de Mackie","- Escreva as teses e as regras adicionais de Mackie.\n- Mostre qual regra um teísta poderia recusar.",["c08","c13"]),
[S("Para Mackie, o conjunto das três teses é:",["inconsistente, dadas certas regras sobre bondade e poder","consistente sem qualquer premissa adicional","verdadeiro apenas em tradições não ocidentais","irrelevante para avaliar a crença religiosa"],"Artigo de 1955.","c04","ARGUMENTATION"),
 S("A versão evidencial do problema sustenta que:",["o mal pesa como indício contra um autor bom","o mal é logicamente impossível de existir","não há sofrimento que precise de explicação","Deus não pode ser definido de modo algum"],"Filão.","c04","ARGUMENTATION"),
 V("Leibniz afirma que cada mal, tomado isoladamente, é um bem.",False,"Ele fala de permissão no melhor conjunto.","c13","CRITICAL_ANALYSIS"),
 V("Compatibilidade lógica e peso da evidência são questões distintas.",True,"Critério de exame.","c08","ARGUMENTATION"),
 S("Voltaire é lembrado porque sua sátira:",["popularizou a objeção ao otimismo do melhor dos mundos","provou a inconsistência lógica das três teses","defendeu a tese de Leibniz contra Mackie","substituiu o argumento do desígnio por outro"],"Recepção.","c04","KNOWLEDGE"),
 D("ARGUMENT_CONSTRUCTION","O mal contradiz ou apenas pesa contra o teísmo? Argumente.",["Distingue os dois problemas.","Examina Mackie ou Filão.","Considera Leibniz.","Conclui com razões."],"rub.argumento",["c08","c13"])],mins=(180,90))
u2=unit(MOD,2,"Livre-arbítrio, sofrimento e sentido: Plantinga, Ricœur e Weil",3,
["Explicar a defesa do livre-arbítrio.","Distinguir defesa e teodiceia.","Comparar respostas especulativas e práticas ao mal."],
r"""### Plantinga

A **defesa do livre-arbítrio** não pretende explicar por que há mal, mas mostrar que não é contraditório que um ser onipotente e bom o permita. Basta uma possibilidade: um mundo com criaturas livres que fazem o bem pode valer mais que um mundo de autômatos, e nem mesmo um ser onipotente pode garantir que criaturas livres escolham sempre o bem sem lhes retirar a liberdade. Uma **teodiceia** pretende dizer a razão efetiva; a defesa só precisa de uma razão possível.

### Limites

A defesa responde ao problema lógico; o sofrimento sem relação com escolhas e a sua quantidade continuam a pesar no problema evidencial. Plantinga estende a defesa lógica ao mal natural, supondo possível que ele resulte da ação livre de seres não humanos.

### Ricœur

Em *O mal: um desafio* (1986), Ricœur percorre figuras do pensamento, do mito à teodiceia, e sustenta que a teoria especulativa encontra um limite: ao mal deve-se responder também com ação e com um trabalho do sentimento, sem pretender que o sofrimento esteja explicado.

### Weil

No texto sobre o amor de Deus e a infelicidade, Simone Weil distingue o sofrimento comum do *malheur*, que desorganiza a pessoa inteira e que ela não minimiza. Não o apresenta como castigo nem como bem em si, mas lhe dá uma interpretação explicitamente religiosa: a alma que, na infelicidade, continua a voltar-se para o amor pode ser alcançada por ele. Se isso é ou não uma forma de justificação é questão a discutir; o texto não é uma demonstração.""",
[("defesa","Defesa do livre-arbítrio","Argumento de que o mal permitido não contradiz os atributos divinos."),
 ("malheur","Infelicidade (malheur)","Sofrimento que desorganiza a pessoa inteira, em Weil.")],
"Explicar uma tragédia a quem a vive pode ser pior que silenciar.",
["Explicar o mal o justifica?","Que resposta não é teórica?"],
["ref.plantinga.evil.livre-arbitrio","ref.ricoeur.mal.integral","ref.weil.attente.malheur"],["ref.mackie.evil.integral"],"ref.sep.r-mal.sel",
[("Defesa e teodiceia diferem como?","A defesa só precisa de uma razão possível."),("O que Ricœur acrescenta?","Ação e trabalho do sentimento.")],
"Leia as seções de Plantinga, o texto de Ricœur e o ensaio de Weil.",
("DEBATE","Explicar ou acompanhar","- Defenda que o mal pede uma explicação teórica e depois o contrário.\n- Diga o que cada lado perde.",["c08","c13"]),
[S("A defesa do livre-arbítrio pretende mostrar que:",["não é contraditório que o mal seja permitido","cada mal particular tem uma razão conhecida","não há sofrimento causado por fenômenos naturais","o teísmo está provado pela existência do mal"],"Defesa, não teodiceia.","c04","ARGUMENTATION"),
 S("Ricœur sustenta que a teoria especulativa do mal:",["encontra um limite e pede resposta prática e afetiva","resolve o problema por meio de uma dedução","é dispensável porque o mal não existe","deve ser substituída pela ciência natural"],"Texto de 1986.","c04","INTERPRETATION"),
 V("A defesa de Plantinga responde sozinha a todo o problema evidencial.",False,"Ela visa o problema lógico.","c13","CRITICAL_ANALYSIS"),
 V("Weil distingue o sofrimento comum do malheur.",True,"Ensaio sobre o amor de Deus.","c04","KNOWLEDGE"),
 S("A diferença entre defesa e teodiceia é que a teodiceia:",["pretende indicar a razão efetiva do mal","dispensa qualquer atributo divino","trata apenas do mal moral individual","não admite premissas sobre a liberdade"],"Distinção.","c08","ARGUMENTATION"),
 D("AUTHOR_COMPARISON","Compare Plantinga e Ricœur quanto ao que se pode pedir a uma resposta ao mal.",["Expõe a defesa.","Expõe o limite apontado por Ricœur.","Declara critério.","Aponta um limite."],"rub.comparacao",["c08","c13"])],mins=(180,90))
module(3,"O problema do mal","Formulação, defesas e respostas não especulativas.",[u1,u2])
