from f15_common import *
MOD="f15.m01"
INSTR="Objetivos e raciocínio são o que se avalia, não a adesão a uma posição."
u1=unit(MOD,1,"Do tema ao problema",3,
["Distinguir tema, pergunta e problema.","Formular uma pergunta que admita respostas opostas.","Justificar por que a pergunta importa."],
r"""### Tema não é problema

«Justiça» é um tema. «O que a justiça exige quando dois direitos colidem?» é uma pergunta. Um **problema** filosófico aparece quando há razões em favor de respostas incompatíveis, e nenhuma se impõe sem argumento. Um bom problema permite discordância informada.

### Como afunilar

Três movimentos ajudam: **delimitar** os conceitos, escolhendo em que sentido serão usados; **situar** quem já respondeu, com localizador; e **declarar o que está em jogo**, isto é, o que muda se uma resposta for verdadeira. Os autores de *A arte da pesquisa* sugerem a fórmula: estou estudando X porque quero saber Y, para que o leitor compreenda Z.

### Perguntas ruins

Há perguntas que se resolvem por consulta a um fato, perguntas que já contêm a resposta e perguntas tão amplas que nada as delimita. Distinguir esses casos economiza esforço. Na *Suma teológica* de Tomás, cada artigo começa por uma pergunta delimitada, seguida de objeções antes da resposta: a forma obriga a reconhecer a disputa antes de decidir.""",
[("problema","Problema filosófico","Questão com razões sérias para respostas incompatíveis."),
 ("delimitacao","Delimitação","Escolha explícita do sentido dos conceitos e do alcance.")],
"De «liberdade» passa-se a «uma escolha determinada por causas pode ser livre?».",
["Sua pergunta admite respostas opostas?","O que muda se a resposta for sim?"],
["ref.booth.craft.perguntas","ref.tomas.st.1-2-3"],[],None,
[("Tema, pergunta e problema diferem como?","Problema tem razões opostas em disputa."),("Que três movimentos afunilam?","Delimitar, situar e declarar o que está em jogo.")],
"Leia os trechos sobre perguntas e problemas de Booth e o artigo 3 da questão 2 de Tomás.",
("CONCEPT_STUDY","Três perguntas e uma escolhida","- Escreva três perguntas sobre um tema que lhe interesse.\n- Escolha uma, delimite os conceitos e diga o que está em jogo.",["c11","c15"]),
[S("Um problema filosófico, no sentido da unidade, é uma questão:",["em que há razões sérias para respostas incompatíveis","que se resolve consultando um dado disponível","cuja resposta já está contida no enunciado","tão ampla que não admite delimitação alguma"],"Definição da unidade.","c11","KNOWLEDGE"),
 V("Delimitar um conceito é usá-lo em todos os sentidos possíveis, para que nenhum leitor discorde.",False,"Delimitar é escolher e declarar um sentido.","c05","ARGUMENTATION"),
 S("A forma do artigo de Tomás é útil porque:",["apresenta objeções antes da resposta e obriga a reconhecer a disputa","dispensa qualquer exame das razões contrárias","substitui o argumento por uma autoridade final","proíbe que o leitor discorde da conclusão"],"Estrutura da questão.","c13","CRITICAL_ANALYSIS"),
 S("«A liberdade» é melhor descrita como:",["um tema ainda sem pergunta nem problema formulado","uma tese pronta para ser defendida no ensaio","um argumento com premissas já explicitadas","uma objeção a ser respondida no fim do texto"],"Distinção básica.","c11","INTERPRETATION"),
 D("SHORT_ANSWER","Formule um problema a partir de um tema e diga por que há razões para respostas opostas.",["Formula uma pergunta delimitada.","Apresenta razão para um lado.","Apresenta razão para o outro.","Declara o que está em jogo."],"rub.producao-curta",["c11","c15"]),
 D("ARGUMENT_CONSTRUCTION","Argumente que sua pergunta é boa, respondendo a quem a julga trivial ou ampla demais.",["Enuncia a pergunta.","Dá razão contra a acusação de trivialidade.","Dá razão contra a de amplitude ou reformula.","Conclui."],"rub.argumento",["c05","c12"],("ARGUMENTATION","INTELLECTUAL_PRODUCTION")),
 D("ESSAY","Escreva um parágrafo que apresente seu problema a um leitor que não conhece o debate.",["Situa o tema.", "Formula a pergunta.", "Mostra por que há disputa."],"rub.producao-curta",["c14","c15"])],mins=(300,600))
u2=unit(MOD,2,"Da pergunta à tese",3,
["Formular uma tese discutível e precisa.","Explicitar premissas e o que as sustenta.","Antecipar o que refutaria a tese."],
r"""### A tese

Uma **tese** é uma resposta que se pode defender e atacar. «A liberdade é importante» não é tese: ninguém a contesta de modo interessante. «A responsabilidade moral não exige que a ação tenha podido ser outra» é: diz o que afirma e o que nega.

### Precisão

Quantificadores e modalidades mudam tudo. «Todo», «em geral», «pode», «deve»: cada um pede uma defesa de força diferente. Prefira uma tese modesta bem sustentada a uma ambiciosa que desmorona.

### Premissas

Escreva as premissas uma a uma e pergunte, a cada qual: por que alguém a aceitaria? Onde estaria o ponto fraco? A tradição do **Nyāya** organizava o argumento em cinco membros (tese, razão, exemplo, aplicação e conclusão), mostrando que a razão precisa de um caso que a ligue à tese.

### A prova do contrário

Pergunte o que, se fosse verdadeiro, derrubaria a sua resposta. Se nada a derrubaria, ela talvez não diga coisa alguma. Essa pergunta orienta a escolha da melhor objeção, que será o centro do ensaio.""",
[("tese","Tese","Resposta precisa, discutível e defensável."),
 ("premissa","Premissa","Razão declarada que sustenta a conclusão.")],
"«Às vezes mentir é permitido» é tese quando diz quando e por quê.",
["Que palavra de sua tese é a mais arriscada?","O que a derrubaria?"],
["ref.nyaya.sutra.1-1-32","ref.weston.rulebook.ensaio"],[],None,
[("O que distingue tese de opinião geral?","Ela afirma e nega algo discutível."),("Que membros tem o argumento no Nyāya?","Tese, razão, exemplo, aplicação e conclusão.")],
"Leia os sūtras 1.1.32–39 do Nyāya e os capítulos de Weston sobre o ensaio.",
("LOGIC_EXERCISE","Tese em premissas","- Escreva sua tese e três premissas.\n- Marque a mais fraca e o que a derrubaria.",["c05","c11"]),
[S("Uma tese, no sentido da unidade, deve ser:",["uma resposta precisa que se pode defender e atacar","uma frase tão geral que ninguém a contesta","a mera escolha de um tema para estudar","a citação de um autor respeitado sem comentário"],"Definição.","c11","ARGUMENTATION"),
 V("O quantificador usado muda a força que a defesa precisa ter.",True,"Precisão.","c05","ARGUMENTATION"),
 S("Os cinco membros do Nyāya mostram, entre outras coisas, que:",["a razão pede um exemplo que a ligue à tese","a conclusão dispensa qualquer razão declarada","o exemplo substitui a tese quando ela é fraca","toda discussão termina pela autoridade do mestre"],"Estrutura do argumento.","c05","INTERPRETATION"),
 S("Uma pergunta útil para testar a tese é:",["o que, sendo verdadeiro, a derrubaria?","quantas páginas o texto terá ao final?","quem concorda comigo entre os colegas?","que palavra soa mais erudita no título?"],"Prova do contrário.","c13","CRITICAL_ANALYSIS"),
 D("ARGUMENT_CONSTRUCTION","Reconstrua sua tese em premissas e conclusão e identifique a premissa mais disputável; formule uma objeção a ela e responda.",["Objeção e resposta.","Tese precisa.","Premissas declaradas.","Ligação com a conclusão.","Premissa disputável com razão."],"rub.argumento",["c05","c12"],("ARGUMENTATION","INTELLECTUAL_PRODUCTION")),
 D("SHORT_ANSWER","Diga o que refutaria sua tese e como você responderia.",["Nomeia um refutador possível.","Explica por que ele a atingiria.","Responde ou restringe a tese.","Mantém coerência."],"rub.producao-curta",["c13","c15"]),
 D("ESSAY","Redija duas versões da sua tese, uma forte e uma modesta, e escolha uma com razões.",["Versão forte.", "Versão modesta.", "Escolha justificada."],"rub.producao-curta",["c14","c15"])],mins=(300,600))
module(1,"Problema, pergunta e tese","Do tema à tese defensável.",[u1,u2])
