import helpers  # F03 aprovada pela banca (R1, R2 e conferência, 2026-12-21)
from helpers import *
import json
MOD="f03.m04"
INT="Responda primeiro às questões objetivas. Na questão discursiva, escreva sem consultar os pontos esperados; eles aparecem depois do envio, com a rubrica, para a sua autoavaliação."
def READ(uid,title,refs,mins,what,comps=("c03","c10"),note="No caderno, faça um resumo de leitura com a tese e os passos do argumento."):
    return T(uid,1,"READING",title,"Leitura da fonte indicada.","Conhecer o texto na fonte.",
      f"- {what}\n- {note}",mins,refs,"Resumo de leitura registrado.","Conhecimento do texto.",list(comps),RS("READING_SUMMARY"))
def AV(uid,n,mins,prev,comps,why="A avaliação pressupõe a atividade anterior."):
    return T(uid,n,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação da unidade.","Verificar a compreensão.","- Faça a avaliação depois das atividades.",mins,[],"Avaliação da unidade enviada.","Evidência de compreensão.",comps,{"assessmentId":"asmt."+uid},pre(uid,prev,why))
P1="Pressupõe a leitura."
# ---------- u01
uid=MOD+".u01"
u01=U(MOD,1,"Anselmo e Gaunilo: o argumento do Proslógio",2,
["Reconstruir o argumento de *Proslógio* 2.","Distinguir o argumento do capítulo 2 do argumento do capítulo 3.","Avaliar a objeção da ilha perdida e a resposta possível."],
r"""
### Anselmo

**Anselmo** (1033–1109), nascido em Aosta, foi abade de Bec, na Normandia, e arcebispo de Cantuária. No *Proslógio*, escrito em forma de oração e intitulado inicialmente «Fé em busca de entendimento», Anselmo procura um único argumento.

### O argumento do capítulo 2

Deus é «aquilo maior do que o qual nada se pode pensar». O insensato dos Salmos, que diz que Deus não existe, entende essa expressão; logo, o que ela designa existe ao menos no seu entendimento. Mas, se existisse só no entendimento, seria possível pensar algo maior: o mesmo existindo também na realidade. Haveria então algo maior do que aquilo maior do que o qual nada se pode pensar, o que é contraditório. Portanto, existe também na realidade. É uma **redução ao absurdo**.

### Capítulos 3 e 4

O capítulo 3 acrescenta que tal ser não pode sequer ser pensado como não existente. O capítulo 4 responde como o insensato pôde dizer o que não pode ser pensado: pode pensar as palavras sem compreender a coisa.

### Gaunilo

**Gaunilo**, monge de Marmoutiers, escreveu «em favor do insensato». Seu exemplo mais famoso: pode-se entender a descrição de uma ilha mais excelente que qualquer outra, e por raciocínio igual concluiríamos que ela existe. Como não aceitamos isso, o argumento prova demais. Anselmo responde que o seu raciocínio só vale para aquilo maior do que o qual nada se pode pensar, e não para algo que é o maior de um gênero.

### Depois

Tomás de Aquino recusou a versão do argumento (u04); Descartes propôs outra; Kant a criticou sob o nome de «argumento ontológico», negando que existência seja um predicado real. O nome não é de Anselmo.
""",
[("argumento-proslogion","Argumento do Proslógio","Redução ao absurdo a partir de «aquilo maior do que o qual nada se pode pensar»."),
 ("reducao-absurdo","Redução ao absurdo","Prova que mostra que a negação da conclusão leva a contradição."),
 ("ilha-perdida","Ilha perdida","Paródia de Gaunilo para mostrar que o argumento prova demais.")],
r"""
- Forma da redução: suponha o contrário; derive uma contradição com o que já foi aceito; rejeite a suposição.
- A paródia é uma técnica de refutação: constrói um argumento da mesma forma com conclusão inaceitável, sem dizer ainda qual premissa falha.
""",
["A existência torna algo «maior»?","A paródia de Gaunilo atinge a mesma forma de argumento?","Um argumento escrito como oração pretende convencer quem não crê?"],
[("ref.anselmo.proslogion.2-4","REQUIRED","INTERMEDIARIA"),("ref.gaunilo.insipiente.6","REQUIRED","INTERMEDIARIA"),("ref.marenbon.medieval.integral","COMPLEMENTARY","INTRODUTORIA")],
[("Que fórmula Anselmo usa para designar Deus?","Aquilo maior do que o qual nada se pode pensar."),("Qual é a forma lógica do capítulo 2?","Uma redução ao absurdo."),("O que o capítulo 3 acrescenta?","Que tal ser não pode ser pensado como não existente."),("Qual é o exemplo de Gaunilo?","A ilha perdida, mais excelente que todas.")],
[READ(uid,"Ler Proslógio 2–4 e Gaunilo § 6",["ref.anselmo.proslogion.2-4","ref.gaunilo.insipiente.6"],60,"Leia Proslógio 2 a 4 e o § 6 da resposta de Gaunilo."),
 T(uid,2,"LOGIC_EXERCISE","Reconstruir o argumento e a paródia","Reconstrução em forma padrão.","Analisar um argumento e uma refutação por paralelo.",
  "- Reconstrua o argumento do capítulo 2 em forma padrão.\n- Escreva a paródia da ilha na mesma forma e aponte onde as duas diferem, se diferem.\n- Registre no caderno como argumento.",60,["ref.anselmo.proslogion.2-4","ref.gaunilo.insipiente.6"],"Dois argumentos reconstruídos.","Análise de forma lógica.",["c05","c10"],RS("ARGUMENT"),pre(uid,1,P1)),
 AV(uid,3,55,2,["c05","c10"])])
a01=A(uid,"Avaliação — Anselmo e Gaunilo",[
 SC(uid,1,"O argumento do capítulo 2 procede por:",["Indução","Redução ao absurdo","Analogia","Autoridade"],"b","Supõe que exista só no entendimento e deriva contradição.",["c05"],("ARGUMENTATION",)),
 TF(uid,2,"Gaunilo, com a ilha perdida, indica qual premissa do argumento é falsa.",False,"A paródia mostra que algo falha, sem identificar a premissa.",["c05"],("CRITICAL_ANALYSIS",)),
 SC(uid,3,"A resposta de Anselmo à ilha é que o raciocínio:",["Vale para qualquer coisa muito boa","Só vale para aquilo maior do que o qual nada se pode pensar","Depende da fé apenas","Não é um argumento"],"b","Restrição do alcance.",["c10"],("INTERPRETATION",)),
 SC(uid,4,"O nome «argumento ontológico» vem:",["Do próprio Anselmo","Da crítica de Kant","De Gaunilo","Dos Salmos"],"b","É posterior.",["c01"]),
 DQ(uid,5,"ARGUMENT_CONSTRUCTION","Construa a melhor versão que puder do argumento de *Proslógio* 2 em forma padrão, apresente a objeção mais forte que conhecer (a de Gaunilo, a de Tomás ou outra) e diga se o argumento sobrevive a ela. Justifique.",
  ["Apresenta premissas e conclusão explícitas.","Reconstrói a redução ao absurdo.","Formula uma objeção dirigida a uma premissa ou à forma.","Dá um veredito justificado."],
  "rub.argumento","Qualquer veredito justificado pode obter o nível máximo; não se avalia posição religiosa.",["c05","c10"],("ARGUMENTATION","CRITICAL_ANALYSIS"))],rubric="rub.argumento",instr=INT)
# ---------- u02
uid=MOD+".u02"
u02=U(MOD,2,"Heloísa e Abelardo: intenção e consentimento",2,
["Apresentar o problema da intenção na correspondência e na *Ética*.","Distinguir vício, vontade, consentimento e pecado em Abelardo.","Avaliar a tese de que o mérito está na intenção."],
r"""
### Duas pessoas, dois gêneros de texto

**Pedro Abelardo** (1079–1142), lógico célebre nas escolas de Paris, e **Heloísa** (c. 1100–c. 1164), depois abadessa do Paracleto, mantiveram uma relação amorosa de consequências trágicas, narrada por ele na *Historia calamitatum*. A autenticidade da correspondência foi debatida; hoje a maioria dos estudiosos a aceita, mas a questão não é unânime.

### Heloísa

Na sua primeira carta, Heloísa afirma ter amado Abelardo por ele mesmo, e não pelo casamento ou pelos bens. Sustenta que a culpa se mede pela disposição de quem age e não pelo que resultou do ato, e aplica isso a si: fez o que trouxe dano, mas sem a intenção de prejudicá-lo. A carta é um documento filosófico e também literário, e há leituras que veem nela uma ética do amor desinteressado.

### Abelardo

Em *Conhece-te a ti mesmo*, Abelardo distingue:

- o **vício**, inclinação para o mal, que não é ainda pecado;
- a **vontade** ou desejo, que também pode ocorrer sem culpa;
- o **consentimento** ao que se crê (julga) não dever fazer, e nisso consiste o pecado.

As obras exteriores, por si, não acrescentam culpa. Uma consequência polêmica: quem persegue um justo julgando, sem culpa, que agrada a Deus não peca no sentido próprio. Teses de Abelardo foram condenadas no concílio de Sens (1140 ou 1141, a data é discutida).

### Objeções

Se só o consentimento conta, o dano causado deixa de importar? E quem julga a intenção, se ela não é visível? Abelardo separa o juízo de Deus, que vê as intenções, do juízo humano, que pune atos por utilidade pública.
""",
[("consentimento","Consentimento","Adesão deliberada ao que se julga não dever fazer; para Abelardo, o pecado."),
 ("vicio-vontade","Vício e vontade","Inclinação e desejo, que ainda não são pecado."),
 ("etica-intencao","Ética da intenção","Tese de que o valor moral do ato depende da intenção do agente.")],
r"""
- Sentir raiva (inclinação), desejar bater (vontade), decidir bater (consentimento).
- Um motorista cuidadoso causa um acidente inevitável: houve dano sem culpa. O caso mostra o apelo e o limite da tese.
""",
["O resultado de um ato pode agravar a culpa?","É possível consentir sem querer?","Uma carta pessoal pode ser um texto filosófico?"],
[("ref.heloisa.cartas.2","REQUIRED","INTERMEDIARIA"),("ref.abelardo.etica.1","REQUIRED","INTERMEDIARIA"),("ref.marenbon.medieval.integral","COMPLEMENTARY","INTRODUTORIA")],
[("Como Heloísa mede a culpa?","Pela disposição de quem age, não pelo resultado."),("O que é o pecado para Abelardo?","O consentimento ao que se julga não dever fazer."),("O vício é pecado?","Não; é uma inclinação."),("Como Abelardo separa juízo divino e humano?","Deus vê a intenção; o juízo humano pune atos por utilidade.")],
[READ(uid,"Ler a carta 2 e o início da Ética",["ref.heloisa.cartas.2","ref.abelardo.etica.1"],75,"Leia a primeira carta de Heloísa e, no livro I de Conhece-te a ti mesmo, as seções sobre vício, vontade, consentimento, a ignorância dos perseguidores e o juízo humano."),
 T(uid,2,"COMPARISON","Comparar Heloísa e Abelardo","Comparação sobre intenção.","Reconhecer convergências e diferenças entre dois textos de gêneros diferentes.",
  "- Compare o que cada texto diz sobre intenção, ação e culpa, levando em conta o gênero de cada um.\n- Registre no caderno como comparação.",45,["ref.heloisa.cartas.2","ref.abelardo.etica.1"],"Comparação registrada.","Comparação atenta ao gênero.",["c07","c03"],RS("COMPARISON"),pre(uid,1,P1)),
 T(uid,3,"LOGIC_EXERCISE","Testar a tese em um caso","Aplicação a um caso moral.","Testar uma teoria ética em um caso.",
  "- Construa um caso em que intenção e resultado divergem muito.\n- Diga o que a tese de Abelardo conclui e se você aceita.\n- Registre no caderno como argumento.",35,["ref.abelardo.etica.1"],"Caso analisado.","Teste de teoria por caso.",["c13","c05"],RS("ARGUMENT"),pre(uid,1,P1)),
 AV(uid,4,55,2,["c03","c13"])])
a02=A(uid,"Avaliação — Heloísa e Abelardo",[
 SC(uid,1,"Para Abelardo, o pecado consiste propriamente em:",["Ter inclinações","Consentir no que se julga não dever fazer","Causar qualquer dano","Ter desejos"],"b","Ética, livro I.",["c03"],("KNOWLEDGE",)),
 SC(uid,2,"Heloísa sustenta que a culpa se mede:",["Pelo resultado do ato","Pela disposição de quem age","Pelo costume","Pelo castigo recebido"],"b","Carta 2.",["c03"],("INTERPRETATION",)),
 TF(uid,3,"A autenticidade da correspondência nunca foi posta em dúvida.",False,"Foi debatida.",["c01"]),
 SC(uid,4,"Uma objeção à ética da intenção é que:",["Ela ignora qualquer estado mental","Parece deixar o dano causado sem peso moral","Ela só trata de leis civis","Ela nega a existência de vícios"],"b","Objeção do resultado.",["c13"],("CRITICAL_ANALYSIS",)),
 DQ(uid,5,"TEXT_INTERPRETATION","Interprete a tese de que o valor do ato está na intenção, a partir da carta 2 de Heloísa e da *Ética* de Abelardo: formule a tese, mostre como cada texto a apresenta, discuta uma objeção e indique o que é interpretação sua.",
  ["Formula a tese com distinção entre inclinação, vontade e consentimento.","Trata os dois textos e respeita o gênero de cada um.","Examina uma objeção.","Usa localizadores e marca o que é interpretação."],
  "rub.interpretacao","Avalia-se a leitura e o argumento, não um juízo sobre a vida dos autores.",["c03","c13"],("INTERPRETATION","CRITICAL_ANALYSIS"))],rubric="rub.interpretacao",instr=INT)
# ---------- u03
uid=MOD+".u03"
u03=U(MOD,3,"Hildegarda de Bingen: visão, saber e autoridade",1,
["Situar Hildegarda e o *Scivias*.","Explicar como a declaração inicial funda a autoridade de quem escreve.","Discutir se e em que sentido um texto visionário é filosófico."],
r"""
### Hildegarda

**Hildegarda de Bingen** (1098–1179), monja beneditina e fundadora de mosteiros no vale do Reno, escreveu obras de visões, textos sobre a natureza e a medicina e compôs música. O *Scivias* («Conhece os caminhos») foi redigido entre cerca de 1141 e 1151, com a ajuda de colaboradores.

### A declaração inicial

Na abertura, ela narra que, já adulta, recebeu a ordem de dizer e escrever o que via e ouvia. Apresenta-se como frágil e sem instrução escolar formal e, ao mesmo tempo, como alguém a quem foi dado compreender as Escrituras. Essa combinação de humildade e autoridade é um modo de falar publicamente num tempo em que as mulheres não ensinavam nas escolas.

### Saber e visão

O livro organiza visões seguidas de explicações que tratam da criação, do ser humano, da história e da salvação. Seu modo de conhecer não é o da disputa escolástica. Se isso é filosofia é questão aberta: alguns a incluem pela cosmologia, pela antropologia e pela reflexão sobre o conhecimento; outros a situam na teologia e na espiritualidade. O currículo a apresenta para discutir justamente os limites do que se chama filosofia e quem podia produzi-la.
""",
[("visao-conhecimento","Visão como via de saber","Pretensão de conhecimento recebido em visão, apresentada com explicação."),
 ("autoridade-autora","Autoridade de quem escreve","Modos pelos quais um texto justifica por que deve ser ouvido.")],
r"""
- Comparar três modos de justificar o que se diz: a demonstração (Tomás), o testemunho (Saadia) e a visão (Hildegarda).
""",
["O que distingue um texto filosófico de um visionário?","A declaração de fraqueza diminui ou aumenta a autoridade da autora?","Que exclusões definiram quem podia filosofar?"],
[("ref.hildegarda.scivias.decl","REQUIRED","INTRODUTORIA"),("ref.newman.sister.intro","COMPLEMENTARY","AVANCADA")],
[("Quando foi redigido o Scivias?","Entre cerca de 1141 e 1151."),("O que a declaração inicial narra?","A ordem de dizer e escrever o que via e ouvia."),("Que tensão aparece na autoapresentação?","Humildade e reivindicação de compreensão."),("Por que o caso é debatido como filosofia?","Porque o modo de conhecer não é o da argumentação escolástica.")],
[READ(uid,"Ler a declaração inicial e a visão I.1",["ref.hildegarda.scivias.decl"],60,"Leia a declaração inicial e a primeira visão do livro I; registre a imagem central e o que a explicação diz dela (um texto visionário não se resume em tese e passos).",("c03","c01"),"No caderno, faça um resumo de leitura com a imagem central, a explicação que o texto lhe dá e a pergunta que fica."),
 T(uid,2,"RESEARCH","Pesquisar o lugar das mulheres nas escolas","Pesquisa curta.","Situar a autoria feminina no século XII.",
  "- A partir da fonte secundária indicada ou de outra que você avalie, registre quem tinha acesso às escolas e que vias de autoria restavam às mulheres.\n- Separe o que a fonte afirma do que você infere.\n- Registre no caderno como nota.",45,["ref.newman.sister.intro"],"Pesquisa registrada.","Uso crítico de fonte secundária.",["c01","c02"],RS("NOTE"),pre(uid,1,P1)),
 T(uid,3,"REFLECTION","Refletir sobre os limites da filosofia","Reflexão.","Explicitar o próprio critério de filosofia.",
  "- Diga se o *Scivias* é filosofia, com que critério, e que consequência o critério tem para outros autores do currículo.\n- Registre no caderno como reflexão.",30,["ref.hildegarda.scivias.decl"],"Reflexão registrada.","Critério explícito e aplicado.",["c13","c15"],RS("REFLECTION"),pre(uid,1,P1)),
 AV(uid,4,20,3,["c01"])])
a03=A(uid,"Avaliação — Hildegarda",[
 SC(uid,1,"O *Scivias* apresenta seu saber principalmente como:",["Demonstrações a partir de princípios","Visões acompanhadas de explicação","Disputa entre mestres","Comentário a um tratado anterior"],"b","Estrutura da obra.",["c03"]),
 SC(uid,2,"A declaração inicial combina:",["Humildade e reivindicação de autoridade","Ceticismo e ironia","Lógica e matemática","Anonimato e sátira"],"a","Autoapresentação.",["c03"],("INTERPRETATION",)),
 TF(uid,3,"Há consenso de que o *Scivias* é um tratado filosófico.",False,"É questão aberta.",["c01","c13"],("CRITICAL_ANALYSIS",))],kind="OBJECTIVE",instr=OBJ)
# ---------- u04
uid=MOD+".u04"
u04=U(MOD,4,"Tomás de Aquino: a existência de Deus e as cinco vias",2,
["Situar Tomás e o método do artigo escolástico.","Explicar por que a existência de Deus não é evidente para nós e como pode ser demonstrada.","Reconstruir ao menos duas das cinco vias e uma objeção."],
r"""
### Tomás e o artigo

**Tomás de Aquino** (1225–1274), frade dominicano, ensinou em Paris e na Itália. A *Suma teológica* é composta de questões divididas em artigos com a mesma forma: **objeções**, um argumento «em contrário», a **resposta** do autor e as **soluções** das objeções. Ler um artigo é reconstruir essa disputa; a resposta sozinha não basta.

### Evidência e demonstração (I, q. 2, a. 1–2)

A proposição «Deus existe» é evidente em si, mas não para nós, que não conhecemos a essência divina; por isso Tomás recusa que se possa partir da noção de Deus para concluir a sua existência. Ela pode, porém, ser demonstrada **a posteriori**, dos efeitos para a causa.

### As cinco vias (a. 3)

1. do **movimento** (o que se move é movido por outro) a um primeiro motor;
2. da **causa eficiente** a uma causa primeira;
3. do **possível e necessário** a um ser necessário por si;
4. dos **graus** de perfeição a um máximo;
5. do **governo** das coisas (o que não conhece age em vista de um fim) a uma inteligência que ordena.

A primeira via não supõe um começo no tempo: trata de uma série de motores ordenados simultaneamente, como a mão que move o bastão que move a pedra. Tomás julga que o começo do mundo é artigo de fé, não demonstrável (I, q. 46).

### Dívidas e disputas

As vias retomam Aristóteles, Ibn Sīnā e Maimônides, entre outros. Há debate sobre o que cada uma prova, já que o passo final («e a isto todos chamam Deus») é completado pelas questões seguintes.
""",
[("artigo-escolastico","Artigo escolástico","Objeções, argumento em contrário, resposta e soluções."),
 ("a-posteriori","Demonstração a posteriori","Que vai dos efeitos à causa."),
 ("serie-ordenada","Série ordenada por si","Causas em que as posteriores só causam enquanto a anterior causa.")],
r"""
- Mão, bastão e pedra: se a mão para, a pedra para. Uma série de pais e filhos é diferente, porque o filho gera sem que o pai esteja agindo.
""",
["Por que Tomás recusa o argumento a partir da noção?","A primeira via depende da física aristotélica?","O que falta a uma via para concluir o Deus de uma religião?"],
[("ref.tomas.st.1-2-3","REQUIRED","AVANCADA"),("ref.avicena.ilahiyyat.1-5","COMPLEMENTARY","AVANCADA"),("ref.marenbon.medieval.integral","COMPLEMENTARY","INTRODUTORIA")],
[("Que partes tem um artigo?","Objeções, argumento em contrário, resposta e soluções."),("«Deus existe» é evidente para nós?","Não, embora seja evidente em si."),("O que é demonstração a posteriori?","A que vai dos efeitos à causa."),("Cite as cinco vias.","Movimento, causa eficiente, possível e necessário, graus, governo das coisas.")],
[READ(uid,"Ler Suma I, q. 2",["ref.tomas.st.1-2-3"],80,"Leia os três artigos da questão 2, com objeções e respostas."),
 T(uid,2,"LOGIC_EXERCISE","Reconstruir duas vias","Reconstrução em forma padrão.","Analisar argumentos cosmológicos.",
  "- Reconstrua duas das cinco vias em forma padrão.\n- Para cada uma, indique a premissa mais discutível.\n- Registre no caderno como argumento.",60,["ref.tomas.st.1-2-3"],"Duas vias reconstruídas.","Análise de argumentos.",["c05","c10"],RS("ARGUMENT"),pre(uid,1,P1)),
 T(uid,3,"COMPARISON","Comparar a terceira via e Ibn Sīnā","Comparação sobre o necessário e o possível.","Reconhecer transmissão e transformação de argumentos.",
  "- Compare a terceira via com a distinção de Ibn Sīnā estudada no módulo m02.\n- Indique o que muda e o que não se pode afirmar sobre a dependência.\n- Registre no caderno como comparação.",45,["ref.tomas.st.1-2-3","ref.avicena.ilahiyyat.1-5"],"Comparação registrada.","Comparação entre tradições.",["c07","c08"],RS("COMPARISON"),pre(uid,1,P1)),
 AV(uid,4,55,2,["c05","c10"])])
a04=A(uid,"Avaliação — As cinco vias",[
 SC(uid,1,"Para Tomás, «Deus existe» é:",["Evidente para todos","Evidente em si, mas não para nós","Indemonstrável","Contraditório"],"b","I, q. 2, a. 1.",["c03"]),
 SC(uid,2,"As vias são demonstrações:",["A priori, da definição","A posteriori, dos efeitos","Por revelação","Por analogia apenas"],"b","a. 2.",["c04"],("ARGUMENTATION",)),
 SC(uid,3,"A série mão–bastão–pedra ilustra causas em que:",["Cada uma age independentemente","As posteriores só causam enquanto a primeira causa","Há começo no tempo provado","Não há ordem"],"b","Série ordenada por si.",["c05"],("ARGUMENTATION",)),
 TF(uid,4,"Para Tomás, o começo temporal do mundo é demonstrável pela razão.",False,"É artigo de fé (I, q. 46).",["c03"]),
 DQ(uid,5,"ARGUMENT_CONSTRUCTION","Escolha uma das cinco vias, reconstrua-a em forma padrão, apresente uma objeção a uma premissa e avalie se há resposta disponível no quadro de Tomás.",
  ["Premissas e conclusão explícitas.","Distingue validade e verdade das premissas.","Formula uma objeção precisa.","Examina uma resposta e conclui."],
  "rub.argumento","Avalia-se o raciocínio; concluir a favor ou contra é igualmente aceito.",["c05","c10"],("ARGUMENTATION","CRITICAL_ANALYSIS"))],rubric="rub.argumento",instr=INT)
# ---------- u05
uid=MOD+".u05"
u05=U(MOD,5,"Tomás de Aquino: a lei natural",2,
["Explicar o primeiro preceito da razão prática.","Relacionar os preceitos com as inclinações naturais.","Discutir a passagem da natureza ao dever."],
r"""
### A lei natural (I-II, q. 94, a. 2)

Para Tomás, assim como a razão teórica parte de um princípio indemonstrável (o de não contradição), a razão prática parte de um primeiro preceito: **o bem deve ser feito e buscado, e o mal, evitado**. Os demais preceitos se fundam nele.

Aquilo que a razão apreende como bem segue a ordem das **inclinações naturais**:

1. a conservação do próprio ser, comum a todas as substâncias;
2. o que é comum aos animais, como a união dos sexos e a educação dos filhos;
3. o que é próprio de um ser racional, como conhecer a verdade sobre Deus e viver em sociedade.

A lei natural participa da **lei eterna** e é o critério das leis humanas.

### Problemas

Um crítico pergunta se não se passa indevidamente do que é (temos inclinações) ao que deve ser (elas devem ser seguidas). Intérpretes respondem de modos diferentes: uns sustentam que os bens são apreendidos diretamente pela razão prática, sem dedução a partir de fatos; outros, que a ética depende de uma concepção da natureza humana. A aplicação a casos particulares admite variação (a. 4), o que impede ler os preceitos como um código completo.
""",
[("lei-natural","Lei natural","Participação da criatura racional na lei eterna."),
 ("primeiro-preceito","Primeiro preceito","O bem deve ser feito e buscado, e o mal, evitado."),
 ("inclinacoes","Inclinações naturais","Tendências que a razão apreende como orientadas a bens.")],
r"""
- A regra de devolver o que se recebeu em depósito vale em geral, mas não quando o bem é reclamado para atacar a pátria: é o exemplo do artigo 4 (o caso das armas pedidas de volta por um amigo que enlouqueceu está em *República* I, 331c).
""",
["Do fato de haver uma inclinação segue um dever?","O primeiro preceito é informativo?","Leis humanas injustas obrigam?"],
[("ref.tomas.st.1-2-94","REQUIRED","AVANCADA"),("ref.marenbon.medieval.integral","COMPLEMENTARY","INTRODUTORIA")],
[("Qual é o primeiro preceito?","Fazer e buscar o bem, evitar o mal."),("Quais são os três níveis de inclinação?","Conservação, o comum aos animais e o próprio do ser racional."),("A que se compara o primeiro preceito?","Ao princípio de não contradição na razão teórica."),("Que objeção usa o par ser e dever?","A de que não se deduz dever de um fato.")],
[READ(uid,"Ler Suma I-II, q. 94, a. 2",["ref.tomas.st.1-2-94"],45,"Leia os artigos 2 e 4 da questão 94, com as objeções."),
 T(uid,2,"DEBATE","Debater a passagem do ser ao dever","Debate escrito.","Examinar uma objeção e uma resposta.",
  "- Escreva a objeção da passagem do ser ao dever e a melhor resposta que conseguir a partir do texto.\n- Diga qual prevalece.\n- Registre no caderno como discordância.",45,["ref.tomas.st.1-2-94"],"Debate registrado.","Exame de objeção.",["c13","c05"],RS("DISAGREEMENT"),pre(uid,1,P1)),
 T(uid,3,"CONCEPT_STUDY","Aplicar os preceitos a um caso","Aplicação prática.","Ver o alcance e o limite de preceitos gerais.",
  "- Escolha um dilema atual e diga o que os preceitos permitem e o que não permitem concluir.\n- Registre no caderno como nota.",30,["ref.tomas.st.1-2-94"],"Aplicação registrada.","Distinção entre princípio e aplicação.",["c02","c15"],RS("NOTE"),pre(uid,1,P1)),
 AV(uid,4,25,2,["c03"])])
a05=A(uid,"Avaliação — Lei natural",[
 SC(uid,1,"O primeiro preceito da razão prática é:",["Buscar o prazer","O bem deve ser feito e buscado, e o mal, evitado","Obedecer a qualquer lei","Conhecer as ciências"],"b","a. 2.",["c03"]),
 SC(uid,2,"A conservação do próprio ser é inclinação:",["Só humana","Comum a todas as substâncias","Só dos animais","Só dos sábios"],"b","Primeiro nível.",["c03"]),
 SC(uid,3,"Viver em sociedade pertence ao nível:",["Comum a todas as coisas","Próprio do ser racional","Puramente sensível","Das leis civis apenas"],"b","Terceiro nível.",["c03"],("INTERPRETATION",)),
 TF(uid,4,"Para Tomás, a aplicação dos preceitos da lei natural pode variar nos casos particulares.",True,"A aplicação varia (a. 4).",["c13"],("CRITICAL_ANALYSIS",))],kind="OBJECTIVE",instr=OBJ)
# ---------- u06
uid=MOD+".u06"
u06=U(MOD,6,"Escoto e Ockham: ser, indivíduo e universal",2,
["Explicar a univocidade do conceito de ente em Escoto.","Apresentar o problema da individuação.","Expor a tese de Ockham de que os universais são signos."],
r"""
### Duns Escoto

**João Duns Escoto** (c. 1266–1308), franciscano, ensinou em Oxford e Paris. Contra a posição de que os predicados se dizem de Deus e das criaturas apenas por analogia, sustenta que há um conceito de **ente unívoco**, com um mesmo sentido em ambos os casos, sem o qual não se poderia inferir nada sobre Deus a partir das criaturas (*Ordinatio* I, d. 3).

Sobre a **individuação**, pergunta o que faz deste ser humano este, e não outro da mesma natureza. Recusa que seja a matéria ou a quantidade e postula uma realidade positiva própria do indivíduo, que a tradição chamou **haecceidade**, distinta da natureza comum só formalmente.

### Guilherme de Ockham

**Ockham** (c. 1287–1347), também franciscano, sustenta na *Suma de lógica* (I, 14–17) que nada existente fora da mente é universal: universal é um **signo**, antes de tudo um conceito, predicável de muitos. Tudo o que existe é singular, e não há necessidade de explicar como uma natureza comum se individua.

O princípio de economia, conhecido como «navalha de Ockham», recomenda não postular entidades sem necessidade; a formulação popular não é uma citação literal dele.

### O que está em disputa

Trata-se de saber o que no mundo torna verdadeiras as proposições gerais: uma natureza comum, uma semelhança entre singulares ou outra coisa. Chamar Ockham de «nominalista» é usual, mas há quem prefira «conceitualista».
""",
[("univocidade","Univocidade","Um mesmo conceito, com o mesmo sentido, aplicado a Deus e às criaturas."),
 ("haecceidade","Haecceidade","O que faz de um indivíduo este indivíduo, segundo a tradição escotista."),
 ("universal-signo","Universal como signo","Universal é o que se predica de muitos, e é um signo, não uma coisa.")],
r"""
- Duas folhas quase idênticas: o que faz serem duas? Matéria, lugar, uma propriedade própria, ou nada além de serem duas coisas singulares.
""",
["Se o conceito de ente é unívoco, Deus e as criaturas estão no mesmo plano?","Precisamos de algo além do singular para explicar que dois singulares se parecem?","A economia é um critério de verdade?"],
[("ref.escoto.ordinatio.1-3","REQUIRED","AVANCADA"),("ref.escoto.ordinatio.2-3","COMPLEMENTARY","AVANCADA"),("ref.ockham.summa.1-14","REQUIRED","AVANCADA"),("ref.marenbon.medieval.integral","COMPLEMENTARY","INTRODUTORIA")],
[("O que Escoto chama de conceito unívoco de ente?","Um conceito com o mesmo sentido para Deus e criaturas."),("Que problema a haecceidade responde?","O da individuação."),("O que é o universal para Ockham?","Um signo predicável de muitos."),("Existe universal fora da mente para Ockham?","Não.")],
[READ(uid,"Ler Ockham I.14–17 e trecho de Escoto",["ref.ockham.summa.1-14","ref.escoto.ordinatio.1-3"],140,"Leia Suma de lógica I.14 a 16 e, na Ordinatio I, d. 3, parte 1, a primeira questão (ao menos o corpo da resposta sobre a univocidade)."),
 T(uid,2,"COMPARISON","Comparar Escoto e Ockham","Comparação sobre o comum e o singular.","Comparar duas soluções a um problema.",
  "- Compare o que cada um põe na realidade para explicar o que é comum e o que é individual.\n- Registre no caderno como comparação.",50,["ref.escoto.ordinatio.2-3","ref.ockham.summa.1-14"],"Comparação registrada.","Comparação de ontologias.",["c07","c04"],RS("COMPARISON"),pre(uid,1,P1)),
 AV(uid,3,30,2,["c04"])])
a06=A(uid,"Avaliação — Escoto e Ockham",[
 SC(uid,1,"Para Escoto, o conceito de ente aplicado a Deus e às criaturas é:",["Equívoco","Unívoco","Apenas metafórico","Vazio"],"b","Ordinatio I, d. 3.",["c03"]),
 SC(uid,2,"A haecceidade pretende explicar:",["O movimento","O que faz deste indivíduo este","O que torna universal um conceito","A validade dos silogismos"],"b","Individuação.",["c04"],("KNOWLEDGE",)),
 SC(uid,3,"Para Ockham, um universal é:",["Uma coisa real fora da mente","Um signo predicável de muitos","Uma forma separada","Um nome sem qualquer significado"],"b","I.14–15.",["c03"],("INTERPRETATION",)),
 TF(uid,4,"A formulação popular da «navalha» é citação literal de Ockham.",False,"Não é.",["c01"]),
 SC(uid,5,"A objeção que um realista faria a Ockham é que:",["Não há singulares","A semelhança entre singulares pede um fundamento comum","Signos não existem","A lógica é impossível"],"b","Problema clássico.",["c05"],("CRITICAL_ANALYSIS",))],kind="OBJECTIVE",instr=OBJ)
# ---------- u07
uid=MOD+".u07"
u07=U(MOD,7,"A lógica escolástica: suposição e consequências",2,
["Distinguir suposição pessoal, simples e material.","Identificar falácias que resultam da troca de suposição.","Explicar a noção de consequência e a divisão entre simples e *ut nunc*."],
r"""
### A lógica nas escolas

Os lógicos latinos herdaram a lógica de Aristóteles (via Boécio e, depois, pelas traduções dos séculos XII e XIII) e criaram teorias próprias: das **propriedades dos termos**, das **consequências**, dos sofismas e das disputas de obrigação.

### Suposição (Ockham, I.63–64)

A **suposição** é o estar por algo que um termo tem numa proposição:

- **pessoal**: o termo está pelas coisas que significa («um homem corre»);
- **simples**: está pelo conceito («homem é uma espécie»);
- **material**: está pela palavra falada ou escrita («homem é um dissílabo»).

A divisão permite desfazer argumentos aparentes: «homem é espécie; Sócrates é homem; logo, Sócrates é espécie» falha porque «homem» tem suposição diferente nas duas premissas. Os escolásticos de outras orientações davam à suposição simples um referente diferente, conforme sua posição sobre os universais.

### Consequências (III-3)

Uma **consequência** é a relação entre antecedente e consequente. Ockham distingue, entre outras, a consequência **simples**, em que em tempo algum o antecedente pode ser verdadeiro sem o consequente, e a **ut nunc**, em que isso vale para o momento presente mas não para sempre; e a **formal**, que vale em virtude de uma estrutura, da **material**, que vale só em razão dos termos (por exemplo, do impossível segue qualquer coisa).

### Relação com o restante do currículo

A F07 apresentou a lógica proposicional e de predicados atual. Compare sem supor que os escolásticos antecipavam exatamente os conceitos modernos: os critérios e as linguagens são diferentes.
""",
[("suposicao","Suposição","O estar por algo de um termo numa proposição: pessoal, simples ou material."),
 ("consequencia","Consequência","Relação entre antecedente e consequente."),
 ("ut-nunc","Consequência *ut nunc*","Válida para o momento presente, não para todo tempo.")],
r"""
- «Rato é uma palavra de quatro letras; o rato roeu a roupa; logo, uma palavra de quatro letras roeu a roupa»: troca de suposição material por pessoal.
- «Todo animal corre; logo, Sócrates corre»: vale enquanto Sócrates for um animal (*ut nunc*), não em todo tempo.
""",
["A teoria da suposição é semântica ou lógica?","Do impossível segue qualquer coisa: isso é aceitável?","O que a lógica atual perde e ganha em relação à escolástica?"],
[("ref.ockham.summa.1-63","REQUIRED","AVANCADA"),("ref.ockham.summa.3-3-1","COMPLEMENTARY","AVANCADA"),("ref.aristoteles.analiticos.a1","COMPLEMENTARY","INTERMEDIARIA")],
[("O que é suposição?","O estar por algo de um termo numa proposição."),("Dê um exemplo de suposição material.","«Homem é um dissílabo»."),("O que é consequência ut nunc?","A que vale para o momento presente, não para sempre."),("Por que o silogismo sobre espécie falha?","Porque o termo muda de suposição.")],
[READ(uid,"Ler Suma de lógica I.63–64 e III-3, cap. 1",["ref.ockham.summa.1-63","ref.ockham.summa.3-3-1"],70,"Leia os capítulos sobre suposição e sobre as divisões das consequências.",("c05","c03")),
 T(uid,2,"LOGIC_EXERCISE","Classificar suposições e desfazer sofismas","Exercício de semântica dos termos.","Aplicar a teoria da suposição.",
  "- Escreva seis proposições, duas de cada tipo de suposição.\n- Construa dois sofismas por troca de suposição e explique o erro.\n- Registre no caderno como argumento.",50,["ref.ockham.summa.1-63"],"Exercício registrado.","Aplicação da teoria.",["c05","c06"],RS("ARGUMENT"),pre(uid,1,P1)),
 T(uid,3,"LOGIC_EXERCISE","Testar consequências","Exercício sobre consequências.","Distinguir validade em todo tempo e validade presente.",
  "- Dê três consequências simples e três *ut nunc*.\n- Compare a consequência simples com a validade estudada em F07.\n- Registre no caderno como nota.",45,["ref.ockham.summa.3-3-1","ref.aristoteles.analiticos.a1"],"Exercício registrado.","Comparação de noções de validade.",["c05","c07"],RS("NOTE"),pre(uid,1,P1)),
 AV(uid,4,35,2,["c05"])])
a07=A(uid,"Avaliação — Lógica escolástica",[
 SC(uid,1,"Em «homem é um dissílabo», o termo «homem» tem suposição:",["Pessoal","Material","Simples","Nenhuma"],"b","Está pela palavra.",["c05"]),
 SC(uid,2,"Em «um homem corre», a suposição é:",["Material","Simples","Pessoal","Imprópria"],"c","Está pelas coisas significadas.",["c05"]),
 FI(uid,3,"«Homem é espécie; Sócrates é homem; logo, Sócrates é espécie.» O erro é:",["Afirmação do consequente","Mudança de suposição do termo «homem»","Petição de princípio","Falsa causa"],"b","Na primeira premissa, suposição simples; na segunda, pessoal.",["c05","c06"],("ARGUMENTATION",)),
 SC(uid,4,"Uma consequência é simples, para Ockham, quando:",["Tem uma só premissa","Em tempo algum o antecedente pode ser verdadeiro sem o consequente","É fácil de entender","Vale só agora"],"b","III-3.",["c04","c05"],("KNOWLEDGE",)),
 TF(uid,5,"Uma consequência *ut nunc* vale em todo tempo.",False,"Vale para o momento presente.",["c05"])],kind="OBJECTIVE",instr=OBJ)
dump('disciplines/F03/modules/m04.json',M("f03",4,"Escolástica latina","Anselmo e Gaunilo; Heloísa e Abelardo; Hildegarda; Tomás de Aquino; Escoto e Ockham; a lógica da suposição e das consequências.",[u01,u02,u03,u04,u05,u06,u07]))
json.dump([a01,a02,a03,a04,a05,a06,a07],open('/home/user/gen/asm_f03_m04.json','w'),ensure_ascii=False)
