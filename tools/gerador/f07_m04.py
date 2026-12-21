import helpers  # F07 aprovada pela banca (R2 + conferência, 2026-12-21)
from helpers import *
import json
MOD="f07.m04"
# ---------- u01
uid=MOD+".u01"
u01=U(MOD,1,"Hume e o problema da indução",2,
["Distinguir relações de ideias e questões de fato na *Investigação* de Hume.",
 "Reconstruir o argumento de Hume de que as inferências causais não se fundam em raciocínio demonstrativo nem provável.",
 "Explicar o papel do costume ou hábito na seção V.",
 "Diferenciar validade dedutiva e força indutiva."],
r"""
### Duas espécies de objetos da razão

Na seção IV da *Investigação sobre o entendimento humano*, Hume divide os objetos da razão humana em **relações de ideias** e **questões de fato**. As primeiras (geometria, álgebra, aritmética) são conhecidas pela simples operação do pensamento, e sua negação implica contradição. As segundas não: que o Sol não nasça amanhã é tão inteligível quanto que nasça.

### De onde vem a inferência causal

Todo raciocínio sobre questões de fato, diz Hume, apoia-se na relação de **causa e efeito**, e esse conhecimento não vem do raciocínio *a priori*, mas da experiência: Adão, com toda a sua razão, não poderia inferir da transparência da água que ela o afogaria. A pergunta seguinte é decisiva: em que se funda a passagem da experiência passada para casos ainda não observados? Hume argumenta que não pode ser um raciocínio demonstrativo, porque não há contradição em supor que o curso da natureza mude. E não pode ser um raciocínio provável, porque todo raciocínio provável já supõe que o futuro se parecerá com o passado. Usá-lo para justificar essa suposição seria andar em círculo.

### O costume

Na seção V, Hume oferece a sua solução, que ele chama de **cética**: o que nos leva da causa ao efeito é o **costume** ou **hábito**, um princípio da natureza humana, e não um raciocínio. A conjunção constante de dois tipos de objetos produz em nós a expectativa de um quando aparece o outro. A tradição chamou o desafio da seção IV de **problema da indução**. Se ele é um ceticismo radical sobre a ciência ou uma explicação naturalista de como de fato raciocinamos é debatido entre os intérpretes.

### Dedução e indução

Um argumento dedutivo válido garante a conclusão se as premissas forem verdadeiras. Um argumento indutivo, no máximo, torna a conclusão **provável**; ele é mais ou menos **forte**, e sua força pode mudar com novas informações. Por isso, criticar um bom argumento indutivo por «não ser válido» confunde os dois padrões. Um problema parecido aparece na lógica indiana: como sabemos que a pervasão (*vyāpti*) entre fumaça e fogo vale em todos os casos? Ele é estudado no módulo 6.
""",
[("relacoes-ideias","Relações de ideias","Na terminologia de Hume, proposições conhecidas pelo pensamento, cuja negação implica contradição."),
 ("questoes-fato","Questões de fato","Na terminologia de Hume, proposições cuja negação é concebível sem contradição e que se conhecem pela experiência."),
 ("problema-inducao","Problema da indução","Desafio de justificar a passagem de casos observados para casos não observados sem pressupor a uniformidade da natureza."),
 ("costume","Costume (hábito)","Princípio da natureza humana que, segundo Hume, produz a expectativa do efeito diante da causa."),
 ("forca-indutiva","Força indutiva","Grau em que as premissas de um argumento não dedutivo tornam provável a conclusão.")],
r"""
- «Todos os cisnes que vi são brancos; logo, todos os cisnes são brancos.» A conclusão foi derrubada quando europeus encontraram cisnes negros na Austrália: as premissas eram verdadeiras, e a conclusão falsa. Nada de errado com a lógica dedutiva; o argumento nunca foi dedutivo.
- Um peru alimentado todas as manhãs durante meses espera ser alimentado na véspera do Natal. A ilustração, popularizada no século XX, mostra que a regularidade observada não garante a próxima ocorrência.
""",
["Você consegue justificar a expectativa de que o Sol nascerá amanhã sem pressupor a uniformidade da natureza?",
 "A solução «cética» de Hume é uma desistência ou uma descrição científica do pensamento?",
 "Em que situações do dia a dia tratamos argumentos indutivos como se fossem dedutivos?"],
[("ref.hume.investigacao.4-5","REQUIRED","INTERMEDIARIA"),("ref.forallx.tfl","COMPLEMENTARY","INTRODUTORIA")],
[("Quais são as duas espécies de objetos da razão para Hume?","Relações de ideias e questões de fato."),
 ("Por que a inferência causal não é demonstrativa, segundo Hume?","Porque não há contradição em supor que o curso da natureza mude."),
 ("Por que ela não pode ser justificada por raciocínio provável?","Porque o raciocínio provável já supõe que o futuro se parece com o passado (círculo)."),
 ("Qual é o princípio que, segundo Hume, nos leva da causa ao efeito?","O costume ou hábito.")],
[T(uid,1,"READING","Ler a Investigação, seções IV e V","Leitura das seções IV e V.","Conhecer o argumento de Hume na fonte.",
 "- Leia a seção IV (as duas partes) e a seção V, parte I.\n- No caderno, faça um resumo de leitura: a divisão relações de ideias e questões de fato, o exemplo de Adão, o argumento do círculo e a tese do costume.",
 100,["ref.hume.investigacao.4-5"],"Resumo de leitura registrado.","Compreensão do argumento de Hume.",["c03","c01"],RS("READING_SUMMARY")),
 T(uid,2,"LOGIC_EXERCISE","Reconstruir o argumento do círculo","Reconstrução em forma padrão.","Exercitar a reconstrução de um argumento filosófico célebre.",
 "- Reconstrua em forma padrão (premissas numeradas e conclusão) o argumento da seção IV, parte II, de que a inferência causal não se justifica por raciocínio.\n- Indique a premissa que você acha mais vulnerável e por quê.\n- Registre no caderno como argumento.",
 60,["ref.hume.investigacao.4-5"],"Argumento reconstruído e premissa vulnerável indicada.","Domínio da estrutura do argumento.",["c05","c06"],RS("ARGUMENT"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,3,"LOGIC_EXERCISE","Classificar argumentos como dedutivos ou indutivos","Exercício com dez argumentos.","Distinguir validade e força indutiva.",
 "- Para dez argumentos (de notícias, ciência e conversas), diga se pretendem ser dedutivos ou indutivos.\n- Avalie os dedutivos quanto à validade e os indutivos quanto à força (forte, moderado, fraco), justificando em uma linha.\n- Registre no caderno como nota.",
 50,[],"Nota com os dez argumentos avaliados.","Uso correto dos dois padrões de avaliação.",["c05","c06"],RS("NOTE")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação mista.","Verificar a compreensão do problema da indução.","- Faça a avaliação depois das atividades.",55,[],"Avaliação da unidade enviada.","Evidência de compreensão do argumento de Hume.",["c05","c13"],{"assessmentId":"asmt."+uid},pre(uid,2,"A avaliação pressupõe a reconstrução."))])
a01=A(uid,"Avaliação — Hume e o problema da indução",[
 SC(uid,1,"Para Hume, «o Sol não nascerá amanhã» é:",["Uma contradição","Uma relação de ideias falsa","Uma questão de fato cuja negação é concebível","Uma proposição sem sentido"],"c","É inteligível sem contradição, como a afirmação contrária.",["c03"],("INTERPRETATION",)),
 SC(uid,2,"Qual é o núcleo do argumento de Hume contra a justificação racional da indução?",["A experiência é sempre enganosa","Todo raciocínio provável já pressupõe que o futuro se parece com o passado","A causalidade é uma relação de ideias","Só a matemática é conhecimento"],"b","Justificar a uniformidade pelo raciocínio provável seria circular.",["c05","c06"],("ARGUMENTATION",)),
 TF(uid,3,"Um argumento indutivo forte com premissas verdadeiras pode ter conclusão falsa.",True,"A força indutiva não garante a conclusão.",["c05"],("ARGUMENTATION",)),
 FI(uid,4,"«A teoria da tectônica de placas não é provada, porque não se deduz logicamente das observações; logo, é só uma opinião.» Qual é o problema principal?",["Ataque à pessoa","Exige de um argumento indutivo o padrão da validade dedutiva","Apelo à tradição","Nenhum problema"],"b","Confunde força indutiva com validade dedutiva.",["c06"]),
 DQ(uid,5,"ARGUMENT_CONSTRUCTION","Construa um argumento sobre a seguinte questão: o argumento de Hume mostra que nossas previsões científicas são irracionais? Defenda a posição que preferir, apresente a objeção mais forte e responda a ela.",
  ["Reconstrói com fidelidade o argumento do círculo.","Distingue «não justificável por raciocínio» de «irracional» ou discute essa distinção.","Apresenta premissas explícitas para a posição defendida.","Apresenta e responde a uma objeção relevante (por exemplo, a resposta naturalista ou a pragmática)."],
  "rub.argumento","As duas posições podem obter o nível máximo; avalia-se o raciocínio, não a conclusão.",["c05","c13","c12"],("ARGUMENTATION","CRITICAL_ANALYSIS"))],rubric="rub.argumento")
# ---------- u02
uid=MOD+".u02"
u02=U(MOD,2,"Mill e os métodos de investigação experimental",2,
["Enunciar os métodos da concordância, da diferença, dos resíduos e das variações concomitantes.",
 "Aplicar os métodos a casos de investigação causal.",
 "Reconhecer os limites dos métodos (causas múltiplas, fatores ocultos, correlação sem causação)."],
r"""
### Os métodos

No *Sistema de lógica* (Livro III, cap. VIII), John Stuart Mill formula «quatro métodos de investigação experimental», que procuram isolar causas comparando casos:

- **Concordância**: se vários casos do fenômeno têm em comum uma única circunstância, ela é a causa (ou o efeito) do fenômeno.
- **Diferença**: se um caso em que o fenômeno ocorre e outro em que não ocorre diferem numa única circunstância, ela é a causa, o efeito ou parte indispensável da causa.
- **Resíduos**: subtraindo de um fenômeno a parte que já se sabe ser efeito de certos antecedentes, o resíduo é efeito dos antecedentes restantes.
- **Variações concomitantes**: um fenômeno que varia sempre que outro varia de certa maneira está ligado a ele por alguma relação causal.

Mill formula também um **método conjunto** da concordância e da diferença, combinação dos dois primeiros; por isso o capítulo enuncia cinco cânones, embora fale em quatro métodos.

### O método da diferença e o experimento

Mill considera o método da diferença o mais seguro, porque ele corresponde ao experimento: produzimos uma mudança controlada e observamos o resultado. Os ensaios clínicos com grupo de controle são um herdeiro direto dessa ideia.

### Limites

Os métodos supõem que listamos todas as circunstâncias relevantes; se um fator oculto acompanha a circunstância comum, a concordância aponta a causa errada. A **pluralidade das causas**, que Mill discute nos capítulos seguintes, também atrapalha: o mesmo efeito pode ter causas diferentes em casos diferentes. As variações concomitantes, por fim, indicam *alguma* relação causal, mas não dizem qual: correlação não é, por si, causação, e ambas as variáveis podem depender de uma terceira.
""",
[("concordancia","Método da concordância","Busca a única circunstância comum aos casos em que o fenômeno ocorre."),
 ("diferenca","Método da diferença","Compara um caso com e outro sem o fenômeno que diferem numa única circunstância."),
 ("residuos","Método dos resíduos","Atribui a parte inexplicada de um fenômeno aos antecedentes ainda não considerados."),
 ("variacoes-concomitantes","Variações concomitantes","Infere relação causal de variações correlatas entre dois fenômenos."),
 ("pluralidade-causas","Pluralidade das causas","Possibilidade de um mesmo efeito ter causas diferentes em casos diferentes.")],
r"""
- **Concordância**: vários convidados passam mal depois de uma festa; o único prato que todos comeram foi a maionese.
- **Diferença**: dois grupos de pacientes iguais em tudo, exceto que um recebe o remédio e o outro um placebo.
- **Variações concomitantes com terceira causa**: a venda de sorvete e os afogamentos aumentam juntos; ambos dependem do calor.
""",
["Por que Mill considera o método da diferença mais confiável que o da concordância?",
 "Dê um exemplo em que o método da concordância indicaria a causa errada.",
 "Como os ensaios clínicos com grupo de controle procuram contornar fatores ocultos?"],
[("ref.mill.sistema.3-8","REQUIRED","INTERMEDIARIA"),("ref.hume.investigacao.4-5","COMPLEMENTARY","INTERMEDIARIA")],
[("O que diz o método da concordância?","A única circunstância comum aos casos do fenômeno é sua causa ou efeito."),
 ("Por que o método da diferença corresponde ao experimento?","Porque varia uma única circunstância e observa o resultado."),
 ("Por que variações concomitantes não bastam para identificar a causa?","Ambas as variáveis podem depender de uma terceira."),
 ("O que é a pluralidade das causas?","Um mesmo efeito pode ter causas diferentes em casos diferentes.")],
[T(uid,1,"READING","Ler Mill, Livro III, cap. VIII","Leitura dos métodos de investigação experimental.","Conhecer os métodos na fonte.",
 "- Leia o capítulo VIII do Livro III.\n- No caderno, faça um resumo de leitura com o enunciado de cada cânone em suas palavras e um exemplo seu para cada um.",
 90,["ref.mill.sistema.3-8"],"Resumo de leitura registrado.","Compreensão dos métodos de Mill.",["c03","c01"],RS("READING_SUMMARY")),
 T(uid,2,"LOGIC_EXERCISE","Aplicar os métodos a casos","Exercício com oito casos.","Identificar o método empregado e avaliar a inferência.",
 "- Para oito casos de investigação causal (saúde, história, cotidiano), diga qual método é usado.\n- Avalie a conclusão: que fator oculto ou causa alternativa poderia enfraquecê-la?\n- Registre no caderno como nota.",
 60,["ref.mill.sistema.3-8"],"Nota com os oito casos avaliados.","Uso crítico dos métodos.",["c05","c06"],RS("NOTE"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,3,"LOGIC_EXERCISE","Analisar uma correlação divulgada","Análise de notícia com correlação.","Distinguir correlação e causação em texto real.",
 "- Escolha uma notícia que apresente uma correlação como causa.\n- Identifique as variáveis, proponha ao menos duas explicações alternativas (terceira causa, causalidade inversa, acaso) e diga que experimento as separaria.\n- Registre no caderno como argumento.",
 50,[],"Análise registrada com duas alternativas e um experimento.","Sensibilidade às armadilhas da inferência causal.",["c06","c13"],RS("ARGUMENT")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação objetiva.","Verificar os métodos de Mill e seus limites.","- Faça a avaliação depois das atividades.",35,[],"Avaliação da unidade enviada.","Evidência de domínio dos métodos.",["c05"],{"assessmentId":"asmt."+uid},pre(uid,2,"A avaliação pressupõe a aplicação."))])
a02=A(uid,"Avaliação — Os métodos de Mill",[
 {**SC(uid,1,"Associe cada caso ao método de Mill.",[],"a","",["c05"]),"type":"MATCHING",
  "options":[{"id":"c1","text":"Todos os doentes beberam da mesma fonte, e nada mais tinham em comum"},{"id":"c2","text":"Grupo tratado e grupo placebo iguais em tudo mais"},{"id":"c3","text":"A parte da órbita não explicada pelos planetas conhecidos é atribuída a outro corpo"},{"id":"c4","text":"Quanto maior a dose, maior o efeito"},
             {"id":"m1","text":"Concordância"},{"id":"m2","text":"Diferença"},{"id":"m3","text":"Resíduos"},{"id":"m4","text":"Variações concomitantes"}],
  "answerKey":{"c1":"m1","c2":"m2","c3":"m3","c4":"m4"},"explanationMarkdown":"Circunstância comum; única diferença; resíduo inexplicado; variação correlata.","dimensions":["ARGUMENTATION"]},
 SC(uid,2,"Qual método Mill considera o mais seguro?",["Concordância","Diferença","Resíduos","Variações concomitantes"],"b","Corresponde ao experimento controlado.",["c03"],("KNOWLEDGE",)),
 FI(uid,3,"«Nas cidades com mais bibliotecas há mais crimes registrados; logo, bibliotecas causam crimes.» Qual é o problema mais provável?",["Uma terceira causa (por exemplo, o tamanho da população) explica as duas variáveis","Generalização a partir de um único caso","Ataque à pessoa","Nenhum problema"],"a","Variações concomitantes não identificam a causa.",["c06"]),
 TF(uid,4,"A pluralidade das causas enfraquece o método da concordância.",True,"Casos diferentes podem ter o mesmo efeito por causas diferentes.",["c06"],("CRITICAL_ANALYSIS",)),
 SC(uid,5,"O método conjunto da concordância e da diferença:",["Dispensa a observação","Combina os dois primeiros métodos","É um quinto método sem relação com os outros","Foi rejeitado por Mill"],"b","Mill o apresenta como combinação dos dois.",["c03"],("KNOWLEDGE",))],kind="OBJECTIVE",instr=OBJ)
# ---------- u03
uid=MOD+".u03"
u03=U(MOD,3,"Peirce: dedução, indução e hipótese",2,
["Apresentar a classificação de Peirce (1878) em dedução, indução e hipótese.",
 "Reconstruir o exemplo dos feijões em termos de regra, caso e resultado.",
 "Reconhecer a inferência à melhor explicação em contextos científicos e cotidianos.",
 "Avaliar hipóteses por critérios explícitos."],
r"""
### Regra, caso e resultado

No artigo «Deduction, Induction, and Hypothesis» (1878), o sexto da série *Illustrations of the Logic of Science*, Charles S. Peirce distingue três modos de inferir a partir de um silogismo de três proposições, uma **regra**, um **caso** e um **resultado**. O exemplo é um saco de feijões:

- **Dedução**: Regra (todos os feijões deste saco são brancos) + Caso (estes feijões são deste saco) ⇒ Resultado (estes feijões são brancos).
- **Indução**: Caso + Resultado ⇒ Regra. Tiro um punhado do saco, vejo que todos são brancos e infiro que todos os feijões do saco são brancos.
- **Hipótese**: Regra + Resultado ⇒ Caso. Sei que os feijões do saco são brancos, encontro feijões brancos na mesa e suponho que vieram do saco.

### Hipótese e abdução

A hipótese, diz Peirce em 1878, é a inferência de um caso a partir de uma regra geral e de um resultado, e é um tipo fraco de argumento. Em escritos posteriores, Peirce passou a chamar esse modo de **abdução**, reviu a sua caracterização (que os intérpretes discutem) e, já no século XX, descreveu-a como a única operação lógica que introduz uma ideia nova. Essa tese sobre a novidade é, portanto, posterior ao artigo de 1878. A literatura contemporânea fala também em **inferência à melhor explicação**: entre hipóteses rivais, aceita-se provisoriamente a que melhor explicaria os dados. Se as duas noções coincidem é debatido.

### Critérios para avaliar hipóteses

A tradição costuma listar critérios como poder explicativo (quantos dados a hipótese explica), simplicidade, coerência com o que já sabemos e **testabilidade** (a hipótese faz previsões que poderiam falhar?). Os critérios podem conflitar entre si, e nenhum transforma a hipótese em conclusão certa: ela continua aberta à revisão.
""",
[("regra-caso-resultado","Regra, caso e resultado","As três proposições com que Peirce distingue dedução, indução e hipótese."),
 ("hipotese-peirce","Hipótese (Peirce, 1878)","Inferência de um caso a partir de uma regra e de um resultado; depois chamada abdução."),
 ("abducao","Abdução","Nome posterior de Peirce para a inferência que propõe hipóteses explicativas."),
 ("melhor-explicacao","Inferência à melhor explicação","Aceitação provisória da hipótese que melhor explicaria os dados entre as rivais."),
 ("testabilidade","Testabilidade","Propriedade de uma hipótese que faz previsões passíveis de falhar.")],
r"""
- O médico observa febre, manchas e dor nas articulações e conjectura dengue: é uma hipótese no sentido de Peirce, a ser testada por exame.
- O detetive encontra pegadas molhadas e uma janela aberta e supõe que alguém entrou pela janela durante a chuva. Outras hipóteses (alguém deixou a janela aberta e pisou na poça ao entrar pela porta) explicam os mesmos dados; o que as decide são novas evidências.
""",
["Por que Peirce considera a hipótese, em 1878, o tipo mais fraco de inferência? E por que, mais tarde, ele a vê como a fonte das ideias novas?",
 "Pense num diagnóstico que você já fez (de um problema no carro, no computador): que hipóteses rivais havia?",
 "Simplicidade é um sinal de verdade ou só uma preferência prática?"],
[("ref.peirce.ilustracoes.3-6","REQUIRED","INTERMEDIARIA"),("ref.aristoteles.analiticos.a1","COMPLEMENTARY","INTERMEDIARIA")],
[("Na dedução de Peirce, de que se parte?","Da regra e do caso, para o resultado."),
 ("Na indução, o que se infere?","A regra, a partir do caso e do resultado."),
 ("Na hipótese, o que se infere?","O caso, a partir da regra e do resultado."),
 ("Cite dois critérios para avaliar hipóteses.","Por exemplo, poder explicativo e testabilidade.")],
[T(uid,1,"READING","Ler «Deduction, Induction, and Hypothesis»","Leitura do sexto artigo das Illustrations.","Conhecer a classificação de Peirce na fonte.",
 "- Leia o artigo (é curto; o texto está em domínio público).\n- No caderno, faça um resumo de leitura com o exemplo dos feijões nas três formas e as razões que Peirce dá para distinguir indução e hipótese.",
 70,["ref.peirce.ilustracoes.3-6"],"Resumo de leitura registrado.","Compreensão da classificação de Peirce.",["c03","c01"],RS("READING_SUMMARY")),
 T(uid,2,"LOGIC_EXERCISE","Classificar inferências como dedução, indução ou hipótese","Exercício com dez inferências.","Aplicar a classificação de Peirce.",
 "- Para dez inferências (ciência, investigação policial, medicina, cotidiano), identifique regra, caso e resultado e diga qual modo de inferência é usado.\n- Registre no caderno como nota.",
 50,["ref.peirce.ilustracoes.3-6"],"Nota com dez inferências classificadas.","Domínio da classificação.",["c05","c04"],RS("NOTE"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,3,"LOGIC_EXERCISE","Comparar hipóteses rivais","Avaliação de hipóteses por critérios.","Exercitar a inferência à melhor explicação com critérios explícitos.",
 "- Escolha um fenômeno (um episódio histórico, uma falha técnica, um dado de pesquisa) e formule três hipóteses rivais.\n- Avalie cada uma por poder explicativo, simplicidade, coerência e testabilidade, e indique que observação decidiria entre elas.\n- Registre no caderno como argumento.",
 60,[],"Três hipóteses avaliadas e uma observação decisiva proposta.","Avaliação explícita de hipóteses.",["c06","c13"],RS("ARGUMENT"),pre(uid,2,"Pressupõe a classificação.")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação objetiva.","Verificar a classificação de Peirce e a avaliação de hipóteses.","- Faça a avaliação depois das atividades.",35,[],"Avaliação da unidade enviada.","Evidência de domínio da classificação.",["c05"],{"assessmentId":"asmt."+uid},pre(uid,3,"A avaliação pressupõe a comparação de hipóteses."))])
a03=A(uid,"Avaliação — Dedução, indução e hipótese",[
 SC(uid,1,"«Todos os feijões deste saco são brancos; estes feijões são brancos; logo, estes feijões são deste saco.» Segundo Peirce (1878), é:",["Dedução","Indução","Hipótese","Silogismo perfeito"],"c","Infere o caso a partir da regra e do resultado.",["c05"],("ARGUMENTATION",)),
 SC(uid,2,"«Estes feijões são deste saco; estes feijões são brancos; logo, todos os feijões deste saco são brancos.» É:",["Dedução","Indução","Hipótese","Analogia"],"b","Infere a regra a partir do caso e do resultado.",["c05"],("ARGUMENTATION",)),
 TF(uid,3,"Para Peirce, a hipótese é a inferência mais forte das três.",False,"Em 1878, Peirce a considera um tipo fraco de argumento. A tese de que a abdução é a única operação que introduz ideias novas vem de escritos posteriores.",["c03"],("INTERPRETATION",)),
 SC(uid,4,"Qual critério pergunta se a hipótese faz previsões que poderiam falhar?",["Simplicidade","Testabilidade","Coerência","Autoridade"],"b","Testabilidade.",["c06"],("KNOWLEDGE",)),
 FI(uid,5,"«A explicação X é a mais simples; logo, X é certamente verdadeira.» Qual é o problema?",["Nenhum: simplicidade garante verdade","Trata um critério de preferência entre hipóteses como prova conclusiva","Ataque à pessoa","Falso dilema"],"b","Inferência à melhor explicação é provisória.",["c06"])],kind="OBJECTIVE",instr=OBJ)
# ---------- u04
uid=MOD+".u04"
u04=U(MOD,4,"Probabilidade e raciocínio sob incerteza",2,
["Explicar a concepção de probabilidade como frequência no longo prazo em «The Doctrine of Chances» (1878).",
 "Reconhecer erros comuns no raciocínio probabilístico (falácia do apostador, negligência da taxa de base, conjunção).",
 "Calcular probabilidades simples com frequências naturais."],
r"""
### Probabilidade como frequência

Em «The Doctrine of Chances» (1878), terceiro artigo das *Illustrations*, Peirce trata a probabilidade de um tipo de inferência como a proporção de casos, **no longo prazo**, em que inferências daquele tipo levam da verdade à verdade. Disso ele tira uma consequência ousada: como um indivíduo vive um número finito de casos, só faz sentido raciocinar por probabilidades se nos identificarmos com os interesses de uma comunidade indefinida. O artigo diz que a lógica está enraizada nesse **princípio social**. A concepção frequentista é uma entre várias; outras tratam a probabilidade como grau de crença racional, e o debate continua.

### Erros frequentes

- **Falácia do apostador**: depois de cinco caras numa moeda honesta, a sexta jogada continua com probabilidade 1/2. Eventos independentes não «compensam» os anteriores.
- **Negligência da taxa de base**: um exame com 99% de acerto para uma doença que atinge 1 em 1.000 pessoas. Se o resultado der positivo, a chance de ter a doença é baixa, porque a maioria dos positivos vem dos muitos saudáveis com resultado falso.
- **Conjunção**: a probabilidade de «A e B» nunca é maior que a de A sozinho, por mais que uma história detalhada pareça mais plausível.

### Frequências naturais

Um modo seguro de raciocinar é contar casos. Em 100.000 pessoas, cerca de 100 têm a doença; o exame acerta em 99 delas. Das 99.900 saudáveis, 1% (999) testam positivo. Dos 1.098 positivos, só 99 estão doentes: cerca de 9%.
""",
[("frequencia","Probabilidade como frequência","Proporção de casos, no longo prazo, em que um tipo de evento ou de inferência ocorre ou acerta."),
 ("principio-social","Princípio social (Peirce)","Tese de que o raciocínio probabilístico exige identificar-se com os interesses de uma comunidade indefinida."),
 ("falacia-apostador","Falácia do apostador","Crença de que eventos independentes compensam os resultados anteriores."),
 ("taxa-base","Taxa de base","Frequência de uma característica na população, que deve entrar no cálculo de probabilidades condicionais."),
 ("conjuncao","Regra da conjunção","A probabilidade de A e B não excede a probabilidade de A.")],
r"""
- Na roleta, depois de dez vermelhos seguidos, muitos apostam no preto. A roda não tem memória.
- Um sistema de reconhecimento facial que reconhece 99% dos procurados e dá alarme falso em 1% dos inocentes, aplicado a uma multidão em busca de poucos suspeitos, produz muito mais alarmes falsos que verdadeiros.
""",
["Por que, segundo Peirce, a probabilidade exige pensar além do próprio indivíduo?",
 "Que decisões públicas dependem de levar em conta a taxa de base?",
 "Por que histórias detalhadas parecem mais prováveis do que realmente são?"],
[("ref.peirce.ilustracoes.3-6","REQUIRED","INTERMEDIARIA"),("ref.forallx.tfl","COMPLEMENTARY","INTRODUTORIA")],
[("Como Peirce define a probabilidade de um tipo de inferência em 1878?","Como a proporção, no longo prazo, de casos em que ela leva da verdade à verdade."),
 ("O que é a falácia do apostador?","Supor que eventos independentes compensam os anteriores."),
 ("Por que um exame muito preciso pode dar maioria de falsos positivos?","Porque a doença é rara (taxa de base baixa)."),
 ("A probabilidade de «A e B» pode superar a de A?","Não.")],
[T(uid,1,"READING","Ler «The Doctrine of Chances»","Leitura do terceiro artigo das Illustrations.","Conhecer a concepção frequentista de Peirce e o princípio social.",
 "- Leia o artigo.\n- No caderno, faça um resumo de leitura: a definição de probabilidade, o argumento sobre o número finito de casos de um indivíduo e a conclusão sobre o princípio social.",
 70,["ref.peirce.ilustracoes.3-6"],"Resumo de leitura registrado.","Compreensão da concepção de Peirce.",["c03","c01"],RS("READING_SUMMARY")),
 T(uid,2,"LOGIC_EXERCISE","Resolver problemas com frequências naturais","Exercício com seis problemas.","Calcular probabilidades condicionais contando casos.",
 "- Resolva seis problemas (exames médicos, testes de detecção, sorteios), primeiro intuitivamente e depois com uma tabela de frequências naturais.\n- Compare a resposta intuitiva com a calculada.\n- Registre no caderno como nota.",
 60,[],"Nota com seis problemas resolvidos.","Uso correto de frequências naturais.",["c05","c06"],RS("NOTE")),
 T(uid,3,"LOGIC_EXERCISE","Identificar erros probabilísticos","Exercício com oito trechos.","Reconhecer falácias probabilísticas em textos reais.",
 "- Em oito trechos (notícias, propagandas, discursos), identifique o erro (apostador, taxa de base, conjunção ou outro) e reescreva a inferência de forma correta.\n- Registre no caderno como nota.",
 45,[],"Nota com oito trechos analisados.","Sensibilidade aos erros probabilísticos.",["c06","c13"],RS("NOTE"),pre(uid,2,"Pressupõe os cálculos.")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação objetiva.","Verificar o raciocínio probabilístico.","- Faça a avaliação depois das atividades.",35,[],"Avaliação da unidade enviada.","Evidência de raciocínio correto sob incerteza.",["c05"],{"assessmentId":"asmt."+uid},pre(uid,3,"A avaliação pressupõe a análise dos erros."))])
a04=A(uid,"Avaliação — Probabilidade e incerteza",[
 FI(uid,1,"«Saíram cinco caras seguidas numa moeda honesta; agora coroa é mais provável.» Qual é o erro?",["Falácia do apostador","Negligência da taxa de base","Regra da conjunção","Nenhum"],"a","Jogadas independentes não se compensam.",["c06"]),
 SC(uid,2,"Uma doença atinge 1 em 1.000 pessoas; um exame acerta 99% dos doentes e dá falso positivo em 1% dos saudáveis. Com resultado positivo, a probabilidade de estar doente é aproximadamente:",["99%","50%","9%","1%"],"c","99 doentes positivos contra 999 saudáveis positivos em 100.000.",["c05","c06"],("ARGUMENTATION",)),
 TF(uid,3,"«Ana é bancária e toca violino» pode ser mais provável que «Ana é bancária».",False,"A conjunção não excede nenhum dos componentes.",["c05"],("ARGUMENTATION",)),
 SC(uid,4,"Em «The Doctrine of Chances», Peirce conclui que a lógica está enraizada:",["No interesse próprio do indivíduo","No princípio social","Na revelação","Na intuição matemática"],"b","O raciocínio probabilístico exige identificar-se com uma comunidade indefinida.",["c03"],("INTERPRETATION",)),
 SC(uid,5,"Um sistema reconhece 99% dos procurados e dá alarme falso em 1% dos inocentes. Ele procura 10 suspeitos numa multidão de 100.000 pessoas. O que esperar?",["Quase todos os alarmes serão verdadeiros","A maioria dos alarmes será falsa","Nenhum alarme falso","Exatamente 10 alarmes"],"b","Cerca de 1.000 inocentes darão alarme contra cerca de 10 suspeitos.",["c06","c13"],("CRITICAL_ANALYSIS",))],kind="OBJECTIVE",instr=OBJ)
dump('disciplines/F07/modules/m04.json',M("f07",4,"Indução, abdução e probabilidade informal","O problema da indução em Hume, os métodos de Mill, a classificação de Peirce em dedução, indução e hipótese, e o raciocínio probabilístico com seus erros mais comuns.",[u01,u02,u03,u04]))
json.dump([a01,a02,a03,a04],open('/home/user/gen/asm_f07_m04.json','w'),ensure_ascii=False)
