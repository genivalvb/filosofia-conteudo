from f11_common import *
MOD="f11.m01"
u1=unit(MOD,1,"Platão: justiça na cidade e na alma",2,
["Explicar a definição de justiça do livro IV.","Relacionar cidade e alma.","Avaliar uma objeção sobre liberdade."],
r"""
### A estratégia

Na *República*, Sócrates procura a justiça primeiro na cidade, onde as letras seriam maiores, e depois na alma. No livro IV, justiça é cada parte **fazer o que lhe cabe**, sem intrometer-se no que é das outras.

### Três partes

À cidade com governantes, guardiões e produtores corresponde a alma com razão, ânimo e apetite.

### Uma objeção

Se cada um só faz o que lhe cabe, que lugar resta para a escolha? Leituras do século XX, como a de Karl Popper, acusaram o projeto de autoritário; outros respondem que o texto é sobretudo uma investigação sobre a alma. A disputa continua.
""",
[("dikaiosyne","Justiça (dikaiosynē)","Cada parte fazer o que lhe é próprio."),
 ("tripartite","Alma tripartite","Razão, ânimo e apetite.")],
"- Uma orquestra em que o percussionista regesse e o regente tocasse o tambor: cada um fora do seu lugar.",
["A analogia cidade-alma é convincente?","Fazer o próprio é o mesmo que obedecer?"],
["ref.platao.republica.2-4"],["ref.platao.republica.1"],"ref.sep.justica.sel",
[("Que é justiça no livro IV?","Cada parte fazer o que lhe cabe."),("Três partes da alma?","Razão, ânimo e apetite.")],
"Leia a República II, 368c–369b, e IV, 427d–445e.",
("REFLECTION","Testar a analogia","- Dê um caso em que a alma justa e a cidade justa poderiam divergir.",["c08","c13"]),
[S("No livro IV, a justiça consiste em:",["cada parte fazer o que lhe cabe","dar a cada um o que ele pede","obedecer a quem for mais forte","tratar todos exatamente do mesmo modo"],"É a definição alcançada a partir da cidade e aplicada à alma.","c04","INTERPRETATION"),
 S("A busca começa pela cidade porque:",["nela a justiça seria mais fácil de ver","a alma não admite justiça alguma","a cidade existe antes dos homens","a política é a única ciência"],"A comparação é com letras maiores e menores.","c04","INTERPRETATION"),
 S("Na alma justa, governa:",["a razão, com o auxílio do ânimo","o apetite, por ser o maior","o ânimo, contra a razão","nenhuma parte sobre as outras"],"Cada parte tem função e a razão delibera pelo todo.","c04","KNOWLEDGE"),
 V("Na *República* IV, a sabedoria e a coragem residem cada uma numa parte da cidade, ao passo que a moderação se estende a todas.",True,"É a distinção feita entre as virtudes da cidade.","c04","KNOWLEDGE"),
 S("Uma objeção à definição é que ela:",["pode justificar a fixação das pessoas em funções","torna a injustiça logicamente impossível","não menciona a razão em momento algum","trata só de deuses e não de cidades"],"A alocação de funções pode restringir escolhas.","c13","CRITICAL_ANALYSIS"),
 D("ARGUMENT_CONSTRUCTION","A justiça como «fazer o próprio» respeita a liberdade? Argumente e responda a uma objeção.",["Definição correta.","Tese.","Objeção respondida."],"rub.argumento",["c08","c12"])])
u2=unit(MOD,2,"Aristóteles: a pólis, o cidadão e os regimes",2,
["Explicar a tese do animal político.","Classificar os regimes.","Avaliar os excluídos da cidadania."],
r"""
### Animal político

Para Aristóteles, o homem é por natureza um **animal político**: a cidade existe para a vida boa, e não apenas para a sobrevivência.

### Cidadão e regimes

No livro III, cidadão é quem participa da função deliberativa ou judiciária. Os regimes corretos visam o interesse comum (realeza, aristocracia, politeia); os desviados visam o de quem governa (tirania, oligarquia, democracia, no sentido dado no texto).

### O que fica de fora

O livro I defende a escravidão «por natureza», registrando que havia quem a contestasse, e sustenta que nas mulheres a capacidade deliberativa não tem autoridade. Ambas as teses são hoje rejeitadas.
""",
[("zoon-politikon","Animal político","Ser cuja vida boa se realiza na comunidade política."),
 ("politeia","Politeia","Regime em que muitos governam para o interesse comum.")],
"- Um governo de poucos que legisla só em favor dos ricos é desviado, mesmo que ordenado.",
["Pode haver vida boa sem participação política?","O critério do interesse comum ainda serve?"],
["ref.aristoteles.politica.1-caps","ref.aristoteles.politica.3"],["ref.aristoteles.etica.1-2"],"ref.sep.justica.sel",
[("Critério dos regimes corretos?","Visam o interesse comum."),("Quem é cidadão?","Quem participa de deliberar e julgar.")],
"Leia os livros I e III da Política, nas partes indicadas.",
("CONCEPT_STUDY","Classificar regimes","- Classifique três casos pelo critério e diga onde hesitou.",["c04","c08"]),
[S("Segundo Aristóteles, a cidade existe em vista:",["da vida boa","do lucro comercial","apenas da defesa militar","do culto aos deuses"],"Nasce para a vida e existe para a vida boa.","c04","INTERPRETATION"),
 S("Um regime é desviado quando:",["visa o interesse de quem governa","tem mais de um governante","admite leis escritas","permite debate público"],"O critério é o fim do governo, não o número.","c08","ARGUMENTATION"),
 S("Cidadão, no livro III, é quem:",["participa da função de julgar e deliberar","nasce em território da cidade","possui terras de qualquer tamanho","paga impostos regularmente"],"A definição é pela participação.","c04","KNOWLEDGE"),
 V("A defesa da escravidão natural em Aristóteles era unanimidade já no seu tempo.",False,"O próprio texto menciona quem a contestava.","c13","CRITICAL_ANALYSIS"),
 S("Uma tensão a explorar é que:",["a vida boa é fim da cidade, mas muitos ficam excluídos","a cidade não tem fim algum","o cidadão não precisa deliberar","os regimes não se distinguem"],"A universalidade do fim contrasta com a restrição de quem participa.","c13","CRITICAL_ANALYSIS"),
 D("ARGUMENT_CONSTRUCTION","O critério do interesse comum basta para julgar um regime? Argumente.",["Critério.","Caso.","Limite."],"rub.argumento",["c08","c13"])])
u3=unit(MOD,3,"Agostinho: as duas cidades",2,
["Apresentar a distinção das duas cidades.","Explicar a paz terrena.","Comparar com a pólis grega."],
r"""
### As duas cidades

Em *A cidade de Deus*, Agostinho distingue duas cidades segundo o **amor** que as funda, o amor de si até o desprezo de Deus e o amor de Deus até o desprezo de si. Elas não coincidem com nenhum Estado concreto.

### A paz

No livro XIX, a **paz** é a «tranquilidade da ordem». A cidade terrena busca uma paz imperfeita que os peregrinos podem usar.

### Debate

Leituras divergem sobre se isso dá base a uma esfera política relativamente autônoma, voltada a fins comuns, ou subordina a política à religião.
""",
[("duas-cidades","Duas cidades","Comunidades definidas pelo que amam."),
 ("paz-ordem","Paz como ordem","A tranquilidade da ordem.")],
"- Dois vizinhos cooperam numa obra pública, um por fé e outro por utilidade: compartilham a paz terrena.",
["Há valor político independente da fé?","Que é um povo?"],
["ref.agostinho.cidade.19"],["ref.aristoteles.politica.1"],"ref.sep.justica.sel",
[("O que funda cada cidade?","O amor que a orienta."),("Que é a paz?","A tranquilidade da ordem.")],
"Leia A cidade de Deus XIV, 28, e XIX, capítulos 13, 17, 21 e 24.",
("COMPARISON","Comparar fins","- Compare o fim da pólis em Aristóteles com a paz em Agostinho.",["c07","c08"]),
[S("As duas cidades se distinguem por:",["o amor que orienta seus membros","a forma de governo adotada","o território que ocupam","a língua falada"],"São comunidades de amor, não Estados.","c04","INTERPRETATION"),
 S("No livro XIX, a paz é:",["a tranquilidade da ordem","a ausência de qualquer lei","o domínio de um só povo","o fim de todo desejo"],"É a fórmula apresentada no texto.","c04","KNOWLEDGE"),
 S("A cidade terrena, para os peregrinos, é:",["uma paz imperfeita que podem usar","um mal a ser destruído logo","o mesmo que a cidade de Deus","sem valor algum em nenhum caso"],"A paz terrena tem um uso, embora limitado.","c04","ARGUMENTATION"),
 V("Em XIX.24, Agostinho propõe definir o povo pela concórdia quanto às coisas que ama, e não pelo consenso sobre o direito.",True,"A definição revê a que ele discute em XIX.21.","c04","KNOWLEDGE"),
 S("Há disputa sobre:",["o alcance político da distinção","se o livro tem capítulos","se Agostinho escreveu em latim","se a paz é mencionada no texto"],"As leituras vão da autonomia secular à subordinação religiosa.","c13","CRITICAL_ANALYSIS"),
 D("AUTHOR_COMPARISON","Compare a finalidade política em Aristóteles e Agostinho, com critério declarado.",["Posições fiéis.","Critério.","Juízo."],"rub.comparacao",["c07","c08"])])
module(1,"Justiça e a pólis","Justiça, cidadania e comunidade em Platão, Aristóteles e Agostinho.",[u1,u2,u3])
