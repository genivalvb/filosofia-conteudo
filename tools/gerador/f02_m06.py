import helpers  # F02 aprovada pela banca (R1, R2 e conferência, 2026-12-21)
from helpers import *
import json
MOD="f02.m06"
INT="Responda primeiro às questões objetivas. Na questão discursiva, escreva sem consultar os pontos esperados; eles aparecem depois do envio, com a rubrica, para a sua autoavaliação."
# ---------- u01
uid=MOD+".u01"
u01=U(MOD,1,"Substância, natureza e as quatro causas",2,
["Situar Aristóteles e o caráter dos textos que nos chegaram.",
 "Distinguir substância primeira e segunda (*Categorias* 5).",
 "Explicar a noção de natureza e as quatro causas (*Física* II.1–3)."],
r"""
### Aristóteles e os seus textos

Aristóteles (384–322 a.C.), nascido em Estagira, estudou na Academia de Platão por cerca de vinte anos e depois fundou a sua própria escola em Atenas, o Liceu. Os diálogos que publicou se perderam quase inteiramente; o que lemos são, em grande parte, textos ligados ao ensino, organizados por editores antigos. Por isso o estilo é denso e há repetições e tensões entre os tratados.

### Substância primeira e segunda

Nas *Categorias* (cap. 5), **substância** (ousía) primeira é o indivíduo: este homem, este cavalo. Ela não é dita de um sujeito nem está num sujeito (2a11–14). Substâncias segundas são as espécies e os gêneros a que os indivíduos pertencem (homem, animal). Tudo o mais (qualidades, quantidades, relações) é dito das substâncias primeiras ou está nelas; por isso, se elas não existissem, nada mais existiria (2b5–6). É uma inversão em relação a Platão: o mais real é o indivíduo, não a Forma.

### Natureza

Na *Física* II.1, as coisas **por natureza** (animais, plantas, os elementos) têm em si mesmas um princípio de movimento e de repouso; os artefatos não (192b13–23). Se uma cama de madeira enterrada brotasse, o que nasceria seria madeira, não cama: a natureza da cama é a da madeira (193a12–17). O argumento é atribuído por Aristóteles a Antifonte, sofista do século V a.C., para quem a natureza de cada coisa é a sua matéria primeira; Aristóteles aceita o exemplo, mas acrescenta que a natureza também é forma (193a28–b18).

### As quatro causas

Em II.3 (194b23–195a3), Aristóteles distingue quatro sentidos de «causa» (aitía), isto é, quatro respostas à pergunta «por quê?»:

- **Material** (de que é feito?): o bronze da estátua.
- **Formal** (o que é?): a forma, a definição da essência.
- **Eficiente** (de onde vem a mudança?): o pai em relação ao filho; quem deliberou.
- **Final** (para quê?): a saúde, em vista da qual se caminha.

No livro I da *Metafísica* (cap. 3), estudado no m01, Aristóteles relê os pré-socráticos como descobridores parciais dessas causas.
""",
[("ousia","Ousía (substância)","O que é em sentido primeiro; nas *Categorias*, o indivíduo (substância primeira)."),
 ("substancia-segunda","Substância segunda","Espécies e gêneros das substâncias primeiras (*Categorias* 5)."),
 ("physis-aristoteles","Natureza (phýsis) em Aristóteles","Princípio interno de movimento e repouso (*Física* II.1)."),
 ("quatro-causas","Quatro causas","Material, formal, eficiente e final: quatro respostas à pergunta «por quê?» (*Física* II.3).")],
r"""
- As quatro causas de uma casa: tijolos e madeira (material), a planta da casa (formal), o construtor (eficiente), abrigar pessoas (final).
- A cama que brotasse: plante um galho de uma árvore e nasce uma árvore; plante uma mesa e, se algo brotar, será madeira. O exemplo distingue natureza e arte.
""",
["Por que o indivíduo seria mais real que a espécie?",
 "A causa final faz sentido para seres naturais sem intenção?",
 "As quatro causas respondem à mesma pergunta?"],
[("ref.aristoteles.categorias.5","REQUIRED","INTERMEDIARIA"),("ref.aristoteles.fisica.2","REQUIRED","INTERMEDIARIA"),("ref.aristoteles.metafisica.a3","COMPLEMENTARY","INTERMEDIARIA")],
[("O que é substância primeira nas Categorias?","O indivíduo, que não é dito de um sujeito nem está num sujeito."),
 ("O que é a natureza, segundo Física II.1?","Um princípio interno de movimento e repouso."),
 ("Quais são as quatro causas?","Material, formal, eficiente e final."),
 ("Que exemplo ilustra a causa final em Física II.3?","A saúde, em vista da qual se caminha.")],
[T(uid,1,"READING","Ler Categorias 5 e Física II.1–3","Leitura dos textos sobre substância, natureza e causas.","Conhecer os textos na fonte.",
 "- Leia *Categorias* 5 e *Física* II.1–3 numa tradução com a paginação de Bekker.\n- No caderno, faça um resumo de leitura com as distinções principais.",
 120,["ref.aristoteles.categorias.5","ref.aristoteles.fisica.2"],"Resumo de leitura registrado.","Conhecimento dos textos.",["c03","c01"],RS("READING_SUMMARY")),
 T(uid,2,"CONCEPT_STUDY","Estudar substância e as quatro causas","Estudo conceitual com exemplos próprios.","Dominar o vocabulário de Aristóteles.",
 "- Defina substância primeira e segunda e dê dois exemplos de cada.\n- Aplique as quatro causas a um ser natural e a um artefato à sua escolha.\n- Registre no caderno como nota.",
 60,["ref.aristoteles.categorias.5","ref.aristoteles.fisica.2"],"Estudo registrado.","Domínio dos conceitos.",["c04","c03"],RS("NOTE"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,3,"COMPARISON","Comparar substância e Forma","Comparação entre Aristóteles e Platão.","Preparar o ensaio do módulo.",
 "- Compare o que é mais real para Platão (Formas, m05) e para Aristóteles nas *Categorias*.\n- Registre no caderno como comparação.",
 45,["ref.aristoteles.categorias.5","ref.platao.fedon.72-84"],"Comparação registrada.","Comparação entre autores.",["c07","c02"],RS("COMPARISON"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação objetiva.","Verificar a compreensão dos conceitos.","- Faça a avaliação depois das atividades.",30,[],"Avaliação da unidade enviada.","Evidência de compreensão.",["c04"],{"assessmentId":"asmt."+uid},pre(uid,2,"A avaliação pressupõe o estudo."))])
a01=A(uid,"Avaliação — Substância e causas",[
 SC(uid,1,"Nas *Categorias*, é exemplo de substância primeira:",["Animal","Este cavalo","Branco","Maior que"],"b","O indivíduo (2a11–14).",["c04"],("KNOWLEDGE",)),
 {**SC(uid,2,"Associe cada causa ao exemplo.",[],"a","",["c04"]),"type":"MATCHING",
  "options":[{"id":"c1","text":"Material"},{"id":"c2","text":"Formal"},{"id":"c3","text":"Eficiente"},{"id":"c4","text":"Final"},{"id":"x1","text":"O bronze da estátua"},{"id":"x2","text":"A definição da essência"},{"id":"x3","text":"O pai em relação ao filho"},{"id":"x4","text":"A saúde em vista da qual se caminha"}],
  "answerKey":{"c1":"x1","c2":"x2","c3":"x3","c4":"x4"},"explanationMarkdown":"*Física* II.3.","dimensions":["KNOWLEDGE"]},
 TF(uid,3,"Para Aristóteles, os artefatos têm em si mesmos um princípio de movimento e repouso enquanto artefatos.",False,"Só as coisas por natureza o têm (192b13–23).",["c03"],("INTERPRETATION",)),
 SC(uid,4,"O exemplo da cama que brotasse mostra que:",["A arte é superior à natureza","A natureza da cama é a da madeira de que é feita","A natureza de algo é sempre a sua forma, nunca a matéria","A forma da cama vem da semente da árvore"],"b","193a12–17.",["c03"],("INTERPRETATION",)),
 SC(uid,5,"Em relação a Platão, a tese de *Categorias* 5 de que sem as substâncias primeiras nada existiria:",["Coincide com a teoria das Formas","Atribui prioridade ao indivíduo, não à Forma separada","Nega a existência de indivíduos","Não tem relação com Platão"],"b","Inversão de prioridade.",["c07","c03"],("CRITICAL_ANALYSIS",))],kind="OBJECTIVE",instr=OBJ)
# ---------- u02
uid=MOD+".u02"
u02=U(MOD,2,"Metafísica: o princípio de não contradição e o motor imóvel",2,
["Enunciar o princípio de não contradição e explicar por que ele não pode ser demonstrado diretamente (Γ3–4).",
 "Reconstruir a demonstração refutativa contra quem nega o princípio.",
 "Explicar o argumento do motor imóvel e a noção de pensamento que pensa a si mesmo (Λ6–9)."],
r"""
### O princípio mais firme

No livro IV (Γ) da *Metafísica*, Aristóteles estuda o ser enquanto ser e os primeiros princípios. O mais firme de todos é o **princípio de não contradição**: é impossível que o mesmo atributo pertença e não pertença ao mesmo sujeito, ao mesmo tempo e sob o mesmo aspecto (Γ3, 1005b19–20). Ninguém pode realmente crer que a mesma coisa é e não é, embora alguns digam que Heráclito o dizia (1005b23–25).

### Sem demonstração direta

Exigir demonstração de tudo é falta de educação: haveria regresso ao infinito (Γ4, 1006a5–12). Mas é possível uma **demonstração refutativa**: basta que o adversário diga algo significativo. Se diz «homem» e quer dizer algo determinado, já exclui que «homem» signifique também «não homem»; se não diz nada, é como uma planta, e não há discussão (1006a11–28). O argumento não prova o princípio a partir de premissas mais básicas; mostra que quem o nega o pressupõe ao falar.

### O motor imóvel

No livro XII (Λ), Aristóteles argumenta que, se o movimento e o tempo são eternos, deve haver uma substância eterna e imóvel que é causa do movimento (Λ6, 1071b4–11). Ela deve ser **ato** sem potência, pois, se pudesse não agir, o movimento poderia cessar (1071b12–22). Como move sem ser movida? Como move o objeto do desejo e do pensamento: **move como o que é amado** (Λ7, 1072b3). A sua atividade é o pensamento, e, como pensa o que há de melhor, pensa a si mesma: é **pensamento do pensamento** (Λ9, 1074b34–35). Em Λ8, Aristóteles chega a estimar o número de motores imóveis com base na astronomia de Eudoxo e Calipo.

### Leituras

A relação entre o motor imóvel e o deus das religiões é discutida: Aristóteles o chama «deus» (Λ7, 1072b25–30), mas ele não cria o mundo nem conhece os indivíduos, segundo a leitura mais comum.
""",
[("pnc","Princípio de não contradição","O mesmo atributo não pode pertencer e não pertencer ao mesmo sujeito, ao mesmo tempo e sob o mesmo aspecto (Γ3, 1005b19–20)."),
 ("refutativa","Demonstração refutativa","Argumento que mostra que quem nega um princípio o pressupõe ao dizer algo significativo (Γ4)."),
 ("motor-imovel","Motor imóvel","Substância eterna, ato sem potência, que move como objeto de amor (Λ6–7)."),
 ("ato-potencia","Ato e potência","Ser em efetividade e ser em capacidade; o motor imóvel é ato puro.")],
r"""
- Uma pessoa que diz «não aceito o princípio de não contradição» e, perguntada se então também o aceita, responde «não!» já está usando a diferença entre sim e não.
- «Move como o que é amado»: um objeto desejado põe alguém em movimento sem se mover. Aristóteles aplica a imagem ao céu.
""",
["A demonstração refutativa é circular?",
 "Por que o primeiro motor não pode ter potência?",
 "Que tipo de deus é o motor imóvel?"],
[("ref.aristoteles.metafisica.4-12","REQUIRED","AVANCADA"),("ref.dk.xenofanes-heraclito","COMPLEMENTARY","INTERMEDIARIA")],
[("Como se enuncia o princípio de não contradição?","O mesmo atributo não pode pertencer e não pertencer ao mesmo sujeito, ao mesmo tempo e sob o mesmo aspecto."),
 ("Por que o princípio não pode ser demonstrado diretamente?","Porque exigir demonstração de tudo leva a um regresso ao infinito."),
 ("Como o motor imóvel move?","Como o que é amado, objeto de desejo."),
 ("Qual é a atividade do motor imóvel?","O pensamento que pensa a si mesmo.")],
[T(uid,1,"READING","Ler Metafísica Γ3–4 e Λ6–9","Leitura das passagens sobre a não contradição e o motor imóvel.","Conhecer os textos na fonte.",
 "- Leia Γ3–4 (até 1007b, se o tempo permitir) e Λ6–9.\n- No caderno, faça um resumo de leitura com o enunciado do princípio, a estratégia refutativa e os passos do argumento do motor imóvel.",
 150,["ref.aristoteles.metafisica.4-12"],"Resumo de leitura registrado.","Conhecimento dos textos.",["c03","c01"],RS("READING_SUMMARY")),
 T(uid,2,"LOGIC_EXERCISE","Reconstruir a demonstração refutativa","Reconstrução de Γ4, 1006a11–28.","Analisar um argumento sobre os primeiros princípios.",
 "- Reconstrua a demonstração refutativa em passos numerados.\n- Diga se ela é circular e por quê.\n- Registre no caderno como argumento.",
 60,["ref.aristoteles.metafisica.4-12"],"Argumento reconstruído.","Análise de argumento.",["c05","c09"],RS("ARGUMENT"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,3,"CONCEPT_STUDY","Estudar ato e potência no motor imóvel","Estudo de Λ6–7.","Compreender por que o primeiro motor é ato puro.",
 "- Explique com as suas palavras ato e potência e por que o primeiro motor não pode ter potência.\n- Registre no caderno como nota.",
 45,["ref.aristoteles.metafisica.4-12"],"Estudo registrado.","Domínio dos conceitos.",["c04","c10"],RS("NOTE"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação mista com interpretação de texto.","Verificar a interpretação.","- Faça a avaliação depois das atividades.",60,[],"Avaliação da unidade enviada.","Evidência de interpretação.",["c03","c05"],{"assessmentId":"asmt."+uid},pre(uid,2,"A avaliação pressupõe a reconstrução."))])
a02=A(uid,"Avaliação — Metafísica Γ e Λ",[
 SC(uid,1,"O enunciado do princípio de não contradição inclui as cláusulas:",["Ao mesmo tempo e sob o mesmo aspecto","Em qualquer tempo e em qualquer aspecto","Só para os seres naturais","Só para as Formas"],"a","1005b19–20.",["c04"],("KNOWLEDGE",)),
 SC(uid,2,"A demonstração refutativa exige do adversário apenas que:",["Aceite o princípio","Diga algo significativo","Demonstre o princípio a partir de premissas mais básicas","Reconheça que Heráclito estava errado"],"b","1006a11–28.",["c05","c03"],("ARGUMENTATION",)),
 TF(uid,3,"Para Aristóteles, o motor imóvel move o céu como o que é amado, e não empurrando-o.",True,"Move como o que é amado (1072b3).",["c03"],("INTERPRETATION",)),
 SC(uid,4,"Sobre a relação entre o motor imóvel e o deus das religiões, é correto dizer que:",["Aristóteles o identifica a um criador do mundo","É discutida; segundo a leitura mais comum, ele não cria o mundo nem conhece indivíduos","Aristóteles nunca o chama de deus","Há consenso de que é o deus bíblico"],"b","Questão interpretativa debatida.",["c10","c03"],("CRITICAL_ANALYSIS",)),
 DQ(uid,5,"TEXT_INTERPRETATION","Explique a estratégia de Aristóteles em Γ4 (1006a5–28) contra quem nega o princípio de não contradição: por que ele recusa uma demonstração direta, o que exige do adversário e o que exatamente a demonstração refutativa estabelece. Use os localizadores.",
  ["Explica a recusa da demonstração direta (regresso ao infinito).","Explica a exigência mínima: dizer algo significativo.","Mostra que o argumento evidencia um pressuposto, sem derivar o princípio de premissas mais básicas.","Usa localizadores e marca o que é interpretação."],
  "rub.interpretacao","Avalia-se a leitura do texto, não a adesão ao princípio.",["c03","c05"],("INTERPRETATION","ARGUMENTATION"))],rubric="rub.interpretacao",instr=INT)
# ---------- u03
uid=MOD+".u03"
u03=U(MOD,3,"Sobre a alma: a alma como forma do corpo vivo",2,
["Explicar a definição da alma como primeira atualidade de um corpo natural orgânico (*De anima* II.1).",
 "Interpretar os exemplos da cera e do olho.",
 "Distinguir as capacidades da alma (nutritiva, perceptiva, intelectiva) e a dúvida sobre o intelecto (II.2)."],
r"""
### A definição

Em *De anima* II.1, Aristóteles aplica à alma a distinção entre matéria e forma. O corpo vivo é como a matéria; a **alma** é a forma, a **primeira atualidade** (entelékheia) de um corpo natural que tem a vida em potência, isto é, de um corpo **orgânico** (412a19–28, 412b4–6). «Primeira» porque é como o saber que se possui, mesmo quando não se está exercendo, e não como o ato de exercer (412a22–27).

### A cera e o olho

Por isso, diz Aristóteles, não é preciso perguntar se alma e corpo são uma só coisa, assim como não se pergunta se a cera e a figura impressa nela são uma só coisa (412b6–9). E: se o olho fosse um animal, a visão seria a sua alma; sem a visão, o olho só seria olho por homonímia, como um olho de pedra ou pintado (412b18–22).

### Capacidades

Em II.2, viver se diz de vários modos: pensar, perceber, mover-se, nutrir-se. As plantas têm só a capacidade **nutritiva**; os animais têm também a **perceptiva**; os humanos, também a **intelectiva** (413a20–b13). Sobre o intelecto e a capacidade de teorizar, porém, nada está ainda claro: parece ser outro gênero de alma, e talvez só ele possa existir separado (413b24–27).

### Comparação

A posição se distancia tanto do *Fédon* (a alma como algo semelhante ao divino, separável do corpo) quanto de um materialismo que identificasse a alma com uma parte do corpo. Até que ponto o intelecto separável reintroduz um dualismo é uma das questões mais debatidas da interpretação de Aristóteles.
""",
[("psyche-aristoteles","Alma (psykhḗ) em Aristóteles","Primeira atualidade de um corpo natural orgânico (*De anima* II.1)."),
 ("entelecheia","Entelékheia (atualidade)","Estado de realização; a alma é a primeira atualidade, como um saber possuído."),
 ("homonimia","Homonímia","Uso do mesmo nome para coisas de definições diferentes, como o olho vivo e o olho de pedra."),
 ("capacidades-alma","Capacidades da alma","Nutritiva, perceptiva e intelectiva (*De anima* II.2).")],
r"""
- O olho de uma estátua e o olho de um animal: o mesmo nome, mas só o segundo vê. Um machado que não cortasse mais seria machado só de nome.
- A cera e a figura: perguntar se a alma está «dentro» do corpo é como perguntar onde está o formato de uma moeda.
""",
["A alma como forma do corpo é compatível com a sobrevivência da alma?",
 "Por que o intelecto seria diferente das outras capacidades?",
 "A comparação com a cera resolve o problema da relação entre alma e corpo?"],
[("ref.aristoteles.de-anima.2","REQUIRED","AVANCADA"),("ref.platao.fedon.72-84","COMPLEMENTARY","INTERMEDIARIA")],
[("Como Aristóteles define a alma?","Como primeira atualidade de um corpo natural orgânico."),
 ("Que exemplo mostra que não se deve perguntar se alma e corpo são um?","O da cera e da figura nela impressa."),
 ("Se o olho fosse um animal, o que seria a sua alma?","A visão."),
 ("Que capacidade da alma Aristóteles diz não estar clara?","O intelecto, que talvez possa existir separado.")],
[T(uid,1,"READING","Ler De anima II.1–2","Leitura da definição da alma.","Conhecer o texto na fonte.",
 "- Leia *De anima* II.1–2.\n- No caderno, faça um resumo de leitura com a definição, os exemplos e as capacidades.",
 90,["ref.aristoteles.de-anima.2"],"Resumo de leitura registrado.","Conhecimento do texto.",["c03","c01"],RS("READING_SUMMARY")),
 T(uid,2,"INTERPRETATION","Interpretar os exemplos da cera e do olho","Interpretação de 412b6–22.","Ler com cuidado dois exemplos centrais.",
 "- Explique em meia página o que cada exemplo pretende mostrar e onde cada um poderia falhar.\n- Registre no caderno como nota.",
 45,["ref.aristoteles.de-anima.2"],"Interpretação registrada.","Interpretação fundamentada.",["c03","c04"],RS("NOTE"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,3,"COMPARISON","Comparar o Fédon e o De anima","Comparação entre duas concepções da alma.","Preparar o ensaio do módulo.",
 "- Compare a alma no *Fédon* (78b–84b) e no *De anima* II.1–2: o que é a alma, a sua relação com o corpo e a possibilidade de separação.\n- Registre no caderno como comparação.",
 50,["ref.aristoteles.de-anima.2","ref.platao.fedon.72-84"],"Comparação registrada.","Comparação entre autores.",["c07","c03"],RS("COMPARISON"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação objetiva.","Verificar a compreensão do texto.","- Faça a avaliação depois das atividades.",30,[],"Avaliação da unidade enviada.","Evidência de compreensão.",["c03"],{"assessmentId":"asmt."+uid},pre(uid,2,"A avaliação pressupõe a interpretação."))])
a03=A(uid,"Avaliação — Sobre a alma",[
 SC(uid,1,"Em *De anima* II.1, a alma é:",["Um corpo sutil","A primeira atualidade de um corpo natural orgânico","Uma Forma separada","O sangue"],"b","412a19–b6.",["c04"],("KNOWLEDGE",)),
 SC(uid,2,"O exemplo da cera serve para mostrar que:",["A alma é feita de cera","Não é preciso perguntar se alma e corpo são uma só coisa","A alma se apaga","O corpo é uma prisão"],"b","412b6–9.",["c03"],("INTERPRETATION",)),
 {**SC(uid,3,"Associe cada tipo de ser vivo às capacidades que Aristóteles lhe atribui.",[],"a","",["c03"]),"type":"MATCHING",
  "options":[{"id":"v1","text":"Plantas"},{"id":"v2","text":"Animais"},{"id":"v3","text":"Humanos"},{"id":"k1","text":"Nutritiva"},{"id":"k2","text":"Nutritiva e perceptiva"},{"id":"k3","text":"Nutritiva, perceptiva e intelectiva"}],
  "answerKey":{"v1":"k1","v2":"k2","v3":"k3"},"explanationMarkdown":"413a20–b13.","dimensions":["KNOWLEDGE"]},
 TF(uid,4,"Aristóteles afirma com segurança, em II.2, que o intelecto não pode existir separado do corpo.",False,"Diz que nada está claro e que talvez só ele possa existir separado (413b24–27).",["c03"],("INTERPRETATION",)),
 SC(uid,5,"Em relação ao *Fédon*, a definição de *De anima* II.1:",["É idêntica","Liga a alma ao corpo como forma à matéria, o que dificulta a tese da alma separável","Nega que exista alma","Afirma a reminiscência"],"b","Contraste central para o ensaio.",["c07"],("CRITICAL_ANALYSIS",))],kind="OBJECTIVE",instr=OBJ)
# ---------- u04
uid=MOD+".u04"
u04=U(MOD,4,"Ética a Nicômaco: felicidade, função e virtude",2,
["Reconstruir o argumento da função (*EN* I.7).",
 "Explicar como a virtude moral se adquire pelo hábito (II.1–2).",
 "Interpretar a definição de virtude como disposição de escolha na mediania relativa a nós (II.5–6)."],
r"""
### O bem humano

Em *EN* I.7, Aristóteles busca o bem supremo: algo completo, escolhido por si mesmo, e autossuficiente. Todos concordam em chamá-lo **felicidade** (eudaimonía), mas divergem sobre o que ela é.

### O argumento da função

Para dizer o que é a felicidade, Aristóteles pergunta pela **função** (érgon) do ser humano (1097b22–1098a20). O flautista e o escultor têm funções, e o bem deles está nelas; o olho e a mão também. A vida nutritiva é comum às plantas; a perceptiva, aos animais. Resta a vida ativa da parte que tem razão. Logo, a função humana é atividade da alma segundo a razão; e o bem humano é **atividade da alma segundo a virtude** e, se há várias virtudes, segundo a melhor e mais completa, **numa vida completa**: uma andorinha só não faz verão, nem um só dia (1098a16–20).

### O hábito

Em II.1, a virtude intelectual nasce sobretudo do ensino; a virtude moral, do **hábito** (éthos). Não somos virtuosos por natureza nem contra a natureza: temos a aptidão, que o hábito aperfeiçoa. Tornamo-nos justos praticando atos justos, como nos tornamos construtores construindo e citaristas tocando cítara (1103a14–b2). Excesso e falta destroem a virtude, como destroem a força e a saúde (II.2).

### A mediania

A virtude não é paixão nem capacidade, mas **disposição** (héxis) (II.5). É uma disposição de escolha que consiste numa **mediania relativa a nós**, determinada pela razão, como a determinaria a pessoa prudente (phrónimos) (II.6, 1106b36–1107a2). A mediania não é aritmética: a quantidade certa de alimento para o atleta Mílon não é a mesma que para um iniciante (1106b1–7). A coragem está entre a temeridade e a covardia. Mas nem toda ação admite mediania: adultério, roubo e homicídio são maus em si (1107a8–17).

### Questões abertas

O argumento da função é discutido: por que o bem de algo estaria na sua função, e por que a função humana seria só o que é exclusivo dos humanos?
""",
[("eudaimonia","Eudaimonía","Felicidade ou florescimento, bem supremo humano (*EN* I.7)."),
 ("ergon","Érgon (função)","Atividade própria de algo; base do argumento de I.7."),
 ("hexis","Héxis (disposição)","Estado estável adquirido; gênero da virtude (*EN* II.5)."),
 ("mediania","Mediania relativa a nós","Ponto entre excesso e falta, determinado pela razão como o faria o prudente (II.6)."),
 ("phronimos","Phrónimos (prudente)","Pessoa de sabedoria prática, padrão da mediania.")],
r"""
- A mediania de Mílon: a porção certa para um atleta de luta não é a mesma para quem começa a treinar. A mediania é relativa à pessoa e à situação, não um meio-termo fixo.
- Aprender uma língua ou um instrumento: ninguém aprende só lendo as regras. Aristóteles compara a virtude a essas aprendizagens práticas.
""",
["O argumento da função supõe que os humanos têm uma finalidade natural. Isso é aceitável?",
 "A mediania dá um critério de ação ou apenas descreve o virtuoso?",
 "Se a virtude se adquire pelo hábito, que papel resta à escolha?"],
[("ref.aristoteles.etica.1-2","REQUIRED","INTERMEDIARIA"),("ref.platao.republica.1","COMPLEMENTARY","INTERMEDIARIA")],
[("Que três critérios o bem supremo deve satisfazer?","Ser completo, escolhido por si e autossuficiente."),
 ("Qual é a conclusão do argumento da função?","O bem humano é atividade da alma segundo a virtude, numa vida completa."),
 ("Como se adquire a virtude moral?","Pelo hábito, praticando atos virtuosos."),
 ("Que ações não admitem mediania?","Adultério, roubo e homicídio, entre outras.")],
[T(uid,1,"READING","Ler EN I.7 e II.1–6","Leitura das passagens sobre função e virtude.","Conhecer os textos na fonte.",
 "- Leia *EN* I.7 e II.1–6.\n- No caderno, faça um resumo de leitura com o argumento da função e a definição de virtude.",
 120,["ref.aristoteles.etica.1-2"],"Resumo de leitura registrado.","Conhecimento dos textos.",["c03","c08"],RS("READING_SUMMARY")),
 T(uid,2,"LOGIC_EXERCISE","Reconstruir o argumento da função","Reconstrução de 1097b22–1098a20.","Analisar um argumento ético central.",
 "- Reconstrua o argumento em forma padrão e identifique as premissas implícitas.\n- Formule a objeção que lhe parecer mais forte.\n- Registre no caderno como argumento.",
 60,["ref.aristoteles.etica.1-2"],"Argumento reconstruído.","Análise de argumento ético.",["c05","c13"],RS("ARGUMENT"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,3,"CONCEPT_STUDY","Aplicar a mediania","Estudo da mediania com exemplos.","Compreender a mediania relativa a nós.",
 "- Escolha duas virtudes de *EN* II e descreva excesso, falta e mediania em situações concretas.\n- Explique por que a mediania não é aritmética.\n- Registre no caderno como nota.",
 50,["ref.aristoteles.etica.1-2"],"Estudo registrado.","Domínio do conceito.",["c04","c08"],RS("NOTE"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação mista com construção de argumento.","Verificar a compreensão e a argumentação.","- Faça a avaliação depois das atividades.",60,[],"Avaliação da unidade enviada.","Evidência de argumentação.",["c05","c08"],{"assessmentId":"asmt."+uid},pre(uid,2,"A avaliação pressupõe a reconstrução."))])
a04=A(uid,"Avaliação — Ética a Nicômaco",[
 SC(uid,1,"No argumento da função, a vida perceptiva é descartada como função própria do ser humano porque:",["É inferior à nutritiva","É comum a todos os animais","Não existe","É irracional demais"],"b","1098a1–3.",["c05","c03"],("ARGUMENTATION",)),
 SC(uid,2,"Segundo II.1, a virtude moral:",["É inata","Nasce do hábito, a partir de uma aptidão natural","É ensinada só por livros","É contrária à natureza"],"b","1103a14–b2.",["c03"],("KNOWLEDGE",)),
 TF(uid,3,"A mediania relativa a nós é a média aritmética entre dois extremos.",False,"O exemplo de Mílon mostra que não (1106b1–7).",["c04"],("INTERPRETATION",)),
 SC(uid,4,"A definição de virtude em II.6 inclui:",["Disposição de escolha numa mediania relativa a nós, determinada pela razão como o prudente a determinaria","Paixão moderada","Capacidade natural","Obediência às leis da cidade"],"a","1106b36–1107a2.",["c04"],("KNOWLEDGE",)),
 DQ(uid,5,"ARGUMENT_CONSTRUCTION","O argumento da função (*EN* I.7) mostra o que é o bem humano? Construa um argumento para a sua resposta, com premissas explícitas, a partir da reconstrução do texto. Apresente a objeção mais forte à sua posição e responda a ela.",
  ["Reconstrui com fidelidade o argumento de 1097b22–1098a20.","Identifica a premissa que aceita ou rejeita e justifica a escolha.","Apresenta a objeção mais forte e responde a ela.","Não atribui a Aristóteles teses que o texto não sustenta."],
  "rub.argumento","Qualquer posição pode obter o nível máximo; avalia-se o raciocínio.",["c05","c13","c08"],("ARGUMENTATION","CRITICAL_ANALYSIS"))],rubric="rub.argumento",instr=INT)
# ---------- u05
uid=MOD+".u05"
u05=U(MOD,5,"Política I: o animal político",2,
["Reconstruir o argumento de que a cidade existe por natureza (*Política* I.2).",
 "Explicar a tese do ser humano como animal político e o papel da fala (lógos).",
 "Situar criticamente as teses de Aristóteles sobre a escravidão e as mulheres no mesmo livro, e compará-lo com o pensamento confuciano sobre família e governo."],
r"""
### Da casa à cidade

Em *Política* I.2, Aristóteles descreve a formação da cidade (pólis). A primeira comunidade é a **casa**, para as necessidades diárias; várias casas formam a **aldeia**; várias aldeias formam a **cidade**, que atinge a autossuficiência. Ela nasce para viver, mas existe para **viver bem** (1252b27–30). Como as primeiras comunidades são naturais, a cidade também é natural: é o seu fim.

### O animal político

Por isso o ser humano é por natureza um **animal político** (1253a2–3). Quem não vive numa cidade por natureza, e não por acaso, ou é inferior ou superior ao humano: um animal ou um deus (1253a3–4, 1253a27–29). A razão de ser mais político que as abelhas é a **fala** (lógos): a voz indica prazer e dor, comum aos animais; a fala exprime o útil e o nocivo, o justo e o injusto, e é a comunhão nessas coisas que faz a casa e a cidade (1253a9–18). A cidade é anterior por natureza ao indivíduo, como o todo à parte: uma mão separada do corpo só é mão por homonímia (1253a18–25).

### O que o mesmo livro defende

No mesmo livro I, Aristóteles defende que há escravos **por natureza** (caps. 4–7) e que o homem deve governar a mulher (caps. 12–13). Essas teses foram criticadas já na Antiguidade (o próprio Aristóteles registra que alguns consideravam a escravidão contra a natureza, I.3, 1253b20–23) e hoje são amplamente rejeitadas. Estudá-las faz parte de ler Aristóteles com fidelidade: é preciso entender os seus argumentos e examinar se os outros conceitos da *Política* dependem delas.

### Uma comparação

Os *Analectos* também pensam o governo a partir das relações familiares e das práticas comuns. Em 2.3, governar pelos ritos e pela virtude é preferível a governar por leis e punições; em 13.18, Confúcio diz que, entre os seus, o pai encobre o filho e o filho encobre o pai, e que a retidão está nisso. Os dois pensamentos ligam a vida boa à vida em comum, mas divergem sobre a relação entre família e comunidade política.
""",
[("polis","Pólis","Cidade, comunidade autossuficiente que existe em vista do viver bem (*Política* I.2)."),
 ("animal-politico","Animal político","Tese de que o ser humano é por natureza destinado a viver na cidade (1253a2–3)."),
 ("logos-politico","Lógos e voz","A fala exprime o útil e o justo; a voz, só prazer e dor (1253a9–18)."),
 ("anterioridade-cidade","Anterioridade da cidade","A cidade é anterior por natureza ao indivíduo, como o todo à parte (1253a18–25).")],
r"""
- A mão separada: uma mão de estátua ou de um corpo morto não faz o que uma mão faz. Aristóteles usa a imagem para dizer que o indivíduo fora da cidade não realiza a sua natureza.
- Abelhas e humanos: ambos vivem em grupo, mas só os humanos discutem o que é justo. É essa diferença que Aristóteles quer destacar.
""",
["O que significa dizer que a cidade é anterior ao indivíduo?",
 "As teses sobre a escravidão natural comprometem o resto da *Política*?",
 "Família e cidade: onde começa a vida política, para Aristóteles e para Confúcio?"],
[("ref.aristoteles.politica.1","REQUIRED","INTERMEDIARIA"),("ref.confucio.analectos.f02","COMPLEMENTARY","INTERMEDIARIA")],
[("Em que ordem se formam as comunidades, segundo Política I.2?","Casa, aldeia, cidade."),
 ("Para que existe a cidade?","Para viver bem, embora nasça para viver."),
 ("Por que o ser humano é mais político que as abelhas?","Porque tem a fala (lógos), que exprime o justo e o injusto."),
 ("Que teses do livro I são hoje amplamente rejeitadas?","A escravidão por natureza e o governo do homem sobre a mulher.")],
[T(uid,1,"READING","Ler Política I.2","Leitura do capítulo sobre a cidade e o animal político.","Conhecer o texto na fonte.",
 "- Leia *Política* I.2 e, de modo corrido, o restante do livro I.\n- No caderno, faça um resumo de leitura com a formação da cidade, a tese do animal político e o argumento da anterioridade.",
 90,["ref.aristoteles.politica.1"],"Resumo de leitura registrado.","Conhecimento do texto.",["c03","c08"],RS("READING_SUMMARY")),
 T(uid,2,"LOGIC_EXERCISE","Reconstruir o argumento da naturalidade da cidade","Reconstrução de I.2.","Analisar um argumento político.",
 "- Reconstrua em forma padrão o argumento de que a cidade existe por natureza.\n- Indique a premissa mais discutível.\n- Registre no caderno como argumento.",
 50,["ref.aristoteles.politica.1"],"Argumento reconstruído.","Análise de argumento político.",["c05","c08"],RS("ARGUMENT"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,3,"COMPARISON","Comparar Aristóteles e Confúcio","Comparação sobre família e comunidade política.","Comparar tradições sobre a vida em comum.",
 "- Compare *Política* I.2 com *Analectos* 2.3 e 13.18: o que fundamenta a ordem política em cada texto e como cada um trata a relação entre família e comunidade.\n- Registre no caderno como comparação.",
 50,["ref.aristoteles.politica.1","ref.confucio.analectos.f02"],"Comparação registrada.","Comparação entre tradições.",["c07","c08"],RS("COMPARISON"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação mista com comparação.","Verificar a compreensão e a comparação.","- Faça a avaliação depois das atividades.",60,[],"Avaliação da unidade enviada.","Evidência de comparação.",["c07","c08"],{"assessmentId":"asmt."+uid},pre(uid,3,"A avaliação pressupõe a comparação."))])
a05=A(uid,"Avaliação — Política I",[
 {**SC(uid,1,"Ordene as comunidades segundo *Política* I.2.",[],"a","",["c03"]),"type":"ORDERING",
  "options":[{"id":"o1","text":"Casa"},{"id":"o2","text":"Aldeia"},{"id":"o3","text":"Cidade"}],
  "answerKey":["o1","o2","o3"],"explanationMarkdown":"1252b9–30.","dimensions":["KNOWLEDGE"]},
 SC(uid,2,"Segundo 1253a9–18, a fala (lógos) distingue-se da voz porque:",["É mais alta","Exprime o útil e o nocivo, o justo e o injusto","É exclusiva dos gregos","Só serve para mandar"],"b","Base da comunidade política.",["c03"],("INTERPRETATION",)),
 TF(uid,3,"Aristóteles registra que, já no seu tempo, alguns consideravam a escravidão contrária à natureza.",True,"*Política* I.3, 1253b20–23.",["c01"],("KNOWLEDGE",)),
 SC(uid,4,"O argumento da mão separada pretende mostrar que:",["A cidade é anterior por natureza ao indivíduo","As mãos são mais importantes que a cidade","O indivíduo é anterior à cidade","A escravidão é natural"],"a","1253a18–25.",["c05"],("ARGUMENTATION",)),
 DQ(uid,5,"AUTHOR_COMPARISON","Compare a concepção da comunidade política em *Política* I.2 com a de *Analectos* 2.3 e 13.18. O que fundamenta a ordem política em cada texto? Como cada um relaciona família e comunidade? Justifique com os textos.",
  ["Apresenta com fidelidade a formação da cidade e a tese do animal político.","Apresenta com fidelidade os passos dos *Analectos* sobre ritos, virtude e o pai que encobre o filho.","Identifica convergências (vida boa em comum) e divergências (lugar da família e da lei).","Usa localizadores e descreve cada tradição nos seus termos."],
  "rub.comparacao","Qualquer conclusão fundamentada pode obter o nível máximo; não se pede adesão a nenhuma das posições.",["c07","c08"],("INTERPRETATION","CRITICAL_ANALYSIS"))],rubric="rub.comparacao",instr=INT)
# ---------- u06
uid=MOD+".u06"
u06=U(MOD,6,"Aristóteles crítico de Platão (com ensaio)",2,
["Reconstruir objeções de Aristóteles à teoria das Formas (*Metafísica* A9; *EN* I.6).",
 "Avaliar se as objeções atingem as teses dos diálogos estudados no m05.",
 "Escrever um ensaio comparativo entre Platão e Aristóteles."],
r"""
### Um discípulo crítico

Aristóteles foi aluno da Academia e conhecia a teoria das Formas por dentro; muitas de suas críticas visam versões discutidas na escola, não necessariamente as dos diálogos. Na *Ética a Nicômaco*, antes de criticar a Forma do Bem, ele diz que a tarefa é penosa porque foram amigos seus que introduziram as Formas, mas que, sendo ambos caros, a verdade e os amigos, é dever honrar mais a verdade (*EN* I.6, 1096a11–17).

### Metafísica A9

Entre as objeções de *Metafísica* I (A), cap. 9:

- As Formas não ajudam a explicar o **movimento** e a geração das coisas sensíveis: não são causa de nenhuma mudança (991a8–11).
- Dizer que as Formas são **modelos** e que as coisas participam delas é usar palavras vazias e metáforas poéticas (991a20–22).
- Se as Formas são a substância das coisas, como podem estar **separadas** delas (991b1–3)?
- Alguns argumentos a favor das Formas levariam ao «**terceiro homem**» (990b15–17): se o que há de comum entre os homens exige uma Forma do Homem, o que há de comum entre os homens e a Forma exigiria outra, ao infinito. O próprio Platão discute uma objeção desse tipo no *Parmênides*.

### EN I.6

Contra uma Forma única do Bem, Aristóteles argumenta que «bem» se diz em tantos sentidos quanto «ser» (na substância, na qualidade, na quantidade, no tempo oportuno) e que, por isso, não pode ser algo comum e único (1096a23–29). E, mesmo que houvesse um Bem separado, ele não seria algo que se pode realizar ou adquirir pela ação, que é o que a ética busca (1096b31–35).

### O ensaio

O ensaio deste módulo pede uma comparação entre Platão e Aristóteles num dos temas estudados: o que é mais real (Formas ou substâncias), a alma ou o bem humano. Não se espera que você declare um vencedor: espera-se uma comparação fiel aos textos, uma tese própria e a resposta a uma objeção.
""",
[("terceiro-homem","Terceiro homem","Objeção de regresso contra as Formas: o comum entre a Forma e os particulares exigiria nova Forma, ao infinito."),
 ("separacao","Separação das Formas","Tese de que as Formas existem à parte das coisas sensíveis; criticada em *Metafísica* A9."),
 ("bem-multiplos-sentidos","Bem em múltiplos sentidos","Tese de *EN* I.6 de que «bem» se diz de muitos modos, como «ser».")],
r"""
- A *Escola de Atenas* de Rafael mostra Platão apontando para cima e Aristóteles com a mão estendida para baixo. A imagem é uma leitura renascentista, útil para lembrar o contraste, mas simplificadora.
- O terceiro homem em formato de lista: homens reais → Forma do Homem → nova Forma que cobre os dois → e assim por diante.
""",
["As objeções de Aristóteles atingem as teses do *Fédon* e da *República*?",
 "«Bem» tem um sentido único? Que diferença isso faz para a ética?",
 "Em que pontos Aristóteles continua platônico?"],
[("ref.aristoteles.metafisica.a9","REQUIRED","AVANCADA"),("ref.aristoteles.etica.1-6","REQUIRED","INTERMEDIARIA"),("ref.platao.republica.6-7","COMPLEMENTARY","AVANCADA"),("ref.platao.fedon.72-84","COMPLEMENTARY","INTERMEDIARIA")],
[("Por que, segundo A9, as Formas não explicam o mundo sensível?","Porque não são causa de movimento nem de geração."),
 ("O que é o argumento do terceiro homem?","Um regresso: o comum entre os homens e a Forma exigiria outra Forma, ao infinito."),
 ("Que argumento de EN I.6 vai contra uma Forma única do Bem?","«Bem» se diz em tantos sentidos quanto «ser»."),
 ("Por que, mesmo existindo, o Bem separado não serviria à ética?","Porque não pode ser realizado nem adquirido pela ação.")],
[T(uid,1,"READING","Ler Metafísica A9 e EN I.6","Leitura das críticas às Formas.","Conhecer os textos na fonte.",
 "- Leia *Metafísica* I (A), cap. 9, e *EN* I.6.\n- No caderno, faça um resumo de leitura com cada objeção e o seu localizador.",
 90,["ref.aristoteles.metafisica.a9","ref.aristoteles.etica.1-6"],"Resumo de leitura registrado.","Conhecimento dos textos.",["c03","c07"],RS("READING_SUMMARY")),
 T(uid,2,"ESSAY","Planejar o ensaio Platão × Aristóteles","Plano do ensaio comparativo.","Preparar um ensaio com tese, estrutura e fontes.",
 "- Escolha um tema (realidade das Formas ou das substâncias; a alma; o bem humano).\n- Escreva no caderno o plano: a tese em uma frase, os passos do argumento, os trechos de Platão e de Aristóteles que usará com localizadores, e a objeção principal que responderá.\n- Registre no caderno como ideia própria.",
 60,["ref.aristoteles.metafisica.a9","ref.aristoteles.etica.1-6"],"Plano registrado.","Planejamento de um ensaio.",["c14","c07"],RS("OWN_IDEA"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,3,"ASSESSMENT","Escrever o ensaio e fazer a avaliação","Avaliação com ensaio de 1.000 a 1.500 palavras.","Produzir um ensaio comparativo e avaliá-lo pela rubrica.","- Faça as questões objetivas e escreva o ensaio a partir do seu plano.\n- Depois do envio, faça a autoavaliação com a rubrica de ensaio.",180,[],"Avaliação e ensaio enviados.","Ensaio comparativo avaliado pela rubrica.",["c14","c07","c03"],{"assessmentId":"asmt."+uid},pre(uid,2,"O ensaio parte do plano."))])
a06=A(uid,"Avaliação — Platão × Aristóteles (com ensaio)",[
 SC(uid,1,"Segundo *Metafísica* A9 (991a20–22), dizer que as coisas participam das Formas como de modelos é:",["A melhor explicação disponível","Usar palavras vazias e metáforas poéticas","Uma tese de Heráclito","Uma definição correta"],"b","Uma das objeções de A9.",["c03","c07"],("INTERPRETATION",)),
 SC(uid,2,"O argumento do terceiro homem é uma objeção de:",["Circularidade","Regresso ao infinito","Ambiguidade","Ataque pessoal"],"b","990b15–17.",["c05"],("ARGUMENTATION",)),
 TF(uid,3,"Em *EN* I.6, Aristóteles argumenta que «bem» se diz em tantos sentidos quanto «ser».",True,"1096a23–29.",["c03"],("KNOWLEDGE",)),
 SC(uid,4,"Uma resposta platônica possível à objeção do movimento (991a8–11) seria dizer que:",["As Formas se movem","As Formas explicam o que as coisas são, não por que mudam; outras causas explicam a mudança","Não existe mudança alguma","As Formas são causas eficientes da geração"],"b","Formulada como resposta possível, não como tese de Platão.",["c13","c07"],("CRITICAL_ANALYSIS",)),
 DQ(uid,5,"ESSAY","Ensaio (1.000 a 1.500 palavras): compare Platão e Aristóteles num dos temas do curso (o que é mais real, Formas ou substâncias; a alma; o bem humano). Apresente as duas posições com fidelidade aos textos, defenda uma tese própria e responda à objeção mais forte contra ela.",
  ["Apresenta com fidelidade as posições de Platão e de Aristóteles, com localizadores.","Identifica com precisão onde as posições convergem e onde divergem.","Defende uma tese própria explícita, com argumentos.","Apresenta e responde à objeção mais forte.","Escreve com clareza, sem atribuir aos autores teses que os textos não sustentam."],
  "rub.ensaio-geral","Qualquer tese pode obter o nível máximo; avalia-se a fidelidade aos textos e a argumentação.",["c14","c07","c03"],("INTELLECTUAL_PRODUCTION","INTERPRETATION","ARGUMENTATION"))],rubric="rub.ensaio-geral",kind="MIXED",instr="Responda primeiro às questões objetivas. Depois escreva o ensaio, a partir do plano que você fez; os pontos esperados e a rubrica aparecem depois do envio, para a autoavaliação.")
dump('disciplines/F02/modules/m06.json',M("f02",6,"Aristóteles","Substância, natureza e as quatro causas; o princípio de não contradição e o motor imóvel; a alma como forma do corpo; felicidade e virtude na *Ética a Nicômaco*; o animal político; e a crítica às Formas, com ensaio comparativo entre Platão e Aristóteles.",[u01,u02,u03,u04,u05,u06]))
json.dump([a01,a02,a03,a04,a05,a06],open('/home/user/gen/asm_f02_m06.json','w'),ensure_ascii=False)
