from f05_common import *
MOD="f05.m01"
u1=unit(MOD,1,"Fichte: idealismo ou dogmatismo",2,
["Explicar a alternativa posta por Fichte.","Entender o ponto de partida no eu.","Avaliar a ideia de uma escolha entre sistemas."],
r"""
### Duas vias

Na *Primeira introdução* à *Doutrina da ciência* (1797), Fichte sustenta que só há dois sistemas coerentes: o **idealismo**, que parte da inteligência (o eu), e o **dogmatismo**, que parte da coisa em si.

### A escolha

Nenhum pode refutar o outro por argumentos, porque divergem no princípio. A escolha depende, em parte, **do tipo de pessoa que se é**: quem se sente livre tende ao idealismo.

### Debate

Há quem veja nisso um convite ao subjetivismo; outros entendem que Fichte oferece ainda razões: o dogmatismo não explica a consciência.
""",
[("idealismo-fichte","Idealismo (Fichte)","Explicação da experiência a partir da inteligência."),
 ("dogmatismo","Dogmatismo","Explicação a partir da coisa em si.")],
"- Perguntar por que há experiência: partir das coisas ou do sujeito que as representa?",
["Uma escolha de princípio pode ser racional?","Que o idealismo explica que o outro não explica?"],
["ref.fichte.introducao.1-6"],["ref.kant.crp.prefacio-b"],"ref.sep.c-fichte.sel",
[("Quais são os dois sistemas?","Idealismo e dogmatismo."),("Do que depende a escolha?","Em parte, do tipo de pessoa que se é.")],
"Leia as seções 1 a 6 da Primeira introdução.",
("LOGIC_EXERCISE","Reconstruir a alternativa","- Formule o argumento de que há só duas vias e diga a premissa contestável.",["c05","c01"]),
[S("Segundo Fichte, o idealismo parte:",["da inteligência, o eu","da coisa em si exterior","da matéria em movimento","de um dado da tradição"],"A explicação da experiência começa pelo sujeito.","c04","INTERPRETATION"),
 S("Os dois sistemas não se refutam porque:",["divergem quanto ao próprio princípio","dizem as mesmas coisas em outros termos","nenhum usa qualquer argumento","um deles não foi formulado"],"Sem premissa comum, o confronto trava no ponto de partida.","c05","ARGUMENTATION"),
 S("Para Fichte, a escolha entre eles depende em parte:",["do tipo de pessoa que se é","do resultado de um experimento","da autoridade do mestre","da época em que se vive apenas"],"É a afirmação mais conhecida do texto.","c04","KNOWLEDGE"),
 V("Fichte sustenta que o dogmatismo explica a consciência tão bem quanto o idealismo.",False,"Ele argumenta que o dogmatismo não explica a consciência.","c04","INTERPRETATION"),
 S("Uma objeção à tese da escolha é que ela:",["parece deixar o princípio sem justificação","elimina qualquer sujeito","nega a existência de textos","só vale para a matemática"],"Fica a dúvida sobre a racionalidade da decisão.","c13","CRITICAL_ANALYSIS"),
 D("ARGUMENT_CONSTRUCTION","Há decisões filosóficas que argumentos não resolvem? Argumente a partir de Fichte.",["Alternativa de Fichte.","Tese própria.","Objeção."],"rub.argumento",["c07","c13"])])
u2=unit(MOD,2,"Hegel: o verdadeiro é o todo",2,
["Explicar a crítica ao saber imediato.","Entender a substância como sujeito.","Distinguir processo e resultado."],
r"""
### Contra o começo pronto

No prefácio da *Fenomenologia*, Hegel recusa que a verdade se diga numa tese isolada ou numa intuição imediata. «**O verdadeiro é o todo**»: o resultado só tem sentido com o caminho que o produziu.

### Substância e sujeito

A verdade deve ser apreendida não só como **substância**, mas também como **sujeito**: algo que se desenvolve por negação de suas formas parciais.

### Debate

Interpretações vão da metafísica do espírito a leituras que veem uma teoria das normas e das práticas de justificação.

### Como ler

O prefácio anuncia um programa antes de cumpri-lo. Convém distinguir o que ele afirma do que o restante da obra procura mostrar, percorrendo as figuras da consciência. A imagem do botão, da flor e do fruto serve para recusar que a verdade de uma forma seja simplesmente a falsidade da anterior: cada uma é um momento necessário de um mesmo processo.
""",
[("totalidade","O todo","A verdade inclui o processo de sua formação."),
 ("negacao-determinada","Negação determinada","A superação que conserva algo do que nega.")],
"- A flor nega o botão sem torná-lo um erro: o exemplo está no prefácio.",
["Uma tese isolada pode ser verdadeira?","O que se conserva ao superar?"],
["ref.hegel.fenomenologia.prefacio"],["ref.fichte.introducao.1-6"],"ref.sep.c-hegel.sel",
[("Que é o verdadeiro?","O todo."),("Substância e sujeito?","A verdade se desenvolve.")],
"Leia o prefácio.",
("SUMMARY","Resumir o método","- Explique com um exemplo seu a negação que conserva.",["c04","c03"]),
[S("No prefácio, Hegel afirma que o verdadeiro é:",["o todo","o imediato","a sensação","o nome"],"O resultado não vale sem o caminho.","c04","INTERPRETATION"),
 S("A verdade é também sujeito porque:",["se desenvolve por suas próprias negações","é apenas opinião de cada um","não muda nunca","é um objeto entre outros"],"Há um movimento interno.","c05","ARGUMENTATION"),
 S("O exemplo do botão e da flor ilustra:",["formas sucessivas que se completam","que só a flor existe","que o botão é falso","que nada se transforma"],"A sucessão é parte de um mesmo organismo.","c03","INTERPRETATION"),
 V("Para Hegel, a superação de uma forma por outra conserva algo do que é negado.",True,"A negação é determinada: conserva o que supera.","c04","ARGUMENTATION"),
 S("As interpretações do texto:",["vão da metafísica a teorias das normas","coincidem em todos os pontos","negam que haja prefácio","reduzem-no à matemática"],"É tema debatido.","c13","CRITICAL_ANALYSIS"),
 D("TEXT_INTERPRETATION","Explique, com suas palavras, por que um resultado sem o caminho seria, para Hegel, pobre. Apresente uma objeção.",["Tese fiel.","Razão textual.","Objeção."],"rub.interpretacao",["c03","c13"])],mins=(180,75))
u3=unit(MOD,3,"Hegel: dominação e servidão",2,
["Descrever a luta por reconhecimento.","Explicar a inversão entre senhor e servo.","Avaliar leituras posteriores."],
r"""
### Reconhecimento

Na seção sobre a autoconsciência, a consciência de si se satisfaz apenas em **outra** consciência que a reconheça. O encontro vira luta, e uma delas teme a morte e se submete.

### A inversão

O senhor depende do trabalho e do reconhecimento de quem não reconhece como igual; o servo, pelo **trabalho** e pelo medo vividos, forma uma consciência de si.

### Depois

A passagem foi retomada por Kojève, por marxistas e por Fanon. Essas leituras acentuam aspectos diversos e não devem ser confundidas com o texto.
""",
[("reconhecimento","Reconhecimento","Ser tomado como sujeito por outro sujeito."),
 ("trabalho-formativo","Trabalho formativo","O trabalho que transforma o objeto e quem trabalha.")],
"- Um chefe que só recebe elogios forçados não sabe o que vale: o elogio não vem de quem ele respeita.",
["Pode haver reconhecimento desigual?","O servo se liberta pelo trabalho?"],
["ref.hegel.fenomenologia.dominacao"],["ref.marx.manuscritos.alienado"],"ref.sep.c-hegel.sel",
[("Onde se satisfaz a consciência de si?","Em outra consciência."),("Que forma a consciência do servo?","O medo e o trabalho.")],
"Leia a seção sobre dominação e servidão.",
("REFLECTION","Testar a inversão","- Descreva uma relação em que o dominante depende do dominado.",["c04","c13"]),
[S("A consciência de si, no texto, busca:",["o reconhecimento de outra consciência","a posse de objetos apenas","o silêncio do mundo","uma lei matemática"],"Só outro sujeito reconhece.","c04","INTERPRETATION"),
 S("A posição do senhor é instável porque:",["depende de quem não reconhece como igual","não possui nada","trabalha mais que o servo","não teme a morte"],"O reconhecimento obtido não vale o esperado.","c05","ARGUMENTATION"),
 S("O servo forma uma consciência de si por meio de:",["medo vivido e trabalho","riqueza herdada","contrato entre iguais","contemplação solitária"],"O trabalho marca o objeto e o próprio trabalhador.","c04","KNOWLEDGE"),
 V("Na passagem, é pelo trabalho que o servo chega a uma forma de consciência independente.",True,"O trabalho, junto ao medo, forma a consciência do servo.","c04","INTERPRETATION"),
 S("Uma questão em aberto é se:",["o trabalho basta para libertar o servo","o texto menciona qualquer luta","há duas consciências","o medo aparece"],"A passagem não descreve uma libertação política.","c13","CRITICAL_ANALYSIS"),
 D("ARGUMENT_CONSTRUCTION","O reconhecimento exige igualdade? Argumente com a passagem.",["Estrutura do argumento de Hegel.","Tese.","Objeção."],"rub.argumento",["c07","c08"])])
u4=unit(MOD,4,"Hegel: eticidade e Estado",3,
["Distinguir moralidade e eticidade.","Situar família, sociedade civil e Estado.","Avaliar a relação entre liberdade e instituições."],
r"""
### Eticidade

Na *Filosofia do direito*, a **eticidade** (*Sittlichkeit*) é a liberdade realizada em instituições: **família**, **sociedade civil** e **Estado**.

### O Estado

Para Hegel, o Estado é a efetividade da ideia ética; nele os interesses particulares devem reconciliar-se com o universal.

### Debate

Foi lido como apologia do Estado prussiano e, por outros, como teoria de liberdade institucional. A divergência continua.
""",
[("eticidade","Eticidade","Liberdade concretizada em instituições."),
 ("sociedade-civil","Sociedade civil","Esfera das necessidades e interesses particulares.")],
"- Ter direitos sem uma família, um ofício e um tribunal onde se apliquem é uma liberdade vazia.",
["As instituições limitam ou realizam a liberdade?","O indivíduo pode opor-se ao Estado?"],
["ref.hegel.direito.142-157"],["ref.rousseau.contrato.1-2"],"ref.sep.c-hegel.sel",
[("Três momentos da eticidade?","Família, sociedade civil, Estado."),("Que é o Estado?","Efetividade da ideia ética.")],
"Leia os parágrafos indicados.",
("COMPARISON","Comparar com Rousseau","- Compare liberdade em Rousseau e em Hegel.",["c07","c08"]),
[S("Eticidade designa:",["a liberdade realizada em instituições","a consciência moral isolada","as regras da lógica","o sentimento de cada um"],"É a esfera concreta da vida ética.","c04","KNOWLEDGE"),
 S("Os três momentos são:",["família, sociedade civil e Estado","arte, religião e ciência","ser, nada e devir","tese, hipótese e lei"],"É a divisão da eticidade.","c04","KNOWLEDGE"),
 S("No Estado, segundo Hegel:",["interesses particulares se reconciliam com o universal","toda particularidade desaparece","não há leis","só vale a força"],"A reconciliação é o ideal.","c05","ARGUMENTATION"),
 V("Para Hegel, a sociedade civil é um momento da eticidade distinto do Estado.",True,"A eticidade se articula em família, sociedade civil e Estado.","c04","KNOWLEDGE"),
 S("Uma crítica possível é que:",["o indivíduo pode ficar sem critério contra o Estado","a família não é mencionada","não há sociedade civil","a liberdade é negada"],"É a preocupação liberal frequente.","c13","CRITICAL_ANALYSIS"),
 D("ARGUMENT_CONSTRUCTION","A liberdade precisa de instituições? Argumente e considere uma objeção liberal.",["Tese.","Argumento.","Objeção."],"rub.argumento",["c08","c13"])])
module(1,"Hegel e o idealismo alemão","Do ponto de partida de Fichte à eticidade de Hegel.",[u1,u2,u3,u4])
