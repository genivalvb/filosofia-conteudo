import helpers; helpers.LOTE_EM_REVISAO()
from helpers import *
import json
MOD="f07.m01"
# ---------- u01
uid=MOD+".u01"
u01=U(MOD,1,"O que é um argumento",1,
["Distinguir argumento de explicação, descrição e mera afirmação.",
 "Identificar premissas e conclusão com a ajuda de indicadores e do contexto.",
 "Pôr um argumento em forma padrão, explicitando premissas implícitas.",
 "Distinguir argumentos que pretendem ser dedutivos dos que pretendem apenas tornar a conclusão provável."],
r"""
### Razões para uma conclusão

Um **argumento** é um conjunto de afirmações em que uma delas, a **conclusão**, é apresentada como apoiada pelas outras, as **premissas**. A palavra «argumento» também é usada para discussões acaloradas, mas aqui o sentido é técnico: argumentar é oferecer razões. Por isso nem todo texto que contém várias frases é um argumento. Uma **descrição** diz como algo é («a sala tem três janelas»). Uma **explicação** diz por que algo aconteceu, tomando o fato como certo («a rua alagou porque choveu duas horas»). Um argumento procura **convencer** de algo que ainda está em questão («deve ter chovido muito, porque a rua alagou»). A mesma palavra «porque» aparece nos dois últimos casos; o que muda é o que está em dúvida.

### Encontrar a conclusão

Comece pela pergunta: o que o texto quer que eu aceite? Indicadores ajudam, mas não decidem sozinhos. Antes da conclusão costumam vir «logo», «portanto», «por isso», «segue-se que»; antes das premissas, «porque», «pois», «dado que», «uma vez que». Muitas vezes, porém, a conclusão vem primeiro, ou nem é dita, e é preciso tirá-la do contexto. Um teste simples é perguntar se a frase poderia ser seguida de «e a razão é que...»: se puder, ela é candidata a conclusão.

### Forma padrão

Pôr um argumento em **forma padrão** é escrevê-lo com as premissas numeradas, cada uma numa linha, e a conclusão por último, depois de um traço:

1. Todo ser humano é mortal.
2. Sócrates é um ser humano.
———
3. Logo, Sócrates é mortal.

Na linguagem comum, quase sempre falta alguma premissa, porque quem fala a considera óbvia. Uma **premissa implícita** deve ser acrescentada quando a conclusão não se segue sem ela e quando o autor plausivelmente a aceitaria. Esse cuidado, que você já praticou em F01, impede tanto o espantalho (atribuir ao autor uma premissa absurda) quanto a leitura generosa demais (atribuir-lhe uma premissa que ele recusaria).

### Dedução e outras formas de apoio

Aristóteles abre os *Analíticos anteriores* definindo o silogismo como um discurso em que, postas certas coisas, algo diferente delas se segue **necessariamente** pelo fato de elas serem o caso (I, 1, 24b18–20). Essa ideia de necessidade marca os argumentos **dedutivos**: se as premissas forem verdadeiras, a conclusão não pode ser falsa. Muitos argumentos legítimos não pretendem tanto. «Nos últimos vinte anos, todos os verões foram secos nesta região; logo, o próximo provavelmente será seco» pretende apenas tornar a conclusão **provável**. Esses argumentos (indutivos, por analogia, por melhor explicação) são estudados no módulo 4. Avaliar um argumento começa por perceber o que ele pretende: cobrar necessidade de um argumento que só promete probabilidade é um erro de leitura, e aceitar como necessária uma conclusão apenas provável também.
""",
[("argumento","Argumento","Conjunto de afirmações em que uma (a conclusão) é apresentada como apoiada pelas outras (as premissas)."),
 ("premissa","Premissa","Afirmação apresentada como razão para aceitar a conclusão."),
 ("conclusao","Conclusão","Afirmação que o argumento procura estabelecer a partir das premissas."),
 ("forma-padrao","Forma padrão","Apresentação do argumento com premissas numeradas, uma por linha, e a conclusão por último."),
 ("deducao","Argumento dedutivo","Argumento que pretende que, sendo verdadeiras as premissas, a conclusão não possa ser falsa.")],
r"""
- **Explicação, não argumento**: «O pão cresceu porque o fermento produziu gás.» Ninguém duvida de que o pão cresceu; o texto explica a causa.
- **Argumento**: «O fermento deve estar vencido, porque o pão não cresceu.» A conclusão (o fermento está vencido) está em questão e é apoiada por uma razão.
- **Premissa implícita**: «Ele é médico, então sabe o que diz sobre vacinas.» Premissa implícita plausível: médicos costumam ser fontes confiáveis sobre vacinas. Explicitá-la permite discuti-la.
""",
["Pense numa discussão recente. Qual era a conclusão de cada lado? Ela foi dita ou ficou implícita?",
 "Por que a mesma palavra «porque» pode introduzir uma explicação ou uma premissa?",
 "É sempre desonesto deixar premissas implícitas? Quando isso é razoável?"],
[("ref.aristoteles.analiticos.a1","REQUIRED","INTRODUTORIA"),("ref.forallx.tfl","COMPLEMENTARY","INTRODUTORIA")],
[("Qual a diferença entre explicar e argumentar?","Na explicação o fato é aceito e se diz por que ocorreu; no argumento a conclusão está em questão e é apoiada por razões."),
 ("Como Aristóteles define o silogismo em *Analíticos anteriores* I, 1?","Discurso em que, postas certas coisas, algo diferente delas se segue necessariamente por elas serem o caso (24b18–20)."),
 ("Quando se deve acrescentar uma premissa implícita?","Quando a conclusão não se segue sem ela e o autor plausivelmente a aceitaria."),
 ("O que distingue um argumento dedutivo de um que só pretende probabilidade?","O dedutivo pretende que a conclusão não possa ser falsa se as premissas forem verdadeiras.")],
[T(uid,1,"READING","Ler a definição de silogismo","Leitura de *Analíticos anteriores* I, 1.","Conhecer a primeira definição sistemática de inferência necessária.",
 "- Leia o capítulo 1 do Livro I, com atenção a 24b18–20.\n- No caderno, faça um resumo de leitura: o que Aristóteles chama de premissa, de termo e de silogismo, e o que significa «seguir-se necessariamente».",
 60,["ref.aristoteles.analiticos.a1"],"Resumo de leitura registrado com as três definições.","Compreensão da definição aristotélica de silogismo.",["c04","c05"],RS("READING_SUMMARY")),
 T(uid,2,"LOGIC_EXERCISE","Separar argumentos de explicações","Exercício de identificação.","Reconhecer argumentos em textos comuns.",
 "- Recolha dez trechos curtos (notícias, anúncios, conversas, textos lidos em F01).\n- Para cada um, diga se é argumento, explicação ou descrição, justificando em uma frase.\n- Para os argumentos, sublinhe a conclusão e os indicadores.\n- Registre no caderno como nota.",
 50,[],"Nota com os dez trechos classificados e as conclusões marcadas.","Capacidade de distinguir argumento de explicação e descrição.",["c05","c06"],RS("NOTE")),
 T(uid,3,"LOGIC_EXERCISE","Pôr argumentos em forma padrão","Reconstrução de três argumentos com premissas implícitas.","Praticar a forma padrão e a explicitação de premissas implícitas.",
 "- Escolha três argumentos da atividade anterior.\n- Escreva cada um em forma padrão, marcando com [implícita] as premissas que você acrescentou.\n- Diga, para cada um, se ele pretende ser dedutivo ou apenas tornar a conclusão provável.\n- Registre no caderno como argumento.",
 50,[],"Três argumentos em forma padrão, com premissas implícitas marcadas e o tipo pretendido.","Domínio da forma padrão.",["c05"],RS("ARGUMENT"),pre(uid,2,"Usa os argumentos identificados na atividade anterior.")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação objetiva e de mapeamento de argumento.","Verificar a identificação de argumentos, premissas e conclusões.","- Faça a avaliação depois das atividades.",40,[],"Avaliação da unidade enviada.","Evidência de reconhecimento de argumentos.",["c05"],{"assessmentId":"asmt."+uid},pre(uid,3,"A avaliação pressupõe a forma padrão."))])
a01=A(uid,"Avaliação — O que é um argumento",[
 SC(uid,1,"Qual destes trechos é um argumento, e não uma explicação?",["A ponte caiu porque o rio subiu demais","O motor parou porque acabou a gasolina","Deve ter acabado a gasolina, porque o motor parou e o marcador está no zero","A planta murchou porque ficou sem água"],"c","Nos outros, o fato é aceito e se explica a causa; em (c), a conclusão (acabou a gasolina) está em questão e é apoiada por razões.",["c05"],("ARGUMENTATION",)),
 {**SC(uid,2,"Marque o papel de cada parte do argumento: «Ana não pode ter ido à festa, pois estava de plantão no hospital.»",[],"a","",["c05"]),"type":"ARGUMENT_MAPPING",
  "options":[{"id":"p1","text":"Ana não pode ter ido à festa"},{"id":"p2","text":"Ana estava de plantão no hospital"},{"id":"p3","text":"Quem está de plantão no hospital não pode estar numa festa ao mesmo tempo"}],
  "answerKey":{"p1":"CONCLUSAO","p2":"PREMISSA","p3":"PREMISSA_IMPLICITA"},"explanationMarkdown":"A conclusão vem antes de «pois»; a razão dada é a premissa explícita; a generalização que liga as duas não foi dita.","dimensions":["ARGUMENTATION"]},
 SC(uid,3,"Segundo *Analíticos anteriores* I, 1, num silogismo a conclusão:",["É uma das premissas repetida","Segue-se necessariamente das premissas, por elas serem o caso","É provável, dadas as premissas","Depende da autoridade de quem fala"],"b","É a definição de 24b18–20.",["c04","c03"],("KNOWLEDGE","INTERPRETATION")),
 SC(uid,4,"«Todos os gatos que observei gostam de peixe; logo, o próximo gato que eu encontrar provavelmente gostará.» Esse argumento pretende:",["Que a conclusão seja necessária","Que a conclusão seja provável","Explicar por que os gatos gostam de peixe","Definir o que é um gato"],"b","O próprio «provavelmente» indica que o argumento não pretende necessidade.",["c05"],("ARGUMENTATION",)),
 TF(uid,5,"Toda frase que contém a palavra «porque» introduz uma premissa.",False,"«Porque» também introduz explicações, em que o fato é aceito e se diz a causa.",["c05"],("KNOWLEDGE",))],kind="OBJECTIVE",instr=OBJ)
# ---------- u02
uid=MOD+".u02"
u02=U(MOD,2,"Validade, solidez e contraexemplo",1,
["Definir validade e solidez e distinguir as duas.",
 "Mostrar que um argumento é inválido construindo um contraexemplo.",
 "Explicar o problema apresentado por Lewis Carroll em «What the Tortoise Said to Achilles».",
 "Avaliar a verdade das premissas separadamente da validade."],
r"""
### Validade

Um argumento dedutivo é **válido** quando é impossível que as premissas sejam verdadeiras e a conclusão falsa. A validade não diz que as premissas são verdadeiras; diz que **se** forem, a conclusão também será. Por isso um argumento pode ser válido com premissas falsas:

1. Toda baleia é peixe.
2. Todo peixe respira por guelras.
———
3. Logo, toda baleia respira por guelras.

As duas premissas são falsas, e a conclusão também, mas a conclusão se segue: quem aceitasse as premissas teria de aceitar a conclusão. E um argumento pode ter premissas e conclusão verdadeiras e ser inválido: «Todo cão é mamífero; alguns mamíferos voam; logo, nenhum cão voa» tem premissas e conclusão verdadeiras, mas a conclusão não se segue das premissas.

### Solidez

Um argumento é **sólido** quando é válido **e** todas as suas premissas são verdadeiras. Só um argumento sólido garante a verdade da conclusão. Avaliar um argumento dedutivo, portanto, tem duas perguntas separadas: a conclusão se segue? (validade, uma questão lógica) e as premissas são verdadeiras? (uma questão que pode ser empírica, conceitual, moral...). Misturar as duas é fonte de muita confusão: rejeitar um argumento válido só porque não se gosta da conclusão, ou aceitar um inválido porque se concorda com ela.

### O método do contraexemplo

Como mostrar que um argumento é inválido? Encontrando um **contraexemplo**: um argumento com a **mesma forma** e premissas claramente verdadeiras, mas conclusão claramente falsa. Se a forma admite esse caso, ela não garante a conclusão.

- Argumento: «Se chover, a rua fica molhada. A rua está molhada. Logo, choveu.»
- Mesma forma: «Se Pelé nasceu em São Paulo, nasceu no Brasil. Pelé nasceu no Brasil. Logo, nasceu em São Paulo.» (Pelé nasceu em Três Corações, Minas Gerais.) Premissas verdadeiras, conclusão falsa: a forma é inválida.

O contraexemplo prova invalidade; não encontrar contraexemplo não prova validade. Para provar validade, são precisos os métodos dos próximos módulos (tabelas de verdade, dedução natural).

### A Tartaruga e Aquiles

Em 1895, Lewis Carroll publicou na revista *Mind* um diálogo curto. Aquiles apresenta à Tartaruga um argumento válido (de A e B segue-se Z). A Tartaruga aceita A e B, mas pede que se acrescente, como nova premissa, «se A e B são verdadeiras, Z é verdadeira» (C). Aceita C também, e pede outra premissa: «se A, B e C são verdadeiras, Z é verdadeira» (D). E assim por diante, sem fim. A lição mais comum tirada do texto é que uma **regra de inferência** não pode ser tratada como mais uma premissa: se toda passagem de premissas a conclusão exigisse uma premissa a mais que a autorizasse, nenhuma conclusão jamais seria alcançada. O que a regra autoriza é o próprio passo. A interpretação exata do diálogo continua discutida, e há leituras que o ligam à justificação da dedução e à diferença entre saber uma regra e saber usá-la.
""",
[("validade","Validade","Propriedade de um argumento em que é impossível as premissas serem verdadeiras e a conclusão falsa."),
 ("solidez","Solidez","Propriedade de um argumento válido cujas premissas são todas verdadeiras."),
 ("contraexemplo","Contraexemplo","Argumento de mesma forma com premissas verdadeiras e conclusão falsa; prova que a forma é inválida."),
 ("regra-inferencia","Regra de inferência","Norma que autoriza passar de premissas de certa forma a uma conclusão; não é mais uma premissa do argumento.")],
r"""
- **Válido e não sólido**: «Se a Lua é feita de queijo, ela é comestível. A Lua é feita de queijo. Logo, é comestível.» A forma é válida; a segunda premissa é falsa.
- **Inválido com conclusão verdadeira**: «Alguns brasileiros são médicos. Alguns médicos são mulheres. Logo, alguns brasileiros são mulheres.» A conclusão é verdadeira, mas não se segue: veja a mesma forma com outros termos: «Alguns cães são animais. Alguns animais são gatos. Logo, alguns cães são gatos.» Premissas verdadeiras, conclusão falsa.
""",
["Por que é útil separar a pergunta sobre a validade da pergunta sobre a verdade das premissas?",
 "Você consegue lembrar de uma situação em que aceitou um argumento porque concordava com a conclusão?",
 "O que a Tartaruga quer mostrar? Ela tem razão em pedir mais premissas?"],
[("ref.carroll.tartaruga.integral","REQUIRED","INTRODUTORIA"),("ref.aristoteles.analiticos.a1","COMPLEMENTARY","INTRODUTORIA"),("ref.forallx.tfl","COMPLEMENTARY","INTRODUTORIA")],
[("Defina validade.","É impossível que as premissas sejam verdadeiras e a conclusão falsa."),
 ("Qual a diferença entre um argumento válido e um sólido?","O sólido é válido e tem todas as premissas verdadeiras."),
 ("O que prova um contraexemplo?","Que a forma do argumento é inválida: mesma forma, premissas verdadeiras, conclusão falsa."),
 ("Qual a lição mais comum do diálogo de Carroll?","Uma regra de inferência não pode ser tratada como mais uma premissa, sob pena de regresso infinito.")],
[T(uid,1,"READING","Ler o diálogo da Tartaruga","Leitura de «What the Tortoise Said to Achilles» (1895).","Ler um texto clássico curto sobre a natureza da inferência.",
 "- Leia o diálogo inteiro (é curto).\n- No caderno, faça um resumo de leitura: o argumento inicial, o que a Tartaruga aceita, o que ela pede a cada passo e por que a série não termina.",
 50,["ref.carroll.tartaruga.integral"],"Resumo de leitura registrado.","Compreensão do regresso apresentado no diálogo.",["c03","c05"],RS("READING_SUMMARY")),
 T(uid,2,"LOGIC_EXERCISE","Classificar argumentos quanto à validade e à solidez","Exercício com oito argumentos.","Separar validade e verdade das premissas.",
 "- Escreva oito argumentos curtos: dois válidos e sólidos, dois válidos e não sólidos, dois inválidos com conclusão verdadeira, dois inválidos com conclusão falsa.\n- Explique cada classificação em uma frase.\n- Registre no caderno como nota.",
 60,[],"Nota com os oito argumentos e as justificativas.","Domínio da distinção entre validade e solidez.",["c05","c04"],RS("NOTE")),
 T(uid,3,"LOGIC_EXERCISE","Refutar por contraexemplo","Construção de contraexemplos.","Aplicar o método do contraexemplo.",
 "- Para cada forma abaixo, construa um contraexemplo com premissas obviamente verdadeiras e conclusão obviamente falsa: (a) Se P então Q; Q; logo P. (b) Se P então Q; não P; logo não Q. (c) Alguns A são B; alguns B são C; logo alguns A são C.\n- Registre no caderno como argumento, com uma frase explicando por que cada contraexemplo funciona.",
 50,[],"Três contraexemplos registrados e explicados.","Uso correto do método do contraexemplo.",["c05","c06"],RS("ARGUMENT"),pre(uid,2,"Pressupõe a distinção entre validade e verdade.")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação com questões objetivas e construção de argumento.","Verificar validade, solidez e contraexemplo.","- Faça a avaliação depois das atividades.",45,[],"Avaliação da unidade enviada.","Evidência de domínio de validade e solidez.",["c05","c13"],{"assessmentId":"asmt."+uid},pre(uid,3,"A avaliação pressupõe os contraexemplos."))])
a02=A(uid,"Avaliação — Validade, solidez e contraexemplo",[
 SC(uid,1,"Um argumento válido:",["Tem sempre premissas verdadeiras","Não pode ter premissas verdadeiras e conclusão falsa","Tem sempre conclusão verdadeira","É sempre sólido"],"b","Validade é a impossibilidade de premissas verdadeiras com conclusão falsa; nada diz sobre a verdade efetiva das premissas.",["c04","c05"],("KNOWLEDGE",)),
 TF(uid,2,"Um argumento com premissas falsas pode ser válido.",True,"Validade é condicional: se as premissas fossem verdadeiras, a conclusão também seria.",["c05"],("KNOWLEDGE",)),
 SC(uid,3,"Qual das alternativas é um contraexemplo à forma «Se P então Q; Q; logo P»?",["Se chove, a rua molha; choveu; logo a rua molhou","Se um número é múltiplo de 4, é par; 6 é par; logo 6 é múltiplo de 4","Se é cão, é mamífero; é cão; logo é mamífero","Se é sábado, não há aula; não há aula; logo pode ser sábado"],"b","Premissas verdadeiras (todo múltiplo de 4 é par; 6 é par) e conclusão falsa (6 não é múltiplo de 4), na mesma forma.",["c05","c06"],("ARGUMENTATION","CRITICAL_ANALYSIS")),
 SC(uid,4,"No diálogo de Carroll, o que a Tartaruga pede depois de aceitar as premissas A e B?",["Que Aquiles prove A","Que se acrescente como premissa a afirmação de que, se A e B são verdadeiras, Z também é","Que Aquiles desista","Que se troque a conclusão"],"b","É o primeiro passo do regresso: a regra é transformada em premissa.",["c03"],("INTERPRETATION",)),
 TF(uid,5,"Não encontrar um contraexemplo prova que o argumento é válido.",False,"Pode-se apenas não ter achado o contraexemplo; para provar validade são precisos métodos como tabelas de verdade ou dedução.",["c05"],("CRITICAL_ANALYSIS",)),
 DQ(uid,6,"ARGUMENT_CONSTRUCTION","Escolha um argumento que você encontrou numa discussão pública. (1) Ponha-o em forma padrão. (2) Diga se é válido; se não for, construa um contraexemplo; se for, explique por quê. (3) Avalie separadamente se as premissas são verdadeiras e diga qual é a mais discutível.",
  ["Apresenta o argumento em forma padrão, com premissas implícitas marcadas.","Julga a validade corretamente e a justifica (contraexemplo ou explicação).","Separa a avaliação da verdade das premissas da avaliação da validade.","Indica a premissa mais discutível e diz por quê."],
  "rub.argumento","O tema e a posição do argumento escolhido não são avaliados; avalia-se a análise.",["c05","c06","c13"],("ARGUMENTATION","CRITICAL_ANALYSIS"))],rubric="rub.argumento")
# ---------- u03
uid=MOD+".u03"
u03=U(MOD,3,"Forma lógica e linguagem natural",1,
["Explicar o que é a forma lógica de um argumento e por que a validade depende dela.",
 "Reconhecer ambiguidades da linguagem comum que afetam a validade.",
 "Explicar o propósito de Frege ao criar uma linguagem lógica (Prefácio da *Conceitografia*).",
 "Simbolizar frases simples com letras e conectivos."],
r"""
### A validade está na forma

Compare: «Se chove, a rua molha; chove; logo, a rua molha» e «Se o número é par, é divisível por 2; o número é par; logo, é divisível por 2». Os assuntos são diferentes, mas a estrutura é a mesma: **se P, então Q; P; logo, Q**. É essa estrutura, a **forma lógica**, que faz os dois argumentos válidos. Por isso a lógica pode estudar a validade sem estudar chuva nem números: ela substitui as frases por letras (variáveis) e examina as formas. Um argumento é formalmente válido quando **toda** substituição que torne as premissas verdadeiras torna a conclusão verdadeira.

### Por que a linguagem comum atrapalha

A linguagem do dia a dia não mostra a forma com clareza.

- **Ambiguidade lexical**: «banco» (de sentar ou de dinheiro). Um argumento que usa a palavra em sentidos diferentes nas premissas pode parecer válido sem ser (é a falácia do equívoco, módulo 5).
- **Ambiguidade estrutural**: «Todos os alunos não fizeram a prova» quer dizer que nenhum fez, ou que nem todos fizeram?
- **Conectivos enganosos**: «e» às vezes indica ordem temporal («casou e teve filhos» não é o mesmo que «teve filhos e casou»); «ou» às vezes exclui as duas alternativas, às vezes não.
- **Formas gramaticais iguais, formas lógicas diferentes**: «Ninguém veio» tem a gramática de «João veio», mas «ninguém» não é o nome de alguém.

### O projeto de Frege

Em 1879, Gottlob Frege publicou a *Conceitografia*, uma «linguagem de fórmulas do pensamento puro, modelada na da aritmética». No Prefácio, ele explica o motivo: queria verificar até onde se pode chegar na aritmética só por inferências, sem apelo à intuição, e para isso precisava que nenhuma premissa entrasse despercebida numa cadeia de raciocínio. A linguagem comum, diz ele, não basta para esse fim, porque não deixa ver todos os passos. Frege compara a relação entre sua conceitografia e a linguagem comum à que há entre o microscópio e o olho: o olho é mais versátil, mas para certos fins científicos o instrumento é indispensável. A comparação também diz o limite do projeto: a linguagem formal não substitui a comum, serve a fins específicos.

### Simbolizar

Neste curso, letras maiúsculas (P, Q, R) representam frases declarativas simples, e os conectivos serão: **¬** (não), **∧** (e), **∨** (ou, no sentido inclusivo), **→** (se... então) e **↔** (se e somente se). «Se chover e fizer frio, não saio» fica (C ∧ F) → ¬S, com C = chove, F = faz frio, S = saio. Simbolizar já é interpretar: é preciso decidir o que a frase quer dizer antes de escrevê-la, e às vezes há mais de uma simbolização razoável. O módulo 2 estuda esses conectivos com precisão.
""",
[("forma-logica","Forma lógica","Estrutura de um argumento obtida substituindo seus conteúdos por variáveis; é dela que depende a validade formal."),
 ("ambiguidade","Ambiguidade","Possibilidade de uma expressão ter mais de um sentido (lexical) ou de uma frase admitir mais de uma estrutura (estrutural)."),
 ("simbolizacao","Simbolização","Tradução de frases da linguagem comum para uma linguagem lógica, com letras e conectivos."),
 ("conceitografia","Conceitografia (Begriffsschrift)","Linguagem lógica criada por Frege (1879) para tornar explícitos todos os passos de uma inferência.")],
r"""
- «Nenhum aluno passou» e «Todo aluno não passou» (numa das suas leituras) são logicamente equivalentes, mas «Nem todo aluno passou» diz menos: basta um aluno reprovado.
- «Você pode pedir sobremesa ou café» num restaurante costuma ser exclusivo (um dos dois); «Para entrar, apresente RG ou passaporte» é inclusivo (os dois também servem). A lógica escolhe um sentido (o inclusivo) e marca o outro explicitamente.
""",
["Por que a lógica pode estudar argumentos sem estudar os assuntos de que eles tratam?",
 "A comparação de Frege entre a conceitografia e o microscópio lhe parece boa? O que ela sugere sobre os limites das linguagens formais?",
 "Dê um exemplo de ambiguidade que já causou um mal-entendido na sua vida."],
[("ref.frege.conceitografia.prefacio","REQUIRED","INTERMEDIARIA"),("ref.forallx.tfl","COMPLEMENTARY","INTRODUTORIA")],
[("De que depende a validade formal de um argumento?","Da sua forma lógica: toda substituição que torna as premissas verdadeiras torna a conclusão verdadeira."),
 ("Por que Frege criou a conceitografia?","Para verificar até onde se chega na aritmética só por inferências, sem que nenhuma premissa entre despercebida."),
 ("Simbolize: «Se chover e fizer frio, não saio».","(C ∧ F) → ¬S."),
 ("Dê um exemplo de ambiguidade estrutural.","«Todos os alunos não fizeram a prova» (nenhum fez, ou nem todos fizeram).")],
[T(uid,1,"READING","Ler o Prefácio da Conceitografia","Leitura do Prefácio de Frege (1879).","Conhecer o motivo do nascimento da lógica moderna nas palavras do autor.",
 "- Leia o Prefácio.\n- No caderno, faça um resumo de leitura: o problema que Frege quer resolver, a insuficiência da linguagem comum e a comparação com o microscópio.",
 60,["ref.frege.conceitografia.prefacio"],"Resumo de leitura registrado com os três elementos.","Compreensão do projeto de Frege.",["c03","c01"],RS("READING_SUMMARY")),
 T(uid,2,"LOGIC_EXERCISE","Desfazer ambiguidades","Exercício com frases ambíguas.","Reconhecer e desfazer ambiguidades que afetam a validade.",
 "- Encontre seis frases ambíguas (três lexicais e três estruturais), em textos reais ou inventadas.\n- Para cada uma, escreva as duas leituras e diga se a diferença poderia mudar a validade de um argumento.\n- Registre no caderno como nota.",
 45,[],"Nota com seis frases e suas leituras.","Sensibilidade às ambiguidades da linguagem comum.",["c06","c04"],RS("NOTE")),
 T(uid,3,"LOGIC_EXERCISE","Simbolizar frases e argumentos","Exercício de simbolização.","Praticar a tradução para a linguagem dos conectivos.",
 "- Simbolize dez frases com dois ou três componentes (indique a legenda das letras).\n- Simbolize dois argumentos completos e diga qual é a sua forma.\n- Registre no caderno como nota.",
 50,["ref.forallx.tfl"],"Nota com as simbolizações e as legendas.","Domínio inicial da simbolização.",["c05","c04"],RS("NOTE"),pre(uid,2,"Desfazer ambiguidades prepara a simbolização.")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação objetiva.","Verificar forma lógica, ambiguidade e simbolização.","- Faça a avaliação depois das atividades.",35,[],"Avaliação da unidade enviada.","Evidência de compreensão da forma lógica.",["c05","c04"],{"assessmentId":"asmt."+uid},pre(uid,3,"A avaliação pressupõe a simbolização."))])
a03=A(uid,"Avaliação — Forma lógica e linguagem natural",[
 SC(uid,1,"Qual é a forma comum aos argumentos «Se chove, a rua molha; chove; logo, a rua molha» e «Se é par, é divisível por 2; é par; logo, é divisível por 2»?",["Se P então Q; Q; logo P","Se P então Q; P; logo Q","P ou Q; não P; logo Q","Se P então Q; não Q; logo não P"],"b","É a forma chamada modus ponens.",["c05"],("ARGUMENTATION",)),
 SC(uid,2,"Com C = chove, F = faz frio e S = saio, qual é a simbolização de «Se chover e fizer frio, não saio»?",["C ∧ F ∧ ¬S","(C ∧ F) → ¬S","C → (F ∧ ¬S)","¬(C ∧ F) → S"],"b","O antecedente é a conjunção; o consequente, a negação de S.",["c05","c04"],("ARGUMENTATION",)),
 SC(uid,3,"No Prefácio da *Conceitografia*, Frege compara sua linguagem formal ao microscópio porque:",["Ela substitui a linguagem comum em todos os usos","Para certos fins científicos ela é indispensável, embora a linguagem comum seja mais versátil","Ela foi inventada por biólogos","Ela só serve para observar objetos pequenos"],"b","O olho é mais versátil; o microscópio é indispensável para fins específicos.",["c03"],("INTERPRETATION",)),
 TF(uid,4,"Em lógica, «P ∨ Q» é verdadeira também quando P e Q são ambas verdadeiras.",True,"A disjunção da lógica é inclusiva.",["c04"],("KNOWLEDGE",)),
 SC(uid,5,"«Ninguém veio à reunião; logo, alguém chamado Ninguém esteve ausente.» O erro está em:",["Confundir uma expressão de quantidade com um nome próprio","Usar uma premissa falsa","Usar uma forma válida","Concluir algo provável"],"a","«Ninguém» tem a gramática de um nome, mas sua forma lógica é a de um quantificador negativo.",["c06","c04"],("CRITICAL_ANALYSIS",))],kind="OBJECTIVE",instr=OBJ)

# ---------- u04 (R1, F07-R-15: mapas de argumento)
uid=MOD+".u04"
u04=U(MOD,4,"Mapas de argumento",1,
["Representar a estrutura de um argumento num mapa de premissas, subconclusões e conclusão.",
 "Distinguir premissas ligadas (que só apoiam juntas) de premissas convergentes (que apoiam cada uma por si).",
 "Marcar premissas implícitas e objeções num mapa.",
 "Mapear um argumento de um texto filosófico clássico."],
r"""
### Por que mapear

Argumentos reais raramente vêm em forma padrão. Têm razões para razões, objeções e respostas, e premissas que o autor não disse. Um **mapa de argumento** é um diagrama que mostra essa estrutura: cada afirmação recebe um número, e setas indicam qual apoia qual. A técnica foi difundida pelos manuais de lógica informal do século XX e hoje é usada no ensino de pensamento crítico.

### Ligadas e convergentes

- **Premissas ligadas** só apoiam a conclusão **juntas**: se uma cair, a outra não sustenta nada sozinha. «Todo metal conduz eletricidade» e «o cobre é um metal» apoiam juntas «o cobre conduz eletricidade». No mapa, ficam unidas por um traço antes da seta.
- **Premissas convergentes** apoiam a conclusão **cada uma por si**: «o restaurante é barato» e «o restaurante é perto» dão duas razões independentes para jantar lá. No mapa, cada uma tem a sua seta.

A diferença importa na avaliação. Derrubar uma premissa ligada derruba o argumento; derrubar uma convergente só o enfraquece.

### Subargumentos, premissas implícitas e objeções

Uma afirmação que é conclusão de umas premissas e premissa de outra conclusão é uma **subconclusão**; o mapa fica em vários níveis. Premissas implícitas, que o argumento precisa mas não diz, aparecem entre colchetes. Objeções podem ser representadas com uma seta de outra cor ou com a marca «mas»; as respostas a elas, com setas apontando para a objeção.

### Caridade

Mapear é interpretar. Quando o texto permite mais de um mapa, escolha o que torna o argumento mais forte, desde que fiel ao texto (o princípio de caridade estudado em F01).
""",
[("mapa-argumento","Mapa de argumento","Diagrama que mostra quais afirmações apoiam quais num argumento."),
 ("premissas-ligadas","Premissas ligadas","Premissas que só apoiam a conclusão em conjunto."),
 ("premissas-convergentes","Premissas convergentes","Premissas que apoiam a conclusão cada uma de modo independente."),
 ("subconclusao","Subconclusão","Afirmação que é conclusão de algumas premissas e premissa de outra conclusão.")],
r"""
- **Ligadas**: (1) Quem está de plantão não pode sair do hospital. (2) Ana está de plantão. Logo, (3) Ana não pode sair do hospital. Mapa: 1 + 2 → 3.
- **Convergentes**: (1) A bicicleta é barata de manter. (2) A bicicleta faz bem à saúde. Logo, (3) vale a pena ir de bicicleta ao trabalho. Mapa: 1 → 3; 2 → 3.
- **Em níveis**: (1) Choveu a noite toda; logo, (2) o campo está encharcado; logo, (3) o jogo será adiado. Mapa: 1 → 2 → 3.
""",
["Por que derrubar uma premissa ligada é mais grave do que derrubar uma convergente?",
 "Num texto que você leu recentemente, que premissa implícita o autor deixou de dizer?",
 "Um mesmo texto pode admitir dois mapas diferentes? Como escolher entre eles?"],
[("ref.platao.eutifron.10a","REQUIRED","INTERMEDIARIA"),("ref.forallx.tfl","COMPLEMENTARY","INTRODUTORIA")],
[("O que são premissas ligadas?","Premissas que só apoiam a conclusão juntas."),
 ("O que são premissas convergentes?","Premissas que apoiam a conclusão cada uma por si."),
 ("Como se marca uma premissa implícita num mapa?","Entre colchetes, como afirmação que o argumento precisa e não diz."),
 ("O que é uma subconclusão?","Uma afirmação que é conclusão de umas premissas e premissa de outra conclusão.")],
[T(uid,1,"LOGIC_EXERCISE","Mapear argumentos curtos","Exercício com oito argumentos curtos.","Praticar a distinção entre premissas ligadas e convergentes.",
 "- Numere as afirmações de oito argumentos curtos (cotidiano, ciência, jornais) e desenhe o mapa de cada um no caderno, em lista de setas (por exemplo, «1 + 2 → 3»).\n- Indique quais premissas são ligadas, quais são convergentes e quais estão implícitas.\n- Registre no caderno como argumento.",
 50,[],"Oito mapas registrados.","Domínio da notação de mapas.",["c05","c04"],RS("ARGUMENT")),
 T(uid,2,"READING","Reler o dilema de Eutífron","Leitura de *Eutífron* 9e–11b.","Preparar o mapeamento de um argumento clássico.",
 "- Releia *Eutífron* 9e–11b (o texto foi lido em F01).\n- Anote no caderno as afirmações de Sócrates que funcionam como premissas e a conclusão a que ele chega.",
 40,["ref.platao.eutifron.10a"],"Lista de premissas e conclusão registrada.","Identificação da estrutura do argumento no texto.",["c03","c05"],RS("READING_SUMMARY")),
 T(uid,3,"LOGIC_EXERCISE","Mapear o argumento de Sócrates","Mapa de um argumento clássico em vários níveis.","Aplicar o mapa a um texto filosófico.",
 "- Desenhe o mapa do argumento de Sócrates contra a definição «o piedoso é o que é amado pelos deuses», com subconclusões e premissas implícitas.\n- Indique a premissa que você considera mais vulnerável e uma objeção que Eutífron poderia ter feito.\n- Registre no caderno como argumento.",
 60,["ref.platao.eutifron.10a"],"Mapa do argumento registrado, com premissa vulnerável e objeção.","Mapeamento caridoso de um argumento clássico.",["c05","c13","c03"],RS("ARGUMENT"),pre(uid,2,"Pressupõe a releitura.")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação objetiva.","Verificar o mapeamento de argumentos.","- Faça a avaliação depois das atividades.",30,[],"Avaliação da unidade enviada.","Evidência de domínio dos mapas de argumento.",["c05"],{"assessmentId":"asmt."+uid},pre(uid,1,"A avaliação pressupõe o exercício de mapeamento."))])
a04=A(uid,"Avaliação — Mapas de argumento",[
 SC(uid,1,"«O restaurante é barato e fica perto; logo, vamos jantar lá.» As duas premissas são:",["Ligadas","Convergentes","Implícitas","Subconclusões"],"b","Cada uma é uma razão independente.",["c05"],("ARGUMENTATION",)),
 SC(uid,2,"«Todo metal conduz eletricidade; o cobre é um metal; logo, o cobre conduz eletricidade.» As premissas são:",["Ligadas","Convergentes","Irrelevantes","Objeções"],"a","Só apoiam a conclusão juntas.",["c05"],("ARGUMENTATION",)),
 TF(uid,3,"Derrubar uma premissa convergente derruba o argumento inteiro.",False,"As outras premissas convergentes continuam apoiando a conclusão; o argumento só fica mais fraco.",["c05","c13"],("CRITICAL_ANALYSIS",)),
 {**SC(uid,4,"Marque o papel de cada afirmação: «Choveu a noite toda, então o campo está encharcado; por isso o jogo será adiado.»",[],"a","",["c05"]),"type":"ARGUMENT_MAPPING",
  "options":[{"id":"p1","text":"Choveu a noite toda"},{"id":"p2","text":"O campo está encharcado"},{"id":"p3","text":"O jogo será adiado"}],
  "answerKey":{"p1":"PREMISSA","p2":"PREMISSA","p3":"CONCLUSAO"},"explanationMarkdown":"«O campo está encharcado» é subconclusão: conclusão do primeiro passo e premissa do segundo. Na marcação por papéis, conta como premissa da conclusão final.","dimensions":["ARGUMENTATION"]},
 SC(uid,5,"Quando um texto admite dois mapas fiéis, o princípio de caridade manda escolher:",["O mapa mais simples","O mapa que torna o argumento mais forte, desde que fiel ao texto","O mapa que favorece a nossa opinião","Qualquer um"],"b","Caridade dentro da fidelidade ao texto.",["c13","c05"],("CRITICAL_ANALYSIS",))],kind="OBJECTIVE",instr=OBJ)
dump('disciplines/F07/modules/m01.json',M("f07",1,"Argumento, validade, solidez e forma lógica","O que é um argumento, a diferença entre dedução e outras formas de apoio, validade, solidez, o método do contraexemplo, forma lógica e simbolização, com Aristóteles, Lewis Carroll e Frege, e mapas de argumento.",[u01,u02,u03,u04]))
json.dump([a01,a02,a03,a04],open('/home/user/gen/asm_f07_m01.json','w'),ensure_ascii=False)
