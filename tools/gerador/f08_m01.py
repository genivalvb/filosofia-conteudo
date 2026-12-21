from f08_common import *
MOD="f08.m01"
u1=unit(MOD,1,"Conhecer e opinar: do Mênon ao Teeteto",2,
["Distinguir opinião verdadeira de conhecimento.","Reconstruir a proposta de que conhecimento é opinião verdadeira com explicação.","Avaliar as dificuldades dessa proposta."],
r"""
### A pergunta

Quem acerta por sorte o caminho para uma cidade sabe o caminho? No *Mênon*, Sócrates diz que a **opinião verdadeira** guia tão bem quanto a ciência enquanto se mantém, mas tende a fugir; torna-se conhecimento quando amarrada por um **raciocínio sobre a causa**.

### O Teeteto

O diálogo (estudado em F02) examina três definições: conhecimento é percepção; é opinião verdadeira; é opinião verdadeira acompanhada de **explicação** (*logos*). A terceira é examinada em vários sentidos de *logos*, e nenhum resolve: o diálogo termina sem definição.

### Por que importa

A fórmula «crença verdadeira justificada», discutida no século XX (módulo 4), costuma ser ligada a essas páginas. A ligação é útil, mas aproximada: *logos* e «justificação» não são a mesma noção, e Platão recusa a última proposta examinada.
""",
[("opiniao-verdadeira","Opinião verdadeira","Crença que acerta sem que se possua o conhecimento."),
 ("logos-explicacao","Explicação (logos)","O que se acrescentaria à opinião verdadeira para haver conhecimento.")],
"- Um jurado convencido por um orador hábil pode acertar o veredito sem saber o que ocorreu (exemplo do Teeteto).",
["O acerto por sorte tem menos valor? Por quê?","Que tipo de explicação bastaria?"],
["ref.platao.menon.97-98","ref.platao.teeteto.200-210"],[],"ref.sep.conhecimento.sel",
[("O que amarra a opinião verdadeira no Mênon?","O raciocínio sobre a causa."),("Como termina o Teeteto?","Sem uma definição aceita.")],
"Leia o trecho do Mênon sobre opinião verdadeira e ciência e a terceira parte do Teeteto.",
("LOGIC_EXERCISE","Reconstruir o exame da terceira definição","- Escreva a definição proposta, um dos sentidos de logos e a objeção feita a ele.",["c05","c04"]),
[S("No *Mênon*, a opinião verdadeira difere da ciência porque:",["não está fixada por um raciocínio e pode escapar","é sempre falsa","não serve para agir","vem só dos sentidos"],"97a–98b.","c09"),
 V("O *Teeteto* termina com uma definição de conhecimento aceita pelos interlocutores.",False,"Termina em aporia.","c09","INTERPRETATION"),
 S("O exemplo do jurado pretende mostrar que:",["pode haver opinião verdadeira sem conhecimento","toda persuasão produz conhecimento","não existe opinião verdadeira","só a testemunha mente"],"201a–c.","c05","ARGUMENTATION"),
 S("Identificar sem mais o *logos* do Teeteto com a «justificação» contemporânea é:",["uma aproximação que exige cautela","uma tradução exata e incontroversa","impossível de discutir","a tese explícita de Platão sobre Gettier"],"Cuidado histórico.","c13","CRITICAL_ANALYSIS")])
u2=unit(MOD,2,"Verdade: correspondência, coerência, prática",2,
["Expor três concepções de verdade.","Distinguir definição de verdade e critério de verdade.","Aplicar a distinção a casos."],
r"""
### Três respostas

A concepção de **correspondência** tem formulação clássica na *Metafísica* de Aristóteles: dizer que o que é não é, ou que o que não é é, é falso; dizer que o que é é, e que o que não é não é, é verdadeiro. Concepções de **coerência** ligam a verdade ao acordo de um juízo com um sistema de juízos. Os **pragmatistas** (Peirce, James, F07) ligam a verdade ao que se confirma na investigação ou na experiência, em versões bem diferentes entre si.

### Definição e critério

Uma coisa é dizer **o que é** ser verdadeiro; outra, **como reconhecemos** o verdadeiro. A coerência pode ser bom critério sem ser a definição.

### Dificuldades

Correspondência: o que são os fatos e como compará-los com as crenças? Coerência: não pode haver dois sistemas coerentes e incompatíveis? Pragmatismo: o útil e o verdadeiro não se separam às vezes?
""",
[("correspondencia","Correspondência","Ser verdadeiro é dizer as coisas como são."),
 ("coerencia-verdade","Coerência","Verdade ligada ao acordo num sistema de juízos."),
 ("definicao-criterio","Definição e critério","O que a verdade é e como a reconhecemos são perguntas distintas.")],
"- Um romance inteiramente coerente não se torna por isso um relato verdadeiro.",
["Que dificuldade lhe parece mais séria?","É possível ter critério sem definição?"],
["ref.aristoteles.metafisica.4-7","ref.russell.problemas.cap12","ref.james.pragmatism.6"],[],"ref.sep.verdade.sel",
[("Que é a distinção entre definição e critério?","O que é a verdade versus como reconhecê-la."),("Qual objeção clássica à coerência?","Sistemas coerentes e incompatíveis.")],
"Leia o trecho da Metafísica IV sobre o verdadeiro e o falso (Γ 7), o capítulo XII de Os problemas da filosofia, de Russell, e a conferência VI de Pragmatismo, de James.",
("COMPARISON","Comparar três concepções","- Para cada uma, dê a tese, um caso favorável e uma dificuldade.",["c07","c04"]),
[S("Segundo a formulação de Aristóteles, é verdadeiro:",["dizer que o que é é e que o que não é não é","dizer o que agrada","o que a maioria repete","o que não contradiz nada que se disse antes"],"Γ 7.","c04","KNOWLEDGE"),
 S("«Duas histórias internamente coerentes se contradizem.» Isso é objeção a:",["identificar verdade com coerência","distinguir definição e critério","dizer que há proposições falsas","a lógica silogística"],"Objeção clássica.","c05","ARGUMENTATION"),
 V("Usar a coerência como critério obriga a definir a verdade como coerência.",False,"Critério e definição diferem.","c05","CRITICAL_ANALYSIS"),
 S("Alguém diz: «essa crença me conforta, logo é verdadeira». O problema é que:",["o conforto não mostra que as coisas são como a crença diz","nenhuma crença pode confortar","crenças confortáveis são sempre falsas","o pragmatismo define a verdade como correspondência"],"Utilidade e verdade.","c13","CRITICAL_ANALYSIS")])
u3=unit(MOD,3,"A ética da crença: Clifford e James",2,
["Reconstruir a tese de Clifford.","Reconstruir a resposta de James.","Avaliar quando é legítimo crer sem evidência suficiente."],
r"""
### O armador

Clifford conta de um armador que silencia as próprias dúvidas sobre um navio e o deixa partir com emigrantes. Sustenta que ele seria culpado **mesmo se o navio chegasse**, pela maneira como veio a crer. E generaliza: é errado, sempre, para qualquer pessoa, crer em algo com evidência insuficiente.

### A vontade de crer

James responde que há escolhas em que as opções são **vivas**, **forçadas** e **momentosas** e que a evidência não decide. Nesses casos, a «natureza passional» pode legitimamente decidir, porque suspender também é decidir e tem custos.

### O que está em jogo

James não autoriza crer contra a evidência nem em qualquer coisa. A discussão é sobre os limites do **evidencialismo** e sobre deveres ligados à formação das crenças.
""",
[("evidencialismo","Evidencialismo","Só é legítimo crer na medida da evidência."),
 ("opcao-genuina","Opção genuína","Escolha viva, forçada e momentosa, na terminologia de James.")],
"- Aceitar um convite para uma amizade supõe alguma confiança antes das provas: é o tipo de caso que James tem em vista.",
["O armador seria culpado se o navio chegasse?","Suspender o juízo é sempre neutro?"],
["ref.clifford.ethics.1","ref.james.will.integral"],[],"ref.sep.etica-crenca.sel",
[("Qual é o princípio de Clifford?","É sempre errado crer com evidência insuficiente."),("Quando James admite decidir sem prova?","Em opções genuínas que a evidência não decide.")],
"Leia a primeira parte do ensaio de Clifford e o ensaio de James.",
("DEBATE","Debater o evidencialismo","- Formule a melhor defesa de Clifford e a melhor defesa de James, e um caso difícil para cada.",["c05","c09"]),
[S("Para Clifford, o armador é culpado:",["pelo modo como formou a crença, ainda que o navio chegasse","porque mentiu aos emigrantes","porque não tinha crença alguma sobre o navio","porque não consultou os emigrantes sobre lógica"],"Argumento do armador.","c09","ARGUMENTATION"),
 V("James sustenta que se pode crer em qualquer coisa contra a evidência, desde que agrade.",False,"A tese é restrita a opções genuínas não decididas pela evidência.","c13","CRITICAL_ANALYSIS"),
 S("Uma opção «forçada», para James, é aquela em que:",["não decidir equivale a uma das alternativas","alguém obriga com violência","há três ou mais alternativas","a evidência já decidiu"],"Terminologia.","c04","KNOWLEDGE"),
 D("AUTHOR_COMPARISON","Compare Clifford e James: a tese de cada um, o caso que a favorece, uma objeção e a sua avaliação.",
   ["Expõe Clifford com fidelidade.","Expõe James com as restrições que ele impõe.","Examina uma objeção.","Sustenta uma avaliação com razões."],"rub.comparacao",["c07","c09"],("INTELLECTUAL_PRODUCTION","CRITICAL_ANALYSIS"))])
module(1,"Conhecimento, crença e verdade","Opinião e conhecimento, concepções de verdade e a ética da crença.",[u1,u2,u3])
