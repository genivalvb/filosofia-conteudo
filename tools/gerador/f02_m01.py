import helpers  # F02 aprovada pela banca (R1, R2 e conferência, 2026-12-21)
from helpers import *
import json
MOD="f02.m01"
INT="Responda primeiro às questões objetivas. Na questão de interpretação, escreva sem consultar os pontos esperados; eles aparecem depois do envio, com a rubrica, para a sua autoavaliação."
# ---------- u01
uid=MOD+".u01"
u01=U(MOD,1,"Os milésios e a pergunta pela physis",1,
["Explicar o que significa perguntar pela physis e pela arkhé.",
 "Distinguir fragmentos e testemunhos como fontes dos pré-socráticos.",
 "Apresentar as respostas de Tales, Anaximandro e Anaxímenes.",
 "Interpretar o fragmento B1 de Anaximandro."],
r"""
### Como conhecemos os pré-socráticos

Dos primeiros filósofos gregos não restou nenhuma obra inteira. Conhecemos o que pensaram por **fragmentos** (frases citadas por autores posteriores, supostamente com as próprias palavras) e por **testemunhos** (relatos e resumos de outros autores, como Aristóteles, Teofrasto e Simplício). Na coletânea de Diels e Kranz, os testemunhos recebem a letra A e os fragmentos a letra B: «DK 12 B1» é o fragmento 1 de Anaximandro. Os testemunhos interpretam enquanto relatam: Aristóteles, por exemplo, lê os antigos à luz da sua própria teoria das causas.

### A pergunta

Os pensadores de Mileto, na Jônia, no século VI a.C., perguntaram pela **physis**, a natureza das coisas, e pela **arkhé**, o princípio de onde tudo vem e para onde tudo volta. O que os torna importantes não é tanto a resposta, mas a forma da pergunta: uma explicação geral do mundo por algo que está no próprio mundo, e não pelas ações de deuses com nome e história.

### Três respostas

- **Tales** teria dito que o princípio é a **água**. Aristóteles (*Metafísica* I, 3) diz que ele talvez tenha chegado a isso vendo que o alimento de todas as coisas é úmido e que as sementes têm natureza úmida, mas apresenta isso como conjectura.
- **Anaximandro** propôs como princípio o **ápeiron**, o ilimitado ou indeterminado, de onde nascem os opostos (quente e frio, seco e úmido). No único fragmento que restou (B1), as coisas «pagam umas às outras pena e reparação pela injustiça, segundo a ordem do tempo»: a linguagem jurídica sugere um equilíbrio entre os opostos. Quanto do fragmento é de Anaximandro, e quanto é paráfrase de Simplício, é discutido.
- **Anaxímenes** voltou a um elemento determinado, o **ar**, e explicou as outras coisas por **rarefação** e **condensação**: um mecanismo único para a diversidade.

### Mito e razão

A narrativa escolar de uma passagem do «mito ao logos» é hoje vista com cautela: os milésios ainda falam de divino, e os poetas já faziam perguntas gerais. Mas há algo novo na exigência de explicar por princípios gerais e na disposição de discutir as teorias uns dos outros.
""",
[("physis","Physis","A natureza das coisas, objeto da investigação dos primeiros filósofos."),
 ("arkhe","Arkhé","O princípio de onde as coisas vêm e para onde retornam."),
 ("fragmento-testemunho","Fragmento e testemunho","Citação supostamente literal (B) e relato ou resumo de outro autor (A), na numeração DK."),
 ("apeiron","Ápeiron","O ilimitado ou indeterminado, princípio segundo Anaximandro."),
 ("rarefacao-condensacao","Rarefação e condensação","Mecanismo pelo qual, segundo Anaxímenes, o ar se transforma nas outras coisas.")],
r"""
- Ler «DK 22 B30» é ler o fragmento 30 de Heráclito (autor 22 na coletânea). Ler «DK 11 A12» é ler um testemunho sobre Tales.
- Anaxímenes observava que o ar soprado com os lábios apertados sai frio e com a boca aberta sai quente: um exemplo antigo de argumento por experiência cotidiana (o relato vem de testemunhos posteriores).
""",
["O que muda quando se explica o mundo por um princípio impessoal, e não por deuses com história?",
 "Por que o ápeiron, sendo indeterminado, seria melhor candidato a princípio do que a água?",
 "Que cuidados exige ler um filósofo apenas pelo relato de outro?"],
[("ref.aristoteles.metafisica.a3","REQUIRED","INTRODUTORIA"),("ref.dk.milesios","REQUIRED","INTRODUTORIA"),("ref.krs.presocraticos","COMPLEMENTARY","INTERMEDIARIA")],
[("O que é a arkhé?","O princípio de onde as coisas vêm e para onde retornam."),
 ("O que distingue fragmento de testemunho?","O fragmento é citação supostamente literal; o testemunho é relato de outro autor."),
 ("Qual é o princípio segundo Anaximandro?","O ápeiron, o ilimitado ou indeterminado."),
 ("Como Anaxímenes explica a diversidade?","Por rarefação e condensação do ar.")],
[T(uid,1,"READING","Ler Metafísica I, 3 e os testemunhos dos milésios","Leitura de Aristóteles sobre os primeiros filósofos e dos textos DK 11–13.","Conhecer as fontes sobre os milésios.",
 "- Leia *Metafísica* I, 3 (a parte sobre Tales e os primeiros filósofos) e os testemunhos e o fragmento B1 de Anaximandro numa tradução com a numeração DK.\n- No caderno, faça um resumo de leitura: a tese de cada milésio e a fonte em que ela aparece.",
 60,["ref.aristoteles.metafisica.a3","ref.dk.milesios"],"Resumo de leitura registrado.","Conhecimento das teses e das fontes.",["c01","c03"],RS("READING_SUMMARY")),
 T(uid,2,"INTERPRETATION","Interpretar o fragmento de Anaximandro","Interpretação do fragmento B1.","Exercitar a leitura cuidadosa de um fragmento.",
 "- Escreva de meia a uma página sobre o fragmento B1: que imagem ele usa, que relação sugere entre os opostos e o que se perde por não termos o contexto.\n- Registre no caderno como nota.",
 40,["ref.dk.milesios"],"Interpretação registrada.","Leitura atenta de um fragmento.",["c03","c04"],RS("NOTE"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,3,"REFLECTION","Mito e razão","Reflexão sobre a narrativa «do mito ao logos».","Avaliar criticamente uma narrativa historiográfica.",
 "- Compare a explicação de um fenômeno natural num mito que você conheça com a de um milésio.\n- Diga o que há de novo nos milésios e por que a narrativa «do mito ao logos» exige cautela.\n- Registre no caderno como reflexão.",
 35,["ref.krs.presocraticos"],"Reflexão registrada.","Olhar crítico sobre a historiografia.",["c01","c02"],RS("REFLECTION")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação objetiva.","Verificar o conhecimento dos milésios e das fontes.","- Faça a avaliação depois das atividades.",25,[],"Avaliação da unidade enviada.","Evidência de domínio do conteúdo.",["c01"],{"assessmentId":"asmt."+uid},pre(uid,1,"A avaliação pressupõe a leitura."))])
a01=A(uid,"Avaliação — Os milésios",[
 {**SC(uid,1,"Associe cada pensador ao seu princípio.",[],"a","",["c01"]),"type":"MATCHING",
  "options":[{"id":"p1","text":"Tales"},{"id":"p2","text":"Anaximandro"},{"id":"p3","text":"Anaxímenes"},{"id":"x1","text":"Água"},{"id":"x2","text":"Ápeiron"},{"id":"x3","text":"Ar"}],
  "answerKey":{"p1":"x1","p2":"x2","p3":"x3"},"explanationMarkdown":"Segundo os testemunhos, sobretudo Aristóteles e Teofrasto.","dimensions":["KNOWLEDGE"]},
 SC(uid,2,"«DK 12 B1» indica:",["Um testemunho sobre Anaximandro","O fragmento 1 de Anaximandro","A página 12 de Diels","O primeiro livro de Anaximandro"],"b","B = fragmento; 12 = Anaximandro.",["c03"],("KNOWLEDGE",)),
 SC(uid,3,"Por que é preciso cautela ao ler Aristóteles sobre Tales?",["Porque Tales deixou escritos que contradizem Aristóteles","Porque Aristóteles relata e interpreta à luz da sua teoria das causas, e ele mesmo apresenta a razão de Tales como conjectura","Porque Tales escreveu em outra língua","Porque o relato vem de Platão, e não de Aristóteles"],"b","É um testemunho, não um fragmento.",["c03","c04"],("INTERPRETATION",)),
 TF(uid,4,"No fragmento B1, Anaximandro usa uma linguagem de justiça e reparação para falar da relação entre as coisas.",True,"«Pagam umas às outras pena e reparação pela injustiça».",["c03"],("INTERPRETATION",)),
 SC(uid,5,"O que há de novo na pergunta dos milésios, segundo a unidade?",["Rejeitam qualquer ideia de divino","Buscam explicar o mundo por princípios gerais presentes nele e discutem as teorias uns dos outros","Fazem experimentos de laboratório","Escrevem tratados completos"],"b","A narrativa «do mito ao logos» é tratada com cautela.",["c01","c04"],("CRITICAL_ANALYSIS",))],kind="OBJECTIVE",instr=OBJ)
# ---------- u02
uid=MOD+".u02"
u02=U(MOD,2,"Xenófanes e Heráclito: crítica dos deuses, logos e mudança",1,
["Apresentar a crítica de Xenófanes ao antropomorfismo dos deuses.",
 "Interpretar fragmentos de Heráclito sobre o logos, o fogo e a unidade dos opostos.",
 "Discutir o problema de autenticidade do fragmento do rio (B12 e B91)."],
r"""
### Xenófanes

Xenófanes de Cólofon critica a imagem dos deuses nos poetas. Homero e Hesíodo, diz ele (B11), atribuíram aos deuses tudo o que entre os humanos é vergonhoso: roubo, adultério, engano. E observa (B15, B16) que os etíopes fazem deuses de nariz chato e pele escura, e os trácios deuses de olhos azuis e cabelos ruivos; se bois e cavalos tivessem mãos, desenhariam deuses com forma de bois e cavalos. A crítica não é ateísmo. Em B23 Xenófanes fala de «um deus, o maior entre deuses e homens», diferente dos mortais no corpo e no pensamento, e em B24–B26 descreve-o como imóvel e movendo tudo pelo pensamento; se isso é monoteísmo é uma questão debatida, já que o próprio verso menciona outros deuses. O ponto filosófico é mostrar como projetamos nossas características no que concebemos.

### Heráclito: o logos

Heráclito de Éfeso escreve em frases densas, que já na Antiguidade lhe valeram o apelido de «obscuro». No fragmento B1, ele diz que os homens não compreendem o **logos** que ele expõe, embora todas as coisas aconteçam segundo ele. Em B50: «ouvindo não a mim, mas ao logos, é sábio concordar que todas as coisas são uma». *Logos* pode significar palavra, discurso, razão, medida, proporção; a tradução é parte da interpretação.

### Fogo, guerra e unidade dos opostos

O cosmos, diz B30, não foi feito por deus nem por homem: sempre foi, é e será **fogo** sempre vivo, que se acende e se apaga com medida. Em B53, a **guerra** é pai de todas as coisas. Os opostos (dia e noite, caminho para cima e para baixo) formam uma unidade em tensão: a estabilidade do mundo é a de um equilíbrio de forças.

### O rio

Dois fragmentos falam do rio. B12: sobre os que entram nos mesmos rios, correm águas sempre diferentes. B91, transmitido por Plutarco: não se pode entrar duas vezes no mesmo rio. A primeira formulação sugere que o rio é **o mesmo** justamente porque as águas mudam; a segunda, que nada permanece. Muitos estudiosos consideram B12 mais próximo das palavras de Heráclito e B91 uma paráfrase posterior, influenciada pela leitura de Platão (no *Crátilo*) de que para Heráclito «tudo flui». A questão continua debatida.
""",
[("antropomorfismo","Antropomorfismo","Atribuição de forma e características humanas ao divino, criticada por Xenófanes."),
 ("logos-heraclito","Logos (Heráclito)","Palavra, discurso, razão ou medida segundo a qual as coisas acontecem; a tradução é discutida."),
 ("unidade-opostos","Unidade dos opostos","Tese de que os opostos formam uma unidade em tensão."),
 ("fogo-sempre-vivo","Fogo sempre vivo","Imagem de B30 para o cosmos, que se acende e se apaga com medida.")],
r"""
- O argumento de Xenófanes em forma padrão: (1) cada povo imagina deuses parecidos consigo; (2) se as imagens dos deuses fossem conhecimento, não variariam assim com quem as faz; logo, (3) essas imagens dizem mais sobre quem as faz do que sobre os deuses. Avalie a premissa 2.
- O caminho que sobe a montanha é o mesmo que desce (cf. B60): um exemplo heraclitiano de opostos que são o mesmo sob aspectos diferentes.
""",
["A crítica de Xenófanes vale para outras representações (de nações, de grupos)? Em que medida?",
 "O rio de B12 é o mesmo rio? O que faz algo continuar o mesmo enquanto muda?",
 "Por que a tradução de logos já é uma interpretação?"],
[("ref.dk.xenofanes-heraclito","REQUIRED","INTRODUTORIA"),("ref.krs.presocraticos","COMPLEMENTARY","INTERMEDIARIA")],
[("O que Xenófanes critica nos poetas?","A atribuição de vícios e de forma humana aos deuses."),
 ("O que diz o fragmento B30 de Heráclito?","O cosmos é fogo sempre vivo, que se acende e se apaga com medida."),
 ("Qual é a diferença entre B12 e B91?","B12: o rio é o mesmo com águas diferentes; B91: não se entra duas vezes no mesmo rio."),
 ("Que sentidos pode ter logos?","Palavra, discurso, razão, medida, proporção.")],
[T(uid,1,"READING","Ler os fragmentos de Xenófanes e Heráclito","Leitura dos fragmentos indicados.","Conhecer os textos na numeração DK.",
 "- Leia DK 21 B11, B15, B16 e DK 22 B1, B12, B30, B50, B53, B91.\n- No caderno, faça um resumo de leitura com uma frase sua para cada fragmento.",
 50,["ref.dk.xenofanes-heraclito"],"Resumo de leitura registrado.","Familiaridade com os fragmentos.",["c03","c01"],RS("READING_SUMMARY")),
 T(uid,2,"INTERPRETATION","Interpretar B12 e B91","Comparação das duas formulações do rio.","Exercitar a leitura crítica de fontes.",
 "- Compare B12 e B91: o que cada um afirma, que imagem de Heráclito cada um sugere e por que muitos estudiosos preferem B12.\n- Registre no caderno como nota.",
 45,["ref.dk.xenofanes-heraclito","ref.krs.presocraticos"],"Comparação registrada.","Sensibilidade a problemas de transmissão.",["c03","c04"],RS("NOTE"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,3,"LOGIC_EXERCISE","Reconstruir o argumento de Xenófanes","Reconstrução em forma padrão.","Aplicar a reconstrução de argumentos a um fragmento.",
 "- Reconstrua o argumento de B15–B16 em forma padrão, com a premissa implícita.\n- Avalie a premissa mais discutível.\n- Registre no caderno como argumento.",
 35,["ref.dk.xenofanes-heraclito"],"Argumento reconstruído.","Uso das ferramentas da F07 num texto antigo.",["c05","c03"],RS("ARGUMENT")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação mista.","Verificar a interpretação dos fragmentos.","- Faça a avaliação depois das atividades.",40,[],"Avaliação da unidade enviada.","Evidência de interpretação de fragmentos.",["c03"],{"assessmentId":"asmt."+uid},pre(uid,2,"A avaliação pressupõe a interpretação."))])
a02=A(uid,"Avaliação — Xenófanes e Heráclito",[
 SC(uid,1,"Em B15–B16, Xenófanes argumenta que:",["Os deuses não existem","Cada povo imagina deuses semelhantes a si, o que mostra a projeção humana nessas imagens","Os etíopes são mais religiosos","Os animais têm deuses"],"b","Crítica do antropomorfismo, não ateísmo.",["c03"],("INTERPRETATION",)),
 SC(uid,2,"Segundo B30, o cosmos:",["Foi criado por um deus","É fogo sempre vivo que se acende e se apaga com medida","É feito de átomos","É ilusão"],"b","Nem deus nem homem o fez.",["c01"],("KNOWLEDGE",)),
 TF(uid,3,"Há consenso de que «não se pode entrar duas vezes no mesmo rio» (B91) são as palavras exatas de Heráclito.",False,"Muitos estudiosos consideram B12 mais próximo do original e B91 uma paráfrase; a questão é debatida.",["c03"],("CRITICAL_ANALYSIS",)),
 SC(uid,3+1,"Em B50, Heráclito pede que se ouça:",["A ele mesmo","O logos","Os poetas","Os deuses de Homero"],"b","«Ouvindo não a mim, mas ao logos».",["c03"],("KNOWLEDGE",)),
 DQ(uid,5,"TEXT_INTERPRETATION","Com base nos fragmentos B12, B30 e B53, explique em que sentido Heráclito pode afirmar ao mesmo tempo que tudo muda e que há uma ordem estável no mundo. Use ao menos dois localizadores.",
  ["Explica a imagem do rio de B12 (mesmo rio, águas diferentes).","Relaciona o fogo de B30 à mudança com medida.","Propõe uma leitura de B53 (a guerra) apoiada no texto, relacionando-a à tensão entre opostos.","Usa ao menos dois localizadores e marca o que é interpretação."],
  "rub.interpretacao","Avalia-se a leitura dos fragmentos, não a adesão às teses de Heráclito.",["c03","c04"],("INTERPRETATION",))],rubric="rub.interpretacao",instr=INT)
# ---------- u03
uid=MOD+".u03"
u03=U(MOD,3,"Parmênides e Zenão: o ser e os paradoxos do movimento",2,
["Apresentar os dois caminhos do poema de Parmênides (B2, B6, B7).",
 "Reconstruir os sinais do que é no fragmento B8.",
 "Expor os paradoxos de Zenão e o que eles pretendiam mostrar."],
r"""
### O poema

Parmênides de Eleia escreveu em versos. Uma deusa apresenta ao jovem narrador dois **caminhos de investigação** (B2): o de que «é, e não é possível não ser», caminho da persuasão que acompanha a verdade, e o de que «não é, e é necessário não ser», que é inteiramente impensável, pois não se pode conhecer nem dizer o que não é. Em B6 e B7 aparece ainda um caminho dos mortais «de duas cabeças», que misturam ser e não ser e se deixam guiar pelo hábito dos sentidos.

### Os sinais do que é

Em B8, a deusa deduz os **sinais** do que é: é ingênito e imperecível (de onde viria? do que não é, que não pode ser pensado?), uno, contínuo, imóvel e completo. O argumento parte só da impossibilidade do não ser e chega a negar o nascimento, a morte, a mudança e a pluralidade. É um dos primeiros textos em que uma conclusão surpreendente é tirada por argumento, contra a evidência dos sentidos.

O que Parmênides quer dizer com «é» (existir? ser algo? ser verdadeiro?) e qual é o sujeito do verbo são questões muito discutidas. O fragmento B3 («pois o mesmo é pensar e ser») tem várias traduções e leituras.

### Zenão

Zenão de Eleia defende Parmênides atacando os adversários: se admitirem pluralidade e movimento, cairão em absurdos. Os paradoxos do movimento chegaram até nós pela *Física* de Aristóteles (VI, 9):

- **Dicotomia**: para percorrer uma distância é preciso primeiro percorrer a metade, e antes a metade da metade, e assim sem fim; o movimento nunca começaria.
- **Aquiles**: o mais rápido nunca alcança o mais lento que partiu na frente, porque precisa primeiro chegar aonde o outro estava, e o outro já avançou.
- **Flecha**: em cada instante, a flecha em voo ocupa um espaço igual a si e está em repouso; logo, está sempre em repouso.

A matemática das séries infinitas convergentes mostra que uma soma de infinitos termos pode ser finita, o que responde a parte do problema. Se isso dissolve os paradoxos ou apenas os reformula (como se completa uma infinidade de tarefas?) ainda é discutido em filosofia.
""",
[("dois-caminhos","Dois caminhos","Em Parmênides, o caminho do «é» e o do «não é», este impensável."),
 ("sinais-do-ser","Sinais do que é","Atributos deduzidos em B8: ingênito, imperecível, uno, contínuo, imóvel, completo."),
 ("reductio-zenao","Argumento de Zenão","Mostrar que a hipótese do adversário (pluralidade, movimento) leva a absurdos."),
 ("dicotomia","Dicotomia","Paradoxo segundo o qual, para percorrer uma distância, é preciso percorrer infinitas metades.")],
r"""
- O argumento de B8 contra o nascimento, em forma padrão: (1) se o que é nasceu, nasceu do que é ou do que não é; (2) não nasceu do que é (já seria); (3) não nasceu do que não é (o que não é não pode ser pensado nem dito); logo, (4) o que é não nasceu.
- Aquiles com números: se Aquiles corre a 10 m/s e a tartaruga a 1 m/s com 10 m de vantagem, a soma 10 + 1 + 0,1 + ... metros converge para 11,1... m, alcançados em pouco mais de 1,1 s.
""",
["Que premissa do argumento de B8 contra o nascimento você atacaria?",
 "A soma de uma série infinita resolve o paradoxo de Aquiles?",
 "O que Parmênides mostra sobre a relação entre razão e sentidos?"],
[("ref.dk.parmenides-zenao","REQUIRED","INTERMEDIARIA"),("ref.krs.presocraticos","COMPLEMENTARY","INTERMEDIARIA")],
[("Quais são os dois caminhos de B2?","O de que é e não pode não ser, e o de que não é."),
 ("Por que o caminho do «não é» é rejeitado?","Porque não se pode conhecer nem dizer o que não é."),
 ("Cite três sinais do que é em B8.","Por exemplo: ingênito, imperecível, imóvel."),
 ("O que pretendem os paradoxos de Zenão?","Mostrar que admitir pluralidade e movimento leva a absurdos.")],
[T(uid,1,"READING","Ler Parmênides e os testemunhos sobre Zenão","Leitura de DK 28 B2–B8 e DK 29 A25–A28.","Conhecer os textos eleatas.",
 "- Leia os fragmentos B2, B3, B6, B7 e B8 de Parmênides e os testemunhos sobre os paradoxos de Zenão.\n- No caderno, faça um resumo de leitura com o percurso do argumento de B8.",
 70,["ref.dk.parmenides-zenao"],"Resumo de leitura registrado.","Conhecimento dos textos eleatas.",["c03","c01"],RS("READING_SUMMARY")),
 T(uid,2,"LOGIC_EXERCISE","Reconstruir os argumentos de B8","Reconstrução de dois argumentos.","Aplicar a reconstrução lógica a Parmênides.",
 "- Reconstrua em forma padrão o argumento contra o nascimento e o argumento contra a divisibilidade.\n- Diga qual premissa cada um usa a partir de B2.\n- Registre no caderno como argumento.",
 50,["ref.dk.parmenides-zenao"],"Dois argumentos reconstruídos.","Domínio da estrutura argumentativa.",["c05","c03"],RS("ARGUMENT"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,3,"REFLECTION","Avaliar um paradoxo de Zenão","Reflexão sobre a dicotomia ou Aquiles.","Pensar criticamente sobre os paradoxos.",
 "- Escolha um paradoxo, reconstrua-o e discuta se a resposta matemática pelas séries convergentes o resolve.\n- Registre no caderno como reflexão.",
 45,["ref.dk.parmenides-zenao"],"Reflexão registrada.","Discussão crítica de um paradoxo.",["c04","c13"],RS("REFLECTION")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação objetiva.","Verificar a compreensão dos eleatas.","- Faça a avaliação depois das atividades.",25,[],"Avaliação da unidade enviada.","Evidência de compreensão.",["c03"],{"assessmentId":"asmt."+uid},pre(uid,2,"A avaliação pressupõe a reconstrução."))])
a03=A(uid,"Avaliação — Parmênides e Zenão",[
 SC(uid,1,"Em B2, o caminho do «não é» é rejeitado porque:",["É longo demais","Não se pode conhecer nem dizer o que não é","Contradiz os sentidos","Os deuses o proíbem"],"b","É inteiramente impensável.",["c03"],("INTERPRETATION",)),
 MC(uid,2,"Quais são sinais do que é em B8? (marque todas)",["Ingênito","Imóvel","Múltiplo","Contínuo"],["a","b","d"],"O que é é uno, não múltiplo.",["c01","c03"],("KNOWLEDGE",)),
 SC(uid,3,"Por onde conhecemos os paradoxos de Zenão do movimento?",["Por um livro completo de Zenão","Principalmente pela Física de Aristóteles (VI, 9)","Por Platão, na República","Por Diógenes Laércio apenas"],"b","Testemunhos, sobretudo aristotélicos.",["c03"],("KNOWLEDGE",)),
 SC(uid,4,"O objetivo dos paradoxos, segundo a unidade, é:",["Provar que o movimento é rápido","Mostrar que a hipótese da pluralidade e do movimento leva a absurdos","Ensinar matemática","Defender os sentidos"],"b","Defesa indireta de Parmênides.",["c05","c03"],("ARGUMENTATION",)),
 TF(uid,5,"O fragmento B3 («o mesmo é pensar e ser») admite mais de uma tradução e leitura.",True,"O fragmento tem várias traduções e leituras.",["c03"],("CRITICAL_ANALYSIS",))],kind="OBJECTIVE",instr=OBJ)
# ---------- u04
uid=MOD+".u04"
u04=U(MOD,4,"Pluralistas e atomistas: respostas a Parmênides",2,
["Apresentar as quatro raízes e as forças de Empédocles (B17).",
 "Explicar o papel do nous em Anaxágoras (B12).",
 "Expor o atomismo de Leucipo e Demócrito e o debate entre razão e sentidos (B9, B125)."],
r"""
### Salvar o mundo dos sentidos

Depois de Parmênides, vários pensadores aceitam que nada nasce do nada nem desaparece no nada, mas tentam salvar a mudança e a pluralidade. A estratégia comum é dizer que o que muda são **combinações** de coisas que, elas mesmas, não nascem nem perecem.

### Empédocles

Empédocles de Agrigento fala de quatro **raízes** (terra, água, ar e fogo) e de duas forças, **Amor** e **Discórdia**, que as unem e separam em ciclos (B17). Nascimento e morte são só mistura e separação.

### Anaxágoras

Anaxágoras de Clazômenas diz que «em tudo há uma porção de tudo» e que o **nous** (intelecto) é ilimitado, autônomo, não misturado com nada, e pôs em ordem todas as coisas (B12). Sócrates, no *Fédon* de Platão, conta que ficou decepcionado ao ler Anaxágoras: esperava que o nous explicasse por que é melhor que as coisas sejam como são, e encontrou explicações por ar, éter e água.

### Os atomistas

Leucipo e Demócrito de Abdera propõem que só há **átomos** (indivisíveis) e **vazio**. Os átomos diferem em forma, ordem e posição, e combinam-se de infinitas maneiras. Contra Parmênides, admitem que o vazio (o «não ser») existe. Em B9, Demócrito diz que doce, amargo, quente, frio e cor são «por convenção»; na realidade, átomos e vazio. Mas em B125 ele faz os sentidos responderem à mente: «Mente miserável, tiras de nós as tuas provas e queres nos derrubar? A nossa queda é a tua ruína.» O conhecimento das coisas invisíveis depende do que os sentidos mostram, e o próprio Demócrito reconhece a tensão.
""",
[("quatro-raizes","Quatro raízes","Terra, água, ar e fogo, que se misturam e separam em Empédocles."),
 ("amor-discordia","Amor e Discórdia","Forças que unem e separam as raízes em Empédocles."),
 ("nous","Nous","Intelecto que, segundo Anaxágoras, pôs em ordem todas as coisas."),
 ("atomos-vazio","Átomos e vazio","Princípios do atomismo: corpos indivisíveis e o espaço vazio em que se movem."),
 ("por-convencao","Por convenção","Em Demócrito, o estatuto das qualidades sensíveis, contraposto ao que é na realidade.")],
r"""
- Hoje dizemos que a cor depende da luz refletida e do olho. Há semelhança com B9, mas também diferença: o átomo da física moderna é divisível, e a ciência atual não se apoia nos argumentos de Demócrito.
- O diálogo de B125 é um exemplo antigo do problema de como a razão pode corrigir os sentidos se depende deles.
""",
["Os pluralistas resolvem o problema de Parmênides ou apenas o contornam?",
 "Por que Sócrates se decepciona com Anaxágoras?",
 "O dilema de B125 continua atual na ciência?"],
[("ref.dk.pluralistas","REQUIRED","INTERMEDIARIA"),("ref.platao.fedon.96-99","COMPLEMENTARY","INTERMEDIARIA"),("ref.krs.presocraticos","COMPLEMENTARY","INTERMEDIARIA")],
[("Quais são as raízes e as forças de Empédocles?","Terra, água, ar e fogo; Amor e Discórdia."),
 ("O que é o nous em Anaxágoras?","Intelecto não misturado que pôs em ordem todas as coisas."),
 ("O que diz B9 de Demócrito?","Qualidades sensíveis são por convenção; na realidade, átomos e vazio."),
 ("Que tensão B125 expressa?","A razão depende dos sentidos que pretende corrigir.")],
[T(uid,1,"READING","Ler os fragmentos dos pluralistas e atomistas","Leitura de DK 31 B17, 59 B12, 68 B9 e B125.","Conhecer os textos.",
 "- Leia os fragmentos indicados.\n- No caderno, faça um resumo de leitura: como cada autor responde à tese de que nada nasce do nada.",
 60,["ref.dk.pluralistas"],"Resumo de leitura registrado.","Conhecimento das respostas a Parmênides.",["c01","c03"],RS("READING_SUMMARY")),
 T(uid,2,"COMPARISON","Comparar as respostas a Parmênides","Quadro comparativo.","Comparar sistemas a partir de um mesmo problema.",
 "- Compare Empédocles, Anaxágoras e os atomistas: o que não nasce nem perece, o que explica a mudança e o que cada um concede a Parmênides.\n- Registre no caderno como comparação.",
 45,["ref.dk.pluralistas"],"Comparação registrada.","Comparação entre sistemas.",["c07","c04"],RS("COMPARISON"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,3,"INTERPRETATION","Interpretar B9 e B125","Interpretação do diálogo entre razão e sentidos.","Ler fragmentos em conjunto.",
 "- Explique como B9 e B125 se relacionam e se há contradição em Demócrito.\n- Registre no caderno como nota.",
 35,["ref.dk.pluralistas"],"Interpretação registrada.","Leitura conjunta de fragmentos.",["c03","c09"],RS("NOTE")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação mista.","Verificar a compreensão dos pluralistas.","- Faça a avaliação depois das atividades.",40,[],"Avaliação da unidade enviada.","Evidência de compreensão.",["c03"],{"assessmentId":"asmt."+uid},pre(uid,2,"A avaliação pressupõe a comparação."))])
a04=A(uid,"Avaliação — Pluralistas e atomistas",[
 SC(uid,1,"O que os pluralistas concedem a Parmênides?",["Que o movimento é ilusão","Que nada nasce do nada nem desaparece no nada","Que só há um ser","Nada"],"b","A mudança vira combinação do que não nasce.",["c01","c07"],("CRITICAL_ANALYSIS",)),
 SC(uid,2,"Segundo B12, o nous de Anaxágoras é:",["Misturado a todas as coisas","Não misturado e pôs em ordem todas as coisas","Uma das quatro raízes","O vazio"],"b","Ilimitado, autônomo, não misturado.",["c03"],("INTERPRETATION",)),
 TF(uid,3,"Os atomistas, contra Parmênides, admitem a existência do vazio.",True,"Átomos e vazio.",["c01"],("KNOWLEDGE",)),
 SC(uid,4,"No *Fédon*, Sócrates se decepciona com Anaxágoras porque:",["Ele nega o nous","Ele não usa o nous para explicar por que é melhor que as coisas sejam como são","Ele atribui ao nous a criação do mundo a partir do nada","Ele explica tudo por amor e ódio, como Empédocles"],"b","Esperava explicações pelo melhor.",["c03"],("INTERPRETATION",)),
 DQ(uid,5,"TEXT_INTERPRETATION","Explique a tensão entre os fragmentos B9 e B125 de Demócrito e proponha uma leitura que a torne coerente, indicando o que nela é interpretação sua.",
  ["Apresenta o conteúdo de B9 (convenção × átomos e vazio).","Apresenta a objeção dos sentidos em B125.","Propõe uma leitura coerente, apoiada no texto.","Marca o que é interpretação e usa os localizadores."],
  "rub.interpretacao","Qualquer leitura fundamentada pode obter o nível máximo.",["c03","c09"],("INTERPRETATION","CRITICAL_ANALYSIS"))],rubric="rub.interpretacao",instr=INT)
dump('disciplines/F02/modules/m01.json',M("f02",1,"Pré-socráticos e a pergunta pela physis","Os milésios, Xenófanes e Heráclito, Parmênides e Zenão, e as respostas pluralistas e atomistas, com atenção às fontes (fragmentos e testemunhos).",[u01,u02,u03,u04]))
json.dump([a01,a02,a03,a04],open('/home/user/gen/asm_f02_m01.json','w'),ensure_ascii=False)
