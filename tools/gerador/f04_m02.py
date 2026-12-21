from f04_common import *
MOD="f04.m02"
u1=unit(MOD,1,"Descartes: o método e a dúvida",2,
["Enunciar os quatro preceitos do método.","Explicar o alcance da dúvida e o argumento do gênio enganador.","Situar o que a certeza do *cogito* estabelece."],
r"""
### O projeto

**René Descartes** (1596–1650) quis dar às ciências um fundamento certo. No *Discurso do método* (1637), parte II, propõe quatro preceitos: aceitar só o que se apresente clara e distintamente; dividir as dificuldades; conduzir os pensamentos do simples ao composto; fazer revisões tão completas que nada se omita.

### A dúvida

Nas *Meditações* (1641), a dúvida é voluntária e metódica: os sentidos enganam às vezes; posso estar sonhando; e um **gênio maligno** poderia enganar-me até sobre o que parece mais evidente. F01 apresentou a primeira meditação.

### O ponto firme

Na segunda, mesmo enganado, **eu sou, eu existo** é verdadeiro sempre que o concebo. O que sou? Uma coisa que pensa. A certeza não diz ainda se há corpo nem se as demais ideias são verdadeiras.

### O problema do círculo

Na terceira meditação, Descartes prova a existência de Deus para garantir a regra das ideias claras e distintas. Arnauld perguntou se não se usa essa regra para provar Deus e Deus para garantir a regra: é o «círculo cartesiano», ainda discutido.
""",
[("metodo","Preceitos do método","Evidência, divisão, ordem e enumeração (*Discurso*, parte II)."),
 ("duvida-metodica","Dúvida metódica","Suspensão voluntária do assentimento para achar o que resiste a toda razão de duvidar."),
 ("circulo-cartesiano","Círculo cartesiano","Objeção de que Deus e a regra da evidência se garantem mutuamente.")],
"- Resolver um problema grande dividindo-o em partes e revisando cada passo é aplicação direta do segundo e do quarto preceitos.",
["A dúvida universal é possível de fato ou só um experimento?","O cogito é uma inferência ou uma intuição?"],
["ref.descartes.discurso.2","ref.descartes.meditacoes.m1","ref.descartes.meditacoes.m2","ref.descartes.meditacoes.m3","ref.descartes.meditacoes.objecoes"],[],None,
[("Quais são os quatro preceitos?","Evidência, divisão, ordem e enumeração."),("O que o cogito estabelece?","Que eu, coisa pensante, existo enquanto penso."),("O que é o círculo cartesiano?","Usar a evidência para provar Deus e Deus para garantir a evidência.")],
"Leia a parte II do Discurso e as Meditações Primeira, Segunda e Terceira; como complemento, a objeção de Arnauld sobre o círculo e a resposta.",
("LOGIC_EXERCISE","Reconstruir o círculo","- Formule a objeção do círculo em forma padrão e uma resposta possível.",["c05","c06"]),
[S("O primeiro preceito do método manda:",["não aceitar como verdadeiro o que não se apresente com evidência","seguir a autoridade dos antigos","começar pelo composto","confiar nos sentidos"],"*Discurso*, II.","c04","KNOWLEDGE"),
 S("O gênio maligno serve para:",["estender a dúvida até ao que parece evidente, como a matemática","provar que os sentidos nunca enganam","afirmar que Deus é enganador","substituir o argumento do sonho por uma tese metafísica definitiva"],"Meditação Primeira.","c09"),
 S("A objeção do círculo aponta que:",["a existência de Deus é usada para garantir a regra usada para prová-la","o cogito depende da existência dos corpos","o método dispensa a enumeração","a dúvida não pode começar"],"Objeção de Arnauld.","c06","ARGUMENTATION"),
 V("Na ordem das *Meditações*, a certeza do *cogito* vem antes de estar provado que há corpos.",True,"Os corpos só são tratados depois.","c09"),
 D("ARGUMENT_CONSTRUCTION","A objeção do círculo é decisiva? Reconstrua o argumento, apresente a melhor resposta que puder e conclua.",
   ["Reconstrói a objeção com premissas explícitas.","Apresenta uma resposta (por exemplo, distinguindo intuição atual de lembrança).","Avalia a resposta.","Conclui com razões."],"rub.argumento",["c05","c09"],("ARGUMENTATION","CRITICAL_ANALYSIS"))])
u2=unit(MOD,2,"Mente e corpo: Elisabeth pergunta a Descartes",2,
["Expor o argumento da distinção real entre mente e corpo.","Formular a objeção de Elisabeth sobre a interação.","Avaliar as respostas de Descartes."],
r"""
### A distinção

Na Meditação Sexta, Descartes argumenta que, como pode conceber clara e distintamente a mente sem o corpo e o corpo sem a mente, são substâncias realmente distintas, com a premissa de que Deus pode produzir separado tudo o que concebo distintamente: uma pensa, sem extensão; a outra é extensa, sem pensamento. Mas acrescenta que a mente não está no corpo como um piloto no navio: estão intimamente unidos.

### A pergunta de Elisabeth

**Elisabeth da Boêmia** (1618–1680), princesa palatina exilada nos Países Baixos, escreveu-lhe em maio de 1643: como pode a alma, sendo só substância pensante, mover o corpo, se todo movimento parece exigir impulso, contato e extensão?

### A resposta

Descartes recorre a noções primitivas: a extensão para o corpo, o pensamento para a alma e a **união** para os dois juntos, que se conheceria melhor pela vida comum e pelos sentidos que pela metafísica. Elisabeth não se dá por satisfeita e diz que lhe seria mais fácil conceder matéria à alma do que entender como um ser imaterial move um corpo.

### Importância

A correspondência mostra Elisabeth como interlocutora filosófica, não mera destinatária, e põe o problema da causalidade mental que ainda ocupa a filosofia da mente (F09, F14).
""",
[("distincao-real","Distinção real","Tese de que mente e corpo são substâncias que podem existir uma sem a outra."),
 ("problema-interacao","Problema da interação","Como algo imaterial pode causar movimento em algo extenso."),
 ("nocoes-primitivas","Noções primitivas","Extensão, pensamento e união, segundo a resposta de Descartes.")],
"- Decido levantar o braço e ele sobe: o dualista precisa dizer o que liga a decisão ao movimento.",
["Conceber separadamente basta para ser separável?","A resposta pela experiência da união resolve o problema?"],
["ref.elisabeth.correspondencia.1643","ref.descartes.meditacoes.m6"],[],"ref.shapiro.correspondence.sel",
[("O que Elisabeth pergunta?","Como a alma imaterial pode mover o corpo."),("Que três noções primitivas Descartes distingue?","Extensão, pensamento e união.")],
"Leia a Meditação Sexta e as cartas de maio e junho de 1643.",
("COMPARISON","Comparar argumento e objeção","- Alinhe cada premissa do argumento da distinção com o ponto que a objeção de Elisabeth pressiona.",["c07","c05"]),
[S("A objeção de Elisabeth em 1643 é que:",["não se vê como algo sem extensão pode impulsionar um corpo","o corpo não existe","a mente é extensa por definição","a união de alma e corpo nunca é sentida"],"Carta de maio de 1643.","c03"),
 S("Para Descartes, a união é conhecida melhor:",["pela vida comum e pelos sentidos","pela geometria","pela revelação apenas","pela física dos choques"],"Carta de junho de 1643.","c04"),
 V("Elisabeth declara que lhe seria mais fácil conceder matéria à alma do que entender como um ser imaterial move um corpo.",True,"Réplica de 1643.","c13","INTERPRETATION"),
 S("O argumento da distinção real parte de que:",["posso conceber clara e distintamente uma sem a outra","os sentidos mostram duas coisas","a alma é visível","os animais pensam"],"Meditação Sexta.","c05","ARGUMENTATION"),
 D("TEXT_INTERPRETATION","Interprete a troca de 1643: a pergunta de Elisabeth, a resposta de Descartes e a réplica. O que cada um pressupõe sobre causalidade? Indique o que é interpretação sua.",
   ["Formula a pergunta e seu pressuposto sobre o movimento.","Expõe a resposta pelas noções primitivas.","Expõe a insatisfação de Elisabeth.","Marca o que é interpretação."],"rub.interpretacao",["c03","c04"])],genre="Como se trata de correspondência, diga quem escreve a quem, o que responde e que réplica provoca.")
u3=unit(MOD,3,"Spinoza: uma só substância",2,
["Ler definições, axiomas e proposições da parte I da *Ética*.","Explicar por que há uma só substância.","Entender «Deus ou Natureza» sem reduzir a fórmula a slogans."],
r"""
### Ordem geométrica

**Baruch Spinoza** (1632–1677), nascido em Amsterdã numa família judaica de origem portuguesa e expulso da comunidade em 1656, escreveu a *Ética* «demonstrada à maneira dos geômetras», publicada postumamente em 1677.

### Substância, atributos, modos

Substância é o que existe em si e se concebe por si; atributo, o que o intelecto percebe como constituindo a sua essência; modo, uma afecção da substância. Deus é a substância de infinitos atributos (I, def. 6) e existe necessariamente (I, 11). Como tem todos os atributos e não há duas substâncias com o mesmo atributo (I, 5), nenhuma outra pode existir (I, 14). Tudo o que existe é em Deus (I, 15).

### Contra as causas finais

O apêndice da parte I critica a ideia de que Deus age em vista de fins, projeção do fato de que os humanos ignoram as causas e conhecem seus próprios apetites.

### «Deus ou Natureza»

A expressão *Deus sive Natura* aparece no prefácio da parte IV e em IV, 4. Se isso é panteísmo, ateísmo ou outra coisa é disputa antiga.
""",
[("substancia-modo","Substância e modo","O que é em si e o que é em outro (*Ética* I, defs. 3 e 5)."),
 ("monismo","Monismo da substância","Há uma só substância, Deus ou Natureza."),
 ("causas-finais","Causas finais","Explicação por fins, que Spinoza recusa para a natureza (I, apêndice).")],
"- Uma onda é um modo do mar: a analogia ajuda a ver a relação entre modo e substância, mas não é de Spinoza e pode enganar se se imaginar o mar como coisa extensa apenas.",
["As definições já contêm a conclusão?","É possível negar os fins na natureza e manter responsabilidade?"],
["ref.spinoza.etica.1"],["ref.maimonides.guia.1-50"],"ref.nadler.sel" if False else None,
[("O que é substância para Spinoza?","O que é em si e concebido por si."),("Por que há uma só substância?","Deus existe necessariamente e tem infinitos atributos, e não há duas substâncias com o mesmo atributo.")],
"Leia a parte I: definições, axiomas, proposições 1 a 15 e o apêndice.",
("LOGIC_EXERCISE","Traçar a demonstração de I, 14","- Faça um mapa das definições e proposições usadas para chegar a I, 14.",["c05","c04"]),
[S("Um modo, na *Ética*, é:",["uma afecção da substância, que existe em outro","uma segunda substância criada","um atributo infinito","um fim de Deus"],"I, def. 5.","c04"),
 S("A recusa de duas substâncias com o mesmo atributo é usada para:",["concluir que Deus é a única substância","provar o livre-arbítrio","distinguir corpo e alma como substâncias","fundar as causas finais"],"I, 5 e 14.","c05","ARGUMENTATION"),
 S("O apêndice da parte I explica a crença em causas finais por:",["ignorarmos as causas e projetarmos nossos apetites","uma revelação mal interpretada apenas","um erro dos geômetras","um decreto divino"],"I, apêndice.","c08"),
 V("Há consenso de que Spinoza é simplesmente ateu.",False,"É disputa antiga.","c10","CRITICAL_ANALYSIS")],genre="Como o texto é em ordem geométrica, indique de que definições e proposições o trecho depende.")
u4=unit(MOD,4,"Spinoza: afetos, servidão e liberdade",2,
["Explicar o *conatus*.","Distinguir paixões e ações.","Avaliar a ideia de liberdade como compreensão."],
r"""
### O esforço de perseverar

Cada coisa se esforça, quanto está em si, por perseverar no seu ser (III, 6); esse esforço é a sua essência atual (III, 7). O desejo, a alegria e a tristeza são os afetos fundamentais, pelos quais aumenta ou diminui a potência de agir (III, 11).

### Paixões e ações

Somos passivos quando sofremos afetos cuja causa adequada não somos nós; ativos quando entendemos adequadamente. Spinoza promete tratar as ações e apetites humanos como linhas, superfícies e corpos (III, prefácio): a fórmula «não rir, não lamentar, mas entender» (próxima de *Tratado político* I, 4) resume o espírito do projeto.

### Liberdade

Não há vontade livre sem causa. A liberdade é agir pela necessidade da própria natureza, e a mente a amplia ao formar ideias claras dos afetos (V, 3), culminando no amor intelectual de Deus (V, 36).

### Uma pergunta

Se tudo é necessário, o que significa progredir na liberdade? Intérpretes respondem de modos diferentes.
""",
[("conatus","Conatus","Esforço de cada coisa por perseverar no seu ser."),
 ("paixao-acao","Paixão e ação","Passividade ou atividade conforme sejamos ou não causa adequada.")],
"- A raiva que se dissolve um pouco quando entendemos por que o outro agiu é o tipo de experiência que V, 3 tem em vista.",
["Entender um afeto o transforma?","Liberdade sem escolha ainda é liberdade?"],
["ref.spinoza.etica.3-5"],["ref.spinoza.etica.1"],None,
[("O que é o conatus?","O esforço de perseverar no próprio ser."),("Quando somos ativos?","Quando somos causa adequada do que fazemos.")],
"Leia, na parte III, o prefácio, as definições 1 a 3 e as proposições 1, 3 e 6 a 11; o prefácio da parte IV; e, na parte V, as proposições 1 a 6 e 36 a 42.",
("REFLECTION","Testar a tese num afeto seu","- Descreva um afeto e o que muda quando você o explica por causas.",["c15","c08"]),
[S("Segundo III, 6, cada coisa:",["se esforça por perseverar no seu ser","tende a destruir-se","não tem essência","age sempre por fins externos"],"III, 6.","c03"),
 S("A liberdade, para Spinoza, é:",["agir pela necessidade da própria natureza, com compreensão adequada","escolher sem nenhuma causa","obedecer a um decreto arbitrário","não ter afetos"],"Ética I def. 7 e V.","c04"),
 S("A alegria é, na parte III, a passagem a:",["maior potência de agir","menor potência de agir","ausência de desejo","uma substância nova"],"III, 11.","c04","KNOWLEDGE"),
 V("Para Spinoza, os afetos devem ser explicados pelas mesmas leis que explicam o restante da natureza.",True,"III, prefácio.","c08","INTERPRETATION")],genre="Como o texto é em ordem geométrica, indique de que definições e proposições o trecho depende.")
u5=unit(MOD,5,"Leibniz: as mônadas",2,
["Explicar o que é uma mônada.","Entender a percepção e a harmonia preestabelecida.","Comparar com o dualismo e com o monismo."],
r"""
### Simples

**G. W. Leibniz** (1646–1716), na *Monadologia* (escrita em 1714), parte de que há compostos e, portanto, há **simples**: as mônadas, sem partes, extensão ou figura (§§ 1–3). Não começam nem acabam por composição.

### Sem janelas

As mônadas não têm janelas por onde algo entre ou saia (§ 7). Cada uma muda por um princípio interno e **percebe** o universo de seu ponto de vista; há percepções sem consciência (§ 14) e, em algumas, apercepção.

### Harmonia

Se não há influxo, o acordo entre o que se passa em mônadas diferentes vem de uma **harmonia preestabelecida** por Deus. Assim, Leibniz evita a interação causal que Elisabeth pressionava, mas paga outro preço: uma ordem global como premissa.
""",
[("monada","Mônada","Substância simples, sem partes, que percebe e apetece."),
 ("harmonia-preestabelecida","Harmonia preestabelecida","Acordo entre as substâncias sem causalidade entre elas.")],
"- Dois relógios ajustados de antemão marcam a mesma hora sem um agir no outro: imagem que o próprio Leibniz usa nos textos sobre o seu «sistema novo».",
["O que se ganha ao negar a causalidade entre substâncias?","Pode haver percepção sem consciência?"],
["ref.leibniz.monadologia.1-30"],["ref.spinoza.etica.1","ref.descartes.meditacoes.m6"],None,
[("O que é uma mônada?","Substância simples sem partes."),("Como se explica o acordo entre mônadas?","Pela harmonia preestabelecida.")],
"Leia os §§ 1 a 30, 49 a 52 e 78 a 81 da Monadologia.",
("COMPARISON","Comparar três metafísicas","- Compare Descartes, Spinoza e Leibniz quanto ao número e à natureza das substâncias.",["c07","c04"]),
[S("Dizer que as mônadas «não têm janelas» significa que:",["não recebem influxo causal umas das outras","não percebem nada","são corpos opacos","não mudam nunca"],"§ 7.","c03"),
 S("A harmonia preestabelecida explica:",["o acordo entre substâncias sem causalidade mútua","a extensão dos corpos","a origem dos afetos pela vontade","a dúvida metódica"],"Doutrina central.","c04"),
 S("As mônadas são simples porque:",["não têm partes","são átomos materiais indivisíveis","não têm qualidades","não existem fora do pensamento humano"],"§ 1.","c04","KNOWLEDGE"),
 V("Para Leibniz, toda percepção é consciente.",False,"§ 14 distingue percepção de apercepção.","c09","KNOWLEDGE")],genre="Como o texto é em aforismos, mostre como o aforismo se articula com os vizinhos.")
u6=unit(MOD,6,"Leibniz: razão suficiente e o melhor dos mundos",2,
["Distinguir os princípios de contradição e de razão suficiente.","Reconstruir o argumento da razão suficiente para Deus.","Avaliar a tese do melhor dos mundos possíveis."],
r"""
### Dois princípios

Os raciocínios fundam-se no princípio de **contradição** e no de **razão suficiente**, pelo qual nada é sem razão por que é assim e não de outro modo (§§ 31–32). Há verdades **de razão**, necessárias, e **de fato**, contingentes (§ 33).

### Deus

A série das coisas contingentes não se explica por dentro: a razão suficiente última está fora da série, num ser necessário (§§ 36–39).

### O melhor

Deus escolhe entre infinitos mundos possíveis o que tem mais perfeição (§§ 53–55). Voltaire satirizou, em *Cândido* (1759), um otimismo que repete que tudo está bem; a sátira não é por si uma refutação do argumento. O problema do mal volta em F12.
""",
[("razao-suficiente","Princípio de razão suficiente","Nada é sem uma razão por que é assim e não de outro modo."),
 ("verdades-razao-fato","Verdades de razão e de fato","Necessárias pela contradição do oposto; contingentes com oposto possível.")],
"- «Choveu» é verdade de fato; «um triângulo tem três lados» é verdade de razão.",
["Todo fato tem uma razão suficiente?","O melhor mundo possível é uma noção coerente?"],
["ref.leibniz.monadologia.31-90"],["ref.tomas.st.1-2-3"],None,
[("Quais são os dois grandes princípios?","Contradição e razão suficiente."),("Onde está a razão última da série contingente?","Num ser necessário fora da série.")],
"Leia os §§ 31 a 60 e 85 a 90.",
("LOGIC_EXERCISE","Reconstruir o argumento da contingência","- Coloque o argumento em forma padrão e compare com a terceira via de Tomás (F03).",["c05","c10"]),
[S("Uma verdade de fato é aquela cujo oposto:",["é possível","é contraditório","não se pode pensar","é sempre falso por definição"],"§ 33.","c04","KNOWLEDGE"),
 S("Para Leibniz, a razão suficiente da série contingente:",["está fora da série, num ser necessário","é a própria série, somada","é o acaso","é a sensação"],"§§ 37–38.","c05","ARGUMENTATION"),
 V("A sátira de *Cândido* é, por si só, uma refutação lógica do argumento de Leibniz.",False,"Sátira não é refutação.","c06","CRITICAL_ANALYSIS"),
 S("A escolha do melhor mundo se funda em que Deus:",["escolhe por razão o que tem mais perfeição","escolhe ao acaso","não pode conceber outros mundos","cria todos os possíveis"],"§§ 53–55.","c10")])
module(2,"Racionalismo","Descartes e Elisabeth da Boêmia, Spinoza e Leibniz.",[u1,u2,u3,u4,u5,u6])
