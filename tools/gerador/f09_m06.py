from f09_common import *
MOD="f09.m06"
u1=unit(MOD,1,"Nāgārjuna: condições sem essência",2,
["Explicar o que é essência própria (svabhāva).","Reconstruir o exame das condições.","Distinguir a crítica da negação."],
r"""
### O problema

A tradição de Nāgārjuna (Madhyamaka, por volta do século II) pergunta se as coisas têm **essência própria** (*svabhāva*): um ser por si, independente de condições.

### O capítulo 1

O texto examina as formas de condição e recusa que o efeito surja **de si**, **de outro**, de ambos ou sem causa. Se o efeito estivesse já na condição, não surgiria; se fosse de todo alheio, qualquer coisa poderia produzi-lo.

### Alcance

A recusa é da **causalidade com essências**, não da experiência de que há dependência. A leitura de que Nāgārjuna nega tudo é contestada por muitos intérpretes.

### Método

O procedimento é mostrar que cada alternativa do adversário tem consequências que ele não aceita.
""",
[("svabhava","Essência própria (svabhāva)","Natureza independente de condições."),
 ("tetralema","Tetralema","Esquema de quatro alternativas (é; não é; é e não é; nem é nem não é). No capítulo 1, aplica-se à origem: de si, de outro, de ambos, sem causa.")],
"- Se o broto já estivesse na semente, nada novo surgiria; se fosse inteiramente outro, a semente não importaria.",
["Uma coisa dependente pode ter essência?","Refutar quatro opções prova qual tese?"],
["ref.nagarjuna.mmk.1"],["ref.aristoteles.fisica.2","ref.hume.investigacao.7"],"ref.sep.nagarjuna.sel",
[("Que é svabhāva?","Essência própria, independente de condições."),("Quais as quatro origens recusadas?","De si, de outro, de ambos, sem causa.")],
"Leia o capítulo 1 numa tradução comentada dos Versos.",
("LOGIC_EXERCISE","Reconstruir o exame","- Escreva o raciocínio por alternativas e diga o que o adversário deve aceitar em cada uma.",["c05","c08"]),
[S("*Svabhāva* designa:",["uma natureza própria, independente de condições","a ausência total de qualquer experiência","a regra moral do caminho budista","o conjunto das palavras de um texto"],"É o alvo da crítica do Madhyamaka.","c04","KNOWLEDGE"),
 S("O capítulo 1 recusa que o efeito surja:",["de si, de outro, de ambos ou sem causa","somente por decisão de um criador","apenas da matéria e nunca da forma","de um tempo anterior a qualquer mundo"],"São as quatro alternativas examinadas.","c03","INTERPRETATION"),
 S("Se o efeito já estivesse na condição, então:",["nada de novo surgiria","o efeito não teria qualquer nome","a causa seria posterior ao efeito","o adversário não teria condições"],"Surgir pede que algo antes não estivesse.","c05","ARGUMENTATION"),
 V("Há intérpretes que contestam a leitura de que Nāgārjuna nega toda experiência de dependência.",True,"A crítica visa essências, o que é discutido entre leitores.","c04","KNOWLEDGE"),
 S("O método do texto é:",["mostrar consequências inaceitáveis de cada alternativa","citar autoridades sem argumentar","definir e demonstrar a essência correta","observar a natureza em laboratório"],"Trabalha com as premissas do próprio oponente.","c13","CRITICAL_ANALYSIS"),
 D("ARGUMENT_CONSTRUCTION","Reconstrua a crítica a uma das quatro alternativas e avalie se ela atinge o que pretende.",["Alternativa.","Crítica reconstruída.","Avaliação."],"rub.argumento",["c05","c13"])])
u2=unit(MOD,2,"Vacuidade, originação dependente e duas verdades",2,
["Relacionar vacuidade e originação dependente.","Explicar as duas verdades.","Responder à acusação de niilismo."],
r"""
### A identificação

No capítulo 24, o texto liga a **originação dependente** à **vacuidade** e a chama também de designação dependente e caminho do meio. Ser vazio é ser dependente, não é não existir.

### Duas verdades

O capítulo distingue a verdade **convencional** e a **última**. Quem não percebe a distinção não compreende o ensino; sem apoiar-se na convencional, não se chega à última.

### A objeção e a resposta

O adversário diz: se tudo é vazio, não há nascimento, caminho nem ensino. A resposta inverte: justamente porque há dependência há mudança e caminho; com essências fixas, nada poderia transformar-se.

### Cautela

Há disputa entre escolas tibetanas e leitores modernos sobre como entender a verdade última.
""",
[("sunyata","Vacuidade (śūnyatā)","Ausência de essência própria."),
 ("duas-verdades","Duas verdades","A verdade convencional e a última.")],
"- A carroça é nomeada em dependência das partes: não é nada em si, e nem por isso nada faz.",
["Vacuidade é o mesmo que nada?","A doutrina se aplica a si mesma?"],
["ref.nagarjuna.mmk.24","ref.nagarjuna.mmk.15"],["ref.milindapanha.2-1-1"],"ref.sep.nagarjuna.sel",
[("Vazio quer dizer o quê?","Dependente, sem essência própria."),("As duas verdades?","Convencional e última.")],
"Leia o capítulo 24 e o capítulo 15.",
("SUMMARY","Reconstruir o diálogo","- Resuma a objeção do adversário e a inversão feita na resposta.",["c03","c08"]),
[S("No capítulo 24, vacuidade é ligada a:",["originação dependente","inexistência absoluta","uma substância única","um criador transcendente"],"Ser vazio é surgir em dependência.","c03","INTERPRETATION"),
 S("Sobre as duas verdades, o texto diz que:",["a convencional é necessária para chegar à última","a última pode ser alcançada sem a convencional","só a convencional é verdadeira de fato","ambas são nomes para a mesma opinião"],"A via para a última passa pela convencional.","c04","ARGUMENTATION"),
 S("A resposta ao niilismo sustenta que:",["com essências fixas é que nada mudaria","nada existe, logo não há objeção","a objeção é verdadeira e ignorada","só os sábios podem responder"],"A dependência torna possível mudança e caminho.","c05","ARGUMENTATION"),
 V("No Madhyamaka, dizer que uma coisa é vazia equivale a dizer que ela não existe de modo algum.",False,"É negar essência própria, não negar o surgimento dependente.","c04","ARGUMENTATION"),
 S("Há disputa entre intérpretes sobre:",["como entender a verdade última","se o texto foi escrito em verso","se há capítulos numerados na obra","se Nāgārjuna escreveu em sânscrito"],"As leituras divergem, e a controvérsia é reconhecida.","c13","CRITICAL_ANALYSIS"),
 D("ARGUMENT_CONSTRUCTION","A vacuidade é niilismo? Responda com o capítulo 24 e uma objeção.",["Objeção correta.","Resposta textual.","Avaliação."],"rub.argumento",["c08","c13"])])
u3=unit(MOD,3,"Daodejing e Wang Bi: ser e não-ser",2,
["Ler o par you e wu.","Explicar a leitura de Wang Bi.","Evitar projetar categorias alheias."],
r"""
### O texto

O *Daodejing* diz que o *dao* que pode ser dito não é o *dao* constante, e relaciona o **haver** (*you*) e o **não haver** (*wu*): as dez mil coisas nascem do haver, e o haver, do não haver (capítulo 40).

A atribuição a Laozi é tradicional; a autoria e a datação da obra são debatidas, e há versões manuscritas com variantes, inclusive no capítulo 40.

### Wang Bi

Wang Bi (século III) interpreta o *wu* como a **base** de que as coisas dependem: o que dá função ao ter forma não é, ele mesmo, uma forma entre as coisas. No capítulo 11, o vazio do cubo da roda é o que a faz útil.

### Cuidado

Traduzir *wu* por «nada» ou «não-ser» pode importar o vocabulário grego. A comparação exige declarar onde os termos divergem.
""",
[("you-wu","You e wu","Haver e não haver; presença e ausência."),
 ("dao","Dao","Caminho; o que, no texto, não cabe em definição fixa.")],
"- O vaso é útil pelo vazio que guarda; a parede é o que o delimita.",
["O não haver é uma coisa?","Que se perde ao traduzir por «não-ser»?"],
["ref.daodejing.1-11-40","ref.wangbi.laozi.1-40"],["ref.zhuangzi.1-2"],"ref.sep.daoismo.sel",
[("Capítulo 40?","O haver nasce do não haver."),("Wang Bi lê wu como?","Base de que as coisas dependem.")],
"Leia os capítulos 1, 11 e 40 do Daodejing e o comentário de Wang Bi aos capítulos 1 e 40.",
("COMPARISON","Comparar vocabulários","- Compare «não haver» com o não-ser de um texto grego e diga onde a comparação falha.",["c07","c02"]),
[S("No capítulo 40, o *Daodejing* relaciona as coisas ao:",["haver, que nasce do não haver","um criador que ordena tudo por leis","fogo, princípio de toda mudança","número como essência das coisas"],"A sequência vai das dez mil coisas ao haver e ao não haver.","c03","INTERPRETATION"),
 S("Para Wang Bi, o *wu* é:",["a base de que o que tem forma depende","a ausência completa de qualquer função","um objeto entre os demais objetos","o mesmo que um erro de percepção"],"Ele não é mais uma forma entre as coisas.","c04","ARGUMENTATION"),
 S("A imagem do cubo da roda mostra que:",["o vazio permite a função do que existe","o vazio é sempre um defeito técnico","a roda é uma essência independente","a madeira é a única coisa real"],"A utilidade depende do espaço vazio.","c05","INTERPRETATION"),
 V("Traduzir *wu* por «não-ser» pode introduzir pressupostos do vocabulário grego.",True,"Os termos têm histórias diferentes e a tradução carrega conceitos.","c07","CRITICAL_ANALYSIS"),
 S("A comparação responsável entre tradições pede:",["declarar onde os termos e problemas divergem","afirmar que todas dizem a mesma coisa","rejeitar qualquer comparação por princípio","escolher a mais antiga como correta"],"Sem isso, a semelhança verbal engana.","c13","CRITICAL_ANALYSIS"),
 D("AUTHOR_COMPARISON","Compare o não haver de Wang Bi com a vacuidade de Nāgārjuna, declarando o limite da comparação.",["Duas posições fiéis.","Semelhança.","Diferença.","Limite."],"rub.comparacao",["c07","c13"])])
u4=unit(MOD,4,"Comparação: dependência e substância",2,
["Comparar Aristóteles e Nāgārjuna sobre o que há de primário.","Explicitar o critério da comparação.","Avaliar o que cada posição pode responder."],
r"""
### A pergunta comum

**Há algo que exista por si e do qual o resto dependa?** Para Aristóteles nas *Categorias*, o indivíduo é o primário. Para o Madhyamaka, nada tem essência própria.

### Onde a comparação é firme

Ambos levam a sério a dependência: a qualidade depende da substância; para Nāgārjuna, tudo depende de condições.

### Onde ela é frágil

Os textos pertencem a projetos distintos: um quer classificar o que há; o outro, libertar da fixação. A «substância» aristotélica depende de causas sem deixar de ser primária no seu sentido; não é o mesmo que *svabhāva*.

### Critério

Comparar pede dizer qual sentido de «independência» está em jogo: não depender de um sujeito, ou não depender de condições.
""",
[("dependencia","Dependência","Relação em que um não pode ser ou ser pensado sem outro."),
 ("independencia","Independência","Ausência de um dado tipo de dependência.")],
"- A árvore não está em outra coisa (categoria), mas depende de água e luz (condições).",
["A substância aristotélica é vazia no sentido budista?","Qual sentido de independência importa?"],
["ref.aristoteles.categorias.5","ref.nagarjuna.mmk.15"],["ref.nagarjuna.mmk.24"],"ref.sep.nagarjuna.sel",
[("Que é independência nas Categorias?","Não ser dito de um sujeito nem estar em um."),("E no Madhyamaka?","Seria não depender de condições.")],
"Leia o capítulo 5 das Categorias e o capítulo 15 dos Versos.",
("COMPARISON","Comparar por problema","- Escreva a pergunta comum, o critério e o que cada posição responderia.",["c07","c08"]),
[S("A comparação deve começar por:",["uma pergunta comum e um critério declarado","uma tradução palavra por palavra","a escolha da posição vencedora","a data de composição das obras"],"Sem pergunta comum, comparam-se coisas diferentes.","c07","CRITICAL_ANALYSIS"),
 S("A independência da substância, nas *Categorias*, é sobretudo:",["não estar em um sujeito nem ser dita dele","não ter causa nenhuma no mundo","não sofrer qualquer mudança","ser anterior a todo o universo"],"É independência quanto ao sujeito, não quanto a causas.","c03","INTERPRETATION"),
 S("Para Nāgārjuna, o que depende de condições:",["não tem essência própria","é a única essência verdadeira","não pode ser nomeado de modo algum","é por isso uma substância primeira"],"A dependência exclui o ser por si.","c04","ARGUMENTATION"),
 V("«Não estar em um sujeito», critério das *Categorias*, é o mesmo que «não depender de condições».",False,"O primeiro critério diz respeito à relação com um sujeito; algo pode satisfazê-lo e ainda ter causas. Se isso torna as duas teses compatíveis é discutível.","c05","ARGUMENTATION"),
 S("Um limite da comparação é que:",["os textos têm projetos e fins distintos","ambos foram escritos na mesma língua","nenhum deles trata de dependência","um deles não usa argumentos"],"Os objetivos de cada obra mudam o sentido das teses.","c13","CRITICAL_ANALYSIS"),
 D("AUTHOR_COMPARISON","Há algo independente? Compare as duas respostas por um critério declarado.",["Pergunta comum.","Critério.","Fidelidade às duas.","Limite."],"rub.comparacao",["c07","c13"])])
module(6,"Vacuidade (Madhyamaka) e metafísica daoísta","Dependência sem essência, e haver e não haver.",[u1,u2,u3,u4])
