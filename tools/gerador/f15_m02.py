from f15_common import *
MOD="f15.m02"
u1=unit(MOD,1,"Fontes primárias e secundárias",3,
["Distinguir fonte primária e secundária.","Montar um plano de pesquisa.","Fichar uma fonte com localizador."],
r"""### Primária e secundária

A **fonte primária** é o texto do autor que se estuda; a **secundária** o comenta. A mesma obra pode ser primária numa pesquisa e secundária noutra: o que importa é a relação com a pergunta. A secundária ajuda a localizar o debate, mas não substitui a leitura do autor.

### Tradução e edição

Registre a edição e o tradutor que você usa. Termos de peso mudam de tradução para tradução; quando um argumento depende deles, compare ao menos duas ou diga que só consultou uma.

### O plano

Um plano de pesquisa tem a pergunta, as fontes primárias indispensáveis, um pequeno número de estudos, e um calendário. Umberto Eco, em *Como se faz uma tese*, insiste em fichas com indicação precisa de onde veio cada ideia; o que se perde sem isso é a possibilidade de verificar.

### Fichamento

Cada ficha separa três coisas: **o que o texto diz** (com localizador), **o que você entende** e **o que você pergunta**. Misturá-las é a origem de muitas atribuições erradas. Uma obra que você não leu não deve ser citada como lida: indique que a conhece por outra.""",
[("primaria","Fonte primária","Texto do autor estudado."),
 ("ficha","Ficha","Registro que separa texto, entendimento e pergunta.")],
"Citar Platão a partir de um manual não é o mesmo que citar Platão.",
["Que edição você usa?","O que é seu e o que é do autor na sua ficha?"],
["ref.eco.tese.fontes"],["ref.haytham.doubts.prefacio"],None,
[("Primária e secundária dependem de quê?","Da relação com a pergunta."),("Três partes da ficha?","Texto, entendimento e pergunta.")],
"Leia os capítulos indicados de Eco.",
("RESEARCH","Plano de pesquisa","- Monte o plano para sua pergunta: fontes primárias, dois ou três estudos e calendário.\n- Faça uma ficha de um trecho com localizador.",["c11","c15"]),
[S("Uma fonte primária, na unidade, é:",["o texto do próprio autor que se estuda","qualquer livro publicado recentemente sobre o tema","o resumo de um manual introdutório confiável","a opinião de um colega que leu a obra"],"Definição.","c11","INTERPRETATION"),
 V("A mesma obra pode ser fonte secundária numa pesquisa e primária em outra.",True,"A classificação depende da pergunta.","c05","ARGUMENTATION"),
 S("A ficha bem feita separa:",["o que o texto diz, o que se entende e o que se pergunta","os dados de catálogo da obra e o sumário dos capítulos","a biografia do autor e a capa da edição usada","as citações que agradam e as que desagradam"],"Fichamento.","c05","ARGUMENTATION"),
 S("Ao citar uma obra que você só conhece por outra, deve-se:",["indicar que a conhece indiretamente","citá-la como se a tivesse lido inteira","omitir a fonte intermediária usada","inventar uma página plausível para ela"],"Honestidade.","c13","CRITICAL_ANALYSIS"),
 D("SHORT_ANSWER","Descreva seu plano de pesquisa e justifique a escolha das fontes primárias.",["Enuncia a pergunta.","Lista primárias com razão.","Indica secundárias.","Declara limites de acesso ou edição."],"rub.producao-curta",["c11","c15"]),
 D("TEXT_INTERPRETATION","Faça a ficha de um trecho curto e explique a diferença entre o que ele diz e o que você conclui.",["Localiza o trecho.","Parafraseia fielmente.","Separa a conclusão própria.","Formula uma dúvida."],"rub.producao-curta",["c05","c13"],("INTERPRETATION",)),
 D("ESSAY","Escreva uma nota que situe sua pergunta em relação a dois estudos, sem substituir a fonte primária.",["Posição de cada estudo.", "Relação com a fonte primária.", "Lugar da sua pergunta."],"rub.producao-curta",["c14","c15"])],mins=(300,600))
u2=unit(MOD,2,"Citação e honestidade intelectual",3,
["Citar, parafrasear e referenciar corretamente.","Reconhecer formas de plágio.","Evitar atribuições não verificadas."],
r"""### Três modos

**Citar** é transcrever, com aspas e localizador. **Parafrasear** é dizer com as próprias palavras, também com referência. **Comentar** é acrescentar o seu juízo, que deve ser reconhecível como seu.

### Plágio

Apresentar como próprias palavras ou ideias alheias é **plágio**, mesmo quando se trocam algumas palavras. Também é falta inventar referências, atribuir a um autor o que ele não escreveu, ou citar fora de contexto de modo a inverter o sentido. Referência não verificada deve ser marcada como tal ou não usada.

### Ferramentas e apoio

Quando um texto recebe ajuda de outra pessoa ou de um programa, convém declarar o que foi usado e conferir cada afirmação e cada referência: a responsabilidade é de quem assina.

### Critério

Pergunte se um leitor, com o seu texto nas mãos, consegue distinguir o que é do autor, o que é de um comentador e o que é seu, e se consegue **verificar** cada passagem. Se não consegue, o texto ainda não está pronto. A crítica das autoridades, como no prefácio de Ibn al-Haytham, começa, em nossa leitura, por saber o que elas disseram.""",
[("plagio","Plágio","Apresentar como próprio o que é de outrem."),
 ("parafrase","Paráfrase","Reescrever com as próprias palavras, mantendo a referência.")],
"Trocar três palavras de uma frase alheia não a torna sua.",
["Seu leitor distingue as vozes?","Que referência você não verificou?"],
["ref.eco.tese.citacao","ref.haytham.doubts.prefacio"],[],None,
[("Paráfrase precisa de referência?","Sim."),("O que fazer com referência não verificada?","Marcar como tal ou não usar.")],
"Leia o capítulo de Eco sobre citação, paráfrase e plágio e leia o prefácio de Ibn al-Haytham.",
("LOGIC_EXERCISE","Citar, parafrasear, comentar","- Reescreva um trecho curto nas três formas.\n- Mostre onde o leitor reconhece cada voz.",["c05","c13"]),
[S("Parafrasear um autor exige:",["referência, mesmo que as palavras sejam suas","nenhuma indicação, pois o texto foi reescrito","aspas em todas as palavras utilizadas","referência apenas quando a ideia for polêmica"],"Regra.","c13","KNOWLEDGE"),
 V("Trocar algumas palavras de uma frase alheia basta para dispensar a referência.",False,"A ideia continua sendo alheia.","c13","CRITICAL_ANALYSIS"),
 S("Uma referência não verificada deve ser:",["marcada como não verificada ou deixada de fora","completada com o ano e a página mais prováveis","repetida em várias partes para parecer sólida","atribuída a um autor mais conhecido do tema"],"Honestidade.","c13","CRITICAL_ANALYSIS"),
 S("Declarar o apoio de um programa na escrita:",["não transfere a responsabilidade de conferir o texto","dispensa conferir as referências indicadas","torna o texto automaticamente plagiado","substitui o argumento do autor do ensaio"],"Responsabilidade.","c12","INTERPRETATION"),
 D("SHORT_ANSWER","Explique com um exemplo seu a diferença entre citação, paráfrase e comentário.",["Exemplo de citação com localizador.","Paráfrase fiel.","Comentário reconhecível.","Indica a fronteira."],"rub.producao-curta",["c05","c13"]),
 D("ARGUMENT_CONSTRUCTION","Argumente por que a honestidade intelectual importa para a confiabilidade de uma discussão filosófica; formule uma objeção a essa ideia e responda.",["Objeção e resposta.","Tese.","Razão ligada à verificabilidade.","Objeção.","Resposta."],"rub.argumento",["c12","c15"],("ARGUMENTATION","INTELLECTUAL_PRODUCTION")),
 D("ESSAY","Revise um parágrafo seu, marcando o que é citação, paráfrase e juízo próprio.",["Parágrafo revisado.", "Três vozes identificadas.", "Referências conferíveis."],"rub.producao-curta",["c14","c15"])],mins=(300,600))
module(2,"Pesquisa, fontes e citação","Pesquisar, fichar e citar com honestidade.",[u1,u2])
