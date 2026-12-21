import helpers  # F02 aprovada pela banca (R1, R2 e conferência, 2026-12-21)
from helpers import *
import json
MOD="f02.m05"
INT="Responda primeiro às questões objetivas. Na questão discursiva, escreva sem consultar os pontos esperados; eles aparecem depois do envio, com a rubrica, para a sua autoavaliação."
# ---------- u01
uid=MOD+".u01"
u01=U(MOD,1,"Mênon: o paradoxo da investigação e a anamnese",2,
["Reconstruir o paradoxo de Mênon (80d–e) e a resposta de Sócrates pela anamnese (81a–86c).",
 "Interpretar o exame do escravo sobre a duplicação do quadrado (82b–85b).",
 "Distinguir o que Sócrates afirma com segurança do que apresenta como relato ou esperança (86b–c)."],
r"""
### A pergunta de Mênon

O *Mênon* começa de modo abrupto: Mênon pergunta se a virtude (aretḗ) pode ser ensinada, se vem da prática ou da natureza (70a). Sócrates responde que não pode saber como a virtude é sem saber **o que ela é** (71b). Mênon oferece uma lista (a virtude do homem, da mulher, da criança, do escravo) e ouve que pediram uma virtude e ele trouxe um enxame (72a). As definições seguintes (capacidade de governar; desejar coisas belas e ser capaz de obtê-las) também são refutadas.

### O torpedo e o paradoxo

Irritado, Mênon compara Sócrates à raia-torpedo, que entorpece quem a toca (80a–b). E propõe um paradoxo (80d): como você vai procurar o que não conhece de modo algum? E, se o encontrar, como saberá que é isso? Sócrates reformula o argumento como um dilema (80e): não se pode investigar o que se sabe, porque não há necessidade; nem o que não se sabe, porque não se sabe o que procurar.

### A anamnese

Sócrates responde com o que diz ter ouvido de sacerdotes e sacerdotisas e de poetas como Píndaro (81a–b): a alma é imortal, nasceu muitas vezes e já viu todas as coisas; por isso, o que chamamos **aprender** é **recordar** (anámnēsis, 81d).

### O escravo e o quadrado

Para mostrar isso, Sócrates interroga um jovem escravo de Mênon que nunca estudou geometria (82b–85b). Dado um quadrado de lado 2 (área 4), qual é o lado do quadrado de área 8? O jovem diz primeiro que é o dobro do lado (mas isso dá área 16), depois que é 3 (área 9). Chega à perplexidade (aporía), e Sócrates observa que entorpecê-lo não lhe fez mal: agora ele sabe que não sabe e desejará procurar (84a–c). Por fim, guiado por perguntas, o jovem reconhece que o quadrado construído sobre a **diagonal** do quadrado original tem a área procurada. Sócrates conclui que as opiniões verdadeiras estavam nele e foram despertadas como num sonho; interrogado muitas vezes, ele chegaria ao conhecimento (85c–d).

### O que Sócrates garante

Sócrates diz que não sustentaria com segurança todos os pontos do relato, mas lutaria pela tese de que seremos melhores se acreditarmos que é preciso procurar o que não sabemos (86b–c). Se as perguntas de Sócrates «ensinam» ao escravo, apesar da insistência em que não, é uma objeção antiga e discutida.
""",
[("arete","Aretḗ (virtude, excelência)","Excelência própria de algo ou de alguém; no *Mênon*, objeto da pergunta pelo que é."),
 ("paradoxo-menon","Paradoxo de Mênon","Dilema segundo o qual não se pode investigar nem o que se sabe nem o que não se sabe (80d–e)."),
 ("anamnese","Anámnēsis (recordação)","Tese de que aprender é recordar o que a alma já conhecia (81d)."),
 ("aporia","Aporía","Perplexidade de quem descobre que não sabe; no *Mênon*, etapa útil da investigação (84a–c).")],
r"""
- Uma conta para acompanhar o diálogo: o quadrado original tem área 4; dobrar o lado dá 16; lado 3 dá 9; o quadrado sobre a diagonal tem área 8, porque contém quatro metades de quadrados de área 4.
- O paradoxo em situações comuns: alguém procura uma palavra «na ponta da língua». Não a sabe, mas reconhece-a quando aparece. O exemplo ajuda a pensar se há graus entre saber e não saber.
""",
["O paradoxo de Mênon é um sofisma ou aponta um problema real sobre o conhecimento?",
 "As perguntas de Sócrates ao escravo são neutras?",
 "Por que a perplexidade seria um ganho?"],
[("ref.platao.menon.70-86","REQUIRED","INTERMEDIARIA"),("ref.platao.apologia.integral","COMPLEMENTARY","INTRODUTORIA")],
[("O que Mênon pergunta no início do diálogo?","Se a virtude pode ser ensinada, vem da prática ou da natureza."),
 ("Como Sócrates formula o dilema da investigação?","Não se investiga o que se sabe (não há necessidade) nem o que não se sabe (não se sabe o que procurar)."),
 ("O que é a anamnese?","A tese de que aprender é recordar o que a alma já viu."),
 ("Sobre que linha se constrói o quadrado de área dobrada?","Sobre a diagonal do quadrado original.")],
[T(uid,1,"READING","Ler o Mênon, 70a–86c","Leitura do diálogo até o fim do exame do escravo.","Conhecer o texto na fonte.",
 "- Leia 70a–86c numa tradução com a paginação de Stephanus.\n- No caderno, faça um resumo de leitura com as definições de virtude, o paradoxo, a anamnese e as etapas do exame do escravo.",
 120,["ref.platao.menon.70-86"],"Resumo de leitura registrado.","Conhecimento do diálogo.",["c03","c01"],RS("READING_SUMMARY")),
 T(uid,2,"INTERPRETATION","Acompanhar o exame do escravo","Interpretação de 82b–85b.","Ler com cuidado a demonstração e o papel das perguntas.",
 "- Desenhe as figuras do exame e anote, para cada etapa, a resposta do jovem e a pergunta de Sócrates que a provoca.\n- Avalie em meia página se alguma pergunta já contém a resposta.\n- Registre no caderno como nota.",
 60,["ref.platao.menon.70-86"],"Interpretação registrada.","Interpretação fundamentada da demonstração.",["c03","c04"],RS("NOTE"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,3,"LOGIC_EXERCISE","Reconstruir o paradoxo e a resposta","Reconstrução do dilema de 80e e da resposta pela anamnese.","Analisar um argumento clássico sobre o conhecimento.",
 "- Reconstrua o dilema em forma padrão.\n- Indique qual premissa a anamnese rejeita (há um terceiro estado entre saber e não saber?).\n- Registre no caderno como argumento.",
 60,["ref.platao.menon.70-86"],"Argumento reconstruído.","Análise do paradoxo.",["c05","c04"],RS("ARGUMENT"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação mista com construção de argumento.","Verificar a compreensão e a argumentação.","- Faça a avaliação depois das atividades.",60,[],"Avaliação da unidade enviada.","Evidência de argumentação.",["c05","c03"],{"assessmentId":"asmt."+uid},pre(uid,3,"A avaliação pressupõe a reconstrução."))])
a01=A(uid,"Avaliação — Mênon",[
 SC(uid,1,"Sócrates recusa a lista de virtudes de Mênon porque:",["A lista é curta demais","Pediu-se o que a virtude é, e Mênon trouxe um «enxame» de casos","Mênon esqueceu a virtude dos escravos","A virtude não existe"],"b","72a.",["c03"],("INTERPRETATION",)),
 SC(uid,2,"No exame do escravo, a primeira resposta para o lado do quadrado de área 8 é:",["A diagonal","O dobro do lado","Três","A metade do lado"],"b","O dobro do lado dá área 16.",["c03"],("KNOWLEDGE",)),
 TF(uid,3,"Sócrates diz que sustentaria com segurança todos os detalhes do relato sobre a alma.",False,"Ele só lutaria pela tese de que é preciso procurar (86b–c).",["c03"],("INTERPRETATION",)),
 SC(uid,4,"A anamnese responde ao paradoxo porque:",["Prova que nada pode ser conhecido","Admite um estado em que se tem o conhecimento sem se dar conta dele, o que torna a busca possível","Mostra que Mênon é desonesto","Elimina a necessidade de perguntas"],"b","Rejeita a disjunção exaustiva entre saber e não saber.",["c05","c04"],("ARGUMENTATION",)),
 DQ(uid,5,"ARGUMENT_CONSTRUCTION","O paradoxo de Mênon (80d–e) mostra que a investigação é impossível? Construa um argumento para a sua resposta, com premissas explícitas. Você pode aceitar, rejeitar ou reformular a solução de Sócrates; apresente a objeção mais forte à sua posição e responda a ela.",
  ["Reconstrui corretamente o dilema de 80e.","Identifica a premissa atacada (ou defendida) e justifica a escolha.","Considera a anamnese com fidelidade ao texto, mesmo que a rejeite.","Apresenta a objeção mais forte e responde a ela."],
  "rub.argumento","Qualquer posição pode obter o nível máximo; avalia-se o raciocínio.",["c05","c13","c03"],("ARGUMENTATION","CRITICAL_ANALYSIS"))],rubric="rub.argumento",instr=INT)
# ---------- u02
uid=MOD+".u02"
u02=U(MOD,2,"Fédon: recordação, afinidade e a alma",2,
["Reconstruir o argumento da recordação (72e–77a) a partir do exemplo do Igual.",
 "Reconstruir o argumento da afinidade (78b–84b) e avaliar a sua força.",
 "Relacionar a teoria das Formas à tese sobre a alma e situar as objeções de Símias e Cebes."],
r"""
### O cenário

O *Fédon* narra a última conversa de Sócrates antes de beber o veneno. Diante dos amigos, ele defende que o filósofo não deve temer a morte e oferece argumentos para a imortalidade da alma. É um diálogo do período médio, e é discutido quanto das teses pertence a Sócrates e quanto a Platão.

### A recordação e o Igual

Cebes lembra a tese de que aprender é recordar (72e–73a). Sócrates a desenvolve: quem vê a lira do amado lembra-se do amado (73d). Vemos paus e pedras **iguais**, mas eles às vezes parecem iguais a um e não a outro; já **o Igual mesmo** nunca parece desigual (74b–c). Logo, o Igual mesmo não é idêntico às coisas iguais, e os iguais sensíveis «ficam aquém» dele (74d–75a). Para julgar que ficam aquém, precisamos já conhecer o Igual; como usamos os sentidos desde o nascimento, esse conhecimento foi adquirido antes. Se existem o Belo, o Bom e as outras Formas, a alma existiu antes de nascer (76d–e). Símias e Cebes observam que isso prova a preexistência, não a sobrevivência depois da morte (77b–c).

### A afinidade

O argumento seguinte (78b–80b) distingue dois tipos de coisas. O composto pode dissolver-se; o não composto, se existe, permanece. As Formas são sempre as mesmas e invisíveis; as coisas sensíveis mudam e são visíveis. O corpo se parece mais com o visível e mutável; a alma, com o invisível e imutável. Quando usa o corpo, a alma é arrastada para o que muda; quando investiga por si mesma, vai para o puro e o eterno (79c–d). A natureza manda que a alma governe e o corpo sirva, e governar é próprio do divino (80a). Por isso a filosofia bem praticada é um **exercício de morrer** (80e–81a): separar quanto possível a alma do corpo. O texto fala do corpo como prisão e diz que cada prazer e cada dor **pregam** a alma ao corpo (83d).

### Uma prova provável

O argumento da afinidade conclui que a alma é «semelhante» ao imutável, o que não equivale a provar que é imortal. Logo depois (85e–88b), Símias objeta que a alma poderia ser como a afinação de uma lira, que se desfaz com o instrumento, e Cebes, que ela poderia durar mais que muitos corpos e ainda assim perecer, como um tecelão que gastou muitos mantos. O próprio diálogo, portanto, mostra que os argumentos estão sujeitos a objeção.
""",
[("forma","Forma (eîdos, idéa)","Aquilo que algo é em si mesmo, invisível e imutável, como o Igual mesmo ou o Belo mesmo."),
 ("igual-mesmo","O Igual mesmo","Forma que as coisas iguais sensíveis imitam e da qual «ficam aquém» (*Fédon* 74d–75a)."),
 ("afinidade","Argumento da afinidade","Argumento de que a alma se parece com o invisível e imutável (*Fédon* 78b–80b)."),
 ("exercicio-morrer","Exercício de morrer","Imagem da filosofia como separação da alma em relação ao corpo (*Fédon* 80e–81a).")],
r"""
- Dois traços desenhados com régua «iguais» nunca são exatamente iguais, mas sabemos o que seria a igualdade exata. O exemplo moderno ajuda a ver a intuição do argumento, sem substituir o texto.
- A objeção de Símias reaparece em debates atuais: uma propriedade que depende da organização do corpo pode deixar de existir quando ele se desfaz.
""",
["O argumento da recordação depende de que premissa sobre a percepção?",
 "Semelhança com o imutável basta para concluir imortalidade?",
 "Que imagem do corpo o *Fédon* propõe? Ela é compatível com outros textos de Platão?"],
[("ref.platao.fedon.72-84","REQUIRED","INTERMEDIARIA"),("ref.platao.fedon.85-88","REQUIRED","INTERMEDIARIA"),("ref.platao.fedon.96-99","COMPLEMENTARY","INTERMEDIARIA"),("ref.platao.menon.70-86","COMPLEMENTARY","INTERMEDIARIA")],
[("Que exemplo sustenta o argumento da recordação?","As coisas iguais sensíveis e o Igual mesmo."),
 ("O que Símias e Cebes dizem que o argumento da recordação prova?","A preexistência da alma, não a sobrevivência à morte."),
 ("Com que se parece a alma, no argumento da afinidade?","Com o invisível, imutável e divino."),
 ("Qual é a objeção de Símias?","A alma poderia ser como a afinação de uma lira, que se desfaz com o instrumento.")],
[T(uid,1,"READING","Ler o Fédon, 72e–84b","Leitura dos argumentos da recordação e da afinidade.","Conhecer o texto na fonte.",
 "- Leia 72e–84b, e de modo corrido 85e–88b (objeções de Símias e Cebes).\n- No caderno, faça um resumo de leitura com os passos dos dois argumentos.",
 120,["ref.platao.fedon.72-84","ref.platao.fedon.85-88"],"Resumo de leitura registrado.","Conhecimento do diálogo.",["c03","c01"],RS("READING_SUMMARY")),
 T(uid,2,"CONCEPT_STUDY","Estudar a noção de Forma no Fédon","Estudo do Igual mesmo e das coisas iguais.","Compreender a distinção entre Forma e sensível.",
 "- Defina com as suas palavras Forma, participação e «ficar aquém», citando 74a–75b.\n- Compare com o uso da anamnese no *Mênon*.\n- Registre no caderno como nota.",
 45,["ref.platao.fedon.72-84","ref.platao.menon.70-86"],"Estudo registrado.","Domínio do conceito.",["c04","c03"],RS("NOTE"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,3,"LOGIC_EXERCISE","Reconstruir e avaliar o argumento da afinidade","Reconstrução de 78b–80b.","Avaliar a força de um argumento por analogia.",
 "- Reconstrua o argumento em forma padrão.\n- Diga se a conclusão é dedutiva ou provável e use a objeção de Símias ou de Cebes para testá-lo.\n- Registre no caderno como argumento.",
 60,["ref.platao.fedon.72-84","ref.platao.fedon.85-88"],"Argumento reconstruído e avaliado.","Avaliação de argumento.",["c05","c13"],RS("ARGUMENT"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,4,"REFLECTION","Refletir sobre a filosofia como exercício de morrer","Reflexão sobre 80e–84b.","Relacionar uma tese do texto com a própria compreensão da filosofia.",
 "- Escreva meia página sobre o que significa, no texto, praticar a filosofia como separação da alma em relação ao corpo, e se essa imagem convence você.\n- Registre no caderno como reflexão.",
 35,["ref.platao.fedon.72-84"],"Reflexão registrada.","Reflexão fundamentada.",["c15","c03"],RS("REFLECTION"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,5,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação objetiva.","Verificar a compreensão dos argumentos.","- Faça a avaliação depois das atividades.",30,[],"Avaliação da unidade enviada.","Evidência de compreensão.",["c03"],{"assessmentId":"asmt."+uid},pre(uid,3,"A avaliação pressupõe a reconstrução."))])
a02=A(uid,"Avaliação — Fédon",[
 SC(uid,1,"No argumento da recordação, os paus e pedras iguais:",["São idênticos ao Igual mesmo","Às vezes parecem iguais a um e não a outro, ao contrário do Igual mesmo","Nunca parecem iguais","São Formas"],"b","74b–c.",["c03"],("INTERPRETATION",)),
 TF(uid,2,"Símias e Cebes aceitam que o argumento da recordação prova a sobrevivência da alma depois da morte.",False,"Dizem que prova a preexistência, não a sobrevivência (77b–c).",["c03"],("INTERPRETATION",)),
 SC(uid,3,"A conclusão do argumento da afinidade é que a alma:",["É composta","É mais semelhante ao invisível e imutável","É idêntica ao corpo","É uma afinação"],"b","78b–80b.",["c03","c05"],("ARGUMENTATION",)),
 SC(uid,4,"A objeção de Cebes usa a imagem:",["Da lira e da afinação","Do tecelão que gastou muitos mantos","Do coxo e do cego","Da caverna"],"b","87b–88b.",["c03"],("KNOWLEDGE",)),
 SC(uid,5,"Do ponto de vista lógico, o argumento da afinidade é mais bem descrito como:",["Uma dedução válida a partir de premissas indiscutíveis","Um argumento por semelhança que torna a conclusão provável, mas não a garante","Uma falácia de ataque pessoal","Uma definição"],"b","A semelhança não equivale a identidade de natureza.",["c05"],("CRITICAL_ANALYSIS",))],kind="OBJECTIVE",instr=OBJ)
# ---------- u03
uid=MOD+".u03"
u03=U(MOD,3,"Banquete: Diotima e a ascensão ao Belo",2,
["Interpretar a lição de Diotima sobre Eros como intermediário (201d–204c).",
 "Explicar a tese de que o amor é desejo de possuir o bem para sempre e de gerar no belo (206a–209e).",
 "Interpretar a «escada» do amor e a descrição do Belo mesmo (210a–212a)."],
r"""
### O discurso de Sócrates

No *Banquete*, cada conviva faz um elogio a Eros. Sócrates diz que só repetirá o que aprendeu de **Diotima**, mulher de Mantineia, que teria adiado uma peste em Atenas por dez anos (201d). Se Diotima existiu ou é uma criação de Platão é discutido; a maioria dos intérpretes a trata como personagem literária, mas a questão permanece aberta.

### Eros intermediário

Diotima mostra que Eros não é belo nem bom, porque deseja o belo e o bom, e só se deseja o que falta; mas também não é feio nem mau. Assim como a opinião correta está entre o saber e a ignorância (202a), Eros está entre o mortal e o imortal: é um grande **dáimōn**, que faz a mediação entre deuses e humanos (202d–203a). Filho de Póros (Recurso) e Pênia (Pobreza), é carente e engenhoso ao mesmo tempo (203b–e). Por isso Eros é **filósofo**: está entre a sabedoria e a ignorância (204a–b).

### Gerar no belo

O amor é desejo de que o bem seja **nosso para sempre** (206a). Como os mortais não duram, buscam a imortalidade gerando **no belo**, segundo o corpo e segundo a alma (206b–e). Uns geram filhos; outros, que estão grávidos na alma, geram sabedoria e virtude: poemas como os de Homero e Hesíodo, leis como as de Licurgo e de Sólon (209a–e).

### A escada

Nos «mistérios superiores» (210a–212a), Diotima descreve uma ascensão: amar um corpo belo; perceber que a beleza de todos os corpos é uma só; valorizar mais a beleza das almas; depois a das práticas e leis, a dos conhecimentos, até contemplar o «vasto mar do belo». Por fim, de repente, avista-se o **Belo mesmo** (210e), que sempre é, não nasce nem perece, não cresce nem diminui, não é belo sob um aspecto e feio sob outro (211a), mas é «ele mesmo, por si mesmo, consigo mesmo» (211b). Quem chega a contemplá-lo gera não imagens de virtude, mas virtude verdadeira (212a).

### Leituras

Discute-se se a escada exige abandonar os amores anteriores ou se os integra, e qual o lugar do amor por pessoas singulares nessa ascensão. Há leituras que veem na escada um modelo de educação; outras, uma desvalorização do indivíduo amado.
""",
[("eros","Eros","No *Banquete*, desejo do belo e do bom; para Diotima, um dáimōn intermediário."),
 ("daimon","Dáimōn","Ser intermediário entre deuses e humanos (*Banquete* 202d–203a)."),
 ("gerar-belo","Gerar no belo","Forma pela qual os mortais buscam a imortalidade, no corpo e na alma (206b–209e)."),
 ("belo-mesmo","O Belo mesmo","Forma do belo, eterna e não relativa, que culmina a escada do amor (210e–211b).")],
r"""
- «Só se deseja o que falta»: quem diz desejar a saúde que já tem, segundo Sócrates (200b–e, logo antes de Diotima), deseja continuar a tê-la no futuro. O exemplo prepara a tese de 206a.
- A escada vai do particular ao geral: da beleza de um rosto à de uma lei justa e à de uma demonstração matemática.
""",
["Por que Eros seria filósofo?",
 "A ascensão ao Belo desvaloriza o amor por pessoas singulares?",
 "Que sentido tem dizer que leis e poemas são «filhos»?"],
[("ref.platao.banquete.201-212","REQUIRED","INTERMEDIARIA"),("ref.platao.fedon.72-84","COMPLEMENTARY","INTERMEDIARIA")],
[("Quem é Diotima, segundo o Banquete?","Uma mulher de Mantineia que teria ensinado a Sócrates sobre Eros."),
 ("Por que Eros é intermediário?","Porque deseja o belo e o bom que lhe faltam; está entre mortal e imortal, entre sabedoria e ignorância."),
 ("O que é o amor, segundo 206a?","Desejo de que o bem seja nosso para sempre."),
 ("Como é descrito o Belo mesmo?","Eterno, sem nascer nem perecer, não relativo, «ele mesmo, por si mesmo».")],
[T(uid,1,"READING","Ler o Banquete, 201d–212c","Leitura da lição de Diotima.","Conhecer o texto na fonte.",
 "- Leia 201d–212c.\n- No caderno, faça um resumo de leitura com as teses sobre Eros, a geração no belo e os degraus da escada.",
 90,["ref.platao.banquete.201-212"],"Resumo de leitura registrado.","Conhecimento do texto.",["c03","c01"],RS("READING_SUMMARY")),
 T(uid,2,"INTERPRETATION","Interpretar a escada do amor","Interpretação de 210a–212a.","Ler com cuidado a ascensão e as suas etapas.",
 "- Liste os degraus da escada com os localizadores e explique a passagem de um para o outro.\n- Diga em meia página se, a seu ver, o texto integra ou abandona os amores anteriores, indicando o que é interpretação sua.\n- Registre no caderno como nota.",
 60,["ref.platao.banquete.201-212"],"Interpretação registrada.","Interpretação fundamentada.",["c03","c04"],RS("NOTE"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,3,"COMPARISON","Comparar o Banquete e o Fédon","Comparação entre duas vias para as Formas.","Comparar textos do mesmo autor.",
 "- Compare o papel do corpo e do desejo no *Fédon* (79c–84b) e no *Banquete* (210a–212a): o que cada texto pede que se faça com eles para chegar às Formas?\n- Registre no caderno como comparação.",
 50,["ref.platao.banquete.201-212","ref.platao.fedon.72-84"],"Comparação registrada.","Comparação entre diálogos.",["c07","c03"],RS("COMPARISON"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação mista com interpretação de texto.","Verificar a interpretação.","- Faça a avaliação depois das atividades.",60,[],"Avaliação da unidade enviada.","Evidência de interpretação.",["c03","c04"],{"assessmentId":"asmt."+uid},pre(uid,2,"A avaliação pressupõe a interpretação."))])
a03=A(uid,"Avaliação — Banquete",[
 SC(uid,1,"Diotima argumenta que Eros não é belo porque:",["É filho de deuses feios","Deseja o belo, e só se deseja o que falta","É mortal","Foi derrotado por Afrodite"],"b","Premissa herdada de 200a–e.",["c03","c05"],("ARGUMENTATION",)),
 SC(uid,2,"Sobre a existência histórica de Diotima, é correto dizer que:",["Está comprovada por inscrições","É discutida; muitos a tratam como personagem literária","Foi negada pelo próprio Platão","Era uma sofista conhecida"],"b","Questão em aberto.",["c01"],("KNOWLEDGE",)),
 TF(uid,3,"Para Diotima, os mortais buscam a imortalidade gerando no belo, segundo o corpo e segundo a alma.",True,"206b–209e.",["c03"],("KNOWLEDGE",)),
 {**SC(uid,4,"Ordene os degraus da escada do amor.",[],"a","",["c03"]),"type":"ORDERING",
  "options":[{"id":"o1","text":"Um corpo belo"},{"id":"o2","text":"A beleza de todos os corpos"},{"id":"o3","text":"A beleza das almas"},{"id":"o4","text":"A beleza das práticas e das leis"},{"id":"o5","text":"A beleza dos conhecimentos"},{"id":"o6","text":"O Belo mesmo"}],
  "answerKey":["o1","o2","o3","o4","o5","o6"],"explanationMarkdown":"210a–211b.","dimensions":["INTERPRETATION"]},
 DQ(uid,5,"TEXT_INTERPRETATION","Interprete a descrição do Belo mesmo em *Banquete* 210e–211b: que características o distinguem das coisas belas, e por que Diotima insiste em que ele não é belo «sob um aspecto e feio sob outro»? Use os localizadores.",
  ["Apresenta as características do Belo mesmo (eterno, não relativo, por si mesmo).","Contrasta com as coisas belas, belas sob um aspecto ou para alguém.","Relaciona a passagem à teoria das Formas (por exemplo, o Igual do *Fédon*).","Usa localizadores e marca o que é interpretação."],
  "rub.interpretacao","Avalia-se a leitura do texto, não a adesão à teoria das Formas.",["c03","c04"],("INTERPRETATION","CRITICAL_ANALYSIS"))],rubric="rub.interpretacao",instr=INT)
# ---------- u04
uid=MOD+".u04"
u04=U(MOD,4,"República IV: as três partes da alma",2,
["Reconstruir o argumento da divisão da alma a partir do princípio dos opostos (436b).",
 "Interpretar os exemplos do sedento que não bebe, de Leôncio e de Ulisses (439c–441c).",
 "Explicar a analogia entre a cidade e a alma."],
r"""
### Da cidade à alma

Na *República*, Sócrates procura a justiça primeiro na cidade, onde estaria «em letras maiores» (imagem introduzida em II 368c–369a e retomada em 434d–435a), e depois na alma. A cidade justa tem três grupos: governantes, auxiliares (guardiões) e produtores. A pergunta é se a alma também tem três partes.

### O princípio dos opostos

O argumento parte de um princípio (436b): a mesma coisa não fará nem sofrerá opostos na mesma parte de si, em relação à mesma coisa, ao mesmo tempo. Sócrates examina contraexemplos aparentes (o pião que gira parado) e os afasta, distinguindo aspectos (436c–e).

### Três exemplos

1. **O sedento que não bebe** (439c–d). A sede, como tal, é desejo de bebida. Mas há quem tenha sede e se recuse a beber. Há nele algo que manda beber e algo que proíbe. Pelo princípio, são partes distintas: a **parte racional** (logistikón), que calcula, e a **parte apetitiva** (epithymētikón).
2. **Leôncio** (439e–440a). Subindo do Pireu, Leôncio vê cadáveres junto ao carrasco; deseja olhar e ao mesmo tempo se indigna. Por fim corre até eles: «Olhem, desgraçados, saciem-se do belo espetáculo!». A raiva contra o próprio desejo mostra uma terceira parte, a **irascível** (thymoeidés), distinta do apetite.
3. **Ulisses** (441b). As crianças têm ímpeto desde que nascem, mas algumas nunca chegam à razão. E Homero mostra Ulisses que «bateu no peito e repreendeu o coração» (*Odisseia* XX 17): a razão repreende o ímpeto. Logo, a parte irascível também é distinta da racional.

Sócrates conclui que as mesmas três partes estão na cidade e na alma (441c). Na sequência (441d–444a), define a justiça na alma como cada parte fazendo o que lhe cabe, sob o governo da razão.

### Questões abertas

Discute-se se as «partes» são entidades separadas, funções ou tipos de motivação, e se a analogia entre cidade e alma é um argumento ou um recurso de exposição.
""",
[("principio-opostos","Princípio dos opostos","A mesma coisa não faz nem sofre opostos na mesma parte, em relação à mesma coisa, ao mesmo tempo (*República* 436b)."),
 ("logistikon","Parte racional (logistikón)","A parte da alma que calcula e deve governar."),
 ("thymoeides","Parte irascível (thymoeidés)","A parte do ímpeto, da honra e da indignação; aliada natural da razão."),
 ("epithymetikon","Parte apetitiva (epithymētikón)","A parte dos desejos de comida, bebida e outros prazeres.")],
r"""
- Alguém com sede diante de um copo de água que sabe estar contaminada: deseja beber e se recusa. O exemplo moderno tem a mesma estrutura do de 439c.
- Indignação consigo mesmo depois de ceder a uma vontade que se reprova: a experiência que o caso de Leôncio descreve.
""",
["O princípio dos opostos é verdadeiro? Há contraexemplos melhores que o pião?",
 "A indignação de Leôncio mostra uma terceira parte ou um conflito entre dois desejos?",
 "A analogia entre cidade e alma é um argumento?"],
[("ref.platao.republica.4","REQUIRED","INTERMEDIARIA"),("ref.platao.republica.4-441-444","COMPLEMENTARY","INTERMEDIARIA"),("ref.platao.republica.1","COMPLEMENTARY","INTERMEDIARIA")],
[("O que diz o princípio dos opostos?","A mesma coisa não faz nem sofre opostos na mesma parte, em relação à mesma coisa, ao mesmo tempo."),
 ("Que partes o caso do sedento que não bebe distingue?","A racional e a apetitiva."),
 ("Que parte o caso de Leôncio revela?","A irascível (thymoeidés), distinta do apetite."),
 ("Que verso de Homero distingue razão e ímpeto?","Ulisses «bateu no peito e repreendeu o coração» (*Odisseia* XX 17).")],
[T(uid,1,"READING","Ler a República IV, 434d–441c","Leitura do argumento das três partes.","Conhecer o texto na fonte.",
 "- Leia 434d–441c e, de modo corrido, 441d–444a.\n- No caderno, faça um resumo de leitura com o princípio e os três exemplos.",
 90,["ref.platao.republica.4","ref.platao.republica.4-441-444"],"Resumo de leitura registrado.","Conhecimento do texto.",["c03","c01"],RS("READING_SUMMARY")),
 T(uid,2,"LOGIC_EXERCISE","Reconstruir o argumento da divisão","Reconstrução a partir do princípio dos opostos.","Analisar a estrutura do argumento.",
 "- Reconstrua em forma padrão o argumento que separa razão e apetite (436b, 439c–d).\n- Indique a premissa mais vulnerável e uma objeção a ela.\n- Registre no caderno como argumento.",
 60,["ref.platao.republica.4"],"Argumento reconstruído.","Análise de argumento.",["c05","c13"],RS("ARGUMENT"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,3,"INTERPRETATION","Interpretar o caso de Leôncio","Interpretação de 439e–440a.","Ler com cuidado um exemplo decisivo.",
 "- Explique em meia página por que Sócrates usa Leôncio para separar o ímpeto do apetite, e não da razão.\n- Registre no caderno como nota.",
 45,["ref.platao.republica.4"],"Interpretação registrada.","Interpretação fundamentada.",["c03","c04"],RS("NOTE"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,4,"REFLECTION","Refletir sobre conflitos internos","Reflexão a partir da divisão da alma.","Testar a teoria com a própria experiência.",
 "- Descreva um conflito interno (sem dados pessoais sensíveis) e diga se a divisão em três partes o descreve bem ou se outra descrição seria melhor.\n- Registre no caderno como reflexão.",
 35,["ref.platao.republica.4"],"Reflexão registrada.","Reflexão fundamentada.",["c15","c04"],RS("REFLECTION"),pre(uid,2,"Pressupõe a reconstrução.")),
 T(uid,5,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação objetiva.","Verificar a compreensão do argumento.","- Faça a avaliação depois das atividades.",30,[],"Avaliação da unidade enviada.","Evidência de compreensão.",["c03"],{"assessmentId":"asmt."+uid},pre(uid,2,"A avaliação pressupõe a reconstrução."))])
a04=A(uid,"Avaliação — República IV",[
 {**SC(uid,1,"Associe cada exemplo à distinção que ele estabelece.",[],"a","",["c03"]),"type":"MATCHING",
  "options":[{"id":"e1","text":"O sedento que não bebe"},{"id":"e2","text":"Leôncio e os cadáveres"},{"id":"e3","text":"Ulisses repreende o coração"},{"id":"d1","text":"Razão × apetite"},{"id":"d2","text":"Ímpeto × apetite"},{"id":"d3","text":"Razão × ímpeto"}],
  "answerKey":{"e1":"d1","e2":"d2","e3":"d3"},"explanationMarkdown":"439c–441c.","dimensions":["INTERPRETATION"]},
 SC(uid,2,"O princípio de 436b afirma que:",["Tudo contém opostos","A mesma coisa não faz nem sofre opostos na mesma parte, em relação à mesma coisa, ao mesmo tempo","Os opostos se geram um do outro","A alma é simples"],"b","Premissa central do argumento.",["c03","c05"],("ARGUMENTATION",)),
 TF(uid,3,"Para Sócrates, a parte irascível é aliada natural da parte apetitiva contra a razão.",False,"O ímpeto se alia à razão (440b).",["c03"],("INTERPRETATION",)),
 SC(uid,4,"A justiça na cidade e na alma é definida, na sequência do livro IV, como:",["Dar a cada um o que lhe é devido","Cada parte fazer o que lhe cabe","A vantagem do mais forte","Obedecer às leis"],"b","441d–444a.",["c04"],("KNOWLEDGE",)),
 SC(uid,5,"Uma objeção à divisão da alma afirma que o caso de Leôncio pode ser descrito como conflito entre dois desejos da mesma parte. Essa objeção ataca:",["O princípio dos opostos","A interpretação do caso como prova de uma terceira parte","A existência da cidade justa","A tradução de Homero"],"b","Discute-se se o exemplo basta.",["c13","c05"],("CRITICAL_ANALYSIS",))],kind="OBJECTIVE",instr=OBJ)
# ---------- u05
uid=MOD+".u05"
u05=U(MOD,5,"República VI–VII: o Sol, a Linha e a Caverna",2,
["Interpretar a analogia do Sol e a tese do Bem «além do ser» (506d–509b).",
 "Explicar as quatro seções da Linha dividida e os estados correspondentes (509d–511e).",
 "Interpretar a alegoria da Caverna e a concepção de educação que dela decorre (514a–518b)."],
r"""
### O Bem e o Sol

Pressionado a dizer o que é o Bem, Sócrates recusa e oferece só «o filho do Bem» (506d–e). O **Sol** é para o visível o que o **Bem** é para o inteligível: a vista precisa de luz, e o sol é a causa da luz, da visibilidade e também da geração e do crescimento das coisas. Assim, o Bem dá às coisas conhecidas a verdade e à alma o poder de conhecer; e as coisas conhecidas recebem dele o ser, embora o Bem não seja ser, mas esteja **além do ser** em dignidade e poder (509b). O sentido dessa última frase é um dos mais discutidos de Platão.

### A Linha

Sócrates propõe uma linha dividida em duas seções desiguais, cada uma de novo dividida na mesma proporção (509d–511e):

1. **Visível, seção inferior**: imagens (sombras, reflexos). Estado: imaginação (eikasía).
2. **Visível, seção superior**: animais, plantas, artefatos. Estado: crença (pístis).
3. **Inteligível, seção inferior**: objetos matemáticos, tratados a partir de hipóteses e com figuras visíveis. Estado: pensamento (diánoia).
4. **Inteligível, seção superior**: as Formas, até o princípio não hipotético. Estado: inteligência (nóēsis), pela dialética.

### A Caverna

No início do livro VII (514a–517a), Sócrates descreve prisioneiros acorrentados desde a infância, que só veem sombras projetadas na parede por objetos carregados diante de um fogo, atrás de um muro. Um deles é solto, forçado a se voltar, ofuscado pelo fogo, arrastado para fora; vê primeiro sombras e reflexos na água, depois as coisas, o céu à noite e por fim o sol. Se voltar à caverna, os olhos, acostumados à luz, não enxergarão nas sombras; os outros rirão dele e, se ele tentasse soltá-los, poderiam matá-lo (517a), alusão que muitos leitores relacionam à morte de Sócrates.

### Educação como conversão

Sócrates relaciona a imagem com a Linha e o Sol (517b–c) e conclui que a educação não é pôr a vista em olhos cegos; é **voltar** a alma inteira, do que muda para o que é (518b–d). A correspondência exata entre as etapas da Caverna e as seções da Linha é discutida.
""",
[("bem","O Bem","Na *República*, princípio que dá verdade e ser ao inteligível e está «além do ser» (509b)."),
 ("linha","Linha dividida","Esquema de quatro seções de objetos e estados da alma (509d–511e)."),
 ("dialetica","Dialética","Método que sobe das hipóteses ao princípio não hipotético, usando só Formas (511b–c)."),
 ("caverna","Alegoria da Caverna","Imagem da condição humana e da educação como libertação e conversão (514a–518b)."),
 ("periagoge","Conversão (periagōgḗ)","Voltar a alma inteira do que muda para o que é (518c–d).")],
r"""
- A Linha aplicada à geometria: um desenho de triângulo no quadro é objeto visível; o geômetra raciocina sobre o triângulo mesmo, a partir de definições aceitas como hipóteses (diánoia).
- A Caverna costuma ser aplicada a situações modernas (propaganda, telas, opinião pública). Essas aplicações são leituras do leitor; o texto fala da educação filosófica e da relação com as Formas.
""",
["O que pode significar que o Bem está «além do ser»?",
 "Por que a matemática ocupa uma seção inferior à dialética?",
 "O retorno à caverna é um dever? O que o texto diz e o que você pensa?"],
[("ref.platao.republica.6-7","REQUIRED","AVANCADA"),("ref.platao.republica.7-518-521","REQUIRED","AVANCADA"),("ref.platao.apologia.integral","COMPLEMENTARY","INTRODUTORIA"),("ref.hadot.filosofia-antiga.integral","COMPLEMENTARY","INTERMEDIARIA")],
[("O que o Sol é para o visível, segundo a analogia?","O que o Bem é para o inteligível."),
 ("Quais são os quatro estados da Linha?","Imaginação, crença, pensamento e inteligência."),
 ("Por que o liberto que volta à caverna é ridicularizado?","Porque, acostumado à luz, não enxerga nas sombras."),
 ("O que é a educação, segundo 518b–d?","Voltar a alma inteira do que muda para o que é.")],
[T(uid,1,"READING","Ler a República, 506d–518b","Leitura do Sol, da Linha e da Caverna.","Conhecer o texto na fonte.",
 "- Leia 506d–518b e, de modo corrido, 518b–521b.\n- No caderno, faça um resumo de leitura com as três imagens e o que cada uma ilustra.",
 150,["ref.platao.republica.6-7","ref.platao.republica.7-518-521"],"Resumo de leitura registrado.","Conhecimento do texto.",["c03","c01"],RS("READING_SUMMARY")),
 T(uid,2,"CONCEPT_STUDY","Desenhar a Linha dividida","Estudo das quatro seções.","Compreender a estrutura de objetos e estados.",
 "- Desenhe a Linha com as proporções e escreva em cada seção o objeto, o estado e um exemplo seu.\n- Explique a diferença entre diánoia e nóēsis com 510b–511d.\n- Registre no caderno como nota.",
 60,["ref.platao.republica.6-7"],"Estudo registrado.","Domínio da estrutura da Linha.",["c04","c09"],RS("NOTE"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,3,"INTERPRETATION","Relacionar a Caverna, a Linha e o Sol","Interpretação de 514a–518b.","Ler as imagens em conjunto.",
 "- Faça uma tabela que relacione as etapas da Caverna com as seções da Linha e diga onde a correspondência parece forçada.\n- Registre no caderno como nota.",
 60,["ref.platao.republica.6-7"],"Interpretação registrada.","Interpretação fundamentada.",["c03","c07"],RS("NOTE"),pre(uid,2,"Pressupõe o desenho da Linha.")),
 T(uid,4,"RESEARCH","Pesquisar a filosofia como conversão","Leitura secundária sobre educação e conversão em Platão.","Relacionar o texto a uma interpretação secundária.",
 "- Na obra de Hadot sobre a filosofia antiga, localize pelo sumário o capítulo dedicado a Platão e à Academia e resuma em meia página como ele entende a filosofia como modo de vida e conversão.\n- Compare com 518b–d e indique, com localizadores, o que é do texto e o que é do intérprete.\n- Registre no caderno como nota.",
 60,["ref.hadot.filosofia-antiga.integral","ref.platao.republica.7-518-521"],"Pesquisa registrada.","Uso crítico de fonte secundária.",["c03","c01"],RS("NOTE"),pre(uid,3,"Pressupõe a interpretação.")),
 T(uid,5,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação mista com interpretação de texto.","Verificar a interpretação.","- Faça a avaliação depois das atividades.",60,[],"Avaliação da unidade enviada.","Evidência de interpretação.",["c03","c04"],{"assessmentId":"asmt."+uid},pre(uid,3,"A avaliação pressupõe a interpretação."))])
a05=A(uid,"Avaliação — Sol, Linha e Caverna",[
 SC(uid,1,"Na analogia do Sol, o Bem dá às coisas conhecidas:",["Só a visibilidade","A verdade e o ser, embora esteja além do ser","A matéria","O movimento"],"b","508e–509b.",["c03"],("INTERPRETATION",)),
 {**SC(uid,2,"Associe cada seção da Linha ao estado da alma correspondente.",[],"a","",["c04"]),"type":"MATCHING",
  "options":[{"id":"s1","text":"Sombras e reflexos"},{"id":"s2","text":"Animais, plantas e artefatos"},{"id":"s3","text":"Objetos matemáticos a partir de hipóteses"},{"id":"s4","text":"Formas até o princípio não hipotético"},{"id":"e1","text":"Imaginação (eikasía)"},{"id":"e2","text":"Crença (pístis)"},{"id":"e3","text":"Pensamento (diánoia)"},{"id":"e4","text":"Inteligência (nóēsis)"}],
  "answerKey":{"s1":"e1","s2":"e2","s3":"e3","s4":"e4"},"explanationMarkdown":"509d–511e.","dimensions":["KNOWLEDGE"]},
 TF(uid,3,"Segundo 518b–d, educar é pôr conhecimento numa alma que não o tem, como pôr a vista em olhos cegos.",False,"Sócrates nega isso: educar é voltar a alma inteira.",["c03"],("INTERPRETATION",)),
 SC(uid,4,"A matemática fica abaixo da dialética na Linha porque:",["Lida com coisas visíveis apenas","Parte de hipóteses que não justifica e usa figuras visíveis","É falsa","Não usa raciocínio"],"b","510b–511a.",["c09","c03"],("CRITICAL_ANALYSIS",)),
 DQ(uid,5,"TEXT_INTERPRETATION","Interprete o retorno do liberto à caverna (516e–517a): o que acontece com ele, como os prisioneiros reagem e que relação a passagem estabelece entre filosofia e vida na cidade? Distinga o que o texto diz das aplicações que os leitores fazem dele.",
  ["Descreve o retorno: ofuscamento nas sombras, riso e ameaça dos prisioneiros.","Relaciona a passagem à conversão e ao estatuto do filósofo na cidade.","Menciona com cautela a possível alusão à morte de Sócrates.","Distingue o texto das aplicações e usa localizadores."],
  "rub.interpretacao","Qualquer leitura fundamentada pode obter o nível máximo.",["c03","c08"],("INTERPRETATION",))],rubric="rub.interpretacao",instr=INT)
# ---------- u06
uid=MOD+".u06"
u06=U(MOD,6,"Teeteto: conhecimento, percepção e lógos",2,
["Explicar a primeira definição de Teeteto (conhecimento é percepção) e a sua ligação com Protágoras (151d–152c).",
 "Reconstruir o «sonho» de Sócrates e a objeção das letras e da sílaba (201c–206b).",
 "Avaliar os três sentidos de lógos e o desfecho aporético (206c–210b)."],
r"""
### Primeira definição

No *Teeteto*, Sócrates se apresenta como parteiro: não gera saber, ajuda os outros a darem à luz e examina se o que nasceu é viável (148e–151d). Teeteto propõe que **conhecimento é percepção** (151e). Sócrates liga a tese à de Protágoras, para quem o homem é a medida de todas as coisas (152a): o mesmo vento é frio para um e não para outro (152b). Grande parte do diálogo examina e refuta essa definição.

### Opinião verdadeira com explicação

Depois de recusar também que conhecimento seja opinião verdadeira, Teeteto propõe que conhecimento é **opinião verdadeira acompanhada de lógos** (explicação, definição, conta) (201c–d). Sócrates conta um «sonho» (201d–202c): os elementos primeiros não têm explicação, só nome; os compostos (como sílabas feitas de letras) podem ser explicados pela combinação dos nomes. Os elementos seriam percebidos, mas não conhecidos; as sílabas, conhecidas.

### A objeção das letras

Sócrates objeta (202e–206b): ou a sílaba é a soma das letras, e então conhecê-la é conhecer as letras, que seriam incognoscíveis; ou é um todo novo, sem partes, e então será tão sem explicação quanto um elemento. Em qualquer caso, não pode ser que o composto seja cognoscível e os elementos não. A experiência de aprender a ler sugere, ao contrário, que conhecemos melhor as letras.

### Três sentidos de lógos

Por fim, examinam-se três sentidos de lógos (206c–210a):

1. Exprimir o pensamento em palavras. Todos que não são mudos o fazem; não distingue conhecimento de opinião verdadeira.
2. Enumerar os elementos. Quem diz que um carro tem rodas, eixo e caixa tem opinião verdadeira; quem enumera as cem peças (como diz Hesíodo) tem lógos. Mas alguém pode enumerar certo as letras de uma sílaba numa palavra e errar a mesma sílaba em outra: quem escreve corretamente «Te» em «Teeteto» e o erra em «Teodoro» tem opinião verdadeira com enumeração, sem conhecimento (207d–208b).
3. Indicar a marca que distingue a coisa de todas as outras. Mas, se a opinião verdadeira sobre Teeteto já precisa incluir o que o distingue, acrescentar a marca nada acrescenta; e se lógos for **conhecer** a diferença, a definição se torna circular (209a–210a).

O diálogo termina em aporia (210a–b). Sócrates diz que Teeteto ao menos sabe agora que não sabe, e sai para responder à acusação de Meleto (210d, logo depois do trecho indicado). Discute-se se a aporia é real ou se Platão pressupõe as Formas, que não aparecem nesta parte do diálogo.
""",
[("conhecimento-percepcao","Conhecimento como percepção","Primeira definição de Teeteto, ligada à tese do homem-medida de Protágoras (151e–152c)."),
 ("logos-teeteto","Lógos (explicação)","O que se acrescentaria à opinião verdadeira para torná-la conhecimento (201c–d)."),
 ("sonho-socrates","Sonho de Sócrates","Teoria de que os elementos não têm explicação e os compostos têm (201d–202c)."),
 ("maieutica","Maiêutica","Imagem de Sócrates como parteiro, que ajuda os outros a dar à luz ideias e as examina (148e–151d).")],
r"""
- O carro de Hesíodo: saber que um carro tem rodas é diferente de saber enumerar as peças. Hoje poderíamos dizer o mesmo de quem sabe que um computador tem processador e memória e de quem sabe montá-lo.
- O terceiro sentido em situações comuns: reconhecer um amigo numa multidão exige já saber o que o distingue. O que se ganha ao «acrescentar» a marca?
""",
["A objeção das letras é decisiva contra o sonho de Sócrates?",
 "Por que o terceiro sentido de lógos leva a um círculo?",
 "Um diálogo que termina em aporia fracassou?"],
[("ref.platao.teeteto.148-151","COMPLEMENTARY","INTRODUTORIA"),("ref.platao.teeteto.151-152","REQUIRED","INTERMEDIARIA"),("ref.platao.teeteto.201-210","REQUIRED","AVANCADA"),("ref.samkhyakarika.1-21","COMPLEMENTARY","INTERMEDIARIA")],
[("Qual é a primeira definição de Teeteto?","Conhecimento é percepção."),
 ("A que tese Sócrates liga essa definição?","À de Protágoras: o homem é a medida de todas as coisas."),
 ("Qual é a última definição examinada?","Opinião verdadeira acompanhada de lógos."),
 ("Por que o terceiro sentido de lógos é circular?","Porque exigiria conhecer a diferença, e é o conhecimento que se quer definir.")],
[T(uid,1,"READING","Ler o Teeteto, 148e–152c e 201c–210b","Leitura das passagens indicadas.","Conhecer o texto na fonte.",
 "- Leia 148e–152c e 201c–210b.\n- No caderno, faça um resumo de leitura com as definições, o sonho, a objeção das letras e os três sentidos de lógos.",
 120,["ref.platao.teeteto.148-151","ref.platao.teeteto.151-152","ref.platao.teeteto.201-210"],"Resumo de leitura registrado.","Conhecimento do texto.",["c03","c09"],RS("READING_SUMMARY")),
 T(uid,2,"LOGIC_EXERCISE","Reconstruir a objeção das letras e o círculo final","Reconstrução de 202e–206b e 209a–210a.","Analisar dois argumentos sobre o conhecimento.",
 "- Reconstrua em forma padrão o dilema da sílaba e o argumento do círculo do terceiro sentido de lógos.\n- Avalie a premissa mais discutível de cada um.\n- Registre no caderno como argumento.",
 60,["ref.platao.teeteto.201-210"],"Argumentos reconstruídos.","Análise de argumentos epistemológicos.",["c05","c09"],RS("ARGUMENT"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,3,"COMPARISON","Comparar o Teeteto e o Sāṃkhya sobre a percepção","Comparação entre duas tradições sobre a percepção como fonte de conhecimento.","Comparar tradições sobre um mesmo problema.",
 "- Compare o lugar da percepção no *Teeteto* (151e–152c) e na *Sāṃkhyakārikā* (estrofe 4, meios de conhecimento): o que cada texto pede para que haja conhecimento?\n- Registre no caderno como comparação.",
 45,["ref.platao.teeteto.151-152","ref.samkhyakarika.1-21"],"Comparação registrada.","Comparação entre tradições.",["c07","c09"],RS("COMPARISON"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação objetiva.","Verificar a compreensão dos argumentos.","- Faça a avaliação depois das atividades.",30,[],"Avaliação da unidade enviada.","Evidência de compreensão.",["c03","c09"],{"assessmentId":"asmt."+uid},pre(uid,2,"A avaliação pressupõe a reconstrução."))])
a06=A(uid,"Avaliação — Teeteto",[
 SC(uid,1,"Sócrates liga a definição «conhecimento é percepção» a:",["Parmênides","Protágoras e a tese do homem-medida","Heráclito apenas","Górgias"],"b","152a.",["c03","c01"],("KNOWLEDGE",)),
 SC(uid,2,"No «sonho» de Sócrates, os elementos primeiros:",["São conhecidos e explicáveis","Não têm explicação, só nome","São as Formas","São opiniões falsas"],"b","201d–202c.",["c03"],("INTERPRETATION",)),
 SC(uid,3,"A objeção das letras conclui que:",["Só os elementos são cognoscíveis","Não pode ser que o composto seja cognoscível e os elementos não","A sílaba não existe","Ler é impossível"],"b","202e–206b.",["c05","c09"],("ARGUMENTATION",)),
 TF(uid,4,"O Teeteto termina com uma definição de conhecimento aceita por Sócrates e Teeteto.",False,"Termina em aporia (210a–b).",["c03"],("KNOWLEDGE",)),
 SC(uid,5,"O segundo sentido de lógos (enumerar os elementos) não basta porque:",["Ninguém consegue enumerar elementos","Quem enumera certo os elementos num caso pode errá-los em outro (Teeteto e Teodoro): há opinião verdadeira com enumeração sem conhecimento","Hesíodo errou o número de peças","Só vale para carros"],"b","207d–208b.",["c05","c09"],("CRITICAL_ANALYSIS",))],kind="OBJECTIVE",instr=OBJ)
dump('disciplines/F02/modules/m05.json',M("f02",5,"Platão","O *Mênon* e a anamnese, os argumentos do *Fédon*, a lição de Diotima no *Banquete*, as partes da alma e as imagens do Sol, da Linha e da Caverna na *República*, e o exame do conhecimento no *Teeteto*.",[u01,u02,u03,u04,u05,u06]))
json.dump([a01,a02,a03,a04,a05,a06],open('/home/user/gen/asm_f02_m05.json','w'),ensure_ascii=False)
