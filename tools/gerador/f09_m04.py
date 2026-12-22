from f09_common import *
MOD="f09.m04"
u1=unit(MOD,1,"Aristóteles: a alma como forma do corpo",2,
["Explicar o hilemorfismo aplicado à alma.","Contrastar com o dualismo.","Discutir a questão do intelecto."],
r"""
### A definição

No livro II do *De anima*, a alma é a **primeira atualidade** (forma) de um corpo natural que tem vida em potência. Assim como não se pergunta se a cera e a figura são uma só coisa, não se deve separar alma e corpo como duas coisas acidentalmente juntas.

### Capacidades

Nutrição, percepção e pensamento são capacidades organizadas em níveis; o vivente mais complexo tem as anteriores.

### O intelecto

Aristóteles deixa aberta, em termos difíceis, a relação do intelecto com um órgão. Intérpretes antigos, árabes e latinos discordaram sobre se ele é separável. A discussão principal está no livro III, fora desta leitura.

### Uma comparação útil

A posição não é dualista, mas tampouco reduz a alma à matéria: a forma não é um pedaço de matéria.
""",
[("hilemorfismo","Hilemorfismo","Composição das coisas naturais por matéria e forma."),
 ("atualidade-primeira","Atualidade primeira","A forma que torna um corpo apto a exercer funções vitais.")],
"- Se o olho fosse um animal, a visão seria a sua alma: um olho que já não pode ver, como um olho de pedra, só se chama olho por homonímia.",
["A alma poderia existir sem o corpo?","O que a forma explica que a matéria não explica?"],
["ref.aristoteles.de-anima.2-1-4"],["ref.avicena.nafs.1-1"],"ref.sep.dualismo.sel",
[("Que é a alma, no De anima II?","A forma ou primeira atualidade de um corpo vivo."),("É dualismo?","Não: alma e corpo não são duas coisas justapostas.")],
"Leia o livro II do De anima, capítulos 1 a 4.",
("CONCEPT_STUDY","Explicar com um exemplo novo","- Aplique matéria e forma a um artefato e a um vivente e marque a diferença.",["c04","c08"]),
[S("No *De anima* II, a alma é:",["a forma de um corpo com vida em potência","uma substância estranha presa ao corpo","o cérebro descrito em termos físicos","o conjunto das lembranças acumuladas"],"A alma é a atualidade do corpo vivo.","c03","INTERPRETATION"),
 S("A comparação da cera e da figura serve para:",["mostrar que a pergunta pela unidade é mal posta","provar que a alma é feita de matéria mole","defender que a alma pode mudar de corpo","ilustrar que a percepção é ilusória"],"Forma e matéria não são duas coisas justapostas.","c04","ARGUMENTATION"),
 S("A posição de Aristóteles quanto ao intelecto:",["é difícil e foi interpretada de modos opostos","afirma sem dúvida que ele é o sangue","nega que o pensamento exista no vivente","é idêntica à de Descartes em tudo"],"A separabilidade é controvertida.","c04","KNOWLEDGE"),
 V("O hilemorfismo identifica a forma com uma porção de matéria.",False,"A forma é organização e função, não um pedaço.","c04","ARGUMENTATION"),
 S("Comparado ao dualismo, o hilemorfismo dispensa a tarefa de:",["explicar como duas coisas separadas interagem","usar a noção de capacidade dos viventes","falar em percepção e nutrição dos animais","distinguir entre vivo e não vivo"],"Sem duas substâncias, o problema da interação muda de forma.","c13","CRITICAL_ANALYSIS"),
 D("AUTHOR_COMPARISON","Compare a alma como forma com a alma como substância separada: o que cada uma explica melhor?",["Posições fiéis.","Critério.","Juízo justificado."],"rub.comparacao",["c07","c08"])])
u2=unit(MOD,2,"Descartes, Elisabeth e Conway: o problema da interação",2,
["Reconstruir o argumento da distinção real.","Apresentar a objeção de Elisabeth.","Comparar com o monismo de Conway."],
r"""
### A distinção

Na sexta meditação, Descartes argumenta que posso conceber clara e distintamente a mente sem extensão e o corpo sem pensamento; o que assim se concebe pode existir separado.

### Elisabeth

Em 1643, a princesa Elisabeth da Boêmia pergunta como algo sem extensão pode mover o corpo, se o movimento parece exigir contato ou extensão. A correspondência mostra uma objeção precisa, que Descartes responde com a ideia de uma noção primitiva de união.

### Conway

Anne Conway, em tratado publicado postumamente em 1690, recusa a separação radical: espírito e corpo seriam de uma mesma substância, diferindo em grau, o que evita a lacuna entre tipos opostos.

### Debate

A força do argumento cartesiano depende de a concebibilidade provar possibilidade.
""",
[("distincao-real","Distinção real","Entre coisas que podem existir separadas."),
 ("problema-interacao","Problema da interação","Como mente imaterial e corpo se afetam.")],
"- Quero mexer o braço, e ele se mexe: o que une as duas coisas?",
["Conceber separado garante poder existir separado?","O monismo de Conway resolve ou desloca o problema?"],
["ref.descartes.meditacoes.m6","ref.elisabeth.correspondencia.1643","ref.conway.principles.6-9"],[],"ref.sep.dualismo.sel",
[("Qual é a objeção de Elisabeth?","Como o imaterial move o corpo sem extensão ou contato."),("Que propõe Conway?","Espírito e corpo como graus de uma mesma substância.")],
"Leia a sexta meditação, as cartas de 1643 e o trecho de Conway.",
("DEBATE","Debater a interação","- Escreva a posição de Elisabeth, a resposta de Descartes e sua avaliação.",["c13","c07"]),
[S("O argumento cartesiano da distinção usa a premissa:",["o concebido separadamente pode existir separado","o que se percebe com os sentidos é real","o que não tem causa não pode ser pensado","toda substância é necessariamente extensa"],"A concebibilidade fundamenta a possibilidade.","c05","ARGUMENTATION"),
 S("A objeção de Elisabeth pergunta:",["como o imaterial pode mover o corpo","se o corpo tem cor quando não é visto","se a mente dorme durante a noite","por que há tantas línguas no mundo"],"Mover pede contato ou extensão, que a mente não teria.","c03","INTERPRETATION"),
 S("Conway recusa a separação radical porque:",["espírito e corpo diferem em grau, não em tipo oposto","só existe o espírito e o corpo é sonho","só existe matéria e o resto é palavra","a mente é o único objeto conhecido"],"Um mesmo gênero de substância permite o contato entre eles.","c04","KNOWLEDGE"),
 V("Elisabeth da Boêmia formulou sua objeção em correspondência com Descartes em 1643.",True,"A troca de cartas começa nesse ano.","c02","KNOWLEDGE"),
 S("Um ponto fraco a discutir no argumento de Descartes é:",["se o concebível implica o possível","se a lógica pode ser usada em metafísica","se a sexta meditação tem seis partes","se o braço é composto de ossos"],"A passagem da concepção à possibilidade é a premissa disputada.","c13","CRITICAL_ANALYSIS"),
 D("ARGUMENT_CONSTRUCTION","Avalie a objeção de Elisabeth: a união como noção primitiva responde a ela?",["Objeção correta.","Resposta avaliada.","Conclusão justificada."],"rub.argumento",["c08","c13"])])
u3=unit(MOD,3,"Ryle e o funcionalismo",3,
["Explicar o erro categorial.","Apresentar a tese da múltipla realização.","Avaliar o que o funcionalismo deixa de fora."],
r"""
### Ryle

Em *O conceito de mente*, Ryle ataca o que chama de dogma do **fantasma na máquina**. Procurar a mente como mais uma coisa ao lado do corpo seria um **erro categorial**, como visitar colégios e bibliotecas e perguntar onde fica «a universidade».

### Funcionalismo

Putnam (1967) propõe que estados como dor se individuam por seu **papel** (causas, efeitos e relações) e podem ser **realizados** por diferentes estruturas físicas. Isso dificulta identificar dor com um único processo cerebral.

Ryle é frequentemente lido como behaviorista lógico. A múltipla realização visa sobretudo a teoria da identidade entre mente e cérebro (Place, Smart). O próprio Putnam depois criticou o funcionalismo.

### Uma dificuldade

Pode haver um sistema com o papel adequado e sem experiência? A questão leva ao problema da consciência.
""",
[("erro-categorial","Erro categorial","Atribuir a algo um tipo lógico que não lhe cabe."),
 ("multipla-realizacao","Múltipla realização","Um mesmo estado funcional pode ter bases físicas diferentes.")],
"- Um visitante vê prédios e pergunta onde está a universidade: erra o tipo de coisa que procura.",
["O papel esgota o que é sentir dor?","Máquinas poderiam ter estados mentais?"],
["ref.ryle.concept.1","ref.putnam.predicates.integral"],["ref.descartes.meditacoes.m6"],"ref.sep.funcionalismo.sel",
[("Que é erro categorial?","Procurar algo como se fosse de outro tipo."),("Que é múltipla realização?","Mesmo papel, bases físicas diferentes.")],
"Leia o capítulo 1 de Ryle e o artigo de Putnam.",
("LOGIC_EXERCISE","Reconstruir a múltipla realização","- Formule o argumento contra identificar dor com um processo cerebral específico.",["c05","c08"]),
[S("Ryle chama o dualismo de dogma do:",["fantasma na máquina","sujeito transcendental","homúnculo no crânio","motor imóvel"],"É a imagem que ele combate no capítulo 1.","c03","KNOWLEDGE"),
 S("O exemplo da universidade ilustra:",["um erro sobre o tipo de coisa procurada","que instituições não existem de fato","que os prédios são mentais por natureza","que só o que se vê é real"],"A universidade não é um prédio a mais.","c04","INTERPRETATION"),
 S("A múltipla realização é usada contra:",["identificar um estado mental com um único processo físico","qualquer explicação física de qualquer fenômeno","a ideia de que há causas no comportamento","o uso de psicologia na investigação científica"],"Se vários suportes realizam dor, a identidade um a um falha.","c05","ARGUMENTATION"),
 V("Para o funcionalismo, o estado mental se individua pelo seu papel causal e relacional.",True,"É a tese central apresentada por Putnam.","c04","ARGUMENTATION"),
 S("Um desafio ao funcionalismo pergunta se:",["um sistema com o papel certo poderia não sentir nada","toda causa precede o efeito no tempo","os computadores consomem energia elétrica","os nomes têm referência em toda língua"],"É a dificuldade da experiência consciente.","c13","CRITICAL_ANALYSIS"),
 D("ARGUMENT_CONSTRUCTION","Um sistema com o papel da dor sentiria dor? Argumente e considere uma objeção.",["Tese.","Argumento.","Objeção."],"rub.argumento",["c08","c13"])])
u4=unit(MOD,4,"Consciência: Nagel e Jackson",3,
["Explicar o caráter subjetivo da experiência.","Reconstruir o argumento de Mary.","Escrever um ensaio com objeção."],
r"""
### Nagel

Em 1974, Nagel argumenta que há consciência quando há **algo que é como ser** aquele organismo. Saber muito sobre a ecolocalização do morcego não nos daria o ponto de vista dele; uma explicação física deixaria, por ora, esse caráter de fora.

### Jackson

Em 1982, Jackson imagina Mary, que sabe tudo o que a ciência física diz sobre a cor, mas viveu num quarto preto e branco. Ao ver o vermelho, parece aprender algo. Logo, concluía ele então, há fatos além dos físicos. Jackson depois **mudou de posição**.

### Réplicas

Alguns dizem que Mary ganha uma **habilidade** (imaginar, reconhecer), não um fato novo; outros, que conhece o mesmo fato sob um modo novo.
""",
[("carater-subjetivo","Caráter subjetivo","O que é, para o sujeito, ter a experiência."),
 ("qualia","Qualia","Aspectos qualitativos da experiência.")],
"- Quem nunca provou café pode saber tudo sobre ele e ainda não saber que gosto tem.",
["Há um saber que só a experiência dá?","Se é habilidade, o argumento falha?"],
["ref.nagel.bat.integral","ref.jackson.qualia.integral"],["ref.ryle.concept.1"],"ref.sep.consciencia.sel",
[("Que argumenta Nagel?","Há algo que é como ser um sujeito, que a explicação objetiva não capta."),("Quem é Mary?","Cientista da cor que nunca viu o vermelho.")],
"Leia o artigo de Nagel e o de Jackson.",
("ESSAY","Ensaio sobre Mary","- Escreva um ensaio de 700 a 1.000 palavras: o que Mary aprende ao ver o vermelho?\n- Inclua uma objeção forte e sua resposta.",["c14","c13"]),
[S("Para Nagel, há consciência quando:",["há algo que é como ser o organismo","há um cérebro com muitos neurônios","o comportamento é previsível","o sujeito fala sobre si mesmo"],"O critério é o ponto de vista subjetivo.","c03","INTERPRETATION"),
 S("O argumento de Mary pretende mostrar que:",["há algo a saber além dos fatos físicos","a ciência da cor é completamente falsa","quem vê em preto e branco não pensa","a memória substitui a experiência"],"Se ela aprende um fato novo, o saber físico não era completo.","c05","ARGUMENTATION"),
 S("A réplica da habilidade sustenta que Mary:",["adquire um saber-como, não um fato novo","aprende um fato físico que ignorava","não aprende absolutamente nada ao sair","já via o vermelho em seu quarto"],"Ela passa a poder reconhecer e imaginar a cor.","c13","CRITICAL_ANALYSIS"),
 V("Jackson continua a sustentar que o argumento de Mary refuta o fisicalismo.",False,"Ele depois reviu a posição.","c02","KNOWLEDGE"),
 S("Nagel não afirma que:",["o fisicalismo é demonstravelmente falso","há um caráter subjetivo na experiência","falta hoje um modo de explicar fisicamente a experiência","o morcego percebe por ecolocalização"],"Ele diz que não compreendemos como seria verdadeiro, não que é falso.","c04","INTERPRETATION"),
 D("ESSAY","Ensaio: o que Mary aprende? Defenda uma tese, considere a melhor objeção e responda.",["Tese clara.","Reconstrução fiel do argumento.","Objeção forte.","Resposta."],"rub.ensaio-geral",["c14","c13"])],mins=(120,150))
module(4,"Mente e corpo","De Aristóteles e Descartes ao funcionalismo e ao problema da consciência.",[u1,u2,u3,u4])
