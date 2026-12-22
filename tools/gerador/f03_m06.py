import helpers  # F03 aprovada pela banca (R1, R2 e conferência, 2026-12-21)
from helpers import *
from f03_common import READ, AV, INT, P1
import json
MOD="f03.m06"
# ---------- u01
uid=MOD+".u01"
u01=U(MOD,1,"Problema: os universais",2,
["Formular as três perguntas de Porfírio como Boécio as transmite.","Mapear as principais respostas medievais.","Construir um argumento a favor de uma posição e enfrentar uma objeção."],
r"""
### As perguntas

Na *Isagoge*, Porfírio menciona e deixa de lado três questões sobre gêneros e espécies, que Boécio comenta: (1) eles subsistem na realidade ou só nos conceitos? (2) se subsistem, são corpóreos ou incorpóreos? (3) estão separados das coisas sensíveis ou nelas?

### Um mapa de respostas

- **a resposta que Boécio expõe** no comentário (e que atribui a Alexandre de Afrodísia): pela abstração, a mente considera à parte o que só existe nos sensíveis; gêneros e espécies subsistem nos sensíveis e são entendidos separadamente, e Boécio avisa que não decide por isso contra Platão;
- **realismo forte**: há naturezas universais independentes da mente;
- **realismo moderado** (associado a Tomás, seguindo Ibn Sīnā): a natureza existe nas coisas individualizada e, universalmente, só no intelecto;
- **posição de Escoto**: natureza comum com unidade menor que a numérica, contraída por uma diferença individual (m04);
- **conceitualismo ou nominalismo** (Abelardo, Ockham): universal é o que se predica, palavra ou conceito.

Os rótulos são posteriores ou simplificadores e não dão conta de cada autor. Há debates paralelos em outras tradições, como a disputa entre a escola Nyāya, que admite universais reais, e os lógicos budistas, que os recusam (a tratar na F08).

### Como avaliar

Cada posição paga um preço: o realista deve dizer onde e como existe o universal; o nominalista, por que coisas distintas recebem com razão o mesmo nome.
""",
[("universal","Universal","O que se diz ou está em muitos."),
 ("realismo-nominalismo","Realismo e nominalismo","Famílias de resposta sobre a existência do universal fora da mente e da linguagem.")],
r"""
- Três maçãs vermelhas: há uma vermelhidão comum, três vermelhidões semelhantes, ou apenas três coisas a que se aplica «vermelho»?
""",
["O problema é sobre as coisas, sobre os conceitos ou sobre as palavras?","A semelhança explica o universal ou o pressupõe?"],
[("ref.boecio.isagoge.1-10","REQUIRED","AVANCADA"),("ref.ockham.summa.1-14","REQUIRED","AVANCADA"),("ref.marenbon.medieval.integral","COMPLEMENTARY","INTRODUTORIA")],
[("Quais são as três perguntas?","Se subsistem, se são corpóreos, se estão separados das coisas."),("O que é realismo moderado?","A natureza existe individualizada nas coisas e como universal no intelecto."),("Que preço paga o nominalista?","Explicar por que o mesmo nome vale para coisas distintas.")],
[READ(uid,"Ler Boécio sobre os universais",["ref.boecio.isagoge.1-10"],60,"Leia os capítulos indicados do comentário à Isagoge e reveja Ockham I.14–17."),
 T(uid,2,"DEBATE","Montar o debate dos universais","Debate entre posições.","Confrontar posições com objeções.",
  "- Escreva uma fala para um realista, uma para um nominalista e uma réplica de cada.\n- Diga qual preço teórico lhe parece menor.\n- Registre no caderno como discordância.",60,["ref.boecio.isagoge.1-10","ref.ockham.summa.1-14"],"Debate registrado.","Confronto de posições.",["c13","c04"],RS("DISAGREEMENT"),pre(uid,1,P1)),
 AV(uid,3,90,2,["c04","c05"])])
a01=A(uid,"Avaliação — Os universais",[
 SC(uid,1,"As perguntas sobre gêneros e espécies são formuladas por:",["Abelardo, sem fonte anterior","Porfírio, e comentadas por Boécio","Ockham, na Suma de lógica","Anselmo, no Proslógio"],"b","Isagoge.",["c01"]),
 SC(uid,2,"Dizer que universal é um signo predicável de muitos é posição associada a:",["Platão","Ockham","Śaṅkara","Saadia"],"b","Suma de lógica.",["c04"]),
 SC(uid,3,"Na posição que Boécio expõe, gêneros e espécies:",["Existem separados e são percebidos pelos sentidos","Subsistem nos sensíveis e são entendidos à parte por abstração","São apenas sons sem significado","Existem só na mente divina"],"b","Comentário à Isagoge, I.10–11.",["c04"],("INTERPRETATION",)),
 DQ(uid,4,"AUTHOR_COMPARISON","Compare a posição que Boécio expõe e a de Ockham sobre os universais: o que existe fora da mente, o que a mente faz e uma dificuldade de cada posição. Indique o que é interpretação sua.",
  ["Expõe a solução por abstração apresentada por Boécio.","Expõe o universal como signo em Ockham.","Aponta convergência e divergência com critério explícito.","Apresenta uma dificuldade de cada posição."],
  "rub.comparacao","Não se pede escolher uma posição; avalia-se a fidelidade e o raciocínio.",["c07","c04"],("INTERPRETATION","CRITICAL_ANALYSIS")),
 DQ(uid,5,"ARGUMENT_CONSTRUCTION","Defenda uma posição sobre os universais: enuncie a tese, apresente um argumento em forma padrão, formule a objeção mais forte e responda a ela. Use ao menos um autor do módulo.",
  ["Enuncia a tese com clareza.","Apresenta premissas e conclusão.","Formula uma objeção forte e responde.","Usa um autor com localizador."],
  "rub.argumento","Qualquer posição pode obter o nível máximo.",["c04","c05"],("ARGUMENTATION","CRITICAL_ANALYSIS"))],rubric="rub.argumento",instr=INT)
# ---------- u02
uid=MOD+".u02"
u02=U(MOD,2,"Problema: fé e razão (ensaio)",2,
["Comparar três modos de relacionar demonstração e revelação.","Distinguir o que cada autor atribui à razão.","Escrever um ensaio com tese própria sobre o problema."],
r"""
### Um problema partilhado

Judeus, cristãos e muçulmanos herdaram a filosofia grega e textos tidos por revelados. Perguntaram o que fazer quando parecem divergir.

- **Ibn Rushd** (*Discurso decisivo*): a lei manda estudar os seres pela razão; a verdade não contradiz a verdade; onde o sentido aparente contraria uma demonstração, interpreta-se o texto, e há modos de ensinar diferentes para públicos diferentes.
- **al-Ghazālī** (*Incoerência*): os filósofos não demonstraram várias teses que dizem demonstrar; a crítica usa a própria lógica.
- **Tomás de Aquino** (*Suma contra os gentios* I, 3–8): há verdades sobre Deus acessíveis à razão e verdades que a excedem; como ambas vêm de Deus, não podem opor-se, e o argumento racional contrário à fé falha em algum ponto.

### Cuidados

Não reduzir a uma fila «racionalista → fideísta»: al-Ghazālī argumenta com rigor, e para Tomás, a fé funciona como norma negativa externa: uma conclusão contrária a ela é falsa e o argumento não é demonstrativo, mas o erro deve ser mostrado com razões; discute-se quanto isso preserva a autonomia da filosofia. A tese de uma «dupla verdade», atribuída a leitores latinos de Averróis, não é a posição do *Discurso decisivo*.

A questão pode ser posta sem pressupor crença: que autoridade, se alguma, pode limitar uma conclusão bem argumentada?
""",
[("acordo-razao-fe","Acordo entre razão e revelação","Tese de que verdades de fontes distintas não se opõem."),
 ("interpretacao-figurada","Interpretação figurada","Leitura não literal de um texto quando o sentido aparente contraria uma demonstração."),
 ("dupla-verdade-latina","Dupla verdade (leitura latina)","Tese de que algo pode ser verdadeiro em filosofia e falso em teologia; atribuição debatida.")],
r"""
- Forma do problema: (1) o texto T parece afirmar p; (2) há argumento para não p. Saídas: reinterpretar T, recusar uma premissa, suspender o juízo ou recusar a autoridade de T.
""",
["A garantia de que não há conflito é um argumento ou um pressuposto?","Quem decide que algo foi demonstrado?","Há analogias atuais, sem religião, para o problema?"],
[("ref.averroes.fasl.integral","REQUIRED","INTERMEDIARIA"),("ref.tomas.scg.1-3","REQUIRED","AVANCADA"),("ref.ghazali.tahafut.1","COMPLEMENTARY","AVANCADA"),("ref.adamson.islamico.integral","COMPLEMENTARY","INTRODUTORIA")],
[("O que Ibn Rushd faz quando o sentido aparente contraria uma demonstração?","Interpreta o texto."),("Como Tomás distingue as verdades sobre Deus?","Acessíveis à razão e acima dela."),("O Discurso decisivo defende a dupla verdade?","Não.")],
[READ(uid,"Ler o Discurso decisivo e Contra os gentios I.3–8",["ref.averroes.fasl.integral","ref.tomas.scg.1-3"],110,"Leia o Discurso decisivo inteiro e os capítulos indicados de Tomás."),
 T(uid,2,"ESSAY","Planejar o ensaio sobre fé e razão","Plano do ensaio.","Preparar um ensaio com tese, estrutura e fontes.",
  "- Escreva no caderno o plano: tese em uma frase, passos do argumento, trechos de pelo menos dois autores com localizadores e a objeção principal.\n- Registre no caderno como ideia própria.",60,["ref.averroes.fasl.integral","ref.tomas.scg.1-3"],"Plano registrado.","Planejamento de ensaio.",["c14","c07"],RS("OWN_IDEA"),pre(uid,1,P1)),
 AV(uid,3,200,2,["c14","c07","c10"],"O ensaio parte do plano.")])
a02=A(uid,"Avaliação — Fé e razão (com ensaio)",[
 SC(uid,1,"No *Discurso decisivo*, o estudo racional dos seres é:",["Proibido pela lei","Recomendado ou obrigatório pela lei para quem é apto","Indiferente","Reservado a juízes"],"b","Tese de abertura da obra.",["c03"]),
 SC(uid,2,"Para Tomás, um argumento racional contra uma verdade de fé:",["Prova a dupla verdade","Contém alguma falha, ainda que se precise encontrá-la","Deve ser aceito","É sempre irrelevante"],"b","Contra os gentios I.7.",["c03","c10"],("INTERPRETATION",)),
 TF(uid,3,"Na sua crítica aos filósofos, al-Ghazālī usa a própria lógica contra as teses deles.",True,"Ele usa a lógica contra as teses deles.",["c05"],("ARGUMENTATION",)),
 DQ(uid,4,"ESSAY","Ensaio (1.000 a 1.500 palavras): quando uma conclusão argumentada contraria o que se recebeu como autoridade, o que se deve fazer? Discuta ao menos dois autores da disciplina (por exemplo Ibn Rushd, al-Ghazālī, Tomás, Saadia, Maimônides ou Śaṅkara), defenda uma tese própria e responda à objeção mais forte.",
  ["Formula o problema com precisão.","Usa dois autores com fidelidade e localizadores.","Defende uma tese própria com argumentos.","Responde a uma objeção forte."],
  "rub.ensaio-geral","Qualquer tese, religiosa ou não, pode obter o nível máximo; avalia-se fidelidade e argumentação.",["c14","c07","c10"],("INTELLECTUAL_PRODUCTION","INTERPRETATION","ARGUMENTATION"))],rubric="rub.ensaio-geral",kind="MIXED",instr="Responda primeiro às questões objetivas. Depois escreva o ensaio, a partir do plano que você fez; os pontos esperados e a rubrica aparecem depois do envio, para a autoavaliação.")
# ---------- u03
uid=MOD+".u03"
u03=U(MOD,3,"Christine de Pizan: a cidade das damas",2,
["Situar Christine de Pizan e a obra.","Reconstruir a refutação do argumento pela autoridade contra as mulheres.","Construir um argumento contra uma generalização."],
r"""
### A autora

**Christine de Pizan** (c. 1364–c. 1430), nascida em Veneza e criada na corte francesa, ficou viúva jovem e sustentou a família escrevendo. *O livro da cidade das damas* (c. 1404–1405) é escrito em francês.

### A cena inicial

A narradora lê um autor que fala mal das mulheres e, diante de tantos sábios que dizem o mesmo, passa a duvidar da própria experiência. Aparecem três damas, **Razão**, **Retidão** e **Justiça**, que a ajudam a construir uma cidade para as mulheres virtuosas.

### O método

Razão propõe que a autoridade não dispensa o exame: os filósofos se contradizem e podem errar; o que os textos afirmam deve ser confrontado com o que se sabe e observa. A obra responde a generalizações com **contraexemplos** e com a distinção entre a natureza e a falta de instrução: se as meninas fossem ensinadas como os meninos, argumenta-se, aprenderiam as ciências (I, 27).

### Leituras

Muitos veem na obra um texto fundador do pensamento sobre a igualdade; outros advertem que chamá-lo de «feminista» projeta categorias posteriores, já que a autora mantém papéis sociais da sua época. As duas observações podem ser verdadeiras.
""",
[("contraexemplo","Contraexemplo","Caso que refuta uma afirmação universal."),
 ("natureza-educacao","Natureza e instrução","Distinção entre o que alguém é capaz por natureza e o que não aprendeu por falta de ensino."),
 ("exame-autoridade","Exame da autoridade","Recusa de aceitar uma tese só pela fama de quem a afirmou.")],
r"""
- «Todas as pessoas do grupo G carecem da capacidade C.» Basta um caso de alguém de G com C para refutar a forma universal; resta a versão «em geral», que pede outro tipo de evidência.
""",
["Um contraexemplo refuta uma generalização estatística?","Em que casos a autoridade é boa razão?","É anacrônico chamar um texto de 1405 de feminista?"],
[("ref.pizan.cidade.1-1","REQUIRED","INTERMEDIARIA"),("ref.browngrant.defence.cidade","COMPLEMENTARY","AVANCADA")],
[("Quais são as três damas?","Razão, Retidão e Justiça."),("Que dúvida abre o livro?","Se os autores que difamam as mulheres teriam razão contra a experiência da narradora."),("Que distinção responde à suposta inferioridade?","A entre natureza e falta de instrução.")],
[READ(uid,"Ler o início do livro I",["ref.pizan.cidade.1-1"],70,"Leia os capítulos 1 a 10 e o capítulo 27 do livro I."),
 T(uid,2,"LOGIC_EXERCISE","Analisar a refutação da autoridade","Reconstrução de um argumento.","Distinguir bom e mau argumento de autoridade.",
  "- Reconstrua o argumento que leva a narradora à dúvida e a resposta de Razão.\n- Diga em que condições apelar a uma autoridade é razoável.\n- Registre no caderno como argumento.",45,["ref.pizan.cidade.1-1"],"Argumento reconstruído.","Avaliação do argumento de autoridade.",["c05","c13"],RS("ARGUMENT"),pre(uid,1,P1)),
 AV(uid,3,65,2,["c05","c13"])])
a03=A(uid,"Avaliação — Christine de Pizan",[
 SC(uid,1,"As figuras que ajudam a narradora são:",["Fé, Esperança e Caridade","Razão, Retidão e Justiça","As três Parcas","Lógica, Retórica e Gramática"],"b","Livro I.",["c01"]),
 FI(uid,2,"«Muitos autores célebres afirmam que as mulheres são incapazes; logo, são.» Sem outra evidência, o problema é:",["Falso dilema","Apelo indevido à autoridade","Círculo na definição","Ambiguidade"],"b","A fama não substitui razões, sobretudo quando há experiência contrária.",["c05","c06"],("ARGUMENTATION",)),
 TF(uid,3,"Um único contraexemplo basta para refutar uma afirmação estritamente universal.",True,"Lógica das generalizações.",["c05"],("ARGUMENTATION",)),
 DQ(uid,4,"ARGUMENT_CONSTRUCTION","Escolha uma generalização atual sobre um grupo de pessoas e construa, à maneira de *A cidade das damas*, um argumento contra ela: identifique a forma da generalização, a evidência alegada, os contraexemplos ou explicações alternativas e o limite do que você consegue concluir.",
  ["Explicita se a generalização é universal ou estatística.","Examina a evidência e a autoridade invocadas.","Usa contraexemplo ou explicação alternativa.","Delimita a conclusão."],
  "rub.argumento","Avalia-se o raciocínio, não a posição política sobre o tema escolhido.",["c05","c13"],("ARGUMENTATION","CRITICAL_ANALYSIS"))],rubric="rub.argumento",instr=INT)
dump('disciplines/F03/modules/m06.json',M("f03",6,"Problemas transversais e ensaio","Os universais; fé e razão, com ensaio; Christine de Pizan e a refutação da autoridade.",[u01,u02,u03]))
json.dump([a01,a02,a03],open('/home/user/gen/asm_f03_m06.json','w'),ensure_ascii=False)
