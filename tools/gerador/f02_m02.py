import helpers  # F02 aprovada pela banca (R1, R2 e conferência, 2026-12-21)
from helpers import *
import json
MOD="f02.m02"
INT="Responda primeiro às questões objetivas. Na questão discursiva, escreva sem consultar os pontos esperados; eles aparecem depois do envio, com a rubrica, para a sua autoavaliação."
# ---------- u01
uid=MOD+".u01"
u01=U(MOD,1,"Os sofistas: Protágoras e Górgias",1,
["Situar os sofistas na Atenas do século V a.C. e o debate entre nomos e physis.",
 "Interpretar o fragmento do homem-medida (DK 80 B1) e a leitura de Platão no *Teeteto*.",
 "Reconstruir o argumento do *Elogio de Helena* de Górgias.",
 "Avaliar a imagem negativa dos sofistas transmitida por Platão."],
r"""
### Professores itinerantes

Os **sofistas** eram professores que viajavam pelas cidades gregas e cobravam para ensinar, sobretudo a arte de falar e argumentar, essencial numa democracia de assembleias e tribunais como Atenas. A imagem de que seriam vendedores de truques vem em grande parte de Platão, adversário deles; os historiadores hoje distinguem a polêmica platônica do que se pode reconstruir do pensamento de cada um. Uma questão central da época é a oposição entre **nomos** (lei, convenção, costume) e **physis** (natureza): as normas morais e políticas são naturais ou convencionais?

### Protágoras

Protágoras de Abdera abre um livro com a frase (B1): «De todas as coisas o homem é a medida, das que são, que são, das que não são, que não são». No *Teeteto* (151e–152c), Platão a interpreta assim: as coisas são para cada um como lhe aparecem; se o mesmo vento parece frio a um e não a outro, é frio para um e não para o outro. Se «o homem» é cada indivíduo, uma comunidade ou a humanidade, e se Protágoras defendia um relativismo amplo, são questões em aberto. Em B4, ele diz que sobre os deuses não pode saber nem se existem nem se não existem, por causa da obscuridade do assunto e da brevidade da vida.

### Górgias e o poder do discurso

No *Elogio de Helena* (B11), Górgias defende Helena de Troia, culpada pela tradição. Ela partiu para Troia por uma de quatro causas: pela vontade dos deuses, do acaso e da necessidade; raptada à força; persuadida pelo discurso; ou tomada pelo amor. Em cada caso, não é culpada. O trecho mais célebre trata do **discurso**, «um grande senhor» que, com corpo mínimo, realiza feitos divinos, e cujo efeito na alma se compara ao dos remédios no corpo. O próprio Górgias chama o texto de um «jogo»: é uma demonstração de técnica e, ao mesmo tempo, uma reflexão sobre a persuasão.
""",
[("sofistas","Sofistas","Professores itinerantes do século V a.C. que ensinavam sobretudo retórica e argumentação."),
 ("nomos-physis","Nomos e physis","Oposição entre convenção (lei, costume) e natureza no debate do século V a.C."),
 ("homem-medida","Homem-medida","Tese de Protágoras (B1) de que o homem é a medida de todas as coisas."),
 ("poder-discurso","Poder do discurso","Tese de Górgias, no *Elogio de Helena*, sobre o efeito da palavra na alma.")],
r"""
- O mesmo vento é frio para quem chega do sol e agradável para quem sai de um forno. Para Protágoras, segundo o *Teeteto*, não há um fato além das duas aparências.
- A estrutura do *Elogio* é a de um argumento por casos: «P ou Q ou R ou S; se P, não culpada; se Q, não culpada; ...; logo, não culpada». O argumento é válido; a discussão está nas premissas.
""",
["Se o homem é a medida, um juízo pode ser mais verdadeiro que outro? Qual a resposta de Platão no *Teeteto*?",
 "O argumento de Górgias isenta de responsabilidade quem foi persuadido? Até onde?",
 "Por que a imagem dos sofistas que herdamos pode ser injusta?"],
[("ref.dk.sofistas","REQUIRED","INTRODUTORIA"),("ref.platao.teeteto.151-152","REQUIRED","INTRODUTORIA")],
[("O que diz o fragmento B1 de Protágoras?","De todas as coisas o homem é a medida, das que são, que são, das que não são, que não são."),
 ("Como o *Teeteto* interpreta o homem-medida?","As coisas são para cada um como lhe aparecem."),
 ("Quais são as quatro causas possíveis no *Elogio de Helena*?","Deuses e necessidade, força, discurso, amor."),
 ("O que é a oposição nomos e physis?","Convenção versus natureza.")],
[T(uid,1,"READING","Ler Protágoras, Górgias e o Teeteto","Leitura de DK 80 B1, B4, DK 82 B11 e Teeteto 151d–152c.","Conhecer os textos dos sofistas e a leitura platônica.",
 "- Leia os fragmentos de Protágoras, o *Elogio de Helena* e o trecho do *Teeteto*.\n- No caderno, faça um resumo de leitura: a tese de Protágoras, como Platão a lê e a estrutura do *Elogio*.",
 70,["ref.dk.sofistas","ref.platao.teeteto.151-152"],"Resumo de leitura registrado.","Conhecimento das fontes.",["c03","c01"],RS("READING_SUMMARY")),
 T(uid,2,"LOGIC_EXERCISE","Reconstruir o Elogio de Helena","Reconstrução do argumento por casos.","Aplicar a reconstrução a um texto retórico.",
 "- Reconstrua o argumento do *Elogio* em forma padrão.\n- Diga se é válido e qual premissa é a mais vulnerável (por exemplo, a do discurso ou a do amor).\n- Registre no caderno como argumento.",
 45,["ref.dk.sofistas"],"Argumento reconstruído.","Análise de um argumento retórico.",["c05","c03"],RS("ARGUMENT"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,3,"REFLECTION","Nomos ou physis","Reflexão sobre convenção e natureza.","Relacionar o debate antigo com questões atuais.",
 "- Escolha uma norma (moral, jurídica ou de etiqueta) e discuta se ela é natural ou convencional, usando os termos do debate antigo.\n- Registre no caderno como reflexão.",
 35,[],"Reflexão registrada.","Uso de categorias antigas em casos atuais.",["c04","c01"],RS("REFLECTION")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação mista.","Verificar a compreensão dos sofistas.","- Faça a avaliação depois das atividades.",40,[],"Avaliação da unidade enviada.","Evidência de compreensão.",["c03"],{"assessmentId":"asmt."+uid},pre(uid,2,"A avaliação pressupõe a reconstrução."))])
a01=A(uid,"Avaliação — Os sofistas",[
 SC(uid,1,"A oposição entre nomos e physis é a oposição entre:",["Razão e emoção","Convenção e natureza","Deuses e homens","Verdade e opinião"],"b","Lei/costume versus natureza.",["c01","c04"],("KNOWLEDGE",)),
 SC(uid,2,"No *Teeteto* (151e–152c), o homem-medida é interpretado como:",["Todos os homens têm a mesma medida","As coisas são para cada um como lhe aparecem","O homem é o mais importante dos seres","A medida das coisas é a lei da cidade"],"b","O exemplo do vento.",["c03"],("INTERPRETATION",)),
 SC(uid,3,"A estrutura do argumento do *Elogio de Helena* é:",["Analogia","Argumento por casos que esgotam as causas possíveis","Indução","Apelo à autoridade"],"b","Em cada caso, Helena não é culpada.",["c05"],("ARGUMENTATION",)),
 TF(uid,4,"Em B4, Protágoras afirma saber que os deuses não existem.",False,"Diz que não pode saber nem se existem nem se não existem.",["c03"],("INTERPRETATION",)),
 SC(uid,5,"Por que a imagem tradicional dos sofistas exige cautela?",["Porque os fragmentos dos sofistas mostram que todos eram céticos radicais","Porque vem em grande parte de Platão, seu adversário","Porque Aristóteles os elogia sem reservas","Porque os sofistas não cobravam pelas aulas"],"b","Distinguir a polêmica do pensamento reconstruído.",["c01","c03"],("CRITICAL_ANALYSIS",))],kind="OBJECTIVE",instr=OBJ)
# ---------- u02
uid=MOD+".u02"
u02=U(MOD,2,"Sócrates e o exame: o Laques",1,
["Apresentar o problema socrático (como conhecemos Sócrates).",
 "Descrever a estrutura do exame socrático (elenchos) a partir do *Laques*.",
 "Reconstruir as definições de coragem propostas e as refutações."],
r"""
### O problema socrático

Sócrates não escreveu nada. Conhecemos as suas ideias por autores que o retrataram de modos diferentes: Platão, Xenofonte, a comédia de Aristófanes (*As nuvens*) e testemunhos posteriores. Que parte do Sócrates de Platão é histórica é o chamado **problema socrático**; muitos estudiosos tomam os diálogos curtos e aporéticos de Platão como os mais próximos do Sócrates histórico, mas essa hipótese é discutida.

### A pergunta «o que é?»

Nos diálogos socráticos, Sócrates pergunta por **definições**: o que é a coragem, a piedade, a virtude. Não quer exemplos, mas o que todos os casos têm em comum. O interlocutor propõe uma definição; Sócrates obtém dele concordância com outras afirmações; mostra que, juntas, elas contradizem a definição. Esse exame é chamado **elenchos** (refutação). Termina muitas vezes em **aporia**: ninguém sabe o que pensava saber.

### O Laques

No *Laques*, dois pais perguntam se os filhos devem aprender a lutar de armadura. A conversa leva à pergunta: o que é a **coragem**?

- Laques diz primeiro que é corajoso quem permanece em seu posto e enfrenta o inimigo (190e). Sócrates lembra que há coragem também em quem combate recuando, como os cavaleiros citas, e em quem enfrenta doenças, pobreza e paixões: Laques deu um exemplo, não uma definição.
- Laques propõe então uma **firmeza da alma** (192b–c). Mas firmeza insensata pode ser nociva, e a coragem é algo belo; a firmeza deveria então ser sensata. Mas quem persiste sabendo que vai ganhar parece menos corajoso do que quem persiste sem esse saber, e a definição se embaraça.
- Nícias propõe que a coragem é um **conhecimento** do que é temível e do que inspira confiança (194e–195a). Sócrates argumenta que o temível são males futuros, e o conhecimento de bens e males não se limita ao futuro; a coragem seria então o conhecimento de todos os bens e males, isto é, a virtude inteira, e não uma parte dela (198a–199e). O diálogo acaba em aporia.
""",
[("problema-socratico","Problema socrático","Dificuldade de saber o que pensava o Sócrates histórico, que nada escreveu."),
 ("elenchos","Elenchos","Exame em que Sócrates mostra que as afirmações do interlocutor, juntas, contradizem a definição proposta."),
 ("definicao-socratica","Definição socrática","Resposta à pergunta «o que é X?» que diga o que todos os casos de X têm em comum."),
 ("aporia-socratica","Aporia","Impasse a que chega o exame quando nenhuma definição resiste.")],
r"""
- Pergunte «o que é um bom professor?» e receba «aquele que explica bem matemática». É um exemplo, não uma definição: um bom professor de piano também é bom professor.
- Quem mergulha num poço sabendo nadar é mais sensato, mas parece menos corajoso do que quem mergulha sem saber (193c). Então a coragem não pode ser só firmeza sensata: é a dificuldade que embaraça Laques.
""",
["Por que um exemplo não basta como definição?",
 "A aporia é um fracasso ou um resultado?",
 "A coragem é um conhecimento? Que objeção você faria a Nícias?"],
[("ref.platao.laques.190-199","REQUIRED","INTRODUTORIA"),("ref.platao.apologia.integral","COMPLEMENTARY","INTRODUTORIA")],
[("O que é o problema socrático?","A dificuldade de reconstruir o Sócrates histórico a partir de fontes diversas."),
 ("O que é o elenchos?","Exame que mostra que as afirmações do interlocutor contradizem a sua definição."),
 ("Qual é a primeira definição de coragem de Laques?","Permanecer no posto e enfrentar o inimigo."),
 ("Por que a definição de Nícias falha, segundo Sócrates?","Ela se torna conhecimento de todos os bens e males, a virtude inteira.")],
[T(uid,1,"READING","Ler o Laques 190e–199e","Leitura da discussão sobre a coragem.","Conhecer o método socrático na fonte.",
 "- Leia o trecho indicado.\n- No caderno, faça um resumo de leitura com cada definição e a objeção que a derruba.",
 70,["ref.platao.laques.190-199"],"Resumo de leitura registrado.","Conhecimento do diálogo.",["c03","c01"],RS("READING_SUMMARY")),
 T(uid,2,"LOGIC_EXERCISE","Mapear um elenchos","Reconstrução da refutação de Nícias.","Mostrar a estrutura do exame socrático.",
 "- Reconstrua a refutação da definição de Nícias como uma lista de afirmações aceitas e a contradição que elas produzem com a definição.\n- Diga qual premissa Nícias poderia ter rejeitado.\n- Registre no caderno como argumento.",
 45,["ref.platao.laques.190-199"],"Refutação reconstruída.","Domínio da estrutura do elenchos.",["c05","c03"],RS("ARGUMENT"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,3,"DEBATE","Praticar o exame","Exame socrático de uma definição.","Exercitar a pergunta «o que é?».",
 "- Escolha um conceito (amizade, justiça, inteligência) e escreva um diálogo curto em que uma definição é proposta e examinada por contraexemplos.\n- Registre no caderno como ideia própria.",
 45,[],"Diálogo registrado.","Uso ativo do método.",["c04","c13"],RS("OWN_IDEA")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação mista.","Verificar a compreensão do método socrático.","- Faça a avaliação depois das atividades.",40,[],"Avaliação da unidade enviada.","Evidência de compreensão.",["c03"],{"assessmentId":"asmt."+uid},pre(uid,2,"A avaliação pressupõe a reconstrução."))])
a02=A(uid,"Avaliação — Sócrates e o Laques",[
 SC(uid,1,"Por que a primeira resposta de Laques não serve como definição?",["Porque é falsa em todos os casos","Porque dá um exemplo de coragem, e não o que todos os casos têm em comum","Porque define a coragem pela ignorância do perigo","Porque fala de guerra"],"b","Sócrates pede o que é comum a todos os casos.",["c03","c04"],("INTERPRETATION",)),
 SC(uid,2,"O problema socrático é:",["Saber se Sócrates foi culpado","A dificuldade de reconstruir o Sócrates histórico a partir de fontes diversas","O paradoxo de Mênon","A teoria das Formas"],"b","Sócrates nada escreveu.",["c01"],("KNOWLEDGE",)),
 TF(uid,3,"O *Laques* termina em aporia, sem uma definição de coragem aceita por todos.",True,"Termina em aporia.",["c03"],("KNOWLEDGE",)),
 SC(uid,4,"Segundo Sócrates, se a coragem for conhecimento do temível, ela se torna:",["Uma parte da virtude","O conhecimento de todos os bens e males, a virtude inteira","Uma opinião","Força física"],"b","198a–199e.",["c03","c05"],("ARGUMENTATION",)),
 DQ(uid,5,"TEXT_INTERPRETATION","Reconstrua o exame da definição de coragem como «firmeza da alma» (*Laques* 192b–193d): que afirmações Laques aceita, onde surge a dificuldade e por que a definição não se sustenta.",
  ["Apresenta a definição e a correção para «firmeza sensata».","Apresenta os exemplos de firmeza com saber (que parecem menos corajosos).","Mostra a tensão entre coragem como algo belo e firmeza insensata.","Usa localizadores e distingue o texto da interpretação."],
  "rub.interpretacao","Avalia-se a fidelidade ao texto, não a concordância com Sócrates.",["c03","c05"],("INTERPRETATION","ARGUMENTATION"))],rubric="rub.interpretacao",instr=INT)
# ---------- u03
uid=MOD+".u03"
u03=U(MOD,3,"Trasímaco e a pergunta pela justiça",1,
["Reconstruir a tese de Trasímaco no Livro I da *República* (justiça como vantagem do mais forte).",
 "Apresentar as respostas de Sócrates (o governante enquanto tal; o argumento da função).",
 "Construir um argumento sobre se a justiça vale a pena por si mesma."],
r"""
### A tese

No Livro I da *República*, depois que as definições tradicionais de justiça são examinadas, Trasímaco irrompe na conversa: a justiça é **o que é vantajoso para o mais forte** (338c). Cada governo faz as leis para a sua própria vantagem e chama de justo obedecer a elas; logo, em toda parte, o justo é a vantagem de quem governa.

### Primeira resposta

Sócrates pergunta se os governantes podem errar sobre a sua vantagem. Se podem, às vezes ordenam o que os prejudica, e obedecer seria fazer o contrário da vantagem do mais forte. Trasímaco responde que o governante, **enquanto governante**, no sentido estrito, não erra. Sócrates explora essa noção estrita: o médico, enquanto médico, visa o bem do doente; o piloto, o dos navegantes; toda arte visa o bem do seu objeto, e não o de quem a exerce (341c–342e). O governante enquanto tal visaria o bem dos governados.

### Contra-ataque e argumento da função

Trasímaco replica com o pastor, que cuida das ovelhas para engordá-las em proveito próprio ou do dono (343b), e muda o foco: a **injustiça completa** é mais vantajosa que a justiça, e quem a pratica em grande escala, como o tirano, é chamado feliz (344a–c). No fim do Livro I (352d–354a), Sócrates usa um argumento da **função** (ergon): cada coisa tem uma função e uma virtude que a faz cumpri-la bem; a função da alma inclui viver, e a sua virtude é a justiça; logo, a alma justa vive bem, e quem vive bem é feliz.

### Um final insatisfatório

O próprio Sócrates diz que a conversa terminou sem saber o que é a justiça. Nos livros seguintes, Gláucon e Adimanto pedem que ele mostre que a justiça vale a pena **por si mesma**, e não só pelas suas consequências; a resposta ocupa o resto da *República*.
""",
[("justica-trasimaco","Justiça segundo Trasímaco","O que é vantajoso para o mais forte (*República* I, 338c)."),
 ("sentido-estrito","Governante em sentido estrito","Noção de Trasímaco do governante enquanto tal, que não erra sobre a sua vantagem."),
 ("argumento-arte","Argumento das artes","Toda arte visa o bem do seu objeto, não o de quem a exerce (341c–342e)."),
 ("argumento-funcao","Argumento da função","Cada coisa tem uma função e uma virtude; a virtude da alma, a justiça, faz viver bem (352d–354a).")],
r"""
- A objeção do erro, em forma padrão: (1) justo é obedecer às leis; (2) justo é o vantajoso para o governante; (3) os governantes às vezes fazem leis que os prejudicam; logo, (4) às vezes é justo fazer o que não é vantajoso para o governante, o que contradiz (2).
- O pastor de Trasímaco tem paralelos modernos: uma empresa que cuida dos clientes para lucrar. Cuidar do objeto e visar o próprio ganho podem coincidir?
""",
["A tese de Trasímaco é uma definição de justiça ou uma denúncia de como a justiça funciona?",
 "O argumento das artes é convincente? O pastor é um bom contraexemplo?",
 "Por que o argumento da função deixa o próprio Sócrates insatisfeito?"],
[("ref.platao.republica.1","REQUIRED","INTERMEDIARIA")],
[("Qual é a tese de Trasímaco?","A justiça é o vantajoso para o mais forte."),
 ("Qual é a objeção do erro?","Se o governante erra, obedecer às leis pode ir contra a sua vantagem."),
 ("O que diz o argumento das artes?","Toda arte visa o bem do seu objeto, não o de quem a exerce."),
 ("Qual exemplo Trasímaco opõe a Sócrates?","O pastor, que cuida das ovelhas em proveito próprio.")],
[T(uid,1,"READING","Ler República I, 336b–354c","Leitura da discussão com Trasímaco.","Conhecer o debate na fonte.",
 "- Leia o trecho indicado.\n- No caderno, faça um resumo de leitura com a tese de Trasímaco, as respostas de Sócrates e as réplicas.",
 90,["ref.platao.republica.1"],"Resumo de leitura registrado.","Conhecimento do debate.",["c03","c01"],RS("READING_SUMMARY")),
 T(uid,2,"LOGIC_EXERCISE","Reconstruir dois argumentos","Reconstrução da objeção do erro e do argumento da função.","Aplicar a reconstrução lógica a Platão.",
 "- Reconstrua em forma padrão a objeção do erro e o argumento da função.\n- Para cada um, indique a premissa mais vulnerável.\n- Registre no caderno como argumento.",
 50,["ref.platao.republica.1"],"Dois argumentos reconstruídos.","Análise de argumentos platônicos.",["c05","c13"],RS("ARGUMENT"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,3,"DEBATE","Defender Trasímaco","Exercício de caridade com a posição derrotada.","Apresentar com força a posição adversária.",
 "- Escreva a melhor defesa possível da posição de Trasímaco contra o argumento das artes, como se você fosse ele.\n- Registre no caderno como discordância.",
 45,["ref.platao.republica.1"],"Defesa registrada.","Capacidade de fortalecer a posição contrária.",["c13","c04"],RS("DISAGREEMENT"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação mista.","Verificar a compreensão do debate e a construção de argumento.","- Faça a avaliação depois das atividades.",55,[],"Avaliação da unidade enviada.","Evidência de compreensão e argumentação.",["c03","c05"],{"assessmentId":"asmt."+uid},pre(uid,2,"A avaliação pressupõe a reconstrução."))])
a03=A(uid,"Avaliação — Trasímaco",[
 SC(uid,1,"Para Trasímaco (338c), a justiça é:",["Dar a cada um o que lhe é devido","O que é vantajoso para o mais forte","Ajudar os amigos e prejudicar os inimigos","A harmonia da alma"],"b","As outras são definições examinadas em outros momentos da obra.",["c03"],("KNOWLEDGE",)),
 SC(uid,2,"Sócrates argumenta que toda arte visa:",["O bem de quem a exerce","O bem do seu objeto","O lucro","A fama"],"b","341c–342e.",["c03","c05"],("INTERPRETATION",)),
 SC(uid,3,"Com o exemplo do pastor, Trasímaco quer mostrar que:",["Os pastores são justos","Cuidar de algo pode servir à vantagem de quem cuida","As ovelhas são felizes","A justiça é natural"],"b","343b.",["c03","c13"],("CRITICAL_ANALYSIS",)),
 TF(uid,4,"No fim do Livro I, Sócrates diz ter descoberto o que é a justiça.",False,"Ele diz que a conversa terminou sem saber o que é a justiça.",["c03"],("INTERPRETATION",)),
 DQ(uid,5,"ARGUMENT_CONSTRUCTION","Construa um argumento sobre a questão: vale a pena ser justo mesmo quando a injustiça traz vantagens e não será descoberta? Você pode defender qualquer posição. Use ao menos um elemento do Livro I, apresente a objeção mais forte e responda a ela.",
  ["Enuncia a tese defendida com clareza.","Apresenta premissas explícitas e usa corretamente um elemento do Livro I (tese de Trasímaco, argumento das artes ou da função).","Apresenta a objeção mais forte e responde a ela.","Distingue valor da justiça por si e pelas consequências, ou discute essa distinção."],
  "rub.argumento","Qualquer posição pode obter o nível máximo; avalia-se o raciocínio.",["c05","c13","c12"],("ARGUMENTATION","CRITICAL_ANALYSIS"))],rubric="rub.argumento",instr=INT)
dump('disciplines/F02/modules/m02.json',M("f02",2,"Sofistas e Sócrates","Os sofistas e o debate entre convenção e natureza, Protágoras e Górgias, o problema socrático e o exame no *Laques*, e o desafio de Trasímaco no Livro I da *República*.",[u01,u02,u03]))
json.dump([a01,a02,a03],open('/home/user/gen/asm_f02_m02.json','w'),ensure_ascii=False)
