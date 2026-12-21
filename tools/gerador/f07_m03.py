import helpers  # F07 aprovada pela banca (R2 + conferência, 2026-12-21)
from helpers import *
import json
MOD="f07.m03"
# ---------- u01
uid=MOD+".u01"
u01=U(MOD,1,"Proposições categóricas e o quadrado das oposições",2,
["Reconhecer as quatro formas de proposição categórica (A, E, I, O).",
 "Aplicar as relações do quadrado das oposições e indicar quais dependem de pressuposto existencial.",
 "Aplicar a conversão e reconhecer quando ela é válida.",
 "Relacionar o quadrado com *Da interpretação*, cap. 7."],
r"""
### Quatro formas

A lógica de Aristóteles trata de proposições que ligam dois **termos**, um sujeito e um predicado, com quantidade (universal ou particular) e qualidade (afirmativa ou negativa). A tradição medieval deu às quatro combinações as letras A, E, I e O:

- **A** (universal afirmativa): Todo S é P.
- **E** (universal negativa): Nenhum S é P.
- **I** (particular afirmativa): Algum S é P.
- **O** (particular negativa): Algum S não é P.

### O quadrado

Em *Da interpretação* 7, Aristóteles distingue as proposições **contraditórias** (A e O; E e I), das quais uma é necessariamente verdadeira e a outra falsa, das **contrárias** (A e E), que não podem ser ambas verdadeiras, mas podem ser ambas falsas («todo homem é branco» e «nenhum homem é branco»). A tradição completou o quadrado com as **subcontrárias** (I e O: não podem ser ambas falsas) e a **subalternação** (de A segue-se I; de E segue-se O).

Há um cuidado moderno: as relações de contrariedade, subcontrariedade e subalternação só valem se o termo sujeito **não for vazio**. «Todo unicórnio tem chifre» implica «algum unicórnio tem chifre»? Se não há unicórnios, a primeira é verdadeira na leitura moderna (não há unicórnio sem chifre) e a segunda é falsa. A lógica moderna lê A como «para todo x, se x é S, x é P», sem pressupor que existam S; por isso só preserva, do quadrado, as contraditórias. Qual leitura Aristóteles adotava é discutido pelos historiadores.

### Conversão

**Converter** é trocar sujeito e predicado. A conversão é válida para E («nenhum S é P» ⇒ «nenhum P é S») e para I («algum S é P» ⇒ «algum P é S»), como Aristóteles mostra em *Analíticos anteriores* I, 2. Para A, só vale a conversão «por limitação» (de «todo S é P» para «algum P é S»), e de novo com pressuposto existencial. Para O, não há conversão: «algum animal não é cão» é verdadeira, «algum cão não é animal» é falsa.
""",
[("termo","Termo","Expressão que funciona como sujeito ou predicado numa proposição categórica."),
 ("aeio","Formas A, E, I, O","Universal afirmativa, universal negativa, particular afirmativa e particular negativa."),
 ("contraditorias","Contraditórias","Proposições das quais uma é verdadeira e a outra falsa (A e O; E e I)."),
 ("contrarias","Contrárias","Proposições que não podem ser ambas verdadeiras, mas podem ser ambas falsas (A e E)."),
 ("pressuposto-existencial","Pressuposto existencial","Suposição de que o termo sujeito não é vazio, necessária para parte das relações do quadrado.")],
r"""
- «Todo remédio natural é inofensivo» e «Algum remédio natural não é inofensivo» são contraditórias: para refutar a primeira basta um remédio natural perigoso. Não é preciso provar que nenhum remédio natural é inofensivo (a contrária).
- «Nenhum peixe é mamífero» converte-se em «nenhum mamífero é peixe». «Todo peixe é vertebrado» não se converte em «todo vertebrado é peixe».
""",
["Por que, para refutar uma generalização universal, basta um contraexemplo?",
 "A leitura moderna de «todo S é P» sem pressuposto existencial lhe parece natural? Em que casos ela importa?",
 "Por que «algum S não é P» não pode ser convertida?"],
[("ref.aristoteles.interpretacao.7-9","REQUIRED","INTERMEDIARIA"),("ref.aristoteles.analiticos.a1-7","COMPLEMENTARY","INTERMEDIARIA")],
[("Quais são as contraditórias do quadrado?","A e O; E e I."),
 ("Contrárias podem ser ambas falsas?","Sim; não podem ser ambas verdadeiras."),
 ("Quais proposições se convertem simplesmente?","E e I."),
 ("Que relações do quadrado dependem de pressuposto existencial?","Contrariedade, subcontrariedade e subalternação.")],
[T(uid,1,"READING","Ler Da interpretação 7","Leitura de *Da interpretação*, cap. 7.","Conhecer a formulação aristotélica das oposições.",
 "- Leia o capítulo 7.\n- No caderno, faça um resumo de leitura: a distinção entre universal e particular, o que são contraditórias e contrárias, e os exemplos de Aristóteles.",
 50,["ref.aristoteles.interpretacao.7-9"],"Resumo de leitura registrado.","Compreensão das oposições em Aristóteles.",["c03","c04"],RS("READING_SUMMARY")),
 T(uid,2,"LOGIC_EXERCISE","Aplicar o quadrado","Exercício com doze proposições.","Dominar as inferências imediatas do quadrado.",
 "- Para doze proposições categóricas, diga a forma (A, E, I, O), escreva a contraditória e, quando houver, a contrária ou subcontrária.\n- Para três delas, diga o que se pode concluir sobre as outras três formas se ela for verdadeira, e se a conclusão depende de pressuposto existencial.\n- Registre no caderno como nota.",
 60,[],"Nota com as doze proposições analisadas.","Uso correto do quadrado.",["c05","c04"],RS("NOTE")),
 T(uid,3,"LOGIC_EXERCISE","Converter proposições","Exercício de conversão.","Aplicar a conversão e reconhecer conversões inválidas.",
 "- Converta oito proposições, indicando se a conversão é simples, por limitação ou inválida.\n- Para as inválidas, dê um contraexemplo.\n- Registre no caderno como nota.",
 40,["ref.aristoteles.analiticos.a1-7"],"Nota com as conversões e os contraexemplos.","Domínio da conversão.",["c05","c06"],RS("NOTE"),pre(uid,2,"Pressupõe o quadrado.")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação objetiva.","Verificar as formas categóricas, o quadrado e a conversão.","- Faça a avaliação depois das atividades.",35,[],"Avaliação da unidade enviada.","Evidência de domínio das inferências imediatas.",["c05"],{"assessmentId":"asmt."+uid},pre(uid,3,"A avaliação pressupõe a conversão."))])
a01=A(uid,"Avaliação — Proposições categóricas",[
 SC(uid,1,"Qual é a contraditória de «Todo filósofo é grego»?",["Nenhum filósofo é grego","Algum filósofo não é grego","Algum filósofo é grego","Todo grego é filósofo"],"b","A contraditória de A é O.",["c05"],("ARGUMENTATION",)),
 TF(uid,2,"Duas proposições contrárias podem ser ambas falsas.",True,"Ex.: «todo homem é branco» e «nenhum homem é branco».",["c04"],("KNOWLEDGE",)),
 SC(uid,3,"Qual conversão é válida?",["Todo S é P ⇒ Todo P é S","Algum S não é P ⇒ Algum P não é S","Nenhum S é P ⇒ Nenhum P é S","Algum S é P ⇒ Todo P é S"],"c","E se converte simplesmente.",["c05"],("ARGUMENTATION",)),
 {**SC(uid,4,"Associe cada proposição à sua forma.",[],"a","",["c04"]),"type":"MATCHING",
  "options":[{"id":"f1","text":"Nenhum peixe é mamífero"},{"id":"f2","text":"Algum aluno não estudou"},{"id":"f3","text":"Todo número par é divisível por 2"},{"id":"f4","text":"Algum livro é caro"},
             {"id":"fa","text":"A"},{"id":"fe","text":"E"},{"id":"fi","text":"I"},{"id":"fo","text":"O"}],
  "answerKey":{"f1":"fe","f2":"fo","f3":"fa","f4":"fi"},"explanationMarkdown":"Universal negativa, particular negativa, universal afirmativa, particular afirmativa."},
 SC(uid,5,"Na leitura moderna, sem pressuposto existencial, «Todo unicórnio tem chifre» é verdadeira se não houver unicórnios. Qual relação do quadrado falha então?",["Contraditoriedade entre A e O","Subalternação de A para I","Contraditoriedade entre E e I","Conversão de E"],"b","De A não se segue mais I: «algum unicórnio tem chifre» é falsa.",["c04","c06"],("CRITICAL_ANALYSIS",))],kind="OBJECTIVE",instr=OBJ)
# ---------- u02
uid=MOD+".u02"
u02=U(MOD,2,"O silogismo: termos, figuras e modos",2,
["Identificar termo maior, menor e médio num silogismo categórico.",
 "Reconhecer as figuras pela posição do termo médio.",
 "Testar a validade de silogismos por regras e por contraexemplo.",
 "Situar a teoria nos *Analíticos anteriores* I, 4–7."],
r"""
### A estrutura

Um **silogismo categórico** tem duas premissas e uma conclusão, todas categóricas, com três termos, cada um aparecendo duas vezes. O **termo maior** é o predicado da conclusão; o **menor**, o sujeito da conclusão; o **médio** aparece nas duas premissas e não na conclusão. Ele é o que liga os outros dois.

- Todo animal é mortal. (premissa maior: médio «animal», maior «mortal»)
- Todo cão é animal. (premissa menor: menor «cão», médio «animal»)
- Logo, todo cão é mortal.

### Figuras e modos

Em *Analíticos anteriores* I, 4–6, Aristóteles organiza os silogismos em **figuras** pela posição do termo médio: na primeira, ele é sujeito de uma premissa e predicado da outra; na segunda, predicado das duas; na terceira, sujeito das duas (uma quarta figura foi destacada mais tarde pela tradição). O **modo** é a sequência das formas (A, E, I, O) das três proposições. A tradição medieval deu nomes aos modos válidos, cujas vogais indicam as formas: **Barbara** (AAA na primeira figura) é o exemplo acima; **Celarent** (EAE) é «nenhum réptil tem pelos; toda cobra é réptil; logo nenhuma cobra tem pelos».

Aristóteles considera **perfeitos** os silogismos da primeira figura, cuja validade seria evidente, e mostra a validade dos outros **reduzindo-os** à primeira figura por conversões ou por absurdo. Segundo uma leitura influente, esse procedimento é um dos primeiros exemplos de demonstração metalógica: prova-se algo sobre o sistema de inferências, e não apenas dentro dele. Os historiadores discutem se a silogística deve ser lida como sistema axiomático ou como sistema de dedução natural.

### Regras práticas

A tradição condensou a teoria em regras. Entre as principais:

1. O termo médio deve estar **distribuído** (tomado em toda a sua extensão) em pelo menos uma premissa. «Todo cão é animal; todo gato é animal; logo todo cão é gato» falha: «animal» não está distribuído em nenhuma.
2. Um termo distribuído na conclusão deve estar distribuído na premissa.
3. De duas premissas negativas nada se segue.
4. Se uma premissa é negativa, a conclusão é negativa.

Um termo está distribuído quando a proposição diz algo sobre **todos** os seus membros: o sujeito de A e E, e o predicado de E e O. O contraexemplo continua sendo o teste mais seguro para mostrar invalidade.
""",
[("silogismo-categorico","Silogismo categórico","Argumento com duas premissas e uma conclusão categóricas e exatamente três termos."),
 ("termo-medio","Termo médio","Termo que aparece nas duas premissas e não na conclusão."),
 ("figura","Figura","Classificação do silogismo pela posição do termo médio nas premissas."),
 ("modo","Modo","Sequência das formas A, E, I, O das proposições do silogismo."),
 ("distribuicao","Distribuição","Um termo está distribuído quando a proposição se refere a todos os seus membros.")],
r"""
- **Médio não distribuído** em argumento público: «Todo terrorista usa celular criptografado; esse jornalista usa celular criptografado; logo, é terrorista.» O médio («usa celular criptografado») não está distribuído em nenhuma premissa.
- **Darii** (AII, primeira figura): «Todo remédio tem efeitos colaterais; alguns chás são remédios; logo, alguns chás têm efeitos colaterais.»
""",
["Por que a primeira figura parecia a Aristóteles mais evidente que as outras?",
 "Que ganho há em reduzir as outras figuras à primeira?",
 "Encontre num texto real um silogismo com o termo médio não distribuído."],
[("ref.aristoteles.analiticos.a1-7","REQUIRED","INTERMEDIARIA"),("ref.forallx.fol","COMPLEMENTARY","INTERMEDIARIA")],
[("Como se identifica o termo maior?","É o predicado da conclusão."),
 ("O que define a figura de um silogismo?","A posição do termo médio nas premissas."),
 ("O que significa o nome Barbara?","Modo AAA da primeira figura."),
 ("O que diz a regra da distribuição do médio?","O médio deve estar distribuído em pelo menos uma premissa.")],
[T(uid,1,"READING","Ler Analíticos anteriores I, 4–7","Leitura dos capítulos sobre as três figuras.","Conhecer a teoria do silogismo na fonte.",
 "- Leia os capítulos 4 a 7 do Livro I (pode começar pelo 4 e voltar aos outros).\n- No caderno, faça um resumo de leitura: como Aristóteles define cada figura, o que chama de silogismo perfeito e como reduz os outros à primeira figura.",
 90,["ref.aristoteles.analiticos.a1-7"],"Resumo de leitura registrado.","Compreensão da teoria das figuras e da redução.",["c03","c01"],RS("READING_SUMMARY")),
 T(uid,2,"LOGIC_EXERCISE","Analisar silogismos","Exercício com dez silogismos.","Identificar termos, figura e modo e testar validade.",
 "- Para dez silogismos (metade tirada de textos reais), identifique termo maior, menor e médio, a figura e o modo.\n- Teste a validade pelas regras e, quando inválido, dê um contraexemplo.\n- Registre no caderno como argumento.",
 70,[],"Dez silogismos analisados.","Domínio da análise silogística.",["c05","c06"],RS("ARGUMENT"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,3,"LOGIC_EXERCISE","Reduzir um silogismo à primeira figura","Exercício de redução.","Praticar a demonstração aristotélica por redução.",
 "- Escolha dois silogismos válidos da segunda ou terceira figura (por exemplo, Cesare: nenhum P é M; todo S é M; logo nenhum S é P).\n- Mostre, com uma conversão, como cada um se reduz a um modo da primeira figura.\n- Registre no caderno como nota.",
 50,["ref.aristoteles.analiticos.a1-7"],"Duas reduções registradas.","Compreensão da redução.",["c05","c03"],RS("NOTE"),pre(uid,2,"Pressupõe a análise de silogismos.")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação objetiva.","Verificar a análise de silogismos.","- Faça a avaliação depois das atividades.",40,[],"Avaliação da unidade enviada.","Evidência de domínio da silogística.",["c05"],{"assessmentId":"asmt."+uid},pre(uid,2,"A avaliação pressupõe a análise."))])
a02=A(uid,"Avaliação — O silogismo",[
 SC(uid,1,"Em «Todo animal é mortal; todo cão é animal; logo, todo cão é mortal», o termo médio é:",["cão","animal","mortal","todo"],"b","Aparece nas duas premissas e não na conclusão.",["c05"],("KNOWLEDGE",)),
 FI(uid,2,"«Todo cão é animal; todo gato é animal; logo, todo cão é gato.» Qual é o erro?",["Duas premissas negativas","Termo médio não distribuído","Conclusão negativa de premissas afirmativas","Nenhum erro"],"b","«Animal» não está distribuído em nenhuma premissa.",["c06"]),
 SC(uid,3,"O modo Celarent tem a forma:",["AAA","EAE","AII","EIO"],"b","As vogais do nome indicam as formas.",["c04"],("KNOWLEDGE",)),
 TF(uid,4,"Para Aristóteles, os silogismos perfeitos são os da primeira figura.",True,"Ele reduz os demais a eles.",["c03"],("INTERPRETATION",)),
 SC(uid,5,"«Nenhum réptil é mamífero; nenhum mamífero é peixe; logo...» O que se pode concluir?",["Nenhum réptil é peixe","Algum réptil é peixe","Nada, porque as duas premissas são negativas","Todo réptil é peixe"],"c","De duas negativas nada se segue.",["c05","c06"],("ARGUMENTATION",))],kind="OBJECTIVE",instr=OBJ)
# ---------- u03
uid=MOD+".u03"
u03=U(MOD,3,"A álgebra da lógica e o antilogismo de Christine Ladd-Franklin",2,
["Situar a lógica algébrica do século XIX entre a silogística e a lógica moderna.",
 "Explicar a «tríade inconsistente» (antilogismo) proposta por Christine Ladd em 1883.",
 "Usar o antilogismo para testar silogismos.",
 "Discutir o reconhecimento das mulheres na história da lógica."],
r"""
### A lógica como álgebra

No século XIX, George Boole, Augustus De Morgan, Charles S. Peirce e outros trataram a lógica como uma **álgebra**: classes e proposições passaram a ser representadas por letras, e as inferências, por operações sobre elas. Esse movimento preparou a lógica moderna de Frege e Peirce. Em 1883, Peirce organizou um volume de estudos dos seus alunos na Universidade Johns Hopkins, os *Studies in Logic*. Um dos textos, «On the Algebra of Logic», é de Christine Ladd (depois Ladd-Franklin).

### O antilogismo

A ideia mais lembrada do texto é a **tríade inconsistente**, que se chamou depois de **antilogismo**. Em vez de perguntar se uma conclusão se segue de duas premissas, Ladd examina o conjunto formado pelas duas premissas e pela **negação** da conclusão: um silogismo é válido exatamente quando esse conjunto é inconsistente, isto é, quando as três proposições não podem ser verdadeiras juntas. (A ideia geral vale para qualquer argumento: ele é válido se e só se premissas mais negação da conclusão formam um conjunto inconsistente.)

Para o silogismo categórico, Ladd mostrou que todas as tríades inconsistentes têm uma estrutura comum: duas proposições universais e uma particular; o termo comum às duas universais aparece com «qualidades» opostas nelas; e os outros dois termos aparecem na particular. Com isso, uma única regra substitui a lista de modos válidos e as várias regras tradicionais: para testar um silogismo, forme a tríade e veja se ela tem essa estrutura. Ao contrário da silogística tradicional, o método não supõe que os termos sejam não vazios, o que o aproxima da lógica moderna.

### Reconhecimento

Christine Ladd concluiu os requisitos de um doutorado em Johns Hopkins no início dos anos 1880, mas a universidade não concedia o título a mulheres; o diploma só lhe foi entregue em 1926. Ela trabalhou depois sobretudo em teoria da visão das cores. A historiografia recente tem reexaminado o lugar de mulheres como ela, Constance Jones ou Susan Stebbing (módulo 5) na história da lógica. Essas histórias mostram que quem é lembrado numa disciplina depende também de quem pôde ocupar seus cargos e publicar.
""",
[("algebra-logica","Álgebra da lógica","Tratamento das classes e proposições por letras e operações, desenvolvido no século XIX (Boole, De Morgan, Peirce)."),
 ("antilogismo","Antilogismo (tríade inconsistente)","Conjunto de duas premissas e da negação da conclusão; o silogismo é válido se e só se esse conjunto é inconsistente."),
 ("inconsistencia","Inconsistência","Propriedade de um conjunto de proposições que não podem ser todas verdadeiras ao mesmo tempo.")],
r"""
- Barbara: «Todo M é P; todo S é M; logo todo S é P». Tríade: todo M é P; todo S é M; algum S não é P. As três não podem ser verdadeiras juntas: o silogismo é válido.
- Em geral: «Se chove, a rua molha; chove; logo a rua molha» é válido porque «se chove, a rua molha», «chove» e «a rua não molha» não podem ser verdadeiras juntas.
""",
["Por que testar a inconsistência de premissas e negação da conclusão equivale a testar a validade?",
 "Que vantagem tem uma regra única sobre a lista tradicional de modos válidos?",
 "Que fatores explicam que certas contribuições à lógica tenham sido pouco lembradas?"],
[("ref.ladd-franklin.algebra.integral","REQUIRED","AVANCADA"),("ref.aristoteles.analiticos.a1-7","COMPLEMENTARY","INTERMEDIARIA")],
[("O que é um antilogismo?","Premissas mais negação da conclusão; o silogismo é válido se e só se esse conjunto é inconsistente."),
 ("Em que volume Ladd publicou «On the Algebra of Logic»?","Studies in Logic (1883), organizado por Peirce."),
 ("O método de Ladd supõe termos não vazios?","Não, o que o aproxima da lógica moderna.")],
[T(uid,1,"READING","Ler Ladd sobre o antilogismo","Leitura orientada de «On the Algebra of Logic» (1883).","Conhecer a tríade inconsistente na fonte.",
 "- Leia o texto procurando a passagem em que Ladd apresenta a tríade inconsistente e a regra que a caracteriza (a notação é do século XIX; o objetivo é entender a ideia, não a notação).\n- No caderno, faça um resumo de leitura com a regra, nas suas palavras, e um exemplo.",
 90,["ref.ladd-franklin.algebra.integral"],"Resumo de leitura com a regra e um exemplo.","Compreensão da tríade inconsistente.",["c03","c05"],RS("READING_SUMMARY")),
 T(uid,2,"LOGIC_EXERCISE","Testar silogismos pelo antilogismo","Exercício com oito silogismos.","Aplicar a tríade inconsistente.",
 "- Para oito silogismos (quatro válidos e quatro inválidos), escreva a tríade e verifique se ela tem a estrutura de Ladd.\n- Compare com o resultado das regras tradicionais da unidade anterior.\n- Registre no caderno como argumento.",
 60,["ref.ladd-franklin.algebra.integral"],"Oito tríades analisadas e comparadas.","Uso do antilogismo como teste.",["c05"],RS("ARGUMENT"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,3,"REFLECTION","Refletir sobre a história da disciplina","Reflexão sobre reconhecimento na história da lógica.","Pensar criticamente sobre como se forma o cânone de uma disciplina.",
 "- Escreva sobre a pergunta: que fatores, além do mérito das ideias, decidem quem é lembrado na história da lógica? Use o caso de Ladd e outro que você conheça.\n- Registre no caderno como reflexão (200 a 300 palavras).",
 35,[],"Reflexão registrada.","Consciência crítica sobre a formação do cânone.",["c15","c01"],RS("REFLECTION")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação objetiva.","Verificar a compreensão do antilogismo.","- Faça a avaliação depois das atividades.",35,[],"Avaliação da unidade enviada.","Evidência de compreensão do antilogismo.",["c05"],{"assessmentId":"asmt."+uid},pre(uid,2,"A avaliação pressupõe os testes."))])
a03=A(uid,"Avaliação — O antilogismo",[
 SC(uid,1,"Segundo a ideia do antilogismo, um argumento é válido quando:",["As premissas são verdadeiras","Premissas e negação da conclusão não podem ser verdadeiras juntas","A conclusão é verdadeira","As premissas são universais"],"b","É a caracterização da validade pela inconsistência.",["c05","c04"],("ARGUMENTATION",)),
 SC(uid,2,"Qual é a tríade correspondente a Barbara (todo M é P; todo S é M; logo todo S é P)?",["Todo M é P; todo S é M; todo S é P","Todo M é P; todo S é M; algum S não é P","Nenhum M é P; todo S é M; algum S é P","Todo P é M; todo M é S; algum S é P"],"b","Acrescenta-se a contraditória da conclusão.",["c05"],("ARGUMENTATION",)),
 TF(uid,3,"O método de Ladd pressupõe que os termos não sejam vazios.",False,"Não pressupõe, o que o aproxima da leitura moderna.",["c04"],("KNOWLEDGE",)),
 SC(uid,4,"Em que publicação apareceu «On the Algebra of Logic» (1883)?",["Mind","Studies in Logic, organizado por C. S. Peirce","Begriffsschrift","Principia Mathematica"],"b","Volume de estudos de alunos de Johns Hopkins.",["c01"],("KNOWLEDGE",)),
 SC(uid,5,"Uma tríade inconsistente, no silogismo categórico, tem:",["Três proposições universais","Duas universais e uma particular, com o termo comum das universais em qualidades opostas","Duas particulares e uma universal","Três particulares"],"b","É a estrutura descrita por Ladd.",["c05"],("KNOWLEDGE",))],kind="OBJECTIVE",instr=OBJ)
# ---------- u04
uid=MOD+".u04"
u04=U(MOD,4,"Quantificadores e predicados",2,
["Explicar por que a lógica proposicional não basta para argumentos como «todo homem é mortal; Sócrates é homem; logo Sócrates é mortal».",
 "Simbolizar frases com predicados, nomes e os quantificadores universal e existencial.",
 "Reconhecer a ambiguidade de escopo entre quantificadores.",
 "Situar a inovação de Frege (*Conceitografia* §§ 11–12) frente à análise em sujeito e predicado."],
r"""
### O que falta à lógica proposicional

«Todo homem é mortal; Sócrates é homem; logo Sócrates é mortal.» Em lógica proposicional, são três frases diferentes, P, Q e R, e «P, Q; logo R» é inválido. A validade depende do que está **dentro** das frases: do predicado «mortal», do nome «Sócrates» e da palavra «todo». A **lógica de predicados** (ou de primeira ordem) analisa essa estrutura interna.

### Predicados, nomes e quantificadores

- **Nomes** (constantes): a, b, s (s = Sócrates).
- **Predicados**: H(x) = x é homem; M(x) = x é mortal; A(x, y) = x ama y.
- **Quantificador universal** ∀x: «para todo x». **Existencial** ∃x: «existe pelo menos um x».

As formas categóricas ficam assim: A, ∀x (S(x) → P(x)); E, ∀x (S(x) → ¬P(x)); I, ∃x (S(x) ∧ P(x)); O, ∃x (S(x) ∧ ¬P(x)). Note o conectivo: com ∀ usa-se → («todo x, se é S, é P»); com ∃, usa-se ∧. Trocar os dois é o erro de simbolização mais comum: ∀x (S(x) ∧ P(x)) diz que tudo é S e P.

### Escopo

Com predicados de duas posições, a ordem dos quantificadores muda o sentido. «Todo mundo ama alguém» pode ser ∀x ∃y A(x, y) (cada pessoa ama alguma pessoa, talvez diferente) ou ∃y ∀x A(x, y) (há alguém amado por todos). A segunda implica a primeira, não o contrário. Muitas confusões em argumentos reais nascem dessa ambiguidade: «toda pessoa tem uma mãe» não quer dizer que há uma mãe de todos.

### A inovação de Frege

Na *Conceitografia*, Frege abandona a análise da frase em sujeito e predicado, herdada da gramática e da silogística, e analisa as frases em **função e argumento**. A generalidade é expressa por uma letra que marca o lugar que pode ser preenchido, com um sinal que indica o alcance dessa generalidade (§§ 11–12). Isso permite tratar frases com vários quantificadores encaixados, que a silogística não conseguia representar, e é por isso que os historiadores costumam ver em 1879 um marco da lógica moderna. Peirce e seus alunos chegaram de modo independente, na mesma época, a uma notação para quantificadores, e, segundo uma leitura historiográfica difundida, a notação que se usa hoje deve mais a essa linha do que aos diagramas de Frege.
""",
[("predicado","Predicado","Expressão que, aplicada a um ou mais nomes, forma uma frase: «x é mortal», «x ama y»."),
 ("quantificador-universal","Quantificador universal (∀)","«Para todo x»; usado com → para simbolizar «todo S é P»."),
 ("quantificador-existencial","Quantificador existencial (∃)","«Existe pelo menos um x»; usado com ∧ para simbolizar «algum S é P»."),
 ("escopo","Escopo","Alcance de um quantificador ou conectivo; a ordem dos quantificadores muda o sentido.")],
r"""
- «Toda criança precisa de um adulto que cuide dela» (∀x ∃y) não diz que um mesmo adulto cuida de todas as crianças (∃y ∀x).
- «Nem todo remédio é seguro»: ¬∀x (R(x) → S(x)), equivalente a ∃x (R(x) ∧ ¬S(x)).
""",
["Por que «Sócrates é mortal» não se segue de «todo homem é mortal» e «Sócrates é homem» em lógica proposicional?",
 "Dê um exemplo de discussão em que a ambiguidade de escopo causou mal-entendido.",
 "O que se ganha ao analisar frases em função e argumento, em vez de sujeito e predicado?"],
[("ref.frege.conceitografia.generalidade","REQUIRED","AVANCADA"),("ref.forallx.fol","REQUIRED","INTERMEDIARIA")],
[("Simbolize «Todo S é P».","∀x (S(x) → P(x))."),
 ("Simbolize «Algum S é P».","∃x (S(x) ∧ P(x))."),
 ("Qual a diferença entre ∀x ∃y A(x, y) e ∃y ∀x A(x, y)?","A primeira: cada um ama alguém; a segunda: há alguém amado por todos."),
 ("Que análise Frege abandona na *Conceitografia*?","A análise em sujeito e predicado, substituída pela de função e argumento.")],
[T(uid,1,"READING","Ler Frege sobre a generalidade","Leitura de *Conceitografia* §§ 11–12.","Conhecer a introdução do quantificador na fonte.",
 "- Leia os §§ 11–12 (a notação é diagramática; concentre-se no que Frege diz sobre a letra que marca o lugar e o alcance da generalidade).\n- No caderno, faça um resumo de leitura.",
 70,["ref.frege.conceitografia.generalidade"],"Resumo de leitura registrado.","Compreensão da ideia de quantificação em Frege.",["c03","c01"],RS("READING_SUMMARY")),
 T(uid,2,"LOGIC_EXERCISE","Simbolizar em lógica de predicados","Exercício de simbolização com o manual.","Dominar a simbolização com quantificadores.",
 "- Estude no manual a simbolização em lógica de primeira ordem.\n- Simbolize doze frases (as quatro formas categóricas, negações e frases com dois quantificadores), indicando a legenda.\n- Registre no caderno como nota.",
 80,["ref.forallx.fol"],"Nota com doze simbolizações corretas.","Domínio da simbolização com quantificadores.",["c05","c04"],RS("NOTE")),
 T(uid,3,"LOGIC_EXERCISE","Desfazer ambiguidades de escopo","Exercício com frases ambíguas.","Reconhecer ambiguidades de escopo.",
 "- Encontre ou invente cinco frases com ambiguidade de escopo.\n- Escreva as duas simbolizações de cada uma e diga qual implica a outra, se alguma.\n- Registre no caderno como nota.",
 45,["ref.forallx.fol"],"Nota com cinco frases e as duas leituras.","Sensibilidade ao escopo.",["c06","c05"],RS("NOTE"),pre(uid,2,"Pressupõe a simbolização.")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação objetiva.","Verificar a simbolização com quantificadores.","- Faça a avaliação depois das atividades.",35,[],"Avaliação da unidade enviada.","Evidência de domínio da lógica de predicados elementar.",["c05"],{"assessmentId":"asmt."+uid},pre(uid,2,"A avaliação pressupõe a simbolização."))])
a04=A(uid,"Avaliação — Quantificadores e predicados",[
 SC(uid,1,"Qual é a simbolização correta de «Todo cão é mamífero»?",["∀x (C(x) ∧ M(x))","∀x (C(x) → M(x))","∃x (C(x) ∧ M(x))","∃x (C(x) → M(x))"],"b","Com o universal, usa-se o condicional.",["c05"],("ARGUMENTATION",)),
 SC(uid,2,"Qual é a simbolização de «Algum aluno não estudou»?",["∃x (A(x) ∧ ¬E(x))","∀x (A(x) → ¬E(x))","¬∃x (A(x) ∧ E(x))","∃x (A(x) → ¬E(x))"],"a","Forma O.",["c05"],("ARGUMENTATION",)),
 SC(uid,3,"Com a legenda M(y, x): «y é mãe de x», e o domínio das pessoas, a frase «Toda pessoa tem uma mãe» simbolizada como ∃y ∀x M(y, x) diria que:",["Cada pessoa tem uma mãe","Existe alguém que é mãe de todas as pessoas","Ninguém tem mãe","Algumas pessoas têm mãe"],"b","A ordem ∃y ∀x põe uma mesma mãe para todos.",["c06","c05"],("CRITICAL_ANALYSIS",)),
 TF(uid,4,"«Todo homem é mortal; Sócrates é homem; logo Sócrates é mortal» é válido em lógica proposicional simples, sem predicados.",False,"Na lógica proposicional são três frases distintas sem relação de forma.",["c05"],("KNOWLEDGE",)),
 SC(uid,5,"Na *Conceitografia*, Frege substitui a análise em sujeito e predicado pela análise em:",["Termos e cópula","Função e argumento","Gênero e espécie","Forma e matéria"],"b","É a inovação central do livro de 1879.",["c03","c01"],("KNOWLEDGE",))],kind="OBJECTIVE",instr=OBJ)

# ---------- u05 (R1, F07-R-15: dedução natural e semântica para predicados)
uid=MOD+".u05"
u05=U(MOD,5,"Lógica de predicados: interpretações e dedução natural",2,
["Avaliar a verdade de fórmulas quantificadas numa interpretação (domínio e extensões).",
 "Mostrar a invalidade de argumentos quantificados com uma interpretação-contraexemplo.",
 "Aplicar as regras de introdução e eliminação dos quantificadores (∀E, ∀I, ∃I, ∃E) e suas restrições."],
r"""
### Interpretações

Na lógica proposicional, uma linha da tabela atribui V ou F a cada letra. Na lógica de predicados, o equivalente é uma **interpretação**: um **domínio** (o conjunto de coisas de que se fala), um objeto para cada nome e uma **extensão** (o conjunto dos objetos que têm a propriedade) para cada predicado. ∀x F(x) é verdadeira na interpretação se todo objeto do domínio está na extensão de F; ∃x F(x), se ao menos um está.

Um argumento quantificado é **válido** quando não há interpretação que torne as premissas verdadeiras e a conclusão falsa. Supomos, como o manual, que o domínio não é vazio. Ao contrário da lógica proposicional, não há tabela finita que percorra todas as interpretações; Alonzo Church e Alan Turing mostraram em 1936 que não existe procedimento mecânico geral que decida a validade na lógica de primeira ordem (embora fragmentos, como o que só usa predicados de um lugar, sejam decidíveis). Mas para mostrar **invalidade** basta encontrar uma. Exemplo: de ∃x F(x) e ∃x G(x) não se segue ∃x (F(x) ∧ G(x)). Interpretação: domínio {1, 2}, F = {1}, G = {2}. As premissas são verdadeiras e a conclusão é falsa.

### Regras dos quantificadores

- **∀E** (eliminação do universal): de ∀x A(x), conclua A(c) para qualquer nome c.
- **∃I** (introdução do existencial): de A(c), conclua ∃x A(x).
- **∀I** (introdução do universal): de A(c), conclua ∀x A(x), **desde que** c não apareça em nenhuma premissa ou suposição ainda aberta, nem na própria fórmula ∀x A(x) (todas as ocorrências de c são substituídas por x). O nome funciona como um objeto «qualquer».
- **∃E** (eliminação do existencial): de ∃x A(x), suponha A(c) com um nome **novo** c; se dessa suposição chegar a uma fórmula B que não contém c, conclua B.

As restrições impedem inferências inválidas. Sem a de ∀I, de «Sócrates é filósofo» se concluiria «todos são filósofos»; sem a de ∃E, de «alguém é filósofo» e «Sócrates é ateniense» se concluiria «algum ateniense é filósofo» por acaso de nomes.

### O silogismo revisitado

Com essas regras, Barbara vira uma prova: de ∀x (A(x) → M(x)) e ∀x (C(x) → A(x)), tome um c qualquer; por ∀E, A(c) → M(c) e C(c) → A(c); suponha C(c), obtenha A(c) e M(c); descarte a suposição, C(c) → M(c); como c não aparece nas premissas, por ∀I, ∀x (C(x) → M(x)).
""",
[("interpretacao","Interpretação","Domínio, objetos para os nomes e extensões para os predicados, que fixam a verdade das fórmulas."),
 ("dominio","Domínio","Conjunto de objetos sobre o qual variam os quantificadores numa interpretação."),
 ("extensao","Extensão","Conjunto dos objetos do domínio que têm a propriedade expressa por um predicado."),
 ("regras-quantificadores","Regras dos quantificadores","Introdução e eliminação de ∀ e ∃, com restrições sobre os nomes usados.")],
r"""
- **Contraexemplo por interpretação**: «Alguns números são pares; alguns números são ímpares; logo, algum número é par e ímpar.» Domínio {1, 2}: as premissas são verdadeiras e a conclusão é falsa.
- **∀I na geometria**: «Este triângulo que desenhei tem os ângulos somando 180°; logo, todo triângulo tem.» Na geometria, a conclusão é legítima só se a prova não usou nada específico do triângulo desenhado: é a mesma ideia da restrição de ∀I.
""",
["Por que, na lógica de predicados, não há um procedimento de tabela que decida sempre a validade?",
 "Qual é a intuição por trás da restrição de ∀I?",
 "Que vantagem a prova de Barbara por dedução natural tem sobre a redução aristotélica, e o que se perde?"],
[("ref.forallx.fol","REQUIRED","INTERMEDIARIA"),("ref.aristoteles.analiticos.a1-7","COMPLEMENTARY","INTERMEDIARIA")],
[("O que é uma interpretação na lógica de predicados?","Um domínio, objetos para os nomes e extensões para os predicados."),
 ("Como se mostra que um argumento quantificado é inválido?","Com uma interpretação que torna as premissas verdadeiras e a conclusão falsa."),
 ("Qual é a restrição de ∀I?","O nome não pode aparecer em premissa, em suposição aberta nem na fórmula ∀x A(x) obtida."),
 ("Qual é a restrição de ∃E?","O nome da suposição deve ser novo e não aparecer na conclusão.")],
[T(uid,1,"READING","Estudar interpretações e regras dos quantificadores no manual","Leitura das partes do forall x sobre interpretações e dedução natural na FOL.","Conhecer a semântica e as regras dos quantificadores.",
 "- Estude no manual as seções sobre interpretações e sobre as regras de dedução natural para os quantificadores.\n- No caderno, faça um resumo de leitura com as quatro regras, suas restrições e um exemplo de interpretação.",
 100,["ref.forallx.fol"],"Resumo de leitura registrado.","Compreensão da semântica e das regras.",["c05","c04"],RS("READING_SUMMARY")),
 T(uid,2,"LOGIC_EXERCISE","Construir interpretações-contraexemplo","Exercício com seis argumentos quantificados inválidos.","Mostrar invalidade por interpretação.",
 "- Para seis argumentos quantificados inválidos, construa uma interpretação (domínio pequeno, extensões explícitas) que torne as premissas verdadeiras e a conclusão falsa.\n- Registre no caderno como nota.",
 70,["ref.forallx.fol"],"Seis interpretações registradas.","Domínio do método semântico.",["c05","c06"],RS("NOTE"),pre(uid,1,"Pressupõe o estudo das interpretações.")),
 T(uid,3,"LOGIC_EXERCISE","Provas com quantificadores","Exercício de dedução natural na FOL.","Aplicar as quatro regras com as restrições.",
 "- Faça oito provas com as regras dos quantificadores, incluindo Barbara, Celarent e a passagem de ∃x ∀y R(x, y) para ∀y ∃x R(x, y).\n- Para duas tentativas inválidas que você mesmo propuser, diga qual restrição seria violada.\n- Registre no caderno como nota.",
 120,["ref.forallx.fol"],"Oito provas registradas e duas violações explicadas.","Domínio da dedução natural na FOL.",["c05"],RS("NOTE"),pre(uid,1,"Pressupõe o estudo das regras.")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação objetiva.","Verificar interpretações e regras dos quantificadores.","- Faça a avaliação depois das atividades.",40,[],"Avaliação da unidade enviada.","Evidência de domínio da lógica de predicados.",["c05"],{"assessmentId":"asmt."+uid},pre(uid,3,"A avaliação pressupõe as provas."))])
a05=A(uid,"Avaliação — Interpretações e dedução natural na lógica de predicados",[
 SC(uid,1,"Na interpretação com domínio {1, 2, 3}, F = {1, 2} e G = {2, 3}, qual fórmula é verdadeira?",["∀x F(x)","∃x (F(x) ∧ G(x))","∀x (F(x) → G(x))","∃x (¬F(x) ∧ ¬G(x))"],"b","O objeto 2 está nas duas extensões.",["c05"],("ARGUMENTATION",)),
 SC(uid,2,"Qual interpretação mostra que «∃x F(x), ∃x G(x) ⊢ ∃x (F(x) ∧ G(x))» é inválido?",["Domínio {1}, F = {1}, G = {1}","Domínio {1, 2}, F = {1}, G = {2}","Domínio {1, 2}, F = {1, 2}, G = {1, 2}","Domínio {1}, F = {}, G = {}"],"b","Premissas verdadeiras e conclusão falsa.",["c05","c06"],("CRITICAL_ANALYSIS",)),
 TF(uid,3,"Pela regra ∀I, de F(a) pode-se concluir ∀x F(x) mesmo que «a» apareça numa premissa.",False,"A restrição proíbe que o nome apareça em premissa ou suposição aberta.",["c05"],("KNOWLEDGE",)),
 SC(uid,4,"No sistema do manual, na regra ∃E, o nome usado na suposição deve ser:",["Qualquer nome já usado","Um nome novo, que não aparece na conclusão obtida","O nome da primeira premissa","Um nome que aparece numa premissa"],"b","Restrição de ∃E.",["c05"],("KNOWLEDGE",)),
 SC(uid,5,"Qual inferência é válida?",["∀y ∃x R(x, y) ⊢ ∃x ∀y R(x, y)","∃x ∀y R(x, y) ⊢ ∀y ∃x R(x, y)","∃x F(x) ⊢ ∀x F(x)","F(a) ⊢ ∀x F(x), com «a» numa premissa"],"b","Se alguém está na relação R com todos, então todos têm alguém na relação R com eles. A recíproca (a) falha: toda pessoa tem uma mãe, mas não há uma mãe de todas.",["c05","c06"],("ARGUMENTATION",))],kind="OBJECTIVE",instr=OBJ)
dump('disciplines/F07/modules/m03.json',M("f07",3,"Silogística e lógica de predicados elementar","Proposições categóricas, quadrado das oposições, silogismo, a álgebra da lógica e o antilogismo de Christine Ladd-Franklin, e a lógica de predicados com quantificadores, de Aristóteles a Frege, com interpretações e dedução natural para os quantificadores.",[u01,u02,u03,u04,u05]))
json.dump([a01,a02,a03,a04,a05],open('/home/user/gen/asm_f07_m03.json','w'),ensure_ascii=False)
