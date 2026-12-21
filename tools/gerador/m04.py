from helpers import *
MOD="f01.m04"
# ---------- u01
uid=MOD+".u01"
u01=U(MOD,1,"Onde começa a filosofia? Um debate antigo e moderno",1,
["Reconstruir o que Diógenes Laércio relata e o que ele próprio sustenta sobre a origem da filosofia.",
 "Distinguir critérios possíveis para chamar algo de filosofia (nome, método, temas, instituições) e seus riscos.",
 "Apresentar o debate contemporâneo sobre o caráter multicultural da filosofia sem tomar partido de antemão."],
r"""
### Um debate que já era antigo

Costuma-se dizer que a filosofia nasceu na Grécia, por volta do século VI a.C. A afirmação parece um dado histórico, mas depende de uma decisão sobre o que conta como filosofia. E o debate não é novo. No prólogo de suas *Vidas e doutrinas dos filósofos ilustres* (século III d.C., datação aproximada), Diógenes Laércio registra que alguns autores atribuíam a origem da filosofia a povos não gregos: aos magos dos persas, aos caldeus da Babilônia ou da Assíria, aos gimnosofistas da Índia, aos druidas dos celtas e gauleses, e ainda aos egípcios (Prólogo, §§ 1–2).

Diógenes discorda. Para ele, foram os gregos que começaram a filosofia, e o próprio nome, diz, recusa ser traduzido para uma língua estrangeira (§§ 3–4). Mesmo assim, ele dedica os parágrafos seguintes (§§ 6–11) a descrever as doutrinas atribuídas a esses povos, e no § 12 relata que Pitágoras teria sido o primeiro a usar a palavra «filósofo». O texto mostra, portanto, duas coisas: que a pergunta pela origem já era disputada na Antiguidade e que um dos argumentos usados para responder a ela era **o nome**.

### Critérios em disputa

Na modernidade europeia, a tese da origem exclusivamente grega ganhou força. Hegel, por exemplo, nas suas *Lições sobre a história da filosofia* (cursos dados entre 1805 e 1831 e publicados depois da sua morte), tratou o pensamento chinês e indiano, na parte que dedica à «filosofia oriental», como uma etapa anterior à filosofia propriamente dita, que para ele começa na Grécia. Desde o século XX, essa exclusão vem sendo contestada por filósofos de várias tradições. O debate gira em torno de critérios:

- **Pelo nome**: só é filosofia o que se chamou assim. O risco é a circularidade: a palavra é grega, logo a coisa seria grega. Além disso, a palavra chinesa e japonesa usada hoje para «filosofia» (*zhexue*, *tetsugaku*) foi cunhada no Japão do século XIX para traduzir o termo europeu; não ter a palavra não prova não ter a prática.
- **Pelo método**: é filosofia o pensamento que argumenta, examina razões e responde a objeções. O critério é mais promissor, mas exige olhar os textos de cada tradição antes de decidir, e não supor de antemão que só uma argumenta.
- **Pelos temas**: é filosofia o que trata de conhecimento, ser, ação boa, linguagem, justiça. O risco é o oposto: incluir qualquer visão de mundo, mesmo sem exame crítico.
- **Pelas instituições**: é filosofia o que se ensina nos departamentos de filosofia. O critério descreve uma prática, mas não justifica por que ela inclui o que inclui.

Bryan Van Norden, em *Taking Back Philosophy* (2017, leitura complementar), argumenta que a exclusão das tradições não europeias dos currículos é injustificada e empobrece a própria filosofia. Contra posições como essa, podem-se levantar objeções que circulam no debate: que o estudo sério de tradições muito diferentes exige línguas e contextos que um curso nem sempre consegue oferecer, ou que nem todo pensamento sapiencial é filosofia. Avaliar essas objeções faz parte do exercício da unidade. Na unidade sobre a filosofia africana você verá que essa discussão também acontece **dentro** das tradições, e não só entre elas.

### A posição deste curso

Este curso adota, como hipótese de trabalho e não como dogma, o critério do método: estuda como filosofia os textos que formulam problemas e sustentam respostas com razões, em qualquer tradição, e os lê com o mesmo rigor. As unidades seguintes apresentam três exemplos (China, Índia, África). Você é convidado a examinar se o critério se sustenta.
""",
[("criterio-de-filosofia","Critério de filosofia","Regra usada para decidir o que conta como filosofia (nome, método, temas, instituições); cada uma tem riscos de exclusão ou de inclusão indevida."),
 ("circularidade","Circularidade","Defeito de um argumento cuja conclusão já está suposta nas premissas, como «a palavra é grega, logo a coisa é grega»."),
 ("gimnosofistas","Gimnosofistas","Nome grego («sábios nus») para ascetas e sábios da Índia, citados por Diógenes Laércio entre os povos a que alguns atribuíam a origem da filosofia.")],
r"""
- Se alguém dissesse que só houve matemática onde se usou a palavra grega *mathēmatiké*, excluiria a matemática babilônica, indiana e chinesa. O exemplo mostra o problema do critério pelo nome, mas não decide sozinho o caso da filosofia: é preciso olhar os textos.
- Um provérbio («quem semeia vento colhe tempestade») contém uma ideia sobre ação e consequência, mas não a examina nem a defende de objeções. Pelo critério do método, um provérbio não é ainda filosofia; um texto que discute se o provérbio é verdadeiro pode ser.
""",
["Qual critério de filosofia lhe parece mais defensável? Que caso o colocaria em dificuldade?",
 "O argumento de Diógenes a partir do nome é bom? Que premissa implícita ele usa?",
 "Por que a escolha de um critério tem consequências para o que se ensina e para quem é reconhecido como filósofo?"],
[("ref.diogenes.vidas.prologo","REQUIRED","INTRODUTORIA"),("ref.vannorden.retomar.integral","COMPLEMENTARY","INTERMEDIARIA"),("ref.hadot.filosofia-antiga.integral","COMPLEMENTARY","INTERMEDIARIA")],
[("A que povos alguns autores atribuíam, segundo Diógenes Laércio, a origem da filosofia?","Magos persas, caldeus, gimnosofistas indianos, druidas celtas e gauleses, egípcios (Prólogo, §§ 1–2)."),
 ("Qual argumento Diógenes usa para defender a origem grega?","O nome: «filosofia» recusaria tradução para língua estrangeira (§§ 3–4)."),
 ("Qual o risco do critério pelo nome? E do critério pelos temas?","Nome: circularidade e exclusão. Temas: incluir qualquer visão de mundo sem exame crítico.")],
[T(uid,1,"READING","Ler o prólogo de Diógenes Laércio","Leitura do Livro I, Prólogo, §§ 1–12.","Conhecer uma fonte antiga sobre o debate das origens.",
 "- Leia os §§ 1–12 do Prólogo.\n- No caderno, faça um resumo de leitura em três partes: as atribuições de origem não grega (§§ 1–2), a posição do autor (§§ 3–4) e a origem da palavra «filósofo» (§ 12).",
 60,["ref.diogenes.vidas.prologo"],"Resumo de leitura com as três partes.","Reconstrução fiel do prólogo.",["c01","c03"],RS("READING_SUMMARY")),
 T(uid,2,"CONCEPT_STUDY","Testar os critérios de filosofia","Aplicação dos quatro critérios a casos.","Ver na prática o que cada critério inclui e exclui.",
 "- Aplique cada critério (nome, método, temas, instituições) a três casos: um diálogo de Platão, um livro de autoajuda e os *Analectos* de Confúcio (pela descrição da próxima unidade).\n- Registre no caderno, como nota, o resultado de cada critério em cada caso e o que isso mostra sobre o critério.",
 50,[],"Nota com a aplicação dos quatro critérios aos três casos.","Compreensão dos efeitos de cada critério.",["c02","c06"],RS("NOTE")),
 T(uid,3,"REFLECTION","Avaliar o argumento do nome","Exame crítico do argumento de Diógenes.","Aplicar a reconstrução de argumentos a um texto histórico.",
 "- Reconstrua o argumento de Diógenes a partir do nome (premissas e conclusão), com a premissa implícita.\n- Avalie-o: a premissa implícita é aceitável? Há objeções?\n- Registre no caderno como argumento.",
 40,["ref.diogenes.vidas.prologo"],"Argumento reconstruído e avaliado no caderno.","Crítica fundamentada de um argumento histórico.",["c05","c06","c13"],RS("ARGUMENT"),pre(uid,1,"Depende da leitura.")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação com questões objetivas e construção de argumento.","Verificar a compreensão do debate e a capacidade de argumentar sobre critérios.","- Faça a avaliação depois das atividades.",40,[],"Avaliação da unidade enviada.","Evidência de compreensão do debate sobre as origens.",["c01","c05"],{"assessmentId":"asmt."+uid},pre(uid,1,"A avaliação pressupõe a leitura."))])
a01=A(uid,"Avaliação — Onde começa a filosofia?",[
 MC(uid,1,"Segundo o Prólogo de Diógenes Laércio, a quem alguns autores atribuíam a origem da filosofia? (marque todas as corretas)",["Magos dos persas","Gimnosofistas da Índia","Druidas dos celtas e gauleses","Sábios da Escola de Kyoto"],["a","b","c"],"Os três aparecem nos §§ 1–2; a Escola de Kyoto é do século XX.",["c01"]),
 SC(uid,2,"Qual a posição do próprio Diógenes Laércio?",["A filosofia nasceu no Egito","Os gregos começaram a filosofia, e o próprio nome recusaria tradução","A filosofia nasceu na Índia","A origem é impossível de determinar"],"b","É o que ele sustenta nos §§ 3–4.",["c01","c03"],("INTERPRETATION",)),
 TF(uid,3,"A palavra usada hoje em chinês e japonês para «filosofia» foi cunhada no Japão do século XIX para traduzir o termo europeu.",True,"O termo foi cunhado no Japão do século XIX; a ausência da palavra antes disso não prova ausência da prática.",["c02"]),
 SC(uid,4,"Qual o principal risco do critério «é filosofia o que se chamou de filosofia»?",["Incluir tudo","Circularidade e exclusão de práticas equivalentes sem o mesmo nome","Exigir argumentos","Depender de instituições"],"b","O nome é grego; concluir daí que a coisa é grega pressupõe o que se quer provar.",["c06"],("CRITICAL_ANALYSIS",)),
 DQ(uid,5,"ARGUMENT_CONSTRUCTION","Escolha um critério para decidir o que conta como filosofia e construa um argumento a favor dele, com premissas explícitas. Apresente a objeção mais forte e responda a ela.",
  ["Enuncia o critério escolhido com clareza.","Apresenta premissas que o sustentam.","Mostra o que o critério inclui e exclui.","Apresenta e responde a uma objeção relevante (por exemplo, circularidade ou inclusão indevida)."],
  "rub.argumento","Qualquer critério pode obter o nível máximo; avalia-se a qualidade do argumento.",["c05","c12","c13"],("ARGUMENTATION","CRITICAL_ANALYSIS","INTELLECTUAL_PRODUCTION")),
 SC(uid,6,"O argumento de Diógenes («o nome *filosofia* é grego e recusa tradução; logo, a filosofia começou com os gregos») depende de qual premissa implícita?",["Uma prática só existe onde há uma palavra própria para ela","Os gregos escreveram mais livros que os outros povos","Pitágoras era grego","Toda palavra pode ser traduzida"],"a","Sem essa premissa a conclusão não se segue; explicitá-la mostra onde o argumento pode ser contestado (práticas sem nome próprio, como a matemática babilônica, indiana ou chinesa, feitas sem a palavra grega).",["c05","c06"],("ARGUMENTATION","CRITICAL_ANALYSIS"))],rubric="rub.argumento")
# ---------- u02
uid=MOD+".u02"
u02=U(MOD,2,"China clássica: aprender, pensar e discutir perspectivas",1,
["Situar os *Analectos* e o *Zhuangzi* e reconhecer os debates sobre sua autoria e compilação.",
 "Interpretar passagens dos *Analectos* sobre aprender, pensar e saber o que se sabe.",
 "Reconstruir o diálogo de Zhuangzi e Huizi sobre a alegria dos peixes como argumento sobre o conhecimento."],
r"""
### Contexto e cuidados

Nos séculos que os historiadores chamam de período dos Reinos Combatentes (c. 475–221 a.C.), a China conheceu um intenso debate entre escolas que disputavam como governar, como viver e como argumentar: confucianos, moístas, daoístas, legistas e outros. Esta unidade lê dois textos dessa época. Ambos exigem cuidado: os *Analectos* (*Lunyu*) reúnem ditos atribuídos a Confúcio (Kongzi) e a seus discípulos, compilados depois da sua morte, e a datação e a autoridade do texto transmitido são debatidas pelos especialistas; o *Zhuangzi* é obra de várias mãos, e mesmo a atribuição dos sete «capítulos internos» ao próprio Zhuangzi é uma hipótese discutida.

Outro cuidado é a tradução. Termos como *ren* (humanidade, benevolência), *li* (ritual, conduta apropriada) ou *dao* (caminho) não têm equivalente exato em português, e cada tradução escolhe uma interpretação. Ler duas traduções de uma mesma passagem é um bom exercício.

### Analectos: aprender, pensar, saber o que se sabe

Algumas passagens curtas mostram uma preocupação que você já conhece do módulo 1:

- **2.15**: aprender sem pensar leva à confusão; pensar sem aprender é perigoso. O dito equilibra duas atividades: receber o que a tradição ensina e examiná-lo por conta própria.
- **2.17**: Confúcio diz ao discípulo Zilu que saber é tomar o que se sabe como sabido e o que não se sabe como não sabido. A comparação com o Sócrates da *Apologia* (21d) é tentadora e já foi feita muitas vezes; ela ajuda, mas tem limites, porque o contexto de Confúcio é o da formação moral e política, não o do exame público de quem tem fama de sábio.
- **15.24**: perguntado pelo discípulo Zigong sobre uma palavra que pudesse guiar a vida inteira, Confúcio responde com *shu* (reciprocidade, consideração): não impor aos outros o que não se deseja para si. A mesma máxima aparece em **12.2**, numa resposta sobre *ren*. A formulação negativa costuma ser comparada à «regra de ouro» de outras tradições, e os comentadores discutem se as diferenças entre as versões importam.

### Zhuangzi: perspectivas e a alegria dos peixes

O segundo capítulo do *Zhuangzi*, um dos internos, discute como os juízos de «isto é assim» e «isto não é assim» (*shi* e *fei*) dependem da posição de quem julga, e sugere que o sábio não se prende a uma única perspectiva. O texto mistura argumento, ironia e narrativa, o que o torna difícil de reduzir a teses.

No capítulo 17 há um diálogo célebre. Zhuangzi e seu amigo Huizi (Hui Shi), conhecido pelo gosto por argumentos, passeiam sobre uma ponte do rio Hao. Zhuangzi comenta que os peixes estão nadando à vontade, e que essa é a alegria dos peixes. Huizi objeta: você não é peixe; como sabe que os peixes estão alegres? Zhuangzi responde: você não é eu; como sabe que eu não sei? Huizi aceita a estrutura: não sendo você, não sei o que você sabe; e, não sendo peixe, você também não sabe a alegria dos peixes. Zhuangzi pede então que voltem à pergunta inicial: ao perguntar «como você sabe», Huizi já admitia que ele sabia, e pergunta apenas **como**; e ele responde que sabe ali, de cima do rio Hao.

O diálogo admite leituras muito diferentes: um jogo de palavras com a expressão «como» (que em chinês pode significar «de que modo» e «de onde»), uma defesa do conhecimento a partir da experiência situada, ou uma ironia contra a exigência de prova que Huizi representa. Discutir essas leituras é discutir um problema que a epistemologia ocidental chama de problema das outras mentes.
""",
[("ren","Ren (humanidade)","Virtude central nos *Analectos*, traduzida como humanidade, benevolência ou bondade; seu sentido exato é debatido."),
 ("shu","Shu (reciprocidade)","Nos *Analectos* (15.24), não impor aos outros o que não se deseja para si."),
 ("shi-fei","Shi e fei","No *Zhuangzi*, os juízos de «isto é assim» e «isto não é assim», cuja dependência da perspectiva o texto discute."),
 ("outras-mentes","Problema das outras mentes","Pergunta sobre como podemos saber o que outro ser sente ou pensa, se só temos acesso direto à nossa própria experiência.")],
r"""
- Você vê um cachorro abanando o rabo e diz que ele está contente. Alguém pergunta: como você sabe? Você não é cachorro. Responder «sei olhando para ele» é próximo da resposta final de Zhuangzi; responder «por analogia com o meu comportamento quando estou contente» é uma resposta clássica da epistemologia moderna.
- Aprender sem pensar (2.15): decorar fórmulas sem entender. Pensar sem aprender: opinar sobre medicina sem estudar nada de medicina.
""",
["Os ditos dos *Analectos* contam como filosofia pelo critério do método da unidade anterior? E o diálogo do *Zhuangzi*?",
 "Qual das leituras do diálogo dos peixes lhe parece mais convincente? Por quê?",
 "Que diferença faz, para a comparação com Sócrates, o fato de os *Analectos* serem uma coletânea de ditos e não um diálogo?"],
[("ref.confucio.analectos.sel","REQUIRED","INTRODUTORIA"),("ref.zhuangzi.cap2-17","REQUIRED","INTERMEDIARIA"),("ref.platao.apologia.integral","COMPLEMENTARY","INTRODUTORIA"),("ref.vannorden.retomar.integral","COMPLEMENTARY","INTERMEDIARIA")],
[("O que diz *Analectos* 2.15?","Aprender sem pensar leva à confusão; pensar sem aprender é perigoso."),
 ("Formule a objeção de Huizi no diálogo dos peixes.","Você não é peixe; como sabe que os peixes estão alegres?"),
 ("O que é *shu*?","Reciprocidade: não impor aos outros o que não se deseja para si (15.24)."),
 ("Por que é preciso cuidado ao atribuir os *Analectos* a Confúcio e o *Zhuangzi* a Zhuangzi?","São compilações posteriores ou obras de várias mãos; autoria e datação são debatidas.")],
[T(uid,1,"READING","Ler as passagens dos Analectos","Leitura de 2.15, 2.17, 12.2 e 15.24, em duas traduções se possível.","Ler um texto clássico chinês atento às escolhas de tradução.",
 "- Leia as quatro passagens. Se tiver acesso a duas traduções, compare-as.\n- No caderno, faça um resumo de leitura: o que cada passagem diz e qual termo foi mais difícil de traduzir.",
 50,["ref.confucio.analectos.sel"],"Resumo de leitura registrado.","Leitura atenta das passagens e de suas traduções.",["c03","c02"],RS("READING_SUMMARY")),
 T(uid,2,"READING","Ler o diálogo dos peixes e o capítulo 2","Leitura do diálogo do cap. 17 e de trechos do cap. 2 do *Zhuangzi*.","Conhecer um texto que argumenta por narrativa e ironia.",
 "- Leia o diálogo do cap. 17 inteiro e ao menos o início do cap. 2.\n- No caderno, reconstrua o diálogo dos peixes em lances: afirmação, objeção, contra-objeção, resposta final.\n- Registre como argumento.",
 80,["ref.zhuangzi.cap2-17"],"Reconstrução do diálogo em lances registrada no caderno.","Mapa da troca argumentativa entre Zhuangzi e Huizi.",["c03","c05"],RS("ARGUMENT")),
 T(uid,3,"COMPARISON","Comparar Analectos 2.17 e Apologia 21d","Comparação entre duas formulações sobre reconhecer o que não se sabe.","Comparar tradições sem tomar uma como medida da outra.",
 "- Compare *Analectos* 2.17 e *Apologia* 21d.\n- Indique uma semelhança e uma diferença que dependa do contexto de cada texto (formação moral num caso, exame público no outro).\n- Registre no caderno como comparação (200 a 400 palavras).",
 50,["ref.confucio.analectos.sel","ref.platao.apologia.integral"],"Comparação registrada com uma semelhança e uma diferença contextualizadas.","Comparação equilibrada entre duas tradições.",["c07"],RS("COMPARISON"),pre(uid,1,"Depende da leitura dos *Analectos*.")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação com questões objetivas e interpretação de texto.","Verificar a leitura dos textos chineses.","- Faça a avaliação depois das atividades.",40,[],"Avaliação da unidade enviada.","Evidência de leitura dos textos.",["c02","c03"],{"assessmentId":"asmt."+uid},pre(uid,2,"A avaliação pressupõe as leituras."))])
a02=A(uid,"Avaliação — China clássica",[
 SC(uid,1,"Na formulação apresentada na unidade, *Analectos* 2.15 diz que aprender sem pensar leva:",["Ao perigo","À confusão","À sabedoria","À riqueza"],"b","Aprender sem pensar leva à confusão; pensar sem aprender é perigoso.",["c03"]),
 SC(uid,2,"Qual afirmação sobre a autoria dos *Analectos* está de acordo com a unidade?",["Confúcio escreveu o livro de próprio punho","Reúne ditos atribuídos a Confúcio e discípulos, compilados depois; datação e autoridade são debatidas","Foi escrito por Zhuangzi","É uma tradução de um texto indiano"],"b","A compilação é posterior e debatida.",["c01","c02"]),
 SC(uid,3,"No diálogo dos peixes, qual é a objeção de Huizi?",["Os peixes não existem","Você não é peixe; como sabe que os peixes estão alegres?","Os peixes estão tristes","A ponte é perigosa"],"b","É a objeção que dá início à troca de argumentos.",["c03"],("INTERPRETATION",)),
 TF(uid,4,"A unidade apresenta uma única leitura correta do diálogo dos peixes.",False,"A unidade apresenta várias leituras debatidas.",["c03"],("INTERPRETATION",)),
 DQ(uid,5,"TEXT_INTERPRETATION","Reconstrua em lances o diálogo de Zhuangzi e Huizi sobre a alegria dos peixes e apresente duas leituras possíveis da resposta final de Zhuangzi.",
  ["Reconstrói a afirmação inicial, a objeção de Huizi, a contra-objeção e a resposta final.","Apresenta uma leitura (por exemplo, jogo com o sentido de «como»/«de onde»).","Apresenta outra leitura (por exemplo, conhecimento situado na experiência, ou ironia contra a exigência de prova).","Não trata nenhuma das leituras como a única correta sem justificar."],
  "rub.interpretacao","A resposta é avaliada pela fidelidade ao texto e pela clareza das leituras, não pela preferência por uma delas.",["c03","c09"],("INTERPRETATION","ARGUMENTATION"))],rubric="rub.interpretacao")
# ---------- u03
uid=MOD+".u03"
u03=U(MOD,3,"Índia: o fundamento de tudo e os meios de conhecimento",1,
["Situar as *Upaniṣads* e o *Nyāya-sūtra* e reconhecer os debates sobre sua datação.",
 "Interpretar o diálogo de Uddālaka e Śvetaketu (*Chāndogya* 6) como investigação sobre o fundamento.",
 "Explicar a noção de *pramāṇa* e os quatro meios de conhecimento do Nyāya."],
r"""
### Contexto e cuidados

O pensamento indiano antigo é muito vasto, e esta unidade apresenta apenas duas entradas. As *Upaniṣads* são textos do final do período védico, de datação debatida, compostos em sânscrito e transmitidos dentro da tradição religiosa védica; muitas têm forma de diálogo entre mestre e discípulo. O *Nyāya-sūtra*, atribuído pela tradição a Gautama (também chamado Akṣapāda), é o texto fundador da escola Nyāya, dedicada ao conhecimento e ao debate; sua datação também é discutida, com estimativas nos primeiros séculos da era comum.

As escolas indianas costumam ser chamadas de *darśana*, palavra que significa «visão» ou «ponto de vista» e que se usa hoje para traduzir «sistema filosófico». A tradição também conhecia o termo *ānvīkṣikī*, investigação por razões. Como na unidade anterior, os termos sânscritos não têm equivalente exato, e as traduções interpretam.

### Chāndogya Upaniṣad 6: aquilo que, conhecido, faz conhecer tudo

O sexto livro da *Chāndogya Upaniṣad* narra o retorno de Śvetaketu à casa do pai, Uddālaka Āruṇi, depois de doze anos de estudo. O jovem volta orgulhoso, e o pai lhe pergunta se ele aprendeu aquela instrução pela qual o não ouvido se torna ouvido e o não conhecido se torna conhecido. Śvetaketu não sabe do que se trata. O pai explica por analogias: conhecendo um único torrão de argila, conhecem-se todas as coisas feitas de argila, porque a modificação é apenas um nome, um apoio para a fala, e o que é real é a argila (6.1.4). A expressão «nome e forma» (*nāmarūpa*), que a tradição posterior tornou central, aparece um pouco adiante, em 6.3.

A partir daí, Uddālaka conduz o filho por uma série de exemplos: o sal dissolvido na água, que não se vê mas está presente em cada gota (6.13); a semente da figueira-de-bengala (*nyagrodha*), que partida não mostra nada e de cuja essência sutil cresce a árvore (6.12). A partir de 6.8.7, cada exemplo termina com um refrão que ficou célebre: aquilo é o real, aquilo é o si mesmo (*ātman*), **tu és aquilo** (*tat tvam asi*). A interpretação dessa fórmula é uma das grandes controvérsias da filosofia indiana: escolas posteriores do Vedānta a leram como identidade estrita entre o si mesmo e o fundamento de tudo (*brahman*), como identidade com diferença, ou como relação de dependência. Você não precisa decidir isso agora; importa ver a forma da investigação: uma pergunta pelo fundamento, respondida por analogias e exemplos que o discípulo examina.

### Nyāya: os meios de conhecimento válido

O *Nyāya-sūtra* começa enumerando os temas cujo conhecimento leva ao bem supremo, e logo depois apresenta os **meios de conhecimento válido** (*pramāṇa*), que define nos sūtras seguintes (1.1.3–1.1.7): **percepção** (*pratyakṣa*), **inferência** (*anumāna*), **comparação** ou analogia (*upamāna*) e **testemunho** confiável (*śabda*). A pergunta de fundo é: como sabemos o que sabemos, e quais fontes de crença são confiáveis? É uma pergunta epistemológica no sentido do módulo 2, formulada numa tradição que desenvolveu também uma teoria detalhada da inferência e das regras do debate (o *vāda*, discussão orientada para a verdade, distinto da disputa para vencer).

### Por que estas leituras aqui

As duas leituras mostram dois modos de fazer filosofia que você já encontrou na tradição grega: o diálogo que leva o discípulo a uma compreensão nova (como em Platão) e a análise sistemática das fontes de conhecimento e do debate (que na Grécia aparece, por exemplo, na lógica e na dialética de Aristóteles). Isso não as torna «iguais» aos gregos; elas têm problemas, conceitos e contextos próprios, que serão estudados com mais vagar na Filosofia Antiga e na Epistemologia.
""",
[("darsana","Darśana","«Visão» ou «ponto de vista»; termo usado para as escolas do pensamento indiano e, hoje, para traduzir «sistema filosófico»."),
 ("tat-tvam-asi","Tat tvam asi","«Tu és aquilo»: fórmula da *Chāndogya Upaniṣad* 6; sua interpretação (identidade, identidade com diferença, dependência) é debatida pelas escolas do Vedānta."),
 ("pramana","Pramāṇa","Meio de conhecimento válido; no Nyāya, percepção, inferência, comparação e testemunho."),
 ("vada","Vāda","Debate orientado para a verdade, distinto das formas de disputa voltadas a vencer o adversário.")],
r"""
- **Testemunho como fonte**: você sabe que o Japão existe sem nunca ter ido lá. Para o Nyāya, o testemunho de uma fonte confiável é um meio próprio de conhecimento, e não apenas uma inferência disfarçada; essa tese é debatida também na epistemologia contemporânea.
- **Analogia da argila**: um ourives que entende o ouro entende algo comum a anéis, colares e brincos, que diferem só no nome que recebem. A analogia ilumina a pergunta de Uddālaka sem resolvê-la.
""",
["A analogia da argila convence? O que ela pressupõe sobre a diferença entre o nome de uma coisa e «o real»?",
 "O testemunho deve contar como fonte de conhecimento independente? Dê um exemplo a favor e um contra.",
 "Que semelhanças e diferenças você vê entre o diálogo de Uddālaka e Śvetaketu e os diálogos de Platão?"],
[("ref.upanisad.chandogya.6","REQUIRED","INTERMEDIARIA"),("ref.nyaya.sutra.1-1","REQUIRED","INTERMEDIARIA"),("ref.vannorden.retomar.integral","COMPLEMENTARY","INTERMEDIARIA")],
[("Que pergunta Uddālaka faz a Śvetaketu no início de *Chāndogya* 6?","Se aprendeu a instrução pela qual o não ouvido se torna ouvido e o não conhecido se torna conhecido."),
 ("Quais são os quatro *pramāṇa* do Nyāya?","Percepção, inferência, comparação (analogia) e testemunho."),
 ("Por que a fórmula *tat tvam asi* é controversa?","As escolas do Vedānta a interpretam de modos diferentes: identidade estrita, identidade com diferença ou dependência.")],
[T(uid,1,"READING","Ler Chāndogya Upaniṣad 6","Leitura do Livro 6 (6.1–6.16).","Ler um diálogo filosófico indiano antigo, atento às analogias.",
 "- Leia o Livro 6. Se o tempo for curto, leia 6.1, 6.8, 6.12 e 6.13.\n- No caderno, faça um resumo de leitura: a pergunta inicial, três analogias usadas por Uddālaka e a fórmula final.",
 90,["ref.upanisad.chandogya.6"],"Resumo de leitura registrado com os três elementos.","Reconstrução do percurso do diálogo.",["c03","c02"],RS("READING_SUMMARY")),
 T(uid,2,"READING","Ler o início do Nyāya-sūtra","Leitura de 1.1.1–1.1.7.","Conhecer a formulação clássica dos meios de conhecimento no Nyāya.",
 "- Leia os sūtras 1.1.1–1.1.7 numa tradução com comentário, se possível.\n- No caderno, faça uma nota com cada *pramāṇa*, sua definição e um exemplo seu.",
 50,["ref.nyaya.sutra.1-1"],"Nota com os quatro *pramāṇa*, definições e exemplos.","Compreensão dos meios de conhecimento do Nyāya.",["c03","c09"],RS("NOTE")),
 T(uid,3,"REFLECTION","Examinar o testemunho como fonte","Reflexão sobre o testemunho.","Aplicar uma tese de outra tradição a um problema atual.",
 "- Escolha três coisas que você sabe só por testemunho.\n- Para cada uma, diga o que torna a fonte confiável.\n- Registre no caderno como reflexão: o testemunho é um meio de conhecimento próprio ou depende sempre de inferência? (200 a 300 palavras).",
 40,["ref.nyaya.sutra.1-1"],"Reflexão registrada com os três casos e a posição justificada.","Primeira discussão epistemológica comparada do estudante.",["c09","c07"],RS("REFLECTION"),pre(uid,2,"Depende da leitura do Nyāya-sūtra.")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação com questões objetivas e interpretação de texto.","Verificar a leitura dos textos indianos.","- Faça a avaliação depois das atividades.",40,[],"Avaliação da unidade enviada.","Evidência de leitura dos textos.",["c02","c03"],{"assessmentId":"asmt."+uid},pre(uid,1,"A avaliação pressupõe as leituras."))])
a03=A(uid,"Avaliação — Índia",[
 MC(uid,1,"Quais destes são *pramāṇa* (meios de conhecimento válido) no *Nyāya-sūtra*? (marque todas as corretas)",["Percepção","Inferência","Testemunho","Revelação em sonho"],["a","b","c"],"Os quatro *pramāṇa* são percepção, inferência, comparação e testemunho.",["c09"]),
 SC(uid,2,"Na analogia da argila (*Chāndogya* 6.1.4), o que distingue as coisas feitas de argila umas das outras?",["Sua substância","A modificação, que é só um nome, um apoio para a fala","Seu peso","Sua cor"],"b","A modificação é apenas um nome; o que é real é a argila (6.1.4).",["c03"],("INTERPRETATION",)),
 TF(uid,3,"A interpretação da fórmula *tat tvam asi* é objeto de controvérsia entre escolas do Vedānta.",True,"Há leituras de identidade estrita, de identidade com diferença e de dependência.",["c02"]),
 SC(uid,4,"*Darśana*, termo usado para as escolas do pensamento indiano, significa literalmente:",["Livro","Visão ou ponto de vista","Templo","Lei"],"b","Daí seu uso, hoje, para «sistema filosófico».",["c02"]),
 DQ(uid,5,"TEXT_INTERPRETATION","Explique a pergunta inicial de Uddālaka em *Chāndogya Upaniṣad* 6 e mostre como uma das analogias (argila, sal ou semente) procura respondê-la. Indique o localizador.",
  ["Formula a pergunta: o que, conhecido, faz conhecer tudo.","Expõe uma analogia com fidelidade ao texto.","Explica como a analogia responde à pergunta (o real comum por trás das diferenças).","Indica o localizador (por exemplo, 6.1.4, 6.12 ou 6.13)."],
  "rub.interpretacao","A resposta é avaliada pela leitura do texto; não se pede adesão a nenhuma doutrina religiosa ou metafísica.",["c03"],("INTERPRETATION",))],rubric="rub.interpretacao")
# ---------- u04
uid=MOD+".u04"
u04=U(MOD,4,"África: etnofilosofia, filosofia da sagacidade e crítica",1,
["Explicar o que se chamou de etnofilosofia e a crítica de Paulin Hountondji a ela.",
 "Explicar o projeto da filosofia da sagacidade de Henry Odera Oruka e a distinção entre sábios populares e sábios filósofos.",
 "Usar o debate africano para reexaminar os critérios de filosofia da primeira unidade do módulo."],
r"""
### Um debate dentro de uma tradição

A pergunta «existe filosofia africana?» foi intensamente discutida no século XX, e o mais interessante é que a discussão aconteceu sobretudo entre filósofos africanos, que discordavam entre si sobre o que deveria contar como filosofia. Esta unidade apresenta duas posições desse debate.

### Etnofilosofia

Em 1945, o missionário franciscano belga Placide Tempels, que atuava no então Congo Belga, publicou *La philosophie bantoue* (*A filosofia banto*), em tradução francesa do original neerlandês, cujos capítulos tinham saído antes em revistas. O livro pretendia expor a visão de mundo dos povos banto como uma «filosofia» implícita, centrada na noção de força vital, e se dirigia sobretudo a missionários e administradores europeus: conhecer essa «filosofia» seria condição para a obra missionária e para a chamada missão civilizadora. Esse contexto colonial é parte do que os críticos posteriores discutiram. Obras desse tipo, que atribuem a um povo inteiro um sistema de pensamento coletivo, reconstruído pelo pesquisador a partir de línguas, costumes, provérbios e crenças, receberam depois o nome de **etnofilosofia**. Para muitos leitores, elas tinham um mérito: recusavam a ideia colonial de que os africanos não pensavam. Mas também levantavam problemas.

### A crítica de Hountondji

O filósofo beninense Paulin Hountondji fez a crítica mais conhecida em ensaios publicados a partir do início dos anos 1970, reunidos no livro *Sur la «philosophie africaine»* (1976). Seus argumentos principais podem ser reconstruídos assim:

- A etnofilosofia trata a filosofia como uma visão de mundo coletiva, implícita e unânime. Mas filosofia, para Hountondji, é um **discurso explícito**, produzido por autores identificáveis, que discutem entre si e podem discordar.
- A etnofilosofia mistura os métodos da antropologia com os da filosofia e produz uma disciplina híbrida, sem estatuto teórico claro.
- Ela responde, no fundo, a um público europeu: quer provar que os africanos «também têm» filosofia, e esse papel polêmico compromete seu valor.
- A filosofia africana, para ele, é um conjunto de textos: os textos escritos por africanos e descritos como filosóficos pelos próprios autores, qualquer que seja o tema. O critério tem duas partes, a autoria e a autodescrição, e por isso exclui o «pensamento coletivo» reconstruído por um pesquisador.

A crítica foi acusada, por sua vez, de adotar um critério europeu de filosofia (escrita, acadêmica) e de desvalorizar o pensamento oral. Hountondji respondeu e matizou sua posição em trabalhos posteriores, e o debate continua.

### A filosofia da sagacidade de Odera Oruka

O filósofo queniano Henry Odera Oruka propôs um caminho diferente. Num trabalho apresentado em 1978 (publicado em 1981), ele distinguiu quatro correntes na filosofia africana: a etnofilosofia, a filosofia nacionalista-ideológica, a filosofia profissional e a **filosofia da sagacidade**; por volta de 1990, acrescentou outras duas, a hermenêutica e a artística ou literária. A filosofia da sagacidade é o seu projeto: entrevistar sábios de comunidades rurais, muitas vezes sem escolaridade formal, para mostrar que entre eles havia pensamento crítico individual. As pesquisas começaram em meados dos anos 1970 na Universidade de Nairóbi; o livro de 1990 expõe o projeto e reúne entrevistas e críticas.

Oruka distingue o **sábio popular**, que conhece e transmite com habilidade as crenças e a sabedoria aceitas da comunidade, do **sábio filósofo**, que examina criticamente essas crenças e as julga pela razão, e não só pelo costume ou pelo consenso. O argumento tem um alvo duplo: contra a etnofilosofia, mostra que o pensamento africano tradicional não é só coletivo e unânime; contra a exigência de escrita, mostra que o pensamento crítico pode existir na oralidade. Lembre-se de que Sócrates também não escreveu nada.

O projeto também recebeu críticas: a seleção dos sábios e a condução das entrevistas pelo pesquisador influenciam o que aparece como «crítico», e a distinção entre os dois tipos de sábio pode não ser tão nítida.

### Voltando aos critérios

O debate africano reencontra a discussão da primeira unidade: o critério do método (exame crítico, razões, discordância) aparece tanto em Hountondji quanto em Oruka, mas os dois o aplicam de modos diferentes. Isso mostra que a pergunta «o que é filosofia?» não opõe simplesmente «a Europa» e «os outros»; ela atravessa cada tradição.
""",
[("etnofilosofia","Etnofilosofia","Tentativa de expor a visão de mundo coletiva de um povo como uma filosofia implícita; nome dado, sobretudo por seus críticos, a obras como a de Tempels."),
 ("filosofia-sagacidade","Filosofia da sagacidade","Projeto de Odera Oruka de identificar, por entrevistas, pensamento crítico individual entre sábios de comunidades tradicionais."),
 ("sabio-filosofo","Sábio popular e sábio filósofo","Distinção de Oruka: o primeiro transmite a sabedoria aceita; o segundo a examina criticamente pela razão.")],
r"""
- Um provérbio iorubá ou um ditado do sertão expressa uma sabedoria coletiva. Para a etnofilosofia, isso poderia ser matéria de uma filosofia do povo; para Hountondji, é matéria de estudo antropológico até que alguém o discuta explicitamente; para Oruka, interessa saber se algum sábio o examina e o critica.
- Uma pessoa idosa da sua família que, sem estudo formal, questiona uma crença tradicional com boas razões seria, nos termos de Oruka, uma sábia filósofa.
""",
["A exigência de discurso explícito e autoral, feita por Hountondji, é um critério universal ou um critério europeu? Argumente.",
 "A entrevista é um bom método para encontrar pensamento filosófico? Que vieses ela pode introduzir?",
 "Que relação você vê entre a filosofia da sagacidade e o Sócrates que não escreveu?"],
[("ref.hountondji.filosofia-africana.cap1","REQUIRED","INTERMEDIARIA"),("ref.oruka.sagacidade.exposicao","REQUIRED","INTERMEDIARIA"),("ref.tempels.filosofia-banto.integral","COMPLEMENTARY","INTERMEDIARIA"),("ref.vannorden.retomar.integral","COMPLEMENTARY","INTERMEDIARIA")],
[("O que é etnofilosofia?","Exposição da visão de mundo coletiva de um povo como filosofia implícita (ex.: Tempels, 1945, obra de um missionário dirigida a europeus)."),
 ("Qual é a principal objeção de Hountondji à etnofilosofia, e como ele define filosofia africana?","Filosofia é discurso explícito de autores que discutem; a etnofilosofia mistura antropologia e filosofia e supõe unanimidade. Filosofia africana: textos escritos por africanos e descritos como filosóficos pelos próprios autores."),
 ("Qual a diferença entre sábio popular e sábio filósofo em Oruka?","O popular transmite a sabedoria aceita; o filósofo a examina criticamente pela razão.")],
[T(uid,1,"READING","Ler Hountondji","Leitura do cap. 1 de *Sur la «philosophie africaine»* (ou da tradução inglesa).","Ler diretamente a crítica mais conhecida à etnofilosofia.",
 "- Leia o capítulo 1 (a leitura integral é recomendada).\n- No caderno, faça um resumo de leitura com a definição de etnofilosofia que o autor critica e as razões da crítica, com localizadores.",
 100,["ref.hountondji.filosofia-africana.cap1"],"Resumo de leitura registrado com definição e razões.","Reconstrução da crítica de Hountondji.",["c03","c02"],RS("READING_SUMMARY")),
 T(uid,2,"READING","Ler a exposição de Odera Oruka","Leitura da exposição do projeto da filosofia da sagacidade.","Conhecer o projeto de Oruka nas palavras do próprio autor.",
 "- Leia os capítulos de Oruka que abrem o livro (Parte I, caps. 1–3) e ao menos uma das entrevistas com sábios filósofos (Parte II, cap. 7).\n- No caderno, faça uma nota com: as quatro correntes da filosofia africana que o autor distingue (e as duas acrescentadas por volta de 1990, se o texto lido as trouxer), a distinção entre sábio popular e sábio filósofo e um trecho da entrevista que ilustre a distinção (com localizador).",
 100,["ref.oruka.sagacidade.exposicao"],"Nota registrada com os três elementos.","Compreensão do projeto e de seu método.",["c03","c02"],RS("NOTE")),
 T(uid,3,"COMPARISON","Comparar Hountondji e Oruka","Comparação entre as duas posições.","Comparar duas posições de uma mesma tradição sobre o que conta como filosofia.",
 "- Compare as duas posições: que critério de filosofia cada uma usa, o que cada uma critica na etnofilosofia e onde discordam.\n- Diga qual das duas responde melhor à objeção de que a escrita não é condição da filosofia, e por quê.\n- Registre no caderno como comparação (300 a 500 palavras).",
 50,["ref.hountondji.filosofia-africana.cap1","ref.oruka.sagacidade.exposicao"],"Comparação registrada cobrindo critérios, críticas e divergências.","Comparação fundamentada entre duas posições.",["c07","c13"],RS("COMPARISON"),pre(uid,2,"Depende das duas leituras.")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação com questões objetivas e construção de argumento.","Verificar a compreensão do debate africano e a capacidade de argumentar sobre ele.","- Faça a avaliação depois das atividades.",40,[],"Avaliação da unidade enviada.","Evidência de compreensão do debate.",["c02","c05"],{"assessmentId":"asmt."+uid},pre(uid,3,"A avaliação pressupõe a comparação."))])
a04=A(uid,"Avaliação — África",[
 SC(uid,1,"Para Hountondji, a filosofia é:",["A visão de mundo coletiva e implícita de um povo","Um discurso explícito, produzido por autores identificáveis que discutem entre si","Um conjunto de provérbios","A religião tradicional"],"b","É o ponto central da crítica à etnofilosofia. Daí a sua definição de filosofia africana: os textos escritos por africanos e descritos como filosóficos pelos próprios autores.",["c03"],("INTERPRETATION",)),
 {**SC(uid,2,"Associe cada autor à posição correspondente.",[],"a","",["c02"]),"type":"MATCHING",
  "options":[{"id":"a1","text":"Placide Tempels"},{"id":"a2","text":"Paulin Hountondji"},{"id":"a3","text":"Henry Odera Oruka"},
             {"id":"p1","text":"Expôs a «filosofia banto» como visão de mundo coletiva (1945)"},{"id":"p2","text":"Criticou a etnofilosofia como disciplina híbrida (ensaios desde o início dos anos 1970; livro de 1976)"},{"id":"p3","text":"Propôs a filosofia da sagacidade a partir de entrevistas com sábios (pesquisas desde os anos 1970; livro de 1990)"}],
  "answerKey":{"a1":"p1","a2":"p2","a3":"p3"},"explanationMarkdown":"Tempels é o exemplo clássico de etnofilosofia; Hountondji, seu crítico; Oruka, o autor do projeto da sagacidade."},
 SC(uid,3,"Na distinção de Oruka, o sábio filósofo:",["Transmite fielmente as crenças da comunidade","Examina criticamente as crenças aceitas e as julga pela razão","Escreve livros acadêmicos","Rejeita toda tradição"],"b","O sábio popular transmite; o sábio filósofo examina e julga.",["c04"]),
 TF(uid,4,"Segundo a unidade, o debate sobre a existência de filosofia africana aconteceu sobretudo entre filósofos africanos que discordavam entre si.",True,"É o ponto de partida da unidade: o debate atravessa a própria tradição.",["c02"]),
 DQ(uid,5,"ARGUMENT_CONSTRUCTION","Construa um argumento sobre a questão: a escrita é condição necessária para haver filosofia? Use ao menos um dos autores da unidade (Hountondji ou Oruka), indicando o texto, apresente a objeção mais forte à sua posição e responda a ela.",
  ["Enuncia a posição com clareza (sim, não ou sim com qualificações).","Usa ao menos um dos autores com fidelidade.","Apresenta premissas explícitas.","Apresenta e responde a uma objeção relevante."],
  "rub.argumento","Qualquer posição pode obter o nível máximo; avalia-se o raciocínio.",["c05","c12","c13"],("ARGUMENTATION","CRITICAL_ANALYSIS","INTELLECTUAL_PRODUCTION"))],rubric="rub.argumento")
dump('disciplines/F01/modules/m04.json',M("f01",4,"Filosofia em diferentes culturas: o debate sobre as origens","A pergunta sobre onde e como a filosofia começa, os critérios em disputa e três tradições lidas em fontes primárias: China clássica, Índia e o debate africano do século XX.",[u01,u02,u03,u04]))
import json
json.dump([a01,a02,a03,a04],open('/home/user/gen/asm_m04.json','w'),ensure_ascii=False)
