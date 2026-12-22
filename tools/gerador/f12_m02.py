from f12_common import *
MOD="f12.m02"
u1=unit(MOD,1,"O argumento ontológico e suas críticas",2,
["Reconstruir o argumento de Anselmo.","Explicar a objeção de Gaunilo.","Avaliar a crítica de Kant."],
r"""### Anselmo

No *Proslogion* (caps. 2–4), Anselmo parte da ideia de algo **maior do que o qual nada pode ser pensado**. Quem nega que Deus exista compreende a expressão; logo, ela está no entendimento. Se existisse só no entendimento, poder-se-ia pensá-lo existindo também na realidade, o que é maior. Haveria então algo maior do que aquilo de que nada maior pode ser pensado, o que é contraditório.

### Gaunilo

Um monge, Gaunilo, objeta em nome do «insensato»: pelo mesmo raciocínio poder-se-ia provar a existência de uma ilha perfeita. A objeção visa a forma do argumento. Anselmo responde que a expressão que usa não se aplica a ilhas, mas a um ser cujo não existir não pode ser pensado.

### Kant

Na *Crítica da razão pura* (B 620–630), Kant sustenta que **existir não é um predicado real**: cem táleres reais não contêm mais que cem táleres possíveis, quanto ao conceito. Se a existência não acrescenta ao conceito, o argumento não pode extraí-la dele.

### Discussão

Há versões modais contemporâneas que dizem escapar da crítica de Kant; sua força depende de aceitar que a existência necessária é possível, o que o cético pode recusar. Avaliar o argumento é examinar premissas, não votar pela conclusão.""",
[("ontologico","Argumento ontológico","Argumento que parte do conceito de Deus para sua existência."),
 ("predicado-real","Predicado real","Determinação que acrescenta conteúdo a um conceito.")],
"Do conceito de um quadrado se deduz que tem quatro lados; deduz-se que há quadrados?",
["Pode um conceito provar uma existência?","A paródia da ilha é justa?"],
["ref.anselmo.proslogion.2-4","ref.gaunilo.insipiente.6","ref.kant.ideal.ontologico"],[],"ref.sep.r-ontologico.sel",
[("Qual é a expressão de Anselmo?","Algo maior do que o qual nada pode ser pensado."),("O que Kant nega?","Que existir seja um predicado real.")],
"Leia o Proslogion 2–4, a resposta de Gaunilo e a passagem de Kant.",
("LOGIC_EXERCISE","Premissas do Proslogion","- Numere as premissas do argumento.\n- Indique qual Kant contesta e qual Gaunilo parodia.",["c08","c04"]),
[S("No Proslogion, a contradição surge porque:",["existir também na realidade seria maior do que existir só no entendimento","o insensato não entende as palavras que usa ao negar","nenhum conceito pode estar no entendimento de alguém","a fé proíbe que se pense no contrário do que se crê"],"Proslogion 2.","c04","ARGUMENTATION"),
 S("A ilha de Gaunilo serve para:",["mostrar que a mesma forma provaria coisas absurdas","provar que há ilhas maiores que qualquer outra","negar que o insensato possa pensar em ilhas","confirmar o argumento de Anselmo passo a passo"],"Paródia.","c08","ARGUMENTATION"),
 V("Para Kant, a existência acrescenta uma nota ao conteúdo de um conceito.",False,"Existir não é predicado real.","c04","INTERPRETATION"),
 V("Anselmo responde que sua expressão vale para um ser que não pode ser pensado como não existente.",True,"Réplica a Gaunilo.","c13","KNOWLEDGE"),
 S("As versões modais do argumento dependem sobretudo de:",["aceitar que a existência necessária seja possível","provar primeiro que existe uma ilha perfeita","dispensar todas as regras da lógica modal","recorrer à observação da ordem da natureza"],"Ponto de disputa.","c13","CRITICAL_ANALYSIS"),
 D("ARGUMENT_CONSTRUCTION","A crítica de Kant refuta Anselmo? Argumente.",["Reconstrói o argumento.","Explica a tese sobre predicado.","Considera a réplica.","Conclui com razões."],"rub.argumento",["c08","c13"])],mins=(180,90))
u2=unit(MOD,2,"Argumentos cosmológicos e do desígnio",2,
["Distinguir causalidade em Tomás e no kalām.","Expor o argumento do desígnio e a crítica de Hume.","Avaliar a força das inferências."],
r"""### Cosmológicos

Nas **cinco vias** (*Suma teológica* I, q. 2, a. 3), Tomás parte de traços do mundo (movimento, causa, contingência, graus, ordem) para um primeiro princípio. A segunda via nega um regresso infinito de causas **subordinadas** em ato, não necessariamente uma série temporal infinita. Essa leitura se apoia na distinção que Tomás explicita em outro lugar (*Suma teológica* I, q. 46, a. 2, ad 7).

No **kalām**, o argumento é temporal: o que começa a existir tem causa; o mundo começou; logo, tem causa. Al-Ghazālī defende o começo do mundo contra os filósofos na primeira questão da *Incoerência dos filósofos*. Ali o trabalho é principalmente refutar os argumentos dos filósofos pela eternidade do mundo; o silogismo acima resume a forma do argumento do kalām, que o próprio Al-Ghazālī expõe em outra obra, fora da leitura desta unidade.

### Desígnio

Nos *Diálogos* de Hume, Cleantes compara o mundo a uma máquina e infere um autor inteligente. Filão responde que a analogia é fraca, que a ordem poderia ter outras causas e que, mesmo concedida, a inferência não entrega um ser único, perfeito ou bom.

### Avaliar

Cada argumento tem uma premissa em disputa: a impossibilidade do regresso, o começo do mundo, a semelhança entre mundo e artefato. Na parte IX, Dêmea propõe um argumento a priori, que Cleantes (com apoio de Filão) rejeita. Na parte XII, Filão concede uma analogia remota entre a causa da ordem e a inteligência humana; o alcance dessa concessão e quem fala por Hume são debatidos. Teorias científicas sobre a origem do universo não resolvem por si sós as questões metafísicas.""",
[("cosmologico","Argumento cosmológico","Argumento de traços do mundo para um primeiro princípio."),
 ("designio","Argumento do desígnio","Inferência da ordem a um autor inteligente.")],
"Um relógio encontrado na praia sugere um relojoeiro; um universo sugere o mesmo?",
["Um regresso infinito é impossível?","Que autor a ordem provaria?"],
["ref.tomas.st.1-2-3","ref.ghazali.tahafut.1","ref.hume.dialogos.2-5"],["ref.hume.dialogos.9"],"ref.sep.r-cosmologico.sel",
[("Que argumento o kalām usa?","O que começa a existir tem causa; o mundo começou."),("Que objeção Filão faz à analogia?","É fraca e não entrega um autor único e perfeito.")],
"Leia a Suma teológica I, q. 2, a. 3, a primeira questão de Al-Ghazālī e as partes II a V dos Diálogos.",
("COMPARISON","Três caminhos","- Compare as premissas dos três argumentos.\n- Diga qual premissa é a mais vulnerável.",["c08","c13"]),
[S("A segunda via nega o regresso infinito de:",["causas subordinadas que agem em ato","quaisquer acontecimentos anteriores no tempo","números que se possam contar um a um","estados de ânimo na mente do observador"],"ST I, q. 2.","c04","ARGUMENTATION"),
 S("O argumento do kalām se distingue por:",["afirmar que o mundo começou a existir","dispensar qualquer noção de causa","partir do conceito de um ser perfeito","concluir pela eternidade do mundo"],"Forma temporal.","c04","KNOWLEDGE"),
 V("Para Filão, a analogia com a máquina é suficiente para provar um Deus perfeito.",False,"A inferência não entrega isso.","c13","CRITICAL_ANALYSIS"),
 V("Al-Ghazālī defende contra os filósofos que o mundo teve um começo.",True,"Primeira questão.","c04","KNOWLEDGE"),
 S("Sobre a cosmologia científica atual e esses argumentos, convém dizer que:",["ela não decide sozinha as questões metafísicas em jogo","ela prova de modo definitivo a existência de Deus","ela demonstra que nenhum começo é possível","ela substitui por inteiro o exame das premissas"],"Delimitação.","c10","ARGUMENTATION"),
 D("ARGUMENT_CONSTRUCTION","Qual argumento é o mais forte? Defenda, sem presumir a conclusão.",["Reconstrói um argumento.","Indica a premissa crítica.","Objeção justa.","Conclui com limite."],"rub.argumento",["c08","c13"])],mins=(240,90))
module(2,"Argumentos sobre a existência de Deus e suas críticas","Ontológico, cosmológico e do desígnio.",[u1,u2])
