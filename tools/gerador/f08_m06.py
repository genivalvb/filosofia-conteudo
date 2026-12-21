from f08_common import *
MOD="f08.m06"
u1=unit(MOD,1,"Nyāya: os quatro meios de conhecimento",2,
["Apresentar a noção de pramāṇa.","Descrever os quatro meios do Nyāya.","Comparar com as fontes estudadas."],
r"""
### A pergunta pelos meios

A filosofia indiana clássica discute os **pramāṇa**, meios de conhecimento válido: quantos são, como operam e o que os valida.

### Nyāya

O *Nyāya-sūtra* reconhece quatro: **percepção**, **inferência**, **comparação** (identificar algo pela semelhança de que se foi informado) e **palavra** de pessoa confiável.

### Comparação com o módulo 5

A palavra conta como meio próprio, o que se aproxima do antirredutivismo, mas com vocabulário e problemas seus. Aproximar não é identificar.
""",
[("pramana","Pramāṇa","Meio de conhecimento válido."),
 ("sabda","Śabda","A palavra de fonte confiável como meio de conhecimento.")],
"- Ouvi que o gavaya se parece com a vaca; na floresta reconheço um: caso tradicional da comparação.",
["A comparação se reduz à inferência?","O que torna alguém confiável?"],
["ref.nyaya.sutra.1-1"],["ref.coady.testimony.reducao"],"ref.sep.india.sel",
[("Quais são os quatro meios?","Percepção, inferência, comparação, palavra."),("O que é śabda?","A palavra confiável.")],
"Leia os sūtras iniciais sobre os meios de conhecimento.",
("COMPARISON","Comparar palavra e testemunho","- Compare o śabda do Nyāya com uma posição do módulo 5 e diga o limite da comparação.",["c07","c02"]),
[S("Os pramāṇa são:",["meios de conhecimento válido","falácias","deveres rituais","nomes de escolas"],"Noção.","c04","KNOWLEDGE"),
 S("Reconhecer um animal pela semelhança anunciada ilustra:",["a comparação (upamāna)","a percepção pura","o silogismo","a memória"],"1.1.6.","c03"),
 V("O Nyāya trata a palavra confiável como redutível à percepção.",False,"É um meio distinto.","c09","INTERPRETATION"),
 S("Ao comparar o Nyāya com o antirredutivismo, é prudente:",["indicar a semelhança e as diferenças de problema e vocabulário","declarar que são a mesma teoria","recusar qualquer comparação","julgar a tradição mais antiga como superada"],"Método comparativo.","c13","CRITICAL_ANALYSIS")])
u2=unit(MOD,2,"Mīmāṃsā: validade intrínseca",2,
["Explicar a tese da validade intrínseca.","Relacioná-la ao regresso.","Contrastar com o Nyāya."],
r"""
### A tese

Na escola Mīmāṃsā, Kumārila sustenta que as cognições são **válidas por si mesmas** (*svataḥ prāmāṇya*): devem ser aceitas, a menos que se descubra um **defeito** nas condições ou que outra cognição as anule.

### O motivo

Se toda cognição precisasse de outra que a validasse, haveria regresso. A tese serve também à defesa da autoridade do Veda, tido como sem autor e, portanto, sem os defeitos de um autor.

### Contraste

A tradição Nyāya posterior sustenta a validade **extrínseca**: depende de qualidades que a produzem e pode ser conferida por sucesso na ação.
""",
[("svatah-pramanya","Validade intrínseca","A cognição se apresenta como válida até que algo a derrote."),
 ("badhaka","Cognição que anula","Conhecimento posterior que corrige o anterior.")],
"- Vejo prata, aproximo-me e vejo madrepérola: a segunda cognição anula a primeira.",
["Validade até prova em contrário é credulidade?","A tese responde ao regresso?"],
["ref.kumarila.slokavarttika.codana"],["ref.nyaya.sutra.1-1","ref.chisholm.theory.fundamentos","ref.sep.india.sel"],"ref.sep.india.sel",
[("Que é validade intrínseca?","Aceitação até haver derrota."),("Que escola sustenta a extrínseca?","O Nyāya.")],
"Numa tradução do Ślokavārttika, leia os versos sobre a validade dos meios de conhecimento na seção indicada.",
("LOGIC_EXERCISE","Reconstruir o argumento do regresso","- Formule o argumento pela validade intrínseca e uma objeção do Nyāya.",["c05","c09"]),
[S("Para Kumārila, uma cognição:",["vale até que um defeito ou outra cognição a derrote","só vale após confirmação por outra","nunca vale","vale apenas se for percepção"],"Tese.","c09","INTERPRETATION"),
 S("O argumento pela validade intrínseca sustenta que exigir validação para tudo:",["leva a um regresso sem fim","torna tudo certo","elimina a percepção","prova o Nyāya"],"Regresso.","c05","ARGUMENTATION"),
 V("O Nyāya e a Mīmāṃsā concordam que a validade é intrínseca.",False,"O Nyāya sustenta a extrínseca.","c07"),
 S("A ligação da tese com o Veda está em que:",["uma palavra sem autor não carrega os defeitos de um autor","o Veda é um manual de lógica budista","toda palavra humana é infalível","o texto substitui a percepção em tudo"],"Uso na escola.","c13","CRITICAL_ANALYSIS")])
u3=unit(MOD,3,"Dignāga: percepção e as três marcas da razão",2,
["Distinguir os dois meios de Dignāga.","Enunciar as três marcas de uma boa razão.","Comparar com o fundacionismo."],
r"""
### Dois meios

O budista **Dignāga** admite apenas **percepção** e **inferência**. A percepção é livre de construção conceitual e tem por objeto o particular; a inferência opera com conceitos gerais.

### As três marcas

Uma razão é boa se (1) está presente no caso em exame, (2) está presente em casos semelhantes e (3) ausente de todos os casos dessemelhantes. «Há fogo na montanha, porque há fumaça».

### Conceitos

Os universais não são coisas: os termos significam por **exclusão** do que não lhes corresponde (*apoha*; capítulo 5 do compêndio, fora da leitura desta unidade).
""",
[("trairupya","Três marcas da razão","Condições para que um sinal prove uma conclusão."),
 ("apoha","Exclusão (apoha)","Teoria do significado por exclusão do que é outro.")],
"- Fumaça está na montanha, ocorre em cozinhas com fogo e nunca num lago: cumpre as três marcas.",
["Uma percepção sem conceito pode justificar um juízo?","Por que a segunda marca não basta?"],
["ref.dignaga.samuccaya.percepcao"],["ref.nyaya.sutra.1-1-32","ref.bonjour.structure.regresso"],"ref.sep.india.sel",
[("Quais são os dois meios?","Percepção e inferência."),("Quais são as três marcas?","No caso, em semelhantes, ausente em dessemelhantes.")],
"Numa tradução ou reconstrução dos capítulos 1 e 2, leia as definições de percepção e de razão.",
("LOGIC_EXERCISE","Aplicar as três marcas","- Teste duas razões, uma boa e uma falha, e diga qual marca falta.",["c05","c09"]),
[S("Para Dignāga, a percepção é:",["livre de construção conceitual","um juízo sobre universais","uma forma de testemunho","sempre inferencial"],"Definição.","c09","KNOWLEDGE"),
 S("«O som é eterno porque é audível», quando nada além do som é audível, falha porque a razão:",["não aparece em nenhum caso semelhante fora do caso em exame","não está no som","está em todos os dessemelhantes","é uma percepção"],"Falta a segunda marca.","c05","ARGUMENTATION"),
 V("A terceira marca exige que a razão esteja ausente dos casos em que a propriedade a provar não ocorre.",True,"Exclusão dos dessemelhantes.","c05","ARGUMENTATION"),
 S("Comparar a percepção sem conceitos com as crenças básicas levanta a questão de:",["como algo não conceitual pode apoiar um juízo","se o conteúdo sem conceito pode ser falso como um juízo","se toda inferência dispensa percepção","se os universais são percebidos diretamente"],"Paralelo com o dilema do dado.","c13","CRITICAL_ANALYSIS")])
u4=unit(MOD,4,"Dharmakīrti: eficácia e vínculo necessário",2,
["Explicar o conhecimento como não enganoso e ligado à ação eficaz.","Explicar o vínculo que autoriza a inferência.","Comparar com Hume e Goldman."],
r"""
### Conhecimento que não engana

No *Nyāyabindu*, o conhecimento correto é o que precede a realização de um fim: quem confia nele não se frustra. A percepção é livre de construção e de erro.

### Por que inferir

Para Dharmakīrti, a razão prova quando há um **vínculo necessário** por **causalidade** (fumaça e fogo) ou por **identidade de natureza** (ser uma śiṃśapā e ser árvore); há também a inferência por não percepção.

### Comparações

O vínculo causal lembra o problema de Hume, e o critério de eficácia, aspectos externalistas. São pontes, não equivalências.
""",
[("arthakriya","Eficácia","Capacidade de realizar um fim, ligada ao critério do real e do conhecimento."),
 ("vinculo-necessario","Vínculo necessário","Relação de causa ou de natureza que autoriza a inferência.")],
"- Quem segue o brilho de uma joia chega à joia; quem segue o de uma lâmpada pensando ser joia não (imagem tradicional).",
["A eficácia basta para chamar uma cognição de conhecimento?","Hume aceitaria o vínculo causal como necessário?"],
["ref.dharmakirti.nyayabindu.1-2"],["ref.dignaga.samuccaya.percepcao","ref.hume.investigacao.4-5"],"ref.sep.india.sel",
[("Quais vínculos autorizam inferir?","Causalidade e identidade de natureza."),("Que critério liga conhecimento e ação?","Não enganar quanto ao fim.")],
"Leia os dois primeiros capítulos do Nyāyabindu.",
("COMPARISON","Comparar Dharmakīrti e Hume sobre a causa","- Compare o que cada um diz que autoriza esperar o fogo pela fumaça.",["c07","c09"]),
[S("Para Dharmakīrti, «é árvore porque é śiṃśapā» apoia-se em:",["identidade de natureza","causalidade entre duas coisas separadas","testemunho védico","mero costume"],"Tipos de razão.","c03","KNOWLEDGE"),
 S("A diferença em relação a Hume, sobre fumaça e fogo, é que Dharmakīrti:",["sustenta um vínculo necessário que fundamenta a inferência","nega qualquer inferência","explica tudo pelo costume sem vínculo","só aceita a palavra"],"Comparação.","c07","ARGUMENTATION"),
 V("O critério de eficácia liga o conhecimento ao êxito da ação guiada por ele.",True,"Não engano.","c09","INTERPRETATION"),
 S("Uma objeção ao critério de eficácia é que:",["uma crença falsa pode, por sorte, levar ao fim desejado","toda ação bem-sucedida exige inferência","a percepção nunca leva à ação","só o que nunca é usado pode ser conhecido"],"Ligação com Gettier.","c13","CRITICAL_ANALYSIS"),
 D("AUTHOR_COMPARISON","Compare uma teoria indiana (Nyāya, Mīmāṃsā, Dignāga ou Dharmakīrti) com uma teoria estudada nos módulos 3 a 5: critério, semelhança, diferença e limite.",
   ["Expõe a teoria indiana com fidelidade.","Expõe a outra teoria com fidelidade.","Compara sob critério explícito.","Indica o limite da comparação."],"rub.comparacao",["c07","c02"],("INTELLECTUAL_PRODUCTION","INTERPRETATION"))])
module(6,"Epistemologias indiana e budista","Pramāṇa no Nyāya e na Mīmāṃsā; Dignāga e Dharmakīrti.",[u1,u2,u3,u4])
