from helpers import *
MOD="f01.m03"
# ---------- u01
uid=MOD+".u01"
u01=U(MOD,1,"Ler um texto filosófico: problema, tese e argumento",1,
["Aplicar um roteiro de leitura em camadas a um texto filosófico.",
 "Identificar no *Eutífron* o problema, as definições propostas e as razões para rejeitá-las.",
 "Usar localizadores canônicos (Stephanus, Bekker, AT, Akademie) para citar textos clássicos."],
r"""
### Ler devagar, ler várias vezes

Textos filosóficos raramente se entregam numa primeira leitura. Não é defeito de quem lê: são textos que argumentam, retomam objeções, usam termos em sentido técnico e muitas vezes respondem a outros textos que não citam. Por isso vale ler em **camadas**:

1. **Leitura de reconhecimento**: de uma vez, sem parar, para saber do que se trata, quem fala (num diálogo, há personagens) e como o texto está dividido.
2. **Leitura analítica**: devagar, perguntando em cada parte: qual é o **problema** (a pergunta que move o texto)? Qual é a **tese** (a resposta proposta)? Quais são as **razões** (os argumentos)? Que **objeções** aparecem e como são respondidas?
3. **Leitura crítica**: só depois de reconstruir o texto com fidelidade, perguntar se os argumentos funcionam, o que pressupõem e o que deixam de fora.

Um erro comum é pular para a terceira camada: discordar (ou concordar) antes de ter entendido. Outro é confundir as vozes. Num diálogo de Platão, nem tudo o que um personagem diz é tese de Platão; às vezes uma definição é proposta justamente para ser refutada.

### Localizadores canônicos

Textos clássicos são citados por sistemas de numeração que não dependem da edição. Assim, «*Eutífron* 10a» indica o mesmo lugar em qualquer tradução que traga a margem.

- **Platão**: paginação de Stephanus (edição de Henri Estienne, 1578), número da página e letra da seção: *Apologia* 21d.
- **Aristóteles**: paginação de Bekker (edição de 1831), página, coluna e linha: *Metafísica* 982b12.
- **Descartes**: edição de Adam e Tannery (AT), volume e página: AT VII 22.
- **Kant**: edição da Academia (Akademie-Ausgabe, AA), volume e página; a *Crítica da razão pura* usa A e B para a primeira e a segunda edição.
- Muitos textos antigos e de outras tradições usam livro, capítulo e verso: *Analectos* 2.17; *Chāndogya Upaniṣad* 6.8.7.

Ao fazer anotações, registre sempre o localizador. É o que permite voltar ao texto e o que permite a outra pessoa conferir o que você afirma.

### O *Eutífron* como exercício

O *Eutífron* é um diálogo curto, situado pouco antes do julgamento de Sócrates. Eutífron vai processar o próprio pai, que deixou morrer um trabalhador que havia matado um escravo, e está seguro de que isso é piedoso. Sócrates, acusado de impiedade, pede-lhe então que diga **o que é o piedoso**, uma única característica que faça de todas as coisas piedosas piedosas.

O diálogo é uma sequência de definições propostas e examinadas. Eutífron primeiro dá um exemplo (o que ele está fazendo) em vez de uma definição; depois propõe que piedoso é o que é caro aos deuses; corrigido, propõe que é o que **todos** os deuses amam; mais adiante, que é a parte do justo que diz respeito ao cuidado com os deuses; e, pressionado, que é saber sacrificar e orar (14b–c), o que Sócrates reformula, por conta própria, como uma espécie de comércio entre deuses e seres humanos (14e). A discussão acaba voltando ao «caro aos deuses» (15b–c), e Sócrates observa que o argumento andou em círculo. Cada definição esbarra numa dificuldade, e o diálogo termina sem resposta, com Eutífron saindo apressado. Esse final em aporia é típico de vários diálogos curtos de Platão.

Ler o *Eutífron* com o roteiro acima é um bom treino: o problema está explícito (o que é o piedoso?), as teses são numeradas pelo próprio movimento do diálogo, e as razões contra cada uma são localizáveis.
""",
[("leitura-em-camadas","Leitura em camadas","Roteiro de leitura em três passagens: reconhecimento, análise (problema, tese, razões, objeções) e crítica."),
 ("localizador-canonico","Localizador canônico","Sistema de referência independente da edição (Stephanus, Bekker, AT, Akademie, livro e capítulo) usado para citar textos clássicos."),
 ("definicao-exemplo","Definição e exemplo","Distinção socrática: um exemplo mostra um caso; uma definição diz o que torna todos os casos daquilo o que são.")],
r"""
- «Coragem é não fugir da batalha» (exemplo de um caso) versus «coragem é a disposição de enfrentar o perigo quando há razão para isso» (proposta de definição). A segunda pode ser testada com contraexemplos; a primeira nem chega a responder à pergunta.
- Citar «Platão disse que piedoso é o que os deuses amam» é um erro de leitura: no *Eutífron*, quem propõe isso é Eutífron, e Sócrates o refuta.
""",
["Que diferença faz, para a sua leitura, saber que o *Eutífron* se passa pouco antes do julgamento de Sócrates?",
 "Por que um exemplo não basta como resposta à pergunta «o que é X?»",
 "Qual das camadas de leitura você costuma pular?"],
[("ref.platao.eutifron.integral","REQUIRED","INTRODUTORIA"),("ref.platao.apologia.integral","COMPLEMENTARY","INTRODUTORIA")],
[("Quais são as três camadas de leitura propostas?","Reconhecimento, análise (problema, tese, razões, objeções) e crítica."),
 ("O que indica «*Metafísica* 982b12»?","Paginação de Bekker: página 982, coluna b, linha 12."),
 ("Qual é a pergunta que move o *Eutífron*?","O que é o piedoso, a característica que torna piedosas todas as coisas piedosas."),
 ("Por que a primeira resposta de Eutífron não satisfaz Sócrates?","Porque é um exemplo, não uma definição.")],
[T(uid,1,"READING","Ler o Eutífron em duas camadas","Leitura integral do *Eutífron* (2a–16a), primeiro de reconhecimento e depois analítica.","Aplicar o roteiro de leitura em camadas a um diálogo completo.",
 "- Primeira leitura: de uma vez, anotando só quem fala e onde muda o assunto.\n- Segunda leitura: devagar, marcando cada definição proposta e o localizador onde aparece.\n- No caderno, faça um resumo de leitura com a situação inicial, as definições e o final.",
 120,["ref.platao.eutifron.integral"],"Resumo de leitura com a situação, as definições com localizadores e o final.","Visão estruturada do diálogo.",["c03"],RS("READING_SUMMARY")),
 T(uid,2,"INTERPRETATION","Montar a tabela de definições","Quadro das definições de piedoso e das objeções a cada uma.","Separar tese e razões contra a tese em cada etapa de um diálogo.",
 "- Para cada definição de piedoso proposta por Eutífron, registre: a formulação, o localizador, a objeção de Sócrates e se Eutífron a aceita.\n- Registre no caderno como nota (lista com um item por definição).",
 60,["ref.platao.eutifron.integral"],"Nota com todas as definições, localizadores e objeções.","Mapa das teses e objeções do diálogo.",["c03","c06"],RS("NOTE"),pre(uid,1,"Depende da leitura.")),
 T(uid,3,"CONCEPT_STUDY","Praticar localizadores canônicos","Exercício de citação com localizadores.","Fixar os sistemas de localização usados no curso.",
 "- Escreva cinco citações curtas (paráfrases bastam) dos textos já lidos na disciplina, cada uma com o localizador canônico correto.\n- Explique, para uma delas, como encontrá-la numa tradução diferente da sua.\n- Registre no caderno como nota.",
 30,["ref.platao.apologia.integral"],"Nota com cinco paráfrases localizadas e a explicação.","Uso correto dos localizadores canônicos.",["c03"],RS("NOTE")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação com questões objetivas e interpretação de texto.","Verificar a leitura do *Eutífron* e o uso de localizadores.","- Faça a avaliação depois das atividades.",40,[],"Avaliação da unidade enviada.","Evidência de leitura estruturada.",["c03"],{"assessmentId":"asmt."+uid},pre(uid,2,"A avaliação usa a tabela de definições."))])
a01=A(uid,"Avaliação — Ler um texto filosófico",[
 SC(uid,1,"«*Apologia* 21d» é uma referência pela paginação de:",["Bekker","Stephanus","Adam e Tannery","Akademie-Ausgabe"],"b","Platão é citado pela paginação de Stephanus.",["c03"]),
 SC(uid,2,"Por que a primeira resposta de Eutífron (o que ele está fazendo ao processar o pai) não satisfaz Sócrates?",["Porque é falsa","Porque é um exemplo, e Sócrates pede a característica comum a todas as coisas piedosas","Porque é impiedosa","Porque contradiz a lei"],"b","Sócrates pede uma definição, não um caso.",["c03","c04"],("INTERPRETATION",)),
 TF(uid,3,"Num diálogo de Platão, toda definição dita por um personagem deve ser lida como tese do próprio Platão.",False,"Muitas definições são propostas por interlocutores justamente para serem examinadas e refutadas.",["c03"],("INTERPRETATION",)),
 SC(uid,4,"Como termina o *Eutífron*?",["Com uma definição aceita por ambos","Sem resposta, com Eutífron saindo apressado","Com a condenação de Sócrates","Com Eutífron desistindo do processo por convicção"],"b","O diálogo termina em aporia.",["c03"]),
 DQ(uid,5,"TEXT_INTERPRETATION","Escolha duas definições de piedoso propostas por Eutífron. Para cada uma, apresente a formulação, o localizador aproximado e a dificuldade que Sócrates aponta. Diga, por fim, o que as duas dificuldades têm em comum, se tiverem algo.",
  ["Apresenta com fidelidade duas definições distintas do diálogo.","Indica localizadores (Stephanus) compatíveis com o texto.","Explica a objeção de Sócrates a cada uma.","Propõe uma relação entre as dificuldades, ou justifica que não há relação."],
  "rub.interpretacao","A resposta é avaliada pela fidelidade ao diálogo e pelo apoio textual.",["c03","c06"],("INTERPRETATION","CRITICAL_ANALYSIS"))],rubric="rub.interpretacao")
# ---------- u02
uid=MOD+".u02"
u02=U(MOD,2,"Reconstruir argumentos com caridade: o dilema de Eutífron",1,
["Reconstruir um argumento em forma padrão, com premissas explícitas e implícitas.",
 "Aplicar o princípio de caridade interpretativa.",
 "Reconstruir o chamado dilema de Eutífron (10a) e reconhecer que suas respostas são debatidas."],
r"""
### Reconstruir antes de avaliar

Reconstruir um argumento é reescrevê-lo de modo que suas partes fiquem visíveis: as **premissas** numeradas, uma por linha, e a **conclusão** depois delas. Num texto real, os argumentos vêm misturados com exemplos, digressões e retórica; algumas premissas nem são ditas, porque o autor as considera óbvias. Essas são as **premissas implícitas**, e explicitá-las é parte do trabalho.

A reconstrução é uma tarefa de interpretação, não de avaliação. Você ainda não está perguntando se o argumento é bom, mas o que ele diz. Por isso vale o **princípio de caridade**: entre as leituras possíveis de um texto, prefira a que torna o argumento mais forte e mais coerente com o resto do que o autor sustenta, desde que o texto a permita. A caridade não é gentileza; é condição de uma crítica que valha a pena. Refutar uma versão fraca de um argumento (o chamado «espantalho») não mostra nada sobre a versão forte.

### Um roteiro

1. Encontre a **conclusão**: o que o trecho quer estabelecer? Indicadores como «logo», «portanto», «segue-se que» ajudam.
2. Encontre as **razões** dadas para ela: indicadores como «porque», «pois», «dado que».
3. Escreva tudo em frases completas e independentes do contexto.
4. Pergunte: a conclusão se segue dessas razões? Se faltar um passo, acrescente a **premissa implícita** mais plausível que o autor aceitaria.
5. Confira com o texto: a reconstrução diz algo que o autor não diria? Se sim, ajuste.

### O dilema de Eutífron

Em *Eutífron* 10a, depois que Eutífron propõe que o piedoso é aquilo que todos os deuses amam, Sócrates faz a pergunta que ficou famosa: **o piedoso é amado pelos deuses porque é piedoso, ou é piedoso porque é amado pelos deuses?** Eutífron aceita a primeira alternativa. Sócrates então argumenta, numa passagem difícil (10a–11b), que, se os deuses amam o piedoso **porque** ele é piedoso, ser amado pelos deuses não pode ser aquilo que o torna piedoso; é apenas algo que lhe acontece. A definição teria indicado uma propriedade do piedoso, mas não a sua essência.

Uma reconstrução simplificada:

1. Se ser piedoso fosse o mesmo que ser amado pelos deuses, o piedoso seria piedoso porque é amado.
2. Mas (como Eutífron admitiu) os deuses amam o piedoso porque ele é piedoso.
3. Não pode valer, ao mesmo tempo, que X é amado porque é piedoso e que X é piedoso porque é amado (premissa implícita: a relação de explicação não é circular).
4. Logo, ser piedoso não é o mesmo que ser amado pelos deuses.

Essa estrutura, generalizada, é chamada de **dilema de Eutífron** e reaparece na filosofia da religião e na ética: os valores dependem de uma vontade (divina, ou de qualquer autoridade), ou essa vontade reconhece valores que existem independentemente dela? Há respostas para os dois lados e posições que recusam o dilema (por exemplo, as que identificam o bem com a natureza de Deus, e não com sua vontade). Essas respostas são estudadas na Filosofia da Religião e na Ética; aqui o objetivo é só reconstruir com fidelidade.
""",
[("premissa-implicita","Premissa implícita","Premissa não dita no texto, mas necessária para a conclusão se seguir e que o autor plausivelmente aceitaria."),
 ("principio-caridade","Princípio de caridade","Regra de interpretação: entre as leituras que o texto permite, preferir a que torna o argumento mais forte e coerente."),
 ("espantalho","Falácia do espantalho","Atacar uma versão enfraquecida de um argumento no lugar do argumento real."),
 ("dilema-eutifron","Dilema de Eutífron","Pergunta de *Eutífron* 10a: o piedoso é amado pelos deuses porque é piedoso, ou é piedoso porque é amado? Generalizada, pergunta se valores dependem de uma vontade.")],
r"""
- Texto: «Não devemos confiar nesse estudo, pois foi financiado por uma empresa interessada no resultado.» Premissa implícita: estudos financiados por partes interessadas tendem a ser enviesados. Explicitá-la permite discuti-la (às vezes é verdadeira, às vezes não).
- Leitura não caridosa: «Kant diz que devemos obedecer a qualquer ordem.» Leitura caridosa: Kant distingue o uso privado, que pode ser limitado, do uso público, que deve ser livre.
""",
["Lembre uma discussão em que alguém atacou um espantalho da sua posição. Como seria a versão forte?",
 "A estrutura do dilema de Eutífron se aplica a regras de uma empresa ou de uma família? Como?",
 "A caridade interpretativa tem limite? Quando uma leitura deixa de ser caridosa e passa a ser infiel ao texto?"],
[("ref.platao.eutifron.10a","REQUIRED","INTERMEDIARIA"),("ref.platao.eutifron.integral","COMPLEMENTARY","INTRODUTORIA")],
[("O que é uma premissa implícita?","Premissa não dita, necessária para a conclusão se seguir, que o autor plausivelmente aceitaria."),
 ("Formule o dilema de Eutífron.","O piedoso é amado pelos deuses porque é piedoso, ou é piedoso porque é amado? (10a)"),
 ("Por que a caridade interpretativa é condição de uma boa crítica?","Porque refutar uma versão fraca (espantalho) nada mostra sobre a versão forte.")],
[T(uid,1,"READING","Reler Eutífron 9e–11b","Leitura atenta da passagem do dilema.","Ler devagar uma passagem argumentativa difícil.",
 "- Releia 9e–11b, duas vezes.\n- No caderno, faça um resumo de leitura marcando a pergunta de 10a, a resposta de Eutífron e cada passo de Sócrates até 11b.",
 50,["ref.platao.eutifron.10a"],"Resumo de leitura com a pergunta, a resposta e os passos.","Leitura detalhada da passagem.",["c03"],RS("READING_SUMMARY")),
 T(uid,2,"LOGIC_EXERCISE","Reconstruir o argumento de Sócrates","Reconstrução em forma padrão de 10a–11b.","Aplicar o roteiro de reconstrução com premissas implícitas.",
 "- Reconstrua o argumento com suas palavras, em premissas numeradas e conclusão.\n- Marque qual premissa é implícita.\n- Compare com a reconstrução do texto da unidade: o que a sua acrescenta ou corrige?\n- Registre no caderno como argumento.",
 60,["ref.platao.eutifron.10a"],"Argumento registrado com premissas, premissa implícita marcada e comparação.","Reconstrução fiel e explícita.",["c05","c03"],RS("ARGUMENT"),pre(uid,1,"Depende da releitura.")),
 T(uid,3,"LOGIC_EXERCISE","Encontrar premissas implícitas","Exercício com argumentos do cotidiano.","Treinar a identificação de premissas implícitas e de espantalhos.",
 "- Recolha três argumentos curtos de jornais, redes sociais ou conversas.\n- Para cada um, escreva a conclusão, as premissas explícitas e a premissa implícita mais plausível.\n- Para um deles, escreva uma versão espantalho e a versão caridosa.\n- Registre no caderno como nota.",
 50,[],"Nota com os três argumentos analisados e o par espantalho/caridosa.","Domínio prático da reconstrução.",["c05","c06"],RS("NOTE")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação com questões objetivas e interpretação de texto.","Verificar a capacidade de reconstruir argumentos com caridade.","- Faça a avaliação depois das atividades.",40,[],"Avaliação da unidade enviada.","Evidência de reconstrução de argumentos.",["c03","c05"],{"assessmentId":"asmt."+uid},pre(uid,2,"A avaliação pressupõe a reconstrução."))])
a02=A(uid,"Avaliação — Reconstruir argumentos com caridade",[
 {**SC(uid,1,"No argumento «Esse estudo não é confiável, pois foi financiado por uma empresa interessada no resultado», marque o papel de cada parte.",[],"a","",["c05"]),"type":"ARGUMENT_MAPPING",
  "options":[{"id":"p1","text":"Esse estudo não é confiável"},{"id":"p2","text":"Foi financiado por uma empresa interessada no resultado"},{"id":"p3","text":"Estudos financiados por partes interessadas tendem a ser enviesados"}],
  "answerKey":{"p1":"CONCLUSAO","p2":"PREMISSA","p3":"PREMISSA_IMPLICITA"},"explanationMarkdown":"A conclusão vem antes do indicador «pois»; a razão dada é a premissa explícita; a generalização que liga as duas é implícita.","dimensions":["ARGUMENTATION","INTERPRETATION"]},
 SC(uid,2,"Qual é a pergunta de *Eutífron* 10a?",["O que é a justiça?","O piedoso é amado pelos deuses porque é piedoso, ou é piedoso porque é amado?","Os deuses existem?","É piedoso processar o próprio pai?"],"b","É a formulação que ficou conhecida como dilema de Eutífron.",["c03"]),
 SC(uid,3,"O princípio de caridade recomenda:",["Concordar com o autor","Preferir, entre as leituras que o texto permite, a que torna o argumento mais forte e coerente","Ignorar as passagens obscuras","Atribuir ao autor a melhor tese possível, mesmo que o texto não a permita"],"b","A caridade tem limite: a leitura precisa ser permitida pelo texto.",["c03","c13"],("INTERPRETATION",)),
 SC(uid,4,"«Você defende mais ciclovias na cidade? Então quer proibir os carros.» Que falha de raciocínio isso exemplifica?",["Princípio de caridade","Espantalho","Dedução válida","Premissa implícita legítima"],"b","Atribui ao interlocutor uma posição mais fraca ou extrema do que a defendida.",["c06"],("CRITICAL_ANALYSIS",)),
 DQ(uid,5,"TEXT_INTERPRETATION","Reconstrua em premissas numeradas e conclusão o argumento de Sócrates em *Eutífron* 10a–11b contra a definição «piedoso é o que todos os deuses amam». Indique qual premissa é implícita.",
  ["Apresenta a pergunta de 10a e a escolha de Eutífron.","Reconstrói os passos até a conclusão de que ser amado pelos deuses não é o que torna algo piedoso.","Identifica a premissa implícita (por exemplo, a não circularidade da explicação).","Mantém a reconstrução fiel ao texto, sem acrescentar teses de Platão sobre a existência ou natureza dos deuses."],
  "rub.interpretacao","A questão avalia a reconstrução, não a posição do estudante sobre religião ou sobre o dilema.",["c03","c05"],("INTERPRETATION","ARGUMENTATION")),
 SC(uid,6,"«Eutífron admitiu que os deuses amam o piedoso porque ele é piedoso; logo, ser amado pelos deuses não é o que torna algo piedoso.» Que premissa implícita completa o argumento?",["Os deuses existem","Uma coisa não pode ser, ao mesmo tempo, a razão e a consequência de outra","Eutífron é piedoso","Todos os deuses concordam entre si"],"b","É a não circularidade da explicação: se ser piedoso explica o amor dos deuses, o amor dos deuses não pode explicar o ser piedoso. As outras opções não ligam a premissa à conclusão.",["c05","c03"],("ARGUMENTATION",))],rubric="rub.interpretacao")
# ---------- u03
uid=MOD+".u03"
u03=U(MOD,3,"Resumo, fichamento e caderno filosófico",1,
["Distinguir resumo, fichamento (citação, paráfrase, comentário) e mapa de argumento.",
 "Explicar o conselho de Sêneca sobre ler poucos autores a fundo e transformar o que se lê.",
 "Aplicar regras de honestidade intelectual: distinguir citação, paráfrase e ideia própria, sempre com a fonte."],
r"""
### Por que anotar

Quem lê filosofia sem escrever esquece depressa e, pior, tende a confundir o que leu com o que pensou. Anotar é uma forma de pensar com o texto: obriga a decidir o que é central, a reformular com as próprias palavras e a perceber o que não se entendeu. O caderno deste aplicativo existe para isso.

### Três formas de registro

- **Resumo**: reconstrói, com suas palavras e de forma bem mais curta, o problema, a tese e os argumentos de um texto, na ordem do texto ou na ordem lógica. Um bom resumo não traz opinião; pode ser conferido por quem leu o original.
- **Fichamento**: registra trechos específicos com o localizador e separa, de modo visível, três coisas: a **citação** (as palavras do autor, entre aspas), a **paráfrase** (a ideia do autor com suas palavras) e o **comentário** (o que você pensa sobre ela). Misturar as três é a origem da maioria dos plágios involuntários.
- **Mapa de argumento**: apresenta premissas e conclusão, com setas ou numeração, como você fez nas unidades anteriores.

### Sêneca: poucos livros, bem digeridos

O filósofo estoico Sêneca, nas *Cartas a Lucílio* (século I), dá dois conselhos que continuam atuais. Na carta 2, adverte contra ler muitos autores e livros de toda espécie de modo dispersivo: quem está em toda parte não está em lugar nenhum, e o alimento que não se fixa não nutre. É melhor demorar-se em poucos autores e, de cada leitura, retirar uma ideia para meditar no dia.

Na carta 84, compara a leitura ao trabalho das abelhas, que recolhem o néctar de muitas flores e o transformam em mel. Quem lê deve separar o que recolheu e depois, pelo próprio esforço, fundi-lo num produto que seja seu, de modo que se veja de onde veio sem que seja mera cópia. A imagem complementa a primeira carta: não se trata de ler pouco por ler pouco, mas de transformar o que se lê.

O historiador Pierre Hadot, cuja obra está entre as leituras complementares, insistiu que na Antiguidade a filosofia era antes de tudo um **modo de vida**, e que práticas como a releitura, a anotação e a meditação diária faziam parte dela. O caderno filosófico continua essa tradição, sem precisar aderir às doutrinas estoicas.

### Honestidade intelectual

Algumas regras simples valem para todo o curso:

1. Toda citação literal vai entre aspas, com autor, obra e localizador.
2. Paráfrase também tem fonte: reformular não torna a ideia sua.
3. Sua opinião aparece marcada como sua («penso que», «a meu ver», ou uma seção «comentário»).
4. Citações de obras protegidas por direito autoral devem ser curtas; o resto é paráfrase.
5. Quando não tiver certeza da fonte, diga que não tem certeza em vez de inventar.

Seguir essas regras não é formalidade: é o que permite que outra pessoa confira o que você diz, que é a base de qualquer discussão filosófica.
""",
[("resumo","Resumo","Reconstrução breve, com as próprias palavras, do problema, da tese e dos argumentos de um texto, sem opinião."),
 ("fichamento","Fichamento","Registro de trechos com localizador que separa citação, paráfrase e comentário."),
 ("parafrase","Paráfrase","Ideia de um autor reformulada com as próprias palavras; continua exigindo a indicação da fonte."),
 ("honestidade-intelectual","Honestidade intelectual","Conjunto de práticas que permite conferir o que se afirma: indicar fontes, marcar citações e opiniões, admitir incerteza.")],
r"""
Um fichamento de *Apologia* 38a poderia ser:

- **Citação** (curta, entre aspas e com a indicação da tradução): «a vida sem exame não é digna de ser vivida» [tradução nossa] (*Apologia* 38a).
- **Paráfrase**: para Sócrates, uma vida em que não se examinam as próprias opiniões e escolhas perde aquilo que a torna propriamente humana.
- **Comentário**: a frase parece exigente demais para quem vive em condições duras; seria possível uma vida boa sem exame filosófico? Retomar na unidade sobre o valor da filosofia.
""",
["Qual das três formas de registro você mais usa? Qual menos?",
 "O conselho da carta 2 (ler poucos autores) combina com um curso de filosofia que apresenta muitos autores? Como conciliar?",
 "Já confundiu, numa anotação sua, uma ideia sua com a de um autor? Como evitar?"],
[("ref.seneca.cartas.2-84","REQUIRED","INTRODUTORIA"),("ref.hadot.filosofia-antiga.integral","COMPLEMENTARY","INTERMEDIARIA")],
[("Qual a diferença entre resumo e fichamento?","Resumo reconstrói o texto todo sem opinião; fichamento registra trechos com localizador e separa citação, paráfrase e comentário."),
 ("Que imagem Sêneca usa na carta 84?","A das abelhas que recolhem néctar de muitas flores e o transformam em mel."),
 ("Paráfrase precisa de fonte? Por quê?","Sim: reformular não torna a ideia sua.")],
[T(uid,1,"READING","Ler as cartas 2 e 84 de Sêneca","Leitura das *Cartas a Lucílio* 2 e 84.","Conhecer uma reflexão antiga sobre como ler.",
 "- Leia as cartas 2 e 84.\n- No caderno, faça um resumo de leitura de cada uma (até 150 palavras cada), sem opinião.",
 50,["ref.seneca.cartas.2-84"],"Dois resumos de leitura registrados.","Resumos fiéis das duas cartas.",["c03"],RS("READING_SUMMARY")),
 T(uid,2,"SUMMARY","Fazer um fichamento completo","Fichamento de uma passagem já lida na disciplina.","Praticar a separação entre citação, paráfrase e comentário.",
 "- Escolha uma passagem de um texto já lido (*Apologia*, *Teeteto*, Russell, Kant ou Sêneca).\n- Faça um fichamento com as três partes visivelmente separadas e o localizador.\n- Registre no caderno como nota.",
 40,["ref.seneca.cartas.2-84"],"Fichamento registrado com citação, paráfrase, comentário e localizador.","Fichamento que outra pessoa poderia conferir.",["c03"],RS("NOTE"),pre(uid,1,"Usa a leitura de Sêneca como modelo.")),
 T(uid,3,"REVIEW","Revisar o caderno da disciplina","Revisão das anotações feitas até aqui.","Aplicar as regras de honestidade intelectual às próprias anotações.",
 "- Releia as anotações que você fez nesta disciplina.\n- Verifique se cada citação tem aspas e localizador, se as paráfrases têm fonte e se as opiniões estão marcadas.\n- Corrija o que for preciso e registre no caderno uma reflexão sobre o que mudou (até 200 palavras).",
 40,[],"Anotações revisadas e reflexão registrada.","Caderno conforme às regras de honestidade intelectual.",["c15"],RS("REFLECTION")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação com questões objetivas e interpretação de texto.","Verificar a compreensão das formas de registro e das regras de honestidade.","- Faça a avaliação depois das atividades.",30,[],"Avaliação da unidade enviada.","Evidência de domínio das práticas de registro.",["c03"],{"assessmentId":"asmt."+uid},pre(uid,1,"A avaliação pressupõe a leitura."))])
a03=A(uid,"Avaliação — Resumo, fichamento e caderno",[
 {**SC(uid,1,"Associe cada trecho de anotação ao seu tipo.",[],"a","",["c03"]),"type":"MATCHING",
  "options":[{"id":"t1","text":"«A vida sem exame não é digna de ser vivida» (Apologia 38a)"},{"id":"t2","text":"Para Sócrates, viver sem examinar as próprias opiniões é perder algo essencial (Apologia 38a)"},{"id":"t3","text":"A meu ver, a exigência parece alta demais para quem vive em condições duras"},
             {"id":"k1","text":"Citação"},{"id":"k2","text":"Paráfrase"},{"id":"k3","text":"Comentário"}],
  "answerKey":{"t1":"k1","t2":"k2","t3":"k3"},"explanationMarkdown":"Palavras do autor entre aspas são citação; a ideia com outras palavras e fonte é paráfrase; a opinião marcada é comentário."},
 SC(uid,2,"Na carta 84, a imagem das abelhas ensina que:",["Deve-se ler um único livro a vida inteira","Deve-se recolher de várias leituras e transformar o recolhido em algo próprio","A leitura é inútil","Deve-se copiar literalmente os bons autores"],"b","As abelhas recolhem néctar de muitas flores e o transformam em mel.",["c03"],("INTERPRETATION",)),
 TF(uid,3,"Uma paráfrase dispensa a indicação da fonte, porque usa as próprias palavras de quem escreve.",False,"Reformular não torna a ideia sua: a fonte continua necessária.",["c15"]),
 SC(uid,4,"Qual destas práticas é recomendada quando você não tem certeza da fonte de uma ideia?",["Atribuí-la ao autor mais famoso do tema","Inventar um localizador aproximado","Dizer que não tem certeza da fonte","Apresentá-la como sua"],"c","Admitir a incerteza é parte da honestidade intelectual.",["c15"]),
 DQ(uid,5,"SHORT_ANSWER","Explique com suas palavras a diferença entre o conselho da carta 2 e a imagem da carta 84 de Sêneca, e diga como as duas se complementam.",
  ["Carta 2: evitar a leitura dispersiva, demorar-se em poucos autores e retirar uma ideia para meditar.","Carta 84: recolher de várias fontes e transformar o recolhido em algo próprio, como as abelhas.","Mostra que as duas convergem na ideia de que ler é assimilar e transformar, não acumular."],
  "rub.interpretacao","A resposta é avaliada pela fidelidade às duas cartas.",["c03"],("INTERPRETATION",))],rubric="rub.interpretacao")
dump('disciplines/F01/modules/m03.json',M("f01",3,"Como ler, resumir e anotar um texto filosófico","Leitura em camadas, localizadores canônicos, reconstrução de argumentos com caridade, formas de registro e honestidade intelectual, a partir do *Eutífron* de Platão e das cartas de Sêneca.",[u01,u02,u03]))
import json
json.dump([a01,a02,a03],open('/home/user/gen/asm_m03.json','w'),ensure_ascii=False)
