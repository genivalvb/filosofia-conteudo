import helpers  # F03 aprovada pela banca (R1, R2 e conferência, 2026-12-21)
from helpers import *
import json
MOD="f03.m02"
INT="Responda primeiro às questões objetivas. Na questão discursiva, escreva sem consultar os pontos esperados; eles aparecem depois do envio, com a rubrica, para a sua autoavaliação."
# ---------- u01
uid=MOD+".u01"
u01=U(MOD,1,"Falsafa e kalām; al-Fārābī e a cidade virtuosa",2,
["Situar a filosofia no mundo islâmico: o movimento de tradução, a falsafa e o kalām.",
 "Explicar a analogia entre a cidade virtuosa e o corpo saudável em al-Fārābī.",
 "Distinguir a cidade virtuosa das cidades opostas e compará-la com a *República* de Platão."],
r"""
### Periodização e contexto

Os séculos estudados neste módulo (IX a XII) não são, para a história do mundo islâmico, uma «Idade Média»: correspondem ao califado abássida, com centro em Bagdá, e aos reinos de al-Andalus, períodos de grande produção científica e filosófica. Entre os séculos VIII e X, um **movimento de tradução** verteu para o árabe, muitas vezes via siríaco, obras de Aristóteles, Platão (em parte), Galeno, Euclides e dos neoplatônicos. Os tradutores eram muitas vezes cristãos.

Dois tipos de reflexão conviviam e disputavam:

- o **kalām**, teologia racional que defendia teses religiosas com argumentos; suas escolas principais foram os **muʿtazilitas**, que davam grande peso à razão e à justiça divina, e os **ashʿaritas**, que sustentavam, entre outras teses, que só Deus é causa verdadeira;
- a **falsafa**, filosofia de matriz grega, praticada por autores como al-Kindī, al-Fārābī, Ibn Sīnā e Ibn Rushd.

### al-Fārābī

**Abū Naṣr al-Fārābī** (c. 870–950), chamado pela tradição de «Segundo Mestre» (depois de Aristóteles), escreveu sobre lógica, música, metafísica e política. Nas *Opiniões dos habitantes da cidade virtuosa*, os capítulos finais tratam da comunidade política.

### A cidade virtuosa

Os seres humanos precisam associar-se para obter o que necessitam e para alcançar a **felicidade** (saʿāda). A **cidade virtuosa** é aquela em que as pessoas cooperam para alcançá-la. Ela é como um corpo saudável, em que os órgãos cooperam sob o coração; o primeiro governante corresponde ao coração e deve ter as melhores qualidades de inteligência e caráter, ligando-se ao intelecto agente. As leituras divergem sobre quanto al-Fārābī identifica esse governante ao filósofo e ao profeta.

### Cidades opostas

Às virtuosas se opõem as cidades **ignorantes**, que não conhecem a felicidade e buscam riqueza, prazer ou honra; as **perversas**, que a conhecem mas agem como as ignorantes; as **transformadas** (*mubaddila*), que já tiveram opiniões e ações virtuosas e as trocaram; e as **extraviadas**, que têm uma imagem falsa dela. A semelhança com a *República* de Platão é evidente e reconhecida pelo próprio contexto da obra, mas al-Fārābī trabalha num quadro cosmológico neoplatônico e aristotélico próprio.
""",
[("falsafa","Falsafa","Filosofia de matriz grega no mundo islâmico."),
 ("kalam","Kalām","Teologia racional islâmica; escolas muʿtazilita e ashʿarita."),
 ("cidade-virtuosa","Cidade virtuosa","Comunidade cujos membros cooperam para alcançar a felicidade (al-Fārābī)."),
 ("cidades-opostas","Cidades opostas","Ignorantes, perversas, transformadas e extraviadas, segundo al-Fārābī.")],
r"""
- O corpo saudável: cada órgão tem uma função e depende do coração. A analogia lembra a cidade de Platão e o corpo político de autores posteriores.
- Uma cidade que busca só riqueza ou só prazer seria, para al-Fārābī, uma cidade ignorante, mesmo que próspera.
""",
["A analogia entre cidade e corpo é um argumento ou uma imagem?",
 "Que diferença há entre a cidade perversa e a extraviada?",
 "Por que a tradução de textos gregos foi tão importante para a filosofia no mundo islâmico?"],
[("ref.farabi.cidade.15-18","REQUIRED","INTERMEDIARIA"),("ref.platao.republica.4","COMPLEMENTARY","INTERMEDIARIA"),("ref.adamson.islamico.integral","COMPLEMENTARY","INTRODUTORIA")],
[("O que é o kalām?","A teologia racional islâmica, com escolas como a muʿtazilita e a ashʿarita."),
 ("Por que al-Fārābī é chamado de «Segundo Mestre»?","Por ser considerado o maior lógico e filósofo depois de Aristóteles."),
 ("A que corresponde o primeiro governante na analogia do corpo?","Ao coração."),
 ("Quais são as cidades opostas à virtuosa?","Ignorantes, perversas, transformadas e extraviadas.")],
[T(uid,1,"READING","Ler a Cidade virtuosa, capítulos políticos","Leitura dos capítulos sobre a comunidade política.","Conhecer o texto na fonte.",
 "- Leia os capítulos finais da obra, sobre a associação humana e as cidades.\n- No caderno, faça um resumo de leitura com a analogia do corpo e os tipos de cidade.",
 70,["ref.farabi.cidade.15-18"],"Resumo de leitura registrado.","Conhecimento do texto.",["c03","c01"],RS("READING_SUMMARY")),
 T(uid,2,"RESEARCH","Pesquisar o movimento de tradução","Leitura secundária sobre o contexto.","Situar a falsafa e o kalām.",
 "- No livro de Adamson, localize os capítulos sobre o movimento de tradução e sobre al-Fārābī e resuma em meia página o contexto.\n- Indique o que é dado histórico e o que é interpretação do autor.\n- Registre no caderno como nota.",
 50,["ref.adamson.islamico.integral"],"Pesquisa registrada.","Uso crítico de fonte secundária.",["c01","c02"],RS("NOTE"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,3,"COMPARISON","Comparar al-Fārābī e Platão","Comparação entre a cidade virtuosa e a República.","Reconhecer a recepção de Platão.",
 "- Compare a cidade virtuosa com a cidade justa da *República* (F02): o papel do governante, a analogia com a alma ou o corpo e o fim da cidade.\n- Registre no caderno como comparação.",
 45,["ref.farabi.cidade.15-18","ref.platao.republica.4"],"Comparação registrada.","Comparação entre tradições.",["c07","c08"],RS("COMPARISON"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação objetiva.","Verificar a compreensão.","- Faça a avaliação depois das atividades.",25,[],"Avaliação da unidade enviada.","Evidência de compreensão.",["c03"],{"assessmentId":"asmt."+uid},pre(uid,3,"A avaliação pressupõe a comparação."))])
a01=A(uid,"Avaliação — Falsafa, kalām e al-Fārābī",[
 SC(uid,1,"O movimento de tradução abássida verteu para o árabe principalmente:",["Tratados jurídicos romanos em latim","Obras gregas de filosofia e ciência, muitas vezes via siríaco","Textos chineses","Sobretudo a poesia e a retórica gregas"],"b","Séculos VIII–X.",["c01"],("KNOWLEDGE",)),
 {**SC(uid,2,"Associe cada termo à sua descrição.",[],"a","",["c02"]),"type":"MATCHING",
  "options":[{"id":"t1","text":"Falsafa"},{"id":"t2","text":"Kalām"},{"id":"t3","text":"Ashʿaritas"},{"id":"d1","text":"Filosofia de matriz grega"},{"id":"d2","text":"Teologia racional"},{"id":"d3","text":"Escola que atribui só a Deus a causalidade verdadeira"}],
  "answerKey":{"t1":"d1","t2":"d2","t3":"d3"},"explanationMarkdown":"Contexto do módulo.","dimensions":["KNOWLEDGE"]},
 SC(uid,3,"Na analogia de al-Fārābī, a cidade virtuosa é como:",["Um navio sem piloto","Um corpo saudável cujos órgãos cooperam sob o coração","Uma caverna","Um mercado livre"],"b","Analogia central.",["c03"],("INTERPRETATION",)),
 SC(uid,4,"A cidade que conhece a felicidade, mas age como as ignorantes, é a:",["Virtuosa","Perversa","Extraviada","Necessária"],"b","Tipologia das cidades opostas.",["c03"],("INTERPRETATION",)),
 SC(uid,5,"Uma diferença entre al-Fārābī e a *República* de Platão é que al-Fārābī:",["Recusa a ideia de um governante excelente","Insere a cidade num quadro cosmológico neoplatônico e aristotélico, com o intelecto agente","Não fala de felicidade","Defende a democracia ateniense"],"b","Recepção com transformação.",["c07"],("CRITICAL_ANALYSIS",))],kind="OBJECTIVE",instr=OBJ)
# ---------- u02
uid=MOD+".u02"
u02=U(MOD,2,"Lógica e gramática: o debate de Bagdá",2,
["Situar o debate de 932 entre o lógico Abū Bishr Mattā e o gramático al-Sīrāfī.",
 "Reconstruir os argumentos de cada lado sobre a universalidade da lógica.",
 "Relacionar o debate com a lógica aristotélica estudada em F07.",
 "Distinguir concepção e assentimento e situar a contribuição de Ibn Sīnā à lógica."],
r"""
### O debate

Em 932, na corte do vizir Ibn al-Furāt, em Bagdá, o lógico **Abū Bishr Mattā ibn Yūnus** (m. 940), cristão nestoriano e tradutor de Aristóteles, debateu com o gramático **Abū Saʿīd al-Sīrāfī** (m. 979). O relato que temos está no *Livro do deleite e da convivência* de **al-Tawḥīdī** (oitava noite), escrito décadas depois, e favorece claramente al-Sīrāfī; até que ponto reproduz as falas reais é discutido.

### Mattā: a lógica como balança

Para Mattā, a lógica é um instrumento que permite distinguir o discurso correto do incorreto e o argumento válido do inválido, como uma balança distingue o mais pesado do mais leve. Ela trata dos **significados**, que são os mesmos para todos os povos, e não das palavras de uma língua.

### al-Sīrāfī: lógica é gramática grega

al-Sīrāfī responde que não há significados separados da língua em que se exprimem; a lógica de Aristóteles foi formulada em grego e é, no fundo, uma gramática do grego. Quem quer raciocinar bem em árabe deve conhecer a gramática árabe. Para mostrar que Mattā não domina a língua em que pretende ensinar lógica, pergunta-lhe pelos usos da partícula «wa» («e»), que Mattā não sabe explicar. A balança, diz ainda, informa o peso, mas não diz o que é a coisa pesada.

### Depois do debate

al-Fārābī (u01), na *Enumeração das ciências*, propõe uma divisão de tarefas que os historiadores costumam ler como resposta ao debate: a gramática dá as regras das expressões de uma língua; a lógica, as regras dos inteligíveis, comuns a todas as línguas. A questão de se há pensamento independente da língua, e se a lógica é universal, reaparece na filosofia contemporânea.

### Por que importa

O debate é um dos documentos mais ricos sobre a recepção da lógica grega fora da Grécia.

### A lógica em língua árabe

A lógica não ficou no debate: tornou-se disciplina central em árabe. Três ideias ajudam a situá-la:

- os lógicos distinguem a **concepção** (*taṣawwur*), apreender o que algo é, do **assentimento** (*taṣdīq*), julgar que algo é o caso; a definição serve à primeira e o silogismo (no grau mais alto, a demonstração) ao segundo;
- Ibn Sīnā (u03) descreve o objeto da lógica como os **inteligíveis segundos**: conceitos de conceitos, como «gênero» ou «predicado», na medida em que levam do conhecido ao desconhecido;
- Ibn Sīnā desenvolve a **silogística modal** (necessário, possível) e a **hipotética** (com premissas condicionais e disjuntivas) para além do que recebeu de Aristóteles; a sua lógica tornou-se o ponto de partida da tradição árabe posterior.

Compare com o que F07 ensinou sobre silogismo e lógica proposicional, sem supor equivalência exata.
""",
[("debate-bagda","Debate de Bagdá (932)","Discussão entre Mattā e al-Sīrāfī sobre a lógica e a gramática."),
 ("logica-balanca","Lógica como balança","Imagem de Mattā para a lógica como instrumento de distinguir o correto do incorreto."),
 ("concepcao-assentimento","Concepção e assentimento","Apreender o que algo é (taṣawwur) e julgar que algo é o caso (taṣdīq)."),
 ("inteligiveis-segundos","Inteligíveis segundos","Conceitos de conceitos, objeto da lógica segundo Ibn Sīnā."),
 ("significado-lingua","Significado e língua","Questão de se os significados existem independentemente da língua em que se exprimem.")],
r"""
- Traduzir um silogismo do grego para o árabe ou para o português: a validade se mantém? A pergunta resume a disputa.
- Os usos do «e» em português: «João e Maria se casaram» (com quem?) e «João e Maria são altos». A mesma partícula tem funções diferentes, o que dá força à objeção de al-Sīrāfī.
""",
["A validade de um argumento depende da língua em que ele é formulado?",
 "A imagem da balança é adequada para a lógica?",
 "Um relato que favorece um dos lados pode ser usado como fonte sobre o debate?"],
[("ref.tawhidi.imta.8","REQUIRED","INTERMEDIARIA"),("ref.farabi.ihsa.2","COMPLEMENTARY","INTERMEDIARIA"),("ref.aristoteles.analiticos.a1","COMPLEMENTARY","INTERMEDIARIA"),("ref.adamson.islamico.integral","COMPLEMENTARY","INTRODUTORIA")],
[("Quem debateu em Bagdá em 932?","O lógico Abū Bishr Mattā e o gramático al-Sīrāfī."),
 ("Que imagem Mattā usa para a lógica?","A de uma balança."),
 ("O que distingue concepção de assentimento?","Conceber é apreender o que algo é; assentir é julgar que algo é o caso."),
 ("Qual é a tese central de al-Sīrāfī?","Que a lógica de Aristóteles é, no fundo, uma gramática do grego."),
 ("Que divisão de tarefas al-Fārābī propõe entre gramática e lógica?","A gramática dá regras das expressões de uma língua; a lógica, dos inteligíveis comuns a todas.")],
[T(uid,1,"READING","Ler o relato do debate (oitava noite)","Leitura do debate em al-Tawḥīdī.","Conhecer a fonte.",
 "- Leia o relato do debate numa tradução.\n- No caderno, faça um resumo de leitura com os argumentos de cada lado.",
 60,["ref.tawhidi.imta.8"],"Resumo de leitura registrado.","Conhecimento do texto.",["c03","c01"],RS("READING_SUMMARY")),
 T(uid,2,"DEBATE","Defender cada lado do debate","Debate escrito.","Exercitar a caridade intelectual.",
 "- Escreva o melhor argumento que conseguir para Mattā e o melhor para al-Sīrāfī, cada um com uma objeção ao outro.\n- Diga qual lhe parece mais forte e por quê.\n- Registre no caderno como discordância.",
 50,["ref.tawhidi.imta.8"],"Debate registrado.","Exame de posições rivais.",["c13","c12"],RS("DISAGREEMENT"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,3,"LOGIC_EXERCISE","Testar a validade em várias línguas","Exercício sobre forma lógica e língua.","Relacionar o debate com a lógica de F07.",
 "- Escolha um silogismo de F07 e formule-o em português, em linguagem simbólica e, se souber, em outra língua.\n- Diga o que muda e o que permanece, e se isso favorece Mattā ou al-Sīrāfī.\n- Registre no caderno como argumento.",
 45,["ref.aristoteles.analiticos.a1"],"Exercício registrado.","Aplicação da lógica a um debate histórico.",["c05","c07"],RS("ARGUMENT"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação mista com interpretação de texto.","Verificar a interpretação.","- Faça a avaliação depois das atividades.",55,[],"Avaliação da unidade enviada.","Evidência de interpretação.",["c03","c05"],{"assessmentId":"asmt."+uid},pre(uid,2,"A avaliação pressupõe o debate."))])
a02=A(uid,"Avaliação — O debate de Bagdá",[
 SC(uid,1,"O relato do debate de 932 que conhecemos:",["Foi escrito por Mattā","Está em al-Tawḥīdī, escrito décadas depois, e favorece al-Sīrāfī","É uma ata oficial, sem autor nem perspectiva","Foi escrito por Aristóteles"],"b","Fonte com perspectiva própria.",["c01","c03"],("KNOWLEDGE",)),
 SC(uid,2,"Para Mattā, a lógica trata:",["Das palavras do grego","Dos significados comuns a todos os povos","Da gramática árabe","Da retórica política"],"b","A lógica como balança dos significados.",["c03"],("INTERPRETATION",)),
 SC(uid,3,"A pergunta de al-Sīrāfī sobre a partícula «wa» pretende mostrar que:",["Mattā não sabe árabe algum","Quem quer ensinar lógica em árabe precisa dominar a gramática árabe","A partícula é inútil","A lógica é inútil para os gregos"],"b","Estratégia argumentativa do gramático.",["c03","c05"],("ARGUMENTATION",)),
 TF(uid,4,"al-Fārābī propôs que a lógica dá regras dos inteligíveis, comuns a todas as línguas, e a gramática, regras das expressões de uma língua.",True,"Formulação da *Enumeração das ciências*, que os historiadores costumam ler como resposta ao debate.",["c02"],("KNOWLEDGE",)),
 DQ(uid,5,"TEXT_INTERPRETATION","Interprete o debate entre Mattā e al-Sīrāfī: reconstrua a posição de cada um sobre a relação entre lógica e língua, explique a imagem da balança e a objeção de al-Sīrāfī a ela, e diga como o caráter do relato de al-Tawḥīdī afeta a leitura. Indique o que é interpretação sua.",
  ["Reconstrói a posição de Mattā (lógica dos significados universais).","Reconstrói a posição de al-Sīrāfī (lógica como gramática do grego).","Explica a imagem da balança e a objeção a ela.","Considera o caráter parcial do relato e marca o que é interpretação."],
  "rub.interpretacao","Qualquer leitura fundamentada pode obter o nível máximo; não se pede adesão a nenhum dos lados.",["c03","c05"],("INTERPRETATION","CRITICAL_ANALYSIS"))],rubric="rub.interpretacao",instr=INT)
# ---------- u03
uid=MOD+".u03"
u03=U(MOD,3,"Ibn Sīnā: o homem suspenso e o ser necessário",2,
["Reconstruir o experimento do «homem suspenso» (*Sobre a alma* I.1).",
 "Explicar as noções primeiras e a distinção entre o necessário e o possível por si (*Metafísica* I.5–7).",
 "Discutir leituras rivais do experimento e da distinção entre essência e existência."],
r"""
### Ibn Sīnā

**Abū ʿAlī ibn Sīnā** (c. 980–1037), conhecido no Ocidente latino como **Avicena**, médico e filósofo persa, escreveu em árabe o *Livro da cura* (*Kitāb al-Shifāʾ*), uma enciclopédia de lógica, física, matemática e metafísica, e o *Cânone da medicina*. A sua influência foi enorme tanto no mundo islâmico quanto, por traduções latinas, na escolástica.

### O homem suspenso

Em *Sobre a alma* I.1, Ibn Sīnā pede que imaginemos um ser humano criado de uma só vez, adulto e perfeito, com a vista velada, suspenso no ar ou no vazio, sem sentir o ar, com os membros afastados de modo que não se toquem. Esse homem não afirmaria a existência de nenhum dos seus membros, nem de órgãos internos, nem de nada exterior; mas **afirmaria a própria existência**. Logo, aquilo cuja existência ele afirma não é o corpo nem uma parte dele. O experimento é retomado em V.7.

As leituras divergem: para uns, é uma prova de que a alma é imaterial; para outros, um alerta (um meio de chamar a atenção para a consciência de si), não uma demonstração. A comparação com o «penso, logo existo» de Descartes é frequente, mas também discutida.

### O necessário e o possível

Na *Metafísica* do *Livro da cura* (I.5), Ibn Sīnā diz que as noções de «existente», «coisa» e «necessário» são impressas na alma de modo primeiro, sem precisar de definição. Em I.6–7, distingue:

- o **necessário por si**, que não pode não existir e não tem causa;
- o **possível por si**, que, considerado em si mesmo, tanto pode existir quanto não existir e, se existe, existe por outro (é «necessário por outro»).

Uma cadeia de possíveis não pode explicar-se a si mesma; daí a conclusão de que há um necessário por si. Este é um resumo reconstruído: a prova se completa mais adiante na *Metafísica* (livro VIII) e em outras obras, e a leitura indicada não a contém por inteiro. Ibn Sīnā distingue também a **essência** de uma coisa (o que ela é) da sua **existência**: nos seres possíveis, existir não pertence à essência. Como entender essa distinção (se a existência é algo «acrescentado» à essência, como diriam leitores latinos) é debatido.
""",
[("homem-suspenso","Homem suspenso","Experimento de Ibn Sīnā em que alguém privado de toda sensação ainda afirma a própria existência (*Sobre a alma* I.1)."),
 ("necessario-possivel","Necessário e possível por si","O necessário por si não tem causa; o possível por si existe por outro (*Metafísica* I.6–7)."),
 ("essencia-existencia","Essência e existência","Distinção entre o que algo é e o fato de existir; nos possíveis, existir não pertence à essência."),
 ("nocoes-primeiras","Noções primeiras","«Existente», «coisa» e «necessário», impressas na alma sem definição (*Metafísica* I.5).")],
r"""
- Imagine flutuar num tanque de privação sensorial: você continua sabendo que existe? O exemplo moderno ajuda a pensar o experimento, mas Ibn Sīnā exclui também a memória de sensações.
- Um unicórnio: sabemos o que é (essência) sem saber se existe. Para Ibn Sīnā, o mesmo vale para todo ser possível.
""",
["O experimento prova que a alma é imaterial ou apenas que posso pensar em mim sem pensar no corpo?",
 "Por que uma cadeia de seres possíveis não se explicaria a si mesma?",
 "A distinção entre essência e existência é real ou só conceitual?"],
[("ref.avicena.nafs.1-1","REQUIRED","INTERMEDIARIA"),("ref.avicena.ilahiyyat.1-5","REQUIRED","AVANCADA"),("ref.adamson.islamico.integral","COMPLEMENTARY","INTRODUTORIA")],
[("O que o homem suspenso afirmaria?","A própria existência, sem afirmar a de nenhum membro."),
 ("Quais são as noções primeiras de Metafísica I.5?","Existente, coisa e necessário."),
 ("O que é o possível por si?","O que, em si, pode existir ou não, e existe por outro."),
 ("O que distingue os seres possíveis quanto à existência?","Neles, existir não pertence à essência.")],
[T(uid,1,"READING","Ler Sobre a alma I.1 e Metafísica I.5–7","Leitura das passagens indicadas.","Conhecer os textos na fonte.",
 "- Leia o experimento em *Sobre a alma* I.1 e a *Metafísica* I.5–7.\n- No caderno, faça um resumo de leitura com o experimento e a distinção entre necessário e possível.",
 75,["ref.avicena.nafs.1-1","ref.avicena.ilahiyyat.1-5"],"Resumo de leitura registrado.","Conhecimento dos textos.",["c03","c01"],RS("READING_SUMMARY")),
 T(uid,2,"LOGIC_EXERCISE","Reconstruir o argumento do homem suspenso","Reconstrução e avaliação.","Analisar um experimento de pensamento.",
 "- Reconstrua o argumento em forma padrão.\n- Indique a premissa que exige que «poder afirmar X sem Y» implique «X não é Y» e avalie-a.\n- Registre no caderno como argumento.",
 50,["ref.avicena.nafs.1-1"],"Argumento reconstruído.","Análise de argumento.",["c05","c13"],RS("ARGUMENT"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,3,"CONCEPT_STUDY","Estudar necessário, possível, essência e existência","Estudo conceitual.","Dominar o vocabulário metafísico de Ibn Sīnā.",
 "- Defina com as suas palavras necessário por si, possível por si e necessário por outro, com um exemplo.\n- Explique a distinção entre essência e existência.\n- Registre no caderno como nota.",
 45,["ref.avicena.ilahiyyat.1-5"],"Estudo registrado.","Domínio dos conceitos.",["c04","c10"],RS("NOTE"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação mista com interpretação de texto.","Verificar a interpretação.","- Faça a avaliação depois das atividades.",55,[],"Avaliação da unidade enviada.","Evidência de interpretação.",["c03","c05"],{"assessmentId":"asmt."+uid},pre(uid,2,"A avaliação pressupõe a reconstrução."))])
a03=A(uid,"Avaliação — Ibn Sīnā",[
 SC(uid,1,"No experimento do homem suspenso, o homem é imaginado:",["Lembrando-se de todas as sensações passadas","Criado de uma vez, sem nenhuma sensação, com os membros afastados","Dormindo","Doente"],"b","*Sobre a alma* I.1.",["c03"],("KNOWLEDGE",)),
 SC(uid,2,"A conclusão que Ibn Sīnā tira do experimento é que:",["O corpo é a alma","Aquilo cuja existência o homem afirma não é o corpo nem uma parte dele","Nada existe","Os sentidos são infalíveis"],"b","Passo central.",["c03","c05"],("ARGUMENTATION",)),
 SC(uid,3,"O possível por si:",["Não pode existir","Pode existir ou não, e se existe, existe por outro","Existe por si, sem causa","É uma noção contraditória"],"b","*Metafísica* I.6–7.",["c04"],("KNOWLEDGE",)),
 TF(uid,4,"O homem suspenso é lido por uns como prova da imaterialidade da alma e, por outros, como alerta para a consciência de si.",True,"Uns o leem como prova; outros, como alerta para a consciência de si.",["c03"],("CRITICAL_ANALYSIS",)),
 DQ(uid,5,"TEXT_INTERPRETATION","Interprete o experimento do homem suspenso (*Sobre a alma* I.1): descreva as condições impostas, reconstrua a conclusão e discuta se ele funciona como prova ou como alerta. Use os localizadores e indique o que é interpretação sua.",
  ["Descreve as condições do experimento.","Reconstrói a conclusão (a existência afirmada não é a do corpo).","Discute as duas leituras (prova ou alerta) com apoio no texto.","Usa localizadores e marca o que é interpretação."],
  "rub.interpretacao","Qualquer leitura fundamentada pode obter o nível máximo.",["c03","c04"],("INTERPRETATION","CRITICAL_ANALYSIS"))],rubric="rub.interpretacao",instr=INT)
# ---------- u04
uid=MOD+".u04"
u04=U(MOD,4,"al-Ghazālī: a crise cética e a crítica aos filósofos",2,
["Interpretar a crise cética narrada no *Libertador do erro*.",
 "Expor as teses dos filósofos que al-Ghazālī considera incompatíveis com a religião (*Incoerência*).",
 "Reconstruir a crítica à causalidade necessária na décima sétima questão."],
r"""
### al-Ghazālī

**Abū Ḥāmid al-Ghazālī** (1058–1111), jurista e teólogo ashʿarita, professor em Bagdá, abandonou o cargo numa crise pessoal e viveu anos como asceta sufi. O *Libertador do erro*, escrito no fim da vida, narra esse percurso; a sua historicidade como autobiografia é discutida, pois o texto tem também intenção apologética.

### A crise cética

No *Libertador*, al-Ghazālī conta que buscou o conhecimento certo, aquele que não deixa lugar à dúvida. Os sentidos se mostraram enganadores: a sombra parece parada e se move; uma estrela parece do tamanho de uma moeda e é maior que a Terra. A razão corrige os sentidos; mas quem garante a razão? Talvez haja uma instância superior que a desminta, como a vigília desmente o sonho. A crise, diz, não foi resolvida por argumento, mas por uma luz que Deus lançou no seu peito.

### A incoerência dos filósofos

Na *Incoerência dos filósofos*, al-Ghazālī examina vinte teses de al-Fārābī e Ibn Sīnā. Em três delas, diz, os filósofos se afastam da religião: a **eternidade do mundo**, a tese de que Deus só conhece os **universais**, e a negação da **ressurreição corporal**. Nas outras, aponta erros ou demonstrações insuficientes. Ele declara que não pretende defender uma doutrina própria, mas mostrar que as demonstrações dos filósofos não são demonstrações.

### A causalidade (17.ª questão)

A ligação entre o que se costuma chamar causa e o que se costuma chamar efeito não é necessária. Quando o algodão encosta no fogo, observamos que ele queima; mas a observação mostra que a queima acontece **com** o contato, não **pelo** contato. Quem queima o algodão é Deus, diretamente ou por anjos; a regularidade vem do **costume** (ʿāda) que Deus segue, não de uma necessidade nas coisas. Ao objetor que diz que, então, um livro deixado em casa poderia ter virado um menino, al-Ghazālī responde que Deus cria em nós o conhecimento de que não fará essas coisas, embora sejam possíveis.

### Leituras

A semelhança com a crítica de Hume à conexão necessária (F04) é frequentemente notada, com a diferença de que al-Ghazālī põe a causalidade em Deus. Discute-se também se ele defende o ocasionalismo ashʿarita ou deixa aberta a possibilidade de causas secundárias.
""",
[("crise-cetica","Crise cética (al-Ghazālī)","Dúvida sobre os sentidos e a razão narrada no *Libertador do erro*."),
 ("tres-teses","Três teses condenadas","Eternidade do mundo, Deus conhecendo só universais e negação da ressurreição corporal."),
 ("ada","Costume (ʿāda)","Regularidade com que Deus cria os efeitos, sem necessidade nas coisas (17.ª questão)."),
 ("ocasionalismo","Ocasionalismo","Tese de que só Deus é causa verdadeira; as «causas» naturais são ocasiões.")],
r"""
- Acender a luz: apertamos o interruptor e a lâmpada acende sempre. Vemos a sucessão, não a necessidade. É a observação de al-Ghazālī, aplicada a um caso moderno.
- A estrela do tamanho de uma moeda: a correção dos sentidos pela razão (a astronomia) mostra que os sentidos enganam, mas levanta a pergunta sobre quem corrige a razão.
""",
["Observamos a necessidade causal ou só a regularidade?",
 "A crise cética de al-Ghazālī pode ser resolvida por argumento?",
 "Negar a necessidade causal ameaça a ciência?"],
[("ref.ghazali.munqidh.inicio","REQUIRED","INTRODUTORIA"),("ref.ghazali.tahafut.1","COMPLEMENTARY","AVANCADA"),("ref.ghazali.tahafut.17","REQUIRED","INTERMEDIARIA")],
[("Que exemplos mostram, no Libertador, que os sentidos enganam?","A sombra que parece parada e a estrela que parece do tamanho de uma moeda."),
 ("Em que três teses os filósofos se afastam da religião, segundo al-Ghazālī?","Eternidade do mundo, Deus só conhecer universais e negação da ressurreição corporal."),
 ("O que a observação mostra sobre o algodão e o fogo?","Que a queima acontece com o contato, não que acontece pelo contato."),
 ("De onde vem a regularidade, segundo a 17.ª questão?","Do costume que Deus segue, não de uma necessidade nas coisas.")],
[T(uid,1,"READING","Ler o Libertador (início) e a Incoerência (17.ª questão)","Leitura das passagens indicadas.","Conhecer os textos na fonte.",
 "- Leia as seções iniciais do *Libertador do erro* e a décima sétima questão da *Incoerência*; percorra também a primeira questão.\n- No caderno, faça um resumo de leitura com a crise cética e a crítica à causalidade.",
 150,["ref.ghazali.munqidh.inicio","ref.ghazali.tahafut.17","ref.ghazali.tahafut.1"],"Resumo de leitura registrado.","Conhecimento dos textos.",["c03","c09"],RS("READING_SUMMARY")),
 T(uid,2,"LOGIC_EXERCISE","Reconstruir a crítica à causalidade","Reconstrução da 17.ª questão.","Analisar um argumento sobre a causalidade.",
 "- Reconstrua o argumento de que a observação não mostra conexão necessária.\n- Reconstrua a objeção do livro que vira menino e a resposta de al-Ghazālī.\n- Registre no caderno como argumento.",
 50,["ref.ghazali.tahafut.17"],"Argumento reconstruído.","Análise de argumento.",["c05","c09"],RS("ARGUMENT"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,3,"REFLECTION","Refletir sobre a certeza","Reflexão sobre a crise do Libertador.","Relacionar a crise com a própria experiência de conhecimento.",
 "- Escreva meia página sobre o que conta, para você, como conhecimento certo e se a dúvida de al-Ghazālī sobre a razão pode ser respondida.\n- Registre no caderno como reflexão.",
 30,["ref.ghazali.munqidh.inicio"],"Reflexão registrada.","Reflexão fundamentada.",["c15","c09"],RS("REFLECTION"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação objetiva.","Verificar a compreensão.","- Faça a avaliação depois das atividades.",25,[],"Avaliação da unidade enviada.","Evidência de compreensão.",["c03"],{"assessmentId":"asmt."+uid},pre(uid,2,"A avaliação pressupõe a reconstrução."))])
a04=A(uid,"Avaliação — al-Ghazālī",[
 SC(uid,1,"No *Libertador do erro*, a crise cética é resolvida:",["Por uma demonstração geométrica","Por uma luz que Deus lançou no peito, segundo o relato","Pela leitura de Aristóteles","Pela confiança nos sentidos"],"b","Não por argumento.",["c03"],("INTERPRETATION",)),
 MC(uid,2,"Quais teses al-Ghazālī considera incompatíveis com a religião? (marque todas)",["A eternidade do mundo","Deus só conhecer os universais","A negação da ressurreição corporal","A existência de Deus"],["a","b","c"],"As três teses da conclusão da *Incoerência*.",["c03","c10"],("KNOWLEDGE",)),
 SC(uid,3,"Segundo a 17.ª questão, a observação mostra que a queima do algodão:",["Acontece pelo contato com o fogo","Acontece com o contato, sem mostrar necessidade","Nunca acontece","É causada pelo algodão"],"b","Com, não por.",["c05","c09"],("ARGUMENTATION",)),
 SC(uid,4,"A resposta à objeção do livro que vira menino é que:",["Isso acontece com frequência","Deus cria em nós o conhecimento de que não fará tais coisas, embora sejam possíveis","É logicamente impossível","Os livros são seres vivos"],"b","Possível, mas não esperado.",["c03"],("INTERPRETATION",)),
 SC(uid,5,"A crítica de al-Ghazālī à causalidade é muitas vezes comparada à de Hume. Uma diferença é que al-Ghazālī:",["Nega qualquer regularidade","Atribui a regularidade ao costume de Deus, enquanto Hume explica pelo hábito a nossa ideia de conexão necessária, sem atribuí-la a Deus","Defende a necessidade causal","Não discute a observação"],"b","Comparação usual, com a diferença indicada.",["c07","c09"],("CRITICAL_ANALYSIS",))],kind="OBJECTIVE",instr=OBJ)
# ---------- u05
uid=MOD+".u05"
u05=U(MOD,5,"Ibn Rushd: filosofia, lei religiosa e causalidade",2,
["Reconstruir o argumento do *Discurso decisivo* de que a lei religiosa recomenda a filosofia.",
 "Explicar a doutrina da interpretação (taʾwīl) e dos três tipos de argumento.",
 "Comparar a resposta de Ibn Rushd a al-Ghazālī sobre a causalidade (*Incoerência da Incoerência*)."],
r"""
### Ibn Rushd

**Abū l-Walīd ibn Rushd** (1126–1198), **Averróis** para os latinos, nasceu em Córdoba, foi juiz e médico e escreveu os comentários a Aristóteles que lhe valeram, no Ocidente latino, o nome de «o Comentador». A sua obra teve recepção limitada no mundo islâmico posterior e enorme influência entre judeus e cristãos.

### O Discurso decisivo

O *Discurso decisivo* tem a forma de um parecer jurídico: o estudo da filosofia é permitido, proibido ou obrigatório pela lei religiosa (sharīʿa)? Ibn Rushd argumenta:

1. A lei manda refletir sobre os seres como sinais do Criador (cita versos do Corão que convidam a «refletir»).
2. A melhor forma de refletir é a **demonstração**, que é o que a filosofia ensina.
3. Logo, para quem é capaz, o estudo da filosofia é recomendado ou obrigatório.

E se a demonstração contrariar o sentido aparente do texto revelado? «A verdade não contraria a verdade»: nesse caso, o texto deve ser **interpretado** (taʾwīl). Mas a interpretação não deve ser divulgada a todos. Há três tipos de pessoas e de argumentos: os **demonstrativos**, os **dialéticos** e os **retóricos**; a lei fala a todos, cada um a seu modo.

### A resposta a al-Ghazālī

Na *Incoerência da Incoerência*, Ibn Rushd responde ponto por ponto. Sobre a causalidade, diz que negar as causas é negar o próprio **intelecto**: conhecer algo é conhecer as suas causas, e as coisas têm naturezas que determinam as suas ações. Se o fogo não tivesse uma natureza que queima, não seria fogo. A ordem regular do mundo é, para ele, sinal de sabedoria divina, não ameaça a ela.

### Leituras

A tese da «dupla verdade» (algo seria verdadeiro em filosofia e falso em teologia) foi atribuída a averroístas latinos, mas não corresponde ao que Ibn Rushd defende no *Discurso decisivo*. Discute-se também se a hierarquia dos três tipos de pessoas é elitista ou pedagógica.
""",
[("tawil","Taʾwīl (interpretação)","Leitura não literal do texto revelado quando o sentido aparente contraria a demonstração."),
 ("tres-argumentos","Demonstrativo, dialético, retórico","Três tipos de argumento e de público, segundo o *Discurso decisivo*."),
 ("verdade-nao-contraria","«A verdade não contraria a verdade»","Princípio de acordo entre demonstração e revelação em Ibn Rushd."),
 ("dupla-verdade","Dupla verdade","Tese atribuída a averroístas latinos, que não corresponde à posição de Ibn Rushd.")],
r"""
- Se uma pesquisa científica bem feita contraria a leitura literal de um texto, há várias saídas: rejeitar a pesquisa, rejeitar o texto ou reinterpretá-lo. Ibn Rushd propõe a terceira, com regras.
- Negar a natureza do fogo é como dizer que conhecemos a água sem saber que ela molha: para Ibn Rushd, o conhecimento é conhecimento das naturezas e causas.
""",
["A analogia entre reflexão sobre os seres e demonstração filosófica é convincente?",
 "A divisão em três tipos de pessoas é compatível com o acesso de todos ao conhecimento?",
 "Quem tem razão sobre a causalidade, al-Ghazālī ou Ibn Rushd?"],
[("ref.averroes.fasl.integral","REQUIRED","INTERMEDIARIA"),("ref.averroes.tahafut.17","REQUIRED","AVANCADA"),("ref.ghazali.tahafut.17","COMPLEMENTARY","INTERMEDIARIA")],
[("Que pergunta o Discurso decisivo responde?","Se o estudo da filosofia é permitido, proibido ou obrigatório pela lei religiosa."),
 ("O que fazer quando a demonstração contraria o sentido aparente do texto?","Interpretar o texto (taʾwīl)."),
 ("Quais são os três tipos de argumento?","Demonstrativo, dialético e retórico."),
 ("O que significa negar as causas, para Ibn Rushd?","Negar o próprio intelecto.")],
[T(uid,1,"READING","Ler o Discurso decisivo e a resposta sobre a causalidade","Leitura das obras indicadas.","Conhecer os textos na fonte.",
 "- Leia o *Discurso decisivo* e a resposta à décima sétima questão na *Incoerência da Incoerência*.\n- No caderno, faça um resumo de leitura com o argumento do parecer e a resposta sobre a causalidade.",
 150,["ref.averroes.fasl.integral","ref.averroes.tahafut.17"],"Resumo de leitura registrado.","Conhecimento dos textos.",["c03","c10"],RS("READING_SUMMARY")),
 T(uid,2,"LOGIC_EXERCISE","Reconstruir o argumento do Discurso decisivo","Reconstrução em forma padrão.","Analisar a estrutura de um parecer filosófico.",
 "- Reconstrua o argumento principal e a regra da interpretação.\n- Indique a premissa mais discutível.\n- Registre no caderno como argumento.",
 45,["ref.averroes.fasl.integral"],"Argumento reconstruído.","Análise de argumento.",["c05","c10"],RS("ARGUMENT"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,3,"COMPARISON","Comparar al-Ghazālī e Ibn Rushd sobre a causalidade","Comparação entre as duas posições.","Preparar a comparação avaliada.",
 "- Compare a 17.ª questão de al-Ghazālī e a resposta de Ibn Rushd: o que cada um entende por causa, o que diz a observação e que papel tem Deus.\n- Registre no caderno como comparação.",
 50,["ref.ghazali.tahafut.17","ref.averroes.tahafut.17"],"Comparação registrada.","Comparação entre autores.",["c07","c09"],RS("COMPARISON"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação mista com comparação.","Verificar a compreensão e a comparação.","- Faça a avaliação depois das atividades.",55,[],"Avaliação da unidade enviada.","Evidência de comparação.",["c07","c10"],{"assessmentId":"asmt."+uid},pre(uid,3,"A avaliação pressupõe a comparação."))])
a05=A(uid,"Avaliação — Ibn Rushd",[
 SC(uid,1,"O *Discurso decisivo* tem a forma de:",["Um diálogo platônico","Um parecer jurídico sobre o estudo da filosofia","Um comentário a Aristóteles","Uma autobiografia"],"b","Pergunta pelo estatuto legal da filosofia.",["c01"],("KNOWLEDGE",)),
 SC(uid,2,"Quando a demonstração contraria o sentido aparente do texto revelado, Ibn Rushd propõe:",["Abandonar a demonstração","Interpretar o texto (taʾwīl), sem divulgar a interpretação a todos","Abandonar o texto","Suspender o juízo para sempre"],"b","«A verdade não contraria a verdade».",["c03","c10"],("INTERPRETATION",)),
 TF(uid,3,"A tese da «dupla verdade» foi atribuída a averroístas latinos e não é o que Ibn Rushd defende no *Discurso decisivo*.",True,"Foi atribuída a averroístas latinos.",["c01","c10"],("CRITICAL_ANALYSIS",)),
 SC(uid,4,"Para Ibn Rushd, negar as causas é:",["Uma forma de piedade","Negar o intelecto, pois conhecer é conhecer as causas","Uma tese de Aristóteles","Irrelevante para a ciência"],"b","Resposta à 17.ª questão.",["c05","c09"],("ARGUMENTATION",)),
 DQ(uid,5,"AUTHOR_COMPARISON","Compare as posições de al-Ghazālī (*Incoerência*, 17.ª questão) e de Ibn Rushd (resposta na *Incoerência da Incoerência*) sobre a causalidade. O que cada um entende por causa? O que diz a observação? Que papel tem Deus em cada posição? Justifique com os textos.",
  ["Apresenta com fidelidade a posição de al-Ghazālī (com, não por; costume divino).","Apresenta com fidelidade a resposta de Ibn Rushd (naturezas, intelecto).","Identifica o problema comum e as diferenças relevantes, inclusive sobre o papel de Deus.","Usa localizadores e descreve cada posição nos seus termos."],
  "rub.comparacao","Qualquer conclusão fundamentada pode obter o nível máximo; não se pede adesão a nenhuma das posições nem a qualquer crença religiosa.",["c07","c09"],("INTERPRETATION","CRITICAL_ANALYSIS"))],rubric="rub.comparacao",instr=INT)
# ---------- u06
uid=MOD+".u06"
u06=U(MOD,6,"Suhrawardī e a filosofia da iluminação",2,
["Situar Suhrawardī e a escola iluminacionista (ishrāq).",
 "Explicar a crítica às definições peripatéticas e o conhecimento por presença.",
 "Explicar a metafísica da luz e comparar a sua posição sobre a existência com a de Ibn Sīnā."],
r"""
### Suhrawardī

**Shihāb al-Dīn Yaḥyā al-Suhrawardī** (1154–1191), persa, foi executado em Alepo em circunstâncias políticas e religiosas discutidas. A sua *Filosofia da iluminação* (*Ḥikmat al-ishrāq*, 1186) fundou uma tradição que teve longa vida, sobretudo na Pérsia. Ele se apresentava como herdeiro de uma sabedoria antiga, grega e persa, que teria sido esquecida pelos peripatéticos.

### Crítica às definições

A primeira parte da obra critica a lógica peripatética. Para Ibn Sīnā e os aristotélicos, definir é dar o gênero e a diferença essencial. Suhrawardī objeta que o traço essencial próprio de uma coisa é tão desconhecido para quem a ignora quanto a própria coisa, e que nunca se garante que a enumeração dos essenciais esteja completa. A definição aristotélica não entrega o que promete; ele admite, porém, identificar uma coisa por um conjunto de propriedades que, reunidas, só a ela pertencem.

### Conhecimento por presença

Há, porém, um conhecimento que não passa por definições nem por representações: o que temos de **nós mesmos**. Ninguém se conhece por uma imagem de si; o si está **presente** a si mesmo. A tradição posterior chamou isso de conhecimento por presença (ʿilm ḥuḍūrī), em oposição ao conhecimento por representação.

### A luz

Na segunda parte, a realidade é descrita como **luz**. A luz é o que é evidente por si e torna as outras coisas evidentes; por isso não precisa de definição. Há graus de luz, até a **Luz das Luzes**; e há a escuridão, que não é algo positivo, mas ausência de luz. As luzes se distinguem entre si por maior ou menor intensidade; a doutrina não se aplica do mesmo modo aos corpos e à escuridão.

### Existência

Contra a leitura de Ibn Sīnā, Suhrawardī sustenta que a **existência** é uma consideração da mente, não algo real acrescentado às essências. O debate sobre a primazia da essência ou da existência marcaria a filosofia islâmica posterior (por exemplo, em Mullā Ṣadrā, séc. XVII, que defenderia a primazia da existência).
""",
[("ishraq","Ishrāq (iluminação)","Escola fundada por Suhrawardī, que descreve a realidade como graus de luz."),
 ("ilm-huduri","Conhecimento por presença","Conhecimento de si sem representação; o si está presente a si."),
 ("luz-das-luzes","Luz das Luzes","Grau supremo de luz na metafísica de Suhrawardī."),
 ("critica-definicao","Crítica à definição essencial","O essencial próprio é tão desconhecido quanto o definido, e a lista dos essenciais nunca é garantidamente completa.")],
r"""
- A dor de cabeça: sei que tenho dor sem precisar de uma imagem da dor. É um exemplo de conhecimento por presença, segundo leitores contemporâneos de Suhrawardī.
- Definir «vermelho» a quem nunca viu cores: a definição não ajuda. O exemplo ilustra a crítica às definições.
""",
["A crítica às definições essenciais é decisiva?",
 "Conhecer-se é um conhecimento diferente de conhecer coisas?",
 "Que vantagem tem descrever a realidade por graus de uma só luz?"],
[("ref.suhrawardi.ishraq.2-1","REQUIRED","AVANCADA"),("ref.suhrawardi.ishraq.1","REQUIRED","AVANCADA"),("ref.avicena.ilahiyyat.1-5","COMPLEMENTARY","AVANCADA"),("ref.adamson.islamico.integral","COMPLEMENTARY","INTRODUTORIA")],
[("Quando foi escrita a Filosofia da iluminação?","Em 1186."),
 ("Qual é o dilema de Suhrawardī contra as definições essenciais?","Quem ignora a coisa ignora também o seu traço essencial próprio, e nunca se sabe se a lista dos essenciais está completa."),
 ("O que é o conhecimento por presença?","Conhecimento de si sem representação."),
 ("Como Suhrawardī entende a existência?","Como consideração da mente, não algo real acrescentado às essências.")],
[T(uid,1,"READING","Ler a Filosofia da iluminação, Parte II, primeiro discurso","Leitura da metafísica da luz.","Conhecer o texto na fonte.",
 "- Leia o primeiro discurso da Parte II numa tradução e, de modo corrido, a crítica às definições na Parte I.\n- No caderno, faça um resumo de leitura com a noção de luz e a crítica às definições.",
 100,["ref.suhrawardi.ishraq.2-1","ref.suhrawardi.ishraq.1"],"Resumo de leitura registrado.","Conhecimento do texto.",["c03","c02"],RS("READING_SUMMARY")),
 T(uid,2,"LOGIC_EXERCISE","Reconstruir o dilema das definições","Reconstrução do argumento.","Analisar uma crítica à lógica peripatética.",
 "- Reconstrua o dilema em forma padrão e avalie se há uma terceira opção (conhecer parcialmente a essência).\n- Registre no caderno como argumento.",
 45,["ref.suhrawardi.ishraq.1"],"Argumento reconstruído.","Análise de argumento.",["c05","c13"],RS("ARGUMENT"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,3,"COMPARISON","Comparar Suhrawardī e Ibn Sīnā sobre a existência","Comparação sobre essência e existência.","Comparar dois autores da mesma tradição.",
 "- Compare a distinção entre essência e existência em Ibn Sīnā (u03) com a posição de Suhrawardī.\n- Registre no caderno como comparação.",
 40,["ref.suhrawardi.ishraq.1","ref.avicena.ilahiyyat.1-5"],"Comparação registrada.","Comparação entre autores.",["c07","c04"],RS("COMPARISON"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação objetiva.","Verificar a compreensão.","- Faça a avaliação depois das atividades.",25,[],"Avaliação da unidade enviada.","Evidência de compreensão.",["c03"],{"assessmentId":"asmt."+uid},pre(uid,2,"A avaliação pressupõe a reconstrução."))])
a06=A(uid,"Avaliação — Suhrawardī",[
 SC(uid,1,"Para Suhrawardī, a luz não precisa de definição porque:",["É material","É evidente por si e torna as outras coisas evidentes","É inexistente","Foi definida por Aristóteles"],"b","Metafísica da luz.",["c03"],("INTERPRETATION",)),
 SC(uid,2,"O dilema contra as definições essenciais diz que:",["Toda definição é circular","O essencial próprio é tão desconhecido quanto a coisa, e a enumeração dos essenciais nunca é garantidamente completa","Definições são sempre falsas","Só a matemática define"],"b","Crítica à lógica peripatética.",["c05"],("ARGUMENTATION",)),
 SC(uid,3,"O conhecimento por presença é exemplificado sobretudo:",["Pelo conhecimento de objetos distantes","Pelo conhecimento que temos de nós mesmos","Pela definição por gênero e diferença","Pela demonstração geométrica"],"b","O si presente a si.",["c09"],("KNOWLEDGE",)),
 TF(uid,4,"Para Suhrawardī, a escuridão é algo positivo, oposto à luz.",False,"É ausência de luz.",["c03"],("KNOWLEDGE",)),
 SC(uid,5,"Sobre a existência, Suhrawardī diverge da leitura usual de Ibn Sīnā porque:",["Nega que haja essências","Considera a existência uma consideração da mente, não algo real acrescentado às essências","Diz que só a existência é real","Não discute a questão"],"b","Debate posterior sobre a primazia da essência ou da existência.",["c07","c04"],("CRITICAL_ANALYSIS",))],kind="OBJECTIVE",instr=OBJ)
dump('disciplines/F03/modules/m02.json',M("f03",2,"Filosofia no mundo islâmico","Falsafa e kalām; al-Fārābī e a cidade virtuosa; o debate de Bagdá sobre lógica e gramática; Ibn Sīnā e o homem suspenso; al-Ghazālī e a crítica à causalidade; Ibn Rushd e o *Discurso decisivo*; Suhrawardī e a filosofia da iluminação.",[u01,u02,u03,u04,u05,u06]))
json.dump([a01,a02,a03,a04,a05,a06],open('/home/user/gen/asm_f03_m02.json','w'),ensure_ascii=False)
