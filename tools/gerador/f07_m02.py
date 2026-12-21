import helpers  # F07 aprovada pela banca (R2 + conferência, 2026-12-21)
from helpers import *
import json
MOD="f07.m02"
# ---------- u01
uid=MOD+".u01"
u01=U(MOD,1,"Conectivos e tabelas de verdade",1,
["Definir os cinco conectivos verofuncionais pelas suas condições de verdade.",
 "Calcular o valor de verdade de fórmulas compostas.",
 "Reconhecer o que Wittgenstein propõe com as tabelas de verdade no *Tractatus* (4.31, 5.101)."],
r"""
### Verofuncionalidade

Um conectivo é **verofuncional** quando o valor de verdade da frase composta depende só dos valores de verdade das frases componentes. «Não», «e», «ou», «se... então» e «se e somente se», tomados no sentido da lógica clássica, são verofuncionais. «Porque» não é: «a rua molhou porque choveu» pode ser falsa mesmo que as duas frases sejam verdadeiras (talvez a rua tenha sido lavada).

### As condições de verdade

Escreva V para verdadeiro e F para falso.

- **Negação** (¬P): verdadeira quando P é falsa, e falsa quando P é verdadeira.
- **Conjunção** (P ∧ Q): verdadeira só quando P e Q são ambas verdadeiras.
- **Disjunção** (P ∨ Q): falsa só quando P e Q são ambas falsas (sentido inclusivo).
- **Condicional** (P → Q): falsa só quando P é verdadeira e Q é falsa. P é o **antecedente**; Q, o **consequente**.
- **Bicondicional** (P ↔ Q): verdadeira quando P e Q têm o mesmo valor.

Uma **tabela de verdade** percorre todas as combinações de valores das letras. Com duas letras há quatro linhas (VV, VF, FV, FF); com três, oito; com n letras, 2ⁿ. Para calcular uma fórmula composta, calcule primeiro as partes mais internas. Exemplo, ¬(P ∧ Q) ∨ R na linha P = V, Q = V, R = F: P ∧ Q = V; ¬(P ∧ Q) = F; F ∨ R = F ∨ F = F.

### O condicional material

A definição do condicional surpreende: «se a Lua é de queijo, então 2 + 2 = 4» sai verdadeira (antecedente falso), e também «se 2 + 2 = 4, então Paris fica na França» (consequente verdadeiro), embora não haja relação entre as partes. O condicional da lógica clássica, chamado **material**, só exclui um caso: antecedente verdadeiro e consequente falso. Isso captura o núcleo do que prometemos com «se... então» (não pode acontecer P sem Q), mas deixa de fora a conexão de sentido ou de causa que muitas vezes queremos dizer. A distância entre o condicional material e o «se» da linguagem comum é um tema discutido em filosofia da lógica e volta na unidade 4.

### Antes das tabelas: os estoicos

A lógica das proposições ligadas por conectivos não começa no século XIX. Os estoicos, sobretudo Crisipo (século III a.C.), estudaram proposições compostas com «se», «e» e «ou» e listaram cinco formas de argumento que tomavam como **indemonstráveis**, isto é, básicas. Diógenes Laércio as resume (*Vidas* VII, 79–81): se o primeiro, o segundo; o primeiro; logo, o segundo (a forma que a tradição chamou *modus ponens*); se o primeiro, o segundo; não o segundo; logo, não o primeiro (*modus tollens*); e três formas com a conjunção negada e com a disjunção, que nos estoicos é exclusiva. Diógenes é um relato doxográfico tardio (século III d.C.); há também o testemunho de Sexto Empírico. Como os estoicos entendiam o condicional, e quanto essa lógica antecipa a moderna, é discutido pelos historiadores. A lógica estoica é retomada em F02 (escolas helenísticas); a lógica no mundo islâmico e a teoria escolástica das consequências, em F03; a epistemologia budista dos meios de conhecimento, em F08.

### Wittgenstein e as tabelas

O *Tractatus logico-philosophicus* (1921) é um dos textos que popularizaram as tabelas de verdade como método. Em 4.31 Wittgenstein apresenta esquemas em que V e F são combinados para as proposições elementares, e em 5.101 lista as dezesseis funções de verdade possíveis de duas proposições. Para ele, as proposições compostas são funções de verdade das elementares, e as tabelas mostram isso. Você não precisa aderir à filosofia do *Tractatus* para usar o método; mas ler essas passagens mostra que uma técnica de cálculo nasceu de uma tese sobre a natureza da proposição.
""",
[("verofuncional","Conectivo verofuncional","Conectivo cujo valor de verdade depende só dos valores das frases componentes."),
 ("tabela-verdade","Tabela de verdade","Quadro que percorre todas as combinações de valores das letras e calcula o valor da fórmula em cada uma."),
 ("condicional-material","Condicional material","P → Q, falso só quando P é verdadeira e Q é falsa."),
 ("antecedente-consequente","Antecedente e consequente","Em P → Q, P é o antecedente e Q é o consequente.")],
r"""
- «Se você estudar, passará» (E → P) só é desmentida por quem estudou e não passou. Quem não estudou, passe ou não, não desmente a promessa.
- «Ou você paga, ou não entra» é usada no sentido de uma disjunção; logicamente, equivale a «se você não paga, não entra» (¬Pg → ¬En).
""",
["Por que «porque» não é um conectivo verofuncional?",
 "O condicional material lhe parece uma boa tradução de «se... então»? Dê um caso em que ele parece certo e um em que parece estranho.",
 "Que ganho há em transformar a análise de proposições num cálculo?"],
[("ref.wittgenstein.tractatus.4-31","REQUIRED","INTERMEDIARIA"),("ref.forallx.tfl","COMPLEMENTARY","INTRODUTORIA"),("ref.diogenes.vidas.7-79","COMPLEMENTARY","INTERMEDIARIA")],
[("Quando P → Q é falsa?","Só quando P é verdadeira e Q é falsa."),
 ("Quantas linhas tem a tabela de verdade de uma fórmula com três letras?","Oito (2³)."),
 ("O que é um conectivo verofuncional?","Aquele cujo valor de verdade depende só dos valores das componentes."),
 ("O que Wittgenstein apresenta em *Tractatus* 5.101?","As dezesseis funções de verdade possíveis de duas proposições.")],
[T(uid,1,"READING","Ler as passagens do Tractatus sobre funções de verdade","Leitura de *Tractatus* 4.31–4.442 e 5.101.","Ver a origem filosófica do método das tabelas.",
 "- Leia 4.31 a 4.442 e 5.101.\n- No caderno, faça um resumo de leitura: o que é uma proposição elementar, o que é uma função de verdade e como os esquemas de V e F as representam.",
 60,["ref.wittgenstein.tractatus.4-31"],"Resumo de leitura registrado.","Compreensão da ideia de função de verdade.",["c03","c04"],RS("READING_SUMMARY")),
 T(uid,2,"LOGIC_EXERCISE","Construir tabelas de verdade","Exercício com dez fórmulas.","Dominar o cálculo de valores de verdade.",
 "- Construa as tabelas de verdade completas de dez fórmulas (cinco com duas letras e cinco com três), por exemplo: ¬(P ∨ Q); (P → Q) ∧ (Q → P); (P ∧ Q) → R; ¬P → (P → Q).\n- Escreva as linhas como listas (P = V, Q = F: ...).\n- Registre no caderno como nota.",
 70,["ref.forallx.tfl"],"Nota com as dez tabelas completas.","Cálculo correto de valores de verdade.",["c05","c04"],RS("NOTE")),
 T(uid,3,"CONCEPT_STUDY","Comparar o «se» comum e o condicional material","Estudo de casos.","Perceber o que o condicional material captura e o que deixa de fora.",
 "- Escreva seis frases condicionais da vida comum.\n- Para cada uma, diga em que situação ela seria desmentida e se o condicional material dá o resultado intuitivo.\n- Registre no caderno como nota, com uma conclusão de três a cinco linhas.",
 40,[],"Nota com os seis casos e a conclusão.","Compreensão dos limites do condicional material.",["c04","c06"],RS("NOTE"),pre(uid,2,"Pressupõe as tabelas.")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação objetiva.","Verificar as condições de verdade dos conectivos.","- Faça a avaliação depois das atividades.",35,[],"Avaliação da unidade enviada.","Evidência de domínio das tabelas.",["c05"],{"assessmentId":"asmt."+uid},pre(uid,2,"A avaliação pressupõe as tabelas."))])
a01=A(uid,"Avaliação — Conectivos e tabelas de verdade",[
 SC(uid,1,"Em que caso P → Q é falsa?",["P falsa e Q verdadeira","P verdadeira e Q falsa","P e Q falsas","P e Q verdadeiras"],"b","É o único caso excluído pelo condicional material.",["c04"],("KNOWLEDGE",)),
 SC(uid,2,"Qual é o valor de ¬(P ∧ Q) ∨ R quando P = V, Q = V e R = F?",["V","F","Depende do contexto","Não está definido"],"b","P ∧ Q = V; ¬(P ∧ Q) = F; F ∨ F = F.",["c05"],("ARGUMENTATION",)),
 TF(uid,3,"«Porque» é um conectivo verofuncional.",False,"Duas frases verdadeiras não bastam para que «A porque B» seja verdadeira.",["c04"],("KNOWLEDGE",)),
 SC(uid,4,"Quantas linhas tem a tabela de verdade de (P ∧ Q) → (R ∨ S)?",["4","8","16","32"],"c","Quatro letras: 2⁴ = 16.",["c05"],("KNOWLEDGE",)),
 SC(uid,5,"Em *Tractatus* 5.101, Wittgenstein lista:",["As regras da dedução natural","As dezesseis funções de verdade de duas proposições","Os silogismos válidos","As falácias informais"],"b","Duas proposições têm 4 combinações de valores (4 linhas); as funções de verdade são as 2⁴ = 16 maneiras de atribuir V ou F a essas quatro linhas.",["c03"],("INTERPRETATION",))],kind="OBJECTIVE",instr=OBJ)
# ---------- u02
uid=MOD+".u02"
u02=U(MOD,2,"Tautologia, contradição, equivalência e validade",1,
["Classificar fórmulas como tautologias, contradições ou contingências.",
 "Testar a equivalência entre fórmulas e reconhecer equivalências úteis (De Morgan, contraposição).",
 "Testar a validade de argumentos pelo método das tabelas.",
 "Interpretar o que o *Tractatus* diz sobre tautologia e contradição (4.46–4.4661)."],
r"""
### Três tipos de fórmula

Olhando a última coluna de uma tabela de verdade:

- **Tautologia**: verdadeira em todas as linhas. Ex.: P ∨ ¬P.
- **Contradição**: falsa em todas as linhas. Ex.: P ∧ ¬P.
- **Contingência**: verdadeira em algumas linhas e falsa em outras. Ex.: P → Q.

No *Tractatus* (4.46–4.4661), Wittgenstein diz que tautologia e contradição são casos-limite: a tautologia é verdadeira em qualquer situação e por isso não diz nada sobre como o mundo é; a contradição não é verdadeira em situação nenhuma. Ambas «carecem de sentido» (*sinnlos*) no vocabulário dele, sem por isso serem disparates. É uma tese discutida, mas aponta algo que você pode verificar nas tabelas: «chove ou não chove» não informa sobre o tempo.

### Equivalência

Duas fórmulas são **equivalentes** quando têm o mesmo valor em todas as linhas. Algumas equivalências são usadas o tempo todo:

- **De Morgan**: ¬(P ∧ Q) equivale a ¬P ∨ ¬Q; ¬(P ∨ Q) equivale a ¬P ∧ ¬Q. «Não é verdade que ele é rico e feliz» = «ele não é rico ou não é feliz».
- **Contraposição**: P → Q equivale a ¬Q → ¬P. «Se é cão, é mamífero» = «se não é mamífero, não é cão».
- **Condicional como disjunção**: P → Q equivale a ¬P ∨ Q.
- **Dupla negação**: ¬¬P equivale a P.

Atenção: P → Q **não** equivale a Q → P (a **recíproca**) nem a ¬P → ¬Q (a **inversa**). Confundi-las está na origem de duas falácias formais (módulo 5).

### Validade pelo método das tabelas

Um argumento é válido quando não há nenhuma linha em que todas as premissas sejam verdadeiras e a conclusão falsa. O método: (1) faça uma tabela com todas as letras; (2) calcule cada premissa e a conclusão; (3) procure uma linha com premissas todas V e conclusão F. Se houver, o argumento é inválido, e essa linha é um contraexemplo; se não houver, é válido. Para o modus tollens (P → Q; ¬Q; logo ¬P), a única linha em que as duas premissas são verdadeiras é P = F, Q = F, e nela a conclusão ¬P é verdadeira: válido. O método é mecânico e sempre termina, mas cresce depressa: com dez letras são 1.024 linhas. Por isso, na prática, usamos também a dedução natural (próximas unidades).
""",
[("tautologia","Tautologia","Fórmula verdadeira em todas as linhas da tabela."),
 ("contradicao","Contradição","Fórmula falsa em todas as linhas da tabela."),
 ("equivalencia","Equivalência lógica","Relação entre fórmulas que têm o mesmo valor de verdade em todas as linhas."),
 ("de-morgan","Leis de De Morgan","¬(P ∧ Q) ≡ ¬P ∨ ¬Q e ¬(P ∨ Q) ≡ ¬P ∧ ¬Q."),
 ("contraposicao","Contraposição","P → Q equivale a ¬Q → ¬P; não equivale à recíproca Q → P.")],
r"""
- «Se o alarme tocou, alguém entrou» equivale a «se ninguém entrou, o alarme não tocou». Não equivale a «se alguém entrou, o alarme tocou» (talvez o alarme estivesse desligado).
- «Não é verdade que choveu e ventou» não diz que nem choveu nem ventou; pela lei de De Morgan, diz que não choveu ou não ventou (ou nenhum dos dois). Confundir ¬(P ∧ Q) com ¬P ∧ ¬Q é um erro frequente.
""",
["Uma tautologia «não diz nada». Então para que servem as tautologias em lógica?",
 "Por que tantas pessoas confundem um condicional com sua recíproca?",
 "Que vantagens e desvantagens tem um método mecânico como o das tabelas?"],
[("ref.wittgenstein.tractatus.4-31","REQUIRED","INTERMEDIARIA"),("ref.forallx.tfl","COMPLEMENTARY","INTRODUTORIA")],
[("O que é uma tautologia? Dê um exemplo.","Fórmula verdadeira em todas as linhas; P ∨ ¬P."),
 ("Escreva a lei de De Morgan para ¬(P ∧ Q).","¬P ∨ ¬Q."),
 ("P → Q equivale à sua recíproca?","Não; equivale à contrapositiva ¬Q → ¬P."),
 ("Como se testa a validade pelo método das tabelas?","Procurando uma linha com todas as premissas verdadeiras e conclusão falsa; se não houver, o argumento é válido.")],
[T(uid,1,"READING","Ler o Tractatus sobre tautologia e contradição","Leitura de *Tractatus* 4.46–4.4661.","Conhecer uma interpretação filosófica influente das tautologias.",
 "- Leia 4.46 a 4.4661.\n- No caderno, faça um resumo de leitura: o que são tautologia e contradição, por que «não dizem nada» e a diferença entre *sinnlos* e disparate.",
 45,["ref.wittgenstein.tractatus.4-31"],"Resumo de leitura registrado.","Compreensão da tese do *Tractatus* sobre tautologias.",["c03","c04"],RS("READING_SUMMARY")),
 T(uid,2,"LOGIC_EXERCISE","Classificar fórmulas e testar equivalências","Exercício com tabelas.","Aplicar as tabelas para classificar e comparar fórmulas.",
 "- Classifique oito fórmulas como tautologia, contradição ou contingência.\n- Prove por tabela as duas leis de De Morgan e a contraposição.\n- Mostre por tabela que P → Q não equivale a Q → P.\n- Registre no caderno como nota.",
 70,["ref.forallx.tfl"],"Nota com as classificações e as provas por tabela.","Domínio da classificação de fórmulas e da equivalência.",["c05"],RS("NOTE")),
 T(uid,3,"LOGIC_EXERCISE","Testar argumentos por tabela","Teste de validade de seis argumentos.","Aplicar o método das tabelas à validade.",
 "- Teste por tabela: modus ponens, modus tollens, silogismo disjuntivo (P ∨ Q; ¬P; logo Q), afirmação do consequente, negação do antecedente e silogismo hipotético (P → Q; Q → R; logo P → R).\n- Para os inválidos, indique a linha que serve de contraexemplo.\n- Registre no caderno como argumento.",
 60,["ref.forallx.tfl"],"Seis testes registrados, com contraexemplos para os inválidos.","Uso correto do teste de validade.",["c05","c06"],RS("ARGUMENT"),pre(uid,2,"Pressupõe as tabelas.")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação objetiva.","Verificar classificação, equivalência e validade.","- Faça a avaliação depois das atividades.",35,[],"Avaliação da unidade enviada.","Evidência de domínio do método das tabelas.",["c05"],{"assessmentId":"asmt."+uid},pre(uid,3,"A avaliação pressupõe os testes."))])
a02=A(uid,"Avaliação — Tautologia, equivalência e validade",[
 SC(uid,1,"Qual destas fórmulas é uma tautologia?",["P → Q","P ∨ ¬P","P ∧ ¬P","P ∨ Q"],"b","É verdadeira em todas as linhas.",["c04"],("KNOWLEDGE",)),
 SC(uid,2,"Qual fórmula equivale a ¬(P ∨ Q)?",["¬P ∨ ¬Q","¬P ∧ ¬Q","P ∧ Q","¬P → Q"],"b","Lei de De Morgan.",["c04","c05"],("KNOWLEDGE",)),
 SC(uid,3,"«Se é cão, é mamífero.» Qual frase é equivalente?",["Se é mamífero, é cão","Se não é cão, não é mamífero","Se não é mamífero, não é cão","É cão e é mamífero"],"c","É a contrapositiva; (a) é a recíproca e (b) a inversa.",["c05"],("ARGUMENTATION",)),
 MC(uid,4,"Quais destas formas são válidas? (marque todas as corretas)",["P → Q; P; logo Q","P → Q; Q; logo P","P → Q; ¬Q; logo ¬P","P ∨ Q; ¬P; logo Q"],["a","c","d"],"Modus ponens, modus tollens e silogismo disjuntivo são válidos; (b) é a afirmação do consequente.",["c05"],("ARGUMENTATION",)),
 TF(uid,5,"Segundo o *Tractatus*, a tautologia é verdadeira em qualquer situação e por isso não diz nada sobre como o mundo é.",True,"É a tese de 4.461–4.462, interpretada na unidade.",["c03"],("INTERPRETATION",))],kind="OBJECTIVE",instr=OBJ)
# ---------- u03
uid=MOD+".u03"
u03=U(MOD,3,"Dedução natural: regras de introdução e eliminação",1,
["Explicar o que é uma prova em dedução natural.",
 "Aplicar as regras de introdução e eliminação da conjunção, da disjunção e do condicional.",
 "Usar suposições e descartá-las corretamente (prova condicional)."],
r"""
### Por que provas

As tabelas decidem a validade, mas não mostram **por que** a conclusão se segue, e ficam enormes com muitas letras. Um sistema de **dedução natural** faz o que fazemos ao raciocinar: parte das premissas e avança por passos pequenos, cada um autorizado por uma regra. Os sistemas desse tipo foram apresentados nos anos 1930 (Gerhard Gentzen e Stanisław Jaśkowski, de modo independente); aqui usamos a notação de linhas numeradas com barras verticais para as suposições (estilo de Fitch), a do manual indicado como leitura.

### Uma prova

Uma prova é uma lista de linhas numeradas. Cada linha é uma premissa ou se justifica por uma regra aplicada a linhas anteriores, indicadas ao lado.

Prova de P ∧ Q, (P → R) ⊢ R ∧ Q (o símbolo ⊢ lê-se «prova-se»):

1. P ∧ Q (premissa)
2. P → R (premissa)
3. P (∧E, 1)
4. R (→E, 2, 3)
5. Q (∧E, 1)
6. R ∧ Q (∧I, 4, 5)

### Regras básicas

Cada conectivo tem uma regra para **introduzi-lo** (chegar a uma fórmula com ele) e uma para **eliminá-lo** (usar uma fórmula com ele).

- **∧I**: de A e de B, conclua A ∧ B. **∧E**: de A ∧ B, conclua A (ou B).
- **∨I**: de A, conclua A ∨ B (qualquer B). **∨E** (prova por casos): de A ∨ B, de uma subprova que vai de A a C e de outra que vai de B a C, conclua C.
- **→E** (modus ponens): de A → B e de A, conclua B.
- **→I** (prova condicional): suponha A; se, a partir dessa suposição, chegar a B, descarte a suposição e conclua A → B.

### Suposições

A regra →I é a mais importante e a mais delicada. Para provar «se A, então B», você **supõe** A temporariamente, abrindo uma subprova (recuada e marcada com uma barra), e raciocina até B. Ao fechar a subprova, A deixa de valer, e o que fica é A → B. As linhas de dentro de uma subprova fechada não podem ser usadas fora dela: elas dependiam de uma suposição que já foi descartada. É o mesmo cuidado de quem diz «suponhamos, para argumentar, que...» e depois não esquece que só supôs.
""",
[("deducao-natural","Dedução natural","Sistema de prova em que se avança das premissas à conclusão por passos autorizados por regras de introdução e eliminação dos conectivos."),
 ("prova","Prova","Sequência de linhas, cada uma premissa, suposição ou resultado de uma regra aplicada a linhas anteriores."),
 ("suposicao","Suposição","Hipótese introduzida temporariamente numa subprova e descartada ao fechá-la."),
 ("prova-condicional","Prova condicional (→I)","Supor A, derivar B e, ao fechar a subprova, concluir A → B.")],
r"""
- **Prova por casos no cotidiano**: «Ou ela veio de ônibus, ou de metrô. Se veio de ônibus, chegou atrasada (o trânsito parou). Se veio de metrô, também chegou atrasada (o metrô estava em greve). Logo, chegou atrasada.» É a regra ∨E.
- **Prova condicional no cotidiano**: «Suponha que o voo atrase. Então perdemos a conexão, e então chegamos amanhã. Logo, se o voo atrasar, chegamos amanhã.»
""",
["Que vantagem tem uma prova sobre uma tabela de verdade? E que desvantagem?",
 "Por que as linhas de uma subprova fechada não podem ser usadas fora dela?",
 "Você usa provas por casos quando decide alguma coisa? Dê um exemplo."],
[("ref.forallx.tfl","REQUIRED","INTERMEDIARIA"),("ref.carroll.tartaruga.integral","COMPLEMENTARY","INTRODUTORIA")],
[("O que diz a regra →I?","Supondo A e derivando B, descarta-se a suposição e conclui-se A → B."),
 ("O que diz a regra ∨E?","De A ∨ B, de uma subprova de A a C e de outra de B a C, conclui-se C."),
 ("Pode-se usar fora de uma subprova uma linha de dentro dela?","Não: ela dependia de uma suposição já descartada."),
 ("Quem apresentou os primeiros sistemas de dedução natural?","Gentzen e Jaśkowski, de modo independente, nos anos 1930.")],
[T(uid,1,"READING","Estudar as regras básicas no manual","Leitura das partes do *forall x: Calgary* sobre dedução natural para a lógica verofuncional.","Aprender as regras e a notação de prova.",
 "- Leia, no manual, a apresentação das regras básicas da dedução natural (conjunção, condicional, disjunção) e os exemplos resolvidos.\n- No caderno, faça uma nota com cada regra, sua forma e um exemplo seu.",
 80,["ref.forallx.tfl"],"Nota com as regras, as formas e os exemplos.","Conhecimento das regras básicas.",["c05","c04"],RS("NOTE")),
 T(uid,2,"LOGIC_EXERCISE","Fazer provas diretas","Exercício com oito provas sem suposições.","Aplicar ∧I, ∧E, ∨I e →E.",
 "- Faça oito provas curtas usando só ∧I, ∧E, ∨I e →E (por exemplo: P ∧ Q ⊢ Q ∧ P; P, P → Q, Q → R ⊢ R).\n- Justifique cada linha com a regra e as linhas usadas.\n- Registre no caderno como argumento.",
 70,["ref.forallx.tfl"],"Oito provas justificadas linha a linha.","Domínio das regras diretas.",["c05"],RS("ARGUMENT"),pre(uid,1,"Pressupõe o estudo das regras.")),
 T(uid,3,"LOGIC_EXERCISE","Fazer provas com suposições","Exercício com prova condicional e prova por casos.","Usar e descartar suposições corretamente.",
 "- Faça seis provas que exijam →I ou ∨E (por exemplo: P → Q, Q → R ⊢ P → R; P ∨ Q, P → R, Q → R ⊢ R).\n- Marque claramente o início e o fim de cada subprova.\n- Registre no caderno como argumento.",
 80,["ref.forallx.tfl"],"Seis provas com subprovas corretamente abertas e fechadas.","Uso correto de suposições.",["c05"],RS("ARGUMENT"),pre(uid,2,"Pressupõe as provas diretas.")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação objetiva.","Verificar o domínio das regras básicas.","- Faça a avaliação depois das atividades.",40,[],"Avaliação da unidade enviada.","Evidência de domínio da dedução natural.",["c05"],{"assessmentId":"asmt."+uid},pre(uid,3,"A avaliação pressupõe as provas."))])
a03=A(uid,"Avaliação — Dedução natural",[
 SC(uid,1,"Na prova de P ∧ Q, P → R ⊢ R ∧ Q, que regra justifica passar de P ∧ Q a P?",["∧I","∧E","→E","∨I"],"b","Eliminação da conjunção.",["c05"],("ARGUMENTATION",)),
 {**SC(uid,2,"Ordene as linhas de uma prova de P → Q, Q → R ⊢ P → R.",[],"a","",["c05"]),"type":"ORDERING",
  "options":[{"id":"l1","text":"Suponha P"},{"id":"l2","text":"Q, por →E a partir de P → Q e P"},{"id":"l3","text":"R, por →E a partir de Q → R e Q"},{"id":"l4","text":"Feche a subprova e conclua P → R, por →I"}],
  "answerKey":["l1","l2","l3","l4"],"explanationMarkdown":"Supõe-se o antecedente, chega-se ao consequente e descarta-se a suposição.","dimensions":["ARGUMENTATION"]},
 SC(uid,3,"A regra ∨I permite concluir, a partir de P:",["P ∧ Q","P ∨ Q, para qualquer Q","Q","¬P"],"b","Uma disjunção é verdadeira quando um dos lados é.",["c05"],("KNOWLEDGE",)),
 TF(uid,4,"Uma linha obtida dentro de uma subprova pode ser usada depois que a subprova é fechada.",False,"Ela dependia da suposição descartada.",["c05"],("KNOWLEDGE",)),
 SC(uid,5,"«Ou ela veio de ônibus, ou de metrô; nos dois casos chegou atrasada; logo, chegou atrasada.» Que regra está em ação?",["→I","∨E (prova por casos)","∧E","∨I"],"b","Dos dois casos da disjunção chega-se à mesma conclusão.",["c05"],("ARGUMENTATION",))],kind="OBJECTIVE",instr=OBJ)
# ---------- u04
uid=MOD+".u04"
u04=U(MOD,4,"Negação, redução ao absurdo e estratégias de prova",1,
["Aplicar as regras da negação e a redução ao absurdo.",
 "Planejar provas a partir da forma da conclusão.",
 "Discutir os chamados paradoxos do condicional material e a resposta da lógica clássica.",
 "Construir e defender um argumento sobre a adequação do condicional material."],
r"""
### Regras da negação

- **¬I** (redução ao absurdo): suponha A; se dessa suposição se chega a uma contradição (B e ¬B), descarte A e conclua ¬A.
- **¬E**: de A e ¬A, conclua ⊥ (a contradição, «o absurdo»).
- **Explosão** (de ⊥, conclua qualquer fórmula) e **dupla negação** (de ¬¬A, conclua A) completam o sistema clássico. (Algumas versões do manual tomam como básica a regra da prova indireta, da qual a dupla negação é derivada; confira a versão que você usar.) A regra da dupla negação é aceita pela lógica clássica e recusada pela lógica **intuicionista**, que exige, para afirmar A, uma prova construtiva de A, e não apenas a refutação de ¬A. O debate entre as duas escolas é um debate filosófico sobre o que é provar e sobre a natureza da verdade matemática.

A redução ao absurdo é antiga. A prova de Euclides de que os números primos são mais numerosos que qualquer quantidade dada (*Elementos* IX.20) costuma ser apresentada nessa forma, embora a classificação da prova original seja discutida (há quem a leia como construtiva). Na versão usual: suponha que haja só um número finito de primos; multiplique todos e some 1. O número obtido é maior que 1, logo é primo ou tem um fator primo (todo número maior que 1 tem); mas não é divisível por nenhum primo da lista, que deixa resto 1. Há, portanto, um primo fora da lista, o que contradiz a suposição.

### Estratégias

Planeje de trás para a frente, olhando a **conclusão**:

- Se for A → B, suponha A e procure B (→I).
- Se for ¬A, suponha A e procure uma contradição (¬I).
- Se for A ∧ B, prove A e prove B (∧I).
- Se houver uma disjunção entre as premissas, considere a prova por casos (∨E).
- Se nada funcionar, suponha a negação da conclusão e procure o absurdo.

### Os paradoxos do condicional material

Na lógica clássica valem P ⊢ Q → P e ¬P ⊢ P → Q. Isso parece estranho: de «Brasília é a capital do Brasil» segue-se «se a Lua é de queijo, Brasília é a capital do Brasil»; e de «não choveu» segue-se «se choveu, o mundo acabou». Essas consequências foram chamadas de **paradoxos** do condicional material. Há várias respostas. A resposta clássica diz que esses condicionais são verdadeiros mas inúteis na conversa (dizer um condicional quando se sabe que o antecedente é falso engana o ouvinte, embora não diga algo falso). Outras propostas mudam a lógica: condicionais **estritos** (exigem necessidade, módulo 7), lógicas **relevantes** (exigem conexão de conteúdo entre antecedente e consequente) ou teorias que tratam o «se» comum como algo diferente de um conectivo verofuncional. Nenhuma posição é consenso; o importante é saber o que cada uma ganha e perde.
""",
[("reducao-absurdo","Redução ao absurdo (¬I)","Supor A, derivar uma contradição e concluir ¬A."),
 ("intuicionismo","Lógica intuicionista","Lógica que recusa a eliminação da dupla negação e o terceiro excluído como princípios gerais, exigindo prova direta."),
 ("paradoxos-condicional","Paradoxos do condicional material","Consequências como P ⊢ Q → P e ¬P ⊢ P → Q, que parecem estranhas para o «se» comum."),
 ("estrategia-prova","Estratégia de prova","Plano que parte da forma da conclusão para escolher regras e suposições.")],
r"""
- Um detetive raciocina por absurdo: «Suponha que o mordomo seja o culpado. Então ele estava na biblioteca às dez. Mas às dez ele estava na estação, como mostram as câmeras. Logo, o mordomo não é o culpado.»
- «Se eu ganhar na loteria, compro uma casa» dito por quem nem jogou soa enganoso, embora pelo condicional material seja verdadeiro (antecedente falso).
""",
["A redução ao absurdo lhe parece tão convincente quanto uma prova direta? Por quê?",
 "Qual resposta aos paradoxos do condicional material lhe parece mais razoável?",
 "Por que alguém recusaria a regra da dupla negação?"],
[("ref.forallx.tfl","REQUIRED","INTERMEDIARIA"),("ref.wittgenstein.tractatus.4-31","COMPLEMENTARY","INTERMEDIARIA")],
[("O que diz a regra ¬I?","Supondo A e derivando uma contradição, conclui-se ¬A."),
 ("Que regra a lógica intuicionista recusa?","A eliminação da dupla negação (de ¬¬A, concluir A) como regra geral."),
 ("Dê um exemplo de «paradoxo» do condicional material.","¬P ⊢ P → Q: de «não choveu» segue-se «se choveu, o mundo acabou»."),
 ("Qual a estratégia para provar uma conclusão da forma ¬A?","Supor A e procurar uma contradição.")],
[T(uid,1,"READING","Estudar negação e estratégias no manual","Leitura das partes do manual sobre as regras da negação e as estratégias de prova.","Completar o sistema de dedução natural para a lógica verofuncional.",
 "- Leia a apresentação das regras da negação e da redução ao absurdo e a seção de estratégias.\n- No caderno, faça uma nota com as regras e a lista de estratégias com um exemplo de cada.",
 70,["ref.forallx.tfl"],"Nota com regras e estratégias.","Conhecimento do sistema completo.",["c05","c04"],RS("NOTE")),
 T(uid,2,"LOGIC_EXERCISE","Provas por redução ao absurdo","Exercício com seis provas.","Aplicar ¬I e as estratégias.",
 "- Faça seis provas que exijam ¬I (por exemplo: P → Q, ¬Q ⊢ ¬P; ⊢ ¬(P ∧ ¬P); ¬(P ∨ Q) ⊢ ¬P).\n- Antes de cada prova, escreva em uma linha a estratégia escolhida.\n- Registre no caderno como argumento.",
 80,["ref.forallx.tfl"],"Seis provas com a estratégia anotada.","Domínio da redução ao absurdo.",["c05"],RS("ARGUMENT"),pre(uid,1,"Pressupõe o estudo das regras.")),
 T(uid,3,"DEBATE","Debater o condicional material","Argumento a favor e contra a adequação do condicional material.","Examinar uma questão de filosofia da lógica com argumentos dos dois lados.",
 "- Escreva o melhor argumento que conseguir **a favor** de traduzir «se... então» pelo condicional material.\n- Escreva o melhor argumento **contra**.\n- Diga qual lhe parece mais forte e por quê, e qual seria a melhor objeção à sua escolha.\n- Registre no caderno como argumento (até 500 palavras).",
 60,[],"Dois argumentos opostos, a escolha justificada e a objeção.","Capacidade de argumentar dos dois lados de uma questão.",["c05","c13","c12"],RS("ARGUMENT")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação com questões objetivas e construção de argumento.","Verificar regras da negação, estratégias e o debate sobre o condicional.","- Faça a avaliação depois das atividades.",45,[],"Avaliação da unidade enviada.","Evidência de domínio e de argumentação.",["c05","c13"],{"assessmentId":"asmt."+uid},pre(uid,3,"A avaliação pressupõe o debate."))])
a04=A(uid,"Avaliação — Negação e estratégias de prova",[
 SC(uid,1,"Para provar ¬A por redução ao absurdo, você deve:",["Supor ¬A e chegar a A","Supor A e chegar a uma contradição","Provar A","Supor A e chegar a B"],"b","É a regra ¬I.",["c05"],("ARGUMENTATION",)),
 SC(uid,2,"Qual é a melhor estratégia inicial para provar uma conclusão da forma P → (Q ∧ R)?",["Supor ¬P","Supor P e procurar Q ∧ R","Provar Q primeiro, sem suposição","Usar ∨E"],"b","A forma principal é um condicional: →I.",["c05"],("ARGUMENTATION",)),
 TF(uid,3,"A lógica intuicionista aceita, como regra geral, concluir A a partir de ¬¬A.",False,"É justamente a regra que ela recusa.",["c04"],("KNOWLEDGE",)),
 SC(uid,4,"Qual destas é apresentada na unidade como um «paradoxo» do condicional material?",["P → Q, P ⊢ Q","¬P ⊢ P → Q","P ∧ Q ⊢ P","P ⊢ P ∨ Q"],"b","De ¬P segue-se, pela definição do condicional material, qualquer condicional cujo antecedente é P.",["c04","c06"],("CRITICAL_ANALYSIS",)),
 DQ(uid,5,"ARGUMENT_CONSTRUCTION","Construa um argumento, a favor ou contra a tese de que o condicional material é uma boa tradução do «se... então» da linguagem comum. Use ao menos um exemplo, apresente a objeção mais forte e responda a ela.",
  ["Enuncia a tese defendida com clareza.","Apresenta premissas explícitas, com ao menos um exemplo pertinente.","Mostra compreensão das condições de verdade do condicional material.","Apresenta e responde a uma objeção relevante (por exemplo, os paradoxos ou a resposta pragmática)."],
  "rub.argumento","As duas posições podem obter o nível máximo; avalia-se o raciocínio.",["c05","c12","c13"],("ARGUMENTATION","CRITICAL_ANALYSIS"))],rubric="rub.argumento")
dump('disciplines/F07/modules/m02.json',M("f07",2,"Lógica proposicional e dedução natural","Conectivos verofuncionais, tabelas de verdade, tautologia, equivalência e validade, e o sistema de dedução natural para a lógica proposicional, com o *Tractatus* de Wittgenstein e o debate sobre o condicional material.",[u01,u02,u03,u04]))
json.dump([a01,a02,a03,a04],open('/home/user/gen/asm_f07_m02.json','w'),ensure_ascii=False)
