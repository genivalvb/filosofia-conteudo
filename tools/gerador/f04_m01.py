from f04_common import *
MOD="f04.m01"
u1=unit(MOD,1,"Bacon: os ídolos e o método",1,
["Situar a crítica de Bacon à filosofia das escolas.","Distinguir os quatro tipos de ídolos.","Avaliar a proposta de uma indução metódica."],
r"""
### Periodização

«Filosofia moderna» é um rótulo europeu para os séculos XVI a XVIII. Ele não descreve do mesmo modo a China dos Ming, o Irã safávida ou a Etiópia do século XVII, estudados no módulo m05.

### O programa

**Francis Bacon** (1561–1626), jurista e estadista inglês, publicou em 1620 o *Novum Organum*, cujo título responde ao *Organon* de Aristóteles. Sustenta que o saber herdado multiplica disputas sem aumentar o poder humano sobre a natureza e que conhecer exige obedecer à natureza para dominá-la (I, 1–3).

### Os ídolos

Antes do método é preciso limpar o entendimento das ilusões que o ocupam (I, 38–68):

- **ídolos da tribo**: tendências próprias da espécie, como supor mais ordem do que há e dar mais peso aos casos que confirmam;
- **ídolos da caverna**: vieses do indivíduo, por temperamento e educação;
- **ídolos do foro** (ou do mercado): enganos vindos das palavras e do comércio entre as pessoas;
- **ídolos do teatro**: sistemas filosóficos recebidos como peças encenadas.

### O método

Bacon propõe recolher e organizar observações e experimentos, comparar casos em que um fenômeno ocorre, não ocorre e varia, e subir gradualmente a axiomas. Não é a simples enumeração, que um único caso contrário derruba. Discute-se quanto o procedimento basta e que papel deixa a hipóteses.
""",
[("idolos","Ídolos","Fontes sistemáticas de erro que ocupam o entendimento (*Novum Organum* I, 38–68)."),
 ("inducao-baconiana","Indução metódica","Ascensão gradual a axiomas por tabelas e exclusões, distinta da enumeração simples.")],
"- Lembrar os acertos de um horóscopo e esquecer os erros é um caso do que Bacon põe entre os ídolos da tribo.",
["Há um ídolo que você reconhece no seu próprio raciocínio?","É possível observar sem nenhuma hipótese?","Saber é poder em que sentido?"],
["ref.bacon.novum.1-38"],[],None,
[("Quais são os quatro ídolos?","Tribo, caverna, foro e teatro."),("Que obra o título Novum Organum pretende substituir?","O Organon de Aristóteles."),("Por que a enumeração simples não basta?","Um caso contrário a derruba.")],
"Leia os aforismos 1 a 3, 38 a 68, 95 e 105 do livro I e 10 a 20 do livro II.",
("CONCEPT_STUDY","Identificar ídolos em exemplos","- Para cada tipo de ídolo, dê um exemplo atual e diga como se poderia corrigi-lo.",["c04","c06"]),
[S("Os enganos que nascem do uso das palavras são, para Bacon, ídolos:",["do foro","da tribo","da caverna","do teatro"],"I, 43 e 59–60.","c04","KNOWLEDGE"),
 S("Supor na natureza mais regularidade do que há é exemplo de ídolo:",["da tribo","da caverna","do teatro","do foro"],"I, 45.","c04"),
 S("A indução que Bacon propõe difere da enumeração simples porque:",["procede por comparação de casos e exclusão, subindo gradualmente","parte de definições evidentes e deduz delas","conta casos favoráveis até que sejam muitos","dispensa a experiência"],"I, 105; II, 11–18.","c05","ARGUMENTATION"),
 V("Para Bacon, os sistemas filosóficos recebidos pertencem aos ídolos do teatro.",True,"I, 44 e 61.","c02")],genre="Como o texto é em aforismos, mostre como o aforismo se articula com os vizinhos.")
u2=unit(MOD,2,"Galileu: o livro da natureza",2,
["Explicar a tese de que a natureza está escrita em linguagem matemática.","Distinguir qualidades que pertencem aos corpos das que dependem de quem sente.","Discutir a relação entre matemática e experiência."],
r"""
### A polêmica

*O ensaiador* (1623) é uma obra polêmica de **Galileu Galilei** (1564–1642) sobre os cometas. Nela estão duas passagens célebres para a filosofia.

### O livro da natureza

Contra quem busca a verdade na autoridade de um autor, Galileu diz que a filosofia está escrita no grande livro do universo, que só se entende aprendendo a língua em que foi escrito: a matemática, cujos caracteres são triângulos, círculos e outras figuras (§ 6).

### Qualidades

No § 48, distingue o que não se pode separar da noção de um corpo (figura, tamanho, lugar, movimento, número) do que, como sabores, odores e cócegas, existe em quem sente: retirado o animal, restariam só nomes para essas qualidades. A distinção reaparece em Descartes e, com o vocabulário de qualidades **primárias** e **secundárias**, em Boyle e Locke.

### Questões

Se a natureza é matemática, o que é a experiência para Galileu: ponto de partida, teste ou ilustração? Historiadores divergem sobre o peso dos experimentos e das idealizações (planos sem atrito) no seu trabalho.
""",
[("linguagem-matematica","Linguagem matemática da natureza","Tese de que o universo só se entende por meio de relações matemáticas."),
 ("qualidades-sensiveis","Qualidades sensíveis","Cores, sabores e odores como dependentes de quem sente, segundo *O ensaiador* § 48.")],
"- A pena faz cócegas, mas as cócegas não estão na pena: o exemplo é do próprio Galileu.",
["O que se perde ao descrever o mundo só por quantidades?","Uma idealização que não existe pode explicar o que existe?"],
["ref.galileu.ensaiador.6-48"],["ref.bacon.novum.1-38"],None,
[("Em que língua está escrito o livro do universo?","Na linguagem matemática."),("Que qualidades dependem de quem sente?","Sabores, odores, cores, cócegas.")],
"Leia o § 6 e o § 48 de O ensaiador.",
("COMPARISON","Comparar Galileu e Bacon","- Compare o papel da matemática e da observação em Bacon e em Galileu.",["c07","c09"]),
[S("No § 6 de *O ensaiador*, o universo é comparado a:",["um livro escrito em caracteres matemáticos","um animal dotado de alma","um relógio sem relojoeiro","um teatro de sombras"],"§ 6.","c03"),
 S("Para Galileu, as cócegas:",["existem em quem sente, não na pena","são uma qualidade da pena","são ilusão sem causa física","são idênticas à figura da pena"],"§ 48.","c04"),
 V("Galileu inclui a figura e o movimento entre o que não se separa da noção de corpo.",True,"§ 48.","c04"),
 S("A passagem do livro da natureza se dirige sobretudo contra:",["a busca da verdade na autoridade de um autor","o uso de instrumentos","o estudo da geometria","a observação do céu"],"Contexto polêmico do § 6.","c01")])
u3=unit(MOD,3,"Cavendish: matéria que percebe e limites do experimento",2,
["Situar Margaret Cavendish na filosofia natural do século XVII.","Explicar as suas reservas ao microscópio e à filosofia experimental.","Apresentar a tese de que a matéria é automotora e capaz de percepção."],
r"""
### Uma autora na filosofia natural

**Margaret Cavendish** (1623–1673), duquesa de Newcastle, publicou obras de filosofia natural em seu próprio nome, algo raro para uma mulher. Em 1666 saíram as *Observations upon Experimental Philosophy*, que discutem, entre outros, o programa experimental da época e a micrografia.

### Contra o excesso de confiança nos instrumentos

Cavendish sustenta que o microscópio pode deformar, mostra superfícies e não as causas internas, e não substitui o raciocínio. Não recusa toda observação: recusa que a arte instrumental dê, sozinha, o conhecimento da natureza.

### A matéria

Contra o mecanismo, defende que a natureza é material, mas que a matéria **se move por si** e tem, em graus diversos, percepção e razão. Não precisa, assim, de um espírito imaterial para explicar a ordem, nem de puros choques entre partes inertes.

### Como ler

Sua posição é às vezes aproximada de um vitalismo materialista ou de um panpsiquismo; são rótulos posteriores, úteis com cautela.
""",
[("mecanicismo","Mecanicismo","Explicação da natureza por figura, tamanho e movimento de partes."),
 ("materia-automotora","Matéria automotora","Tese de Cavendish de que a matéria se move por si e percebe.")],
"- Uma imagem ampliada de um piolho mostra pelos e articulações, mas não diz por que o animal se move: é o tipo de limite que ela aponta.",
["Um instrumento pode enganar de um modo que o olho não engana?","Atribuir percepção à matéria explica ou apenas renomeia?"],
["ref.cavendish.observations.sel"],["ref.bacon.novum.1-38"],"ref.broad.women.sel",
[("O que Cavendish objeta ao microscópio?","Pode deformar e não revela as causas internas."),("Que tese defende sobre a matéria?","Move-se por si e tem percepção.")],
"Nas Observações, leia as primeiras seções, em que ela discute o microscópio e os limites da observação artificial, e as que tratam da matéria que se move e percebe (numeração a conferir).",
("DEBATE","Debater o valor dos instrumentos","- Escreva o melhor argumento de um experimentalista contra Cavendish e a resposta dela.",["c13","c12"]),
[S("A reserva de Cavendish ao microscópio é que ele:",["pode deformar e não mostra as causas internas","é proibido pela religião","mostra demasiadas causas","só serve para o céu"],"Observations.","c09"),
 S("Contra o mecanicismo, Cavendish sustenta que a matéria:",["se move por si e percebe","é inerte e movida só por choques","não existe","é pura extensão sem atividade"],"Tese central de sua filosofia natural.","c04"),
 V("Cavendish recusa toda observação sensível como fonte de conhecimento.",False,"Recusa a suficiência da arte instrumental, não toda observação.","c09","CRITICAL_ANALYSIS"),
 S("Chamar sua posição de «panpsiquismo» é:",["aplicar um rótulo posterior, que pede cautela","usar o termo que ela mesma cunhou","identificar uma tese que ela combateu expressamente","impossível, pois nega a percepção na matéria"],"Cautela terminológica.","c02","CRITICAL_ANALYSIS")])
u4=unit(MOD,4,"Las Casas: a denúncia e a humanidade dos povos da América",2,
["Situar a *Brevíssima relação* na conquista da América.","Identificar os argumentos implícitos na denúncia.","Distinguir denúncia, testemunho e tratado filosófico."],
r"""
### O contexto

A conquista da América pôs em questão o direito de guerra, de domínio e de evangelização. **Bartolomé de las Casas** (1484–1566), dominicano e bispo de Chiapas, que antes tinha sido ele próprio colono com indígenas encomendados, dedicou a vida a combater a violência contra eles.

### A denúncia

A *Brevíssima relação da destruição das Índias*, publicada em 1552, descreve região após região matanças e escravização. É um texto de denúncia dirigido ao poder real: seus números e cenas servem a um fim e não devem ser lidos como estatística neutra, o que não autoriza negar a violência que documenta.

### O que há de filosófico

A denúncia pressupõe teses, desenvolvidas mais longamente em outras obras de Las Casas: os povos americanos são seres racionais, com sociedades próprias; a fé não se impõe pela força; uma guerra sem injúria prévia é injusta. Essas teses se apoiam na tradição escolástica do direito natural (F03). Las Casas também chegou a admitir, e depois rejeitou com arrependimento, o uso de africanos escravizados, o que complica qualquer retrato simples.
""",
[("guerra-justa","Guerra justa","Doutrina das condições em que a guerra seria moralmente permitida."),
 ("denuncia","Texto de denúncia","Escrito que visa mover um destinatário a agir, e que se lê levando em conta esse fim.")],
"- Perguntar «quem escreve, para quem e para quê» muda o que se pode extrair de um número citado.",
["Um texto interessado pode ser verdadeiro?","Que ideia de humanidade a denúncia pressupõe?"],
["ref.lascasas.relacao.prologo"],["ref.tomas.st.1-2-94"],None,
[("Em que ano foi publicada a Brevíssima relação?","1552."),("Que tese sobre a evangelização a denúncia pressupõe?","A fé não se impõe pela força.")],
"Leia o argumento, o prólogo, a introdução e o capítulo sobre a ilha Espanhola da Brevíssima relação.",
("REFLECTION","Refletir sobre testemunho e prova","- Escreva meia página sobre como avaliar o testemunho de um autor engajado.",["c15","c13"]),
[S("A *Brevíssima relação* é principalmente:",["um texto de denúncia dirigido ao poder real","um tratado de lógica","um relato de um conquistador em defesa própria","um comentário a Aristóteles"],"Gênero e destinatário.","c01","KNOWLEDGE"),
 S("Uma tese pressuposta pela denúncia é que:",["a fé não se impõe pela força","os povos americanos não são racionais","toda conquista é permitida com autorização real","a guerra dispensa injúria prévia"],"Base jurídico-moral.","c03"),
 V("Ler a *Brevíssima relação* como denúncia pede criticar as suas cifras sem negar a violência que ela documenta.",True,"Gênero e finalidade do texto.","c13","CRITICAL_ANALYSIS"),
 S("Sobre a escravização de africanos, Las Casas:",["chegou a admiti-la e depois rejeitou-a","sempre a defendeu","nunca tratou do assunto","foi o primeiro a condená-la, sem jamais tê-la admitido"],"Ponto que complica o retrato.","c01","KNOWLEDGE")],genre="Como é um texto de denúncia ou de defesa, diga a quem se dirige e o que quer obter.")
u5=unit(MOD,5,"Valladolid: Sepúlveda e Las Casas sobre a guerra",2,
["Reconstruir os argumentos de Sepúlveda pela justiça da guerra.","Reconstruir as respostas de Las Casas.","Avaliar os argumentos sem projetar o desfecho sobre o debate."],
r"""
### O debate

Em 1550–1551, em Valladolid, uma junta convocada por Carlos V ouviu **Juan Ginés de Sepúlveda** (c. 1490–1573), humanista e tradutor de Aristóteles, e Las Casas. Não houve um duelo presencial contínuo nem uma sentença conclusiva.

### Sepúlveda

No *Democrates alter*, apresenta causas pelas quais a guerra contra os índios seria justa: a sua condição que ele julga de «barbárie», que os faria servos por natureza (apoiando-se numa leitura de *Política* I); a punição de idolatria e de pecados contra a lei natural; a proteção de vítimas de sacrifícios; a preparação para a pregação da fé.

### Las Casas

Responde que «bárbaro» tem vários sentidos e que os povos americanos têm governo, leis e artes; que não cabe ao rei punir quem não é seu súdito na fé; que a guerra para salvar inocentes causaria males maiores; que a fé se propõe por persuasão.

### Avaliar

É possível achar os argumentos de Las Casas mais fortes e ainda perguntar quais pressupostos partilhava com o adversário, como o direito de evangelizar.
""",
[("servidao-natural","Servidão natural","Tese aristotélica de que há quem seja servo por natureza, invocada por Sepúlveda."),
 ("barbaro","Sentidos de «bárbaro»","Distinção usada por Las Casas para negar que o rótulo justifique a sujeição.")],
"- O argumento da proteção de inocentes reaparece em debates atuais sobre intervenção armada, o que convida a examiná-lo com cuidado.",
["Proteger inocentes justifica uma guerra? Em que condições?","Que pressuposto os dois partilham?"],
["ref.sepulveda.democrates.causas","ref.lascasas.disputa.replicas"],["ref.aristoteles.politica.1-3"] if False else [],None,
[("Quando foi a junta de Valladolid?","1550–1551."),("Cite duas causas de guerra alegadas por Sepúlveda.","Barbárie/servidão natural e punição de pecados contra a lei natural.")],
"Leia a exposição das causas de guerra no Democrates segundo e, no impresso de 1552 sobre a disputa, o sumário de Domingo de Soto, as objeções de Sepúlveda e as réplicas de Las Casas.",
("DEBATE","Montar o debate de Valladolid","- Formule cada causa de Sepúlveda como argumento e dê a resposta de Las Casas.\n- Diga qual premissa é mais vulnerável.",["c05","c13"]),
[S("Sepúlveda apoia parte de sua argumentação em:",["uma leitura da servidão natural em Aristóteles","o contrato social","o ceticismo pirrônico","a liberdade de consciência"],"*Política* I.","c02","KNOWLEDGE"),
 S("Contra a guerra para salvar vítimas de sacrifícios, Las Casas alega que:",["ela causaria males maiores que os evitados","não existe inocente","o rei não pode fazer guerra alguma","sacrifícios são permitidos pela lei natural"],"Argumento da proporção.","c05","ARGUMENTATION"),
 V("A junta de Valladolid proferiu uma sentença final clara a favor de Las Casas.",False,"Não houve decisão conclusiva.","c01"),
 D("TEXT_INTERPRETATION","Interprete o argumento de Sepúlveda pela justiça da guerra e a resposta de Las Casas a uma de suas causas. Indique o pressuposto que ambos partilham, se houver, e o que é interpretação sua.",
   ["Reconstrói ao menos duas causas alegadas por Sepúlveda.","Reconstrói a resposta de Las Casas a uma delas.","Identifica um pressuposto partilhado ou argumenta que não há.","Distingue texto e interpretação."],"rub.interpretacao",["c03","c08"])],genre="Como é um texto de denúncia ou de defesa, diga a quem se dirige e o que quer obter.")
module(1,"Renascimento, revolução científica e método","Bacon, Galileu e Cavendish sobre o método e a natureza; Las Casas, Sepúlveda e a controvérsia de Valladolid.",[u1,u2,u3,u4,u5])
