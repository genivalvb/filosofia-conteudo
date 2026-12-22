import helpers  # F03 aprovada pela banca (R1, R2 e conferência, 2026-12-21)
from helpers import *
import json
MOD="f03.m01"
INT="Responda primeiro às questões objetivas. Na questão discursiva, escreva sem consultar os pontos esperados; eles aparecem depois do envio, com a rubrica, para a sua autoavaliação."
# ---------- u01
uid=MOD+".u01"
u01=U(MOD,1,"Agostinho: os platônicos e o mal como privação",1,
["Situar Agostinho entre a filosofia antiga e o cristianismo latino, e o seu afastamento do maniqueísmo.",
 "Explicar a leitura dos «livros dos platônicos» e a ascensão interior em *Confissões* VII.",
 "Reconstruir o argumento de que o mal não é substância, mas privação de bem (VII.12–16)."],
r"""
### Uma nota de periodização

Chamamos de «Filosofia Medieval» o pensamento produzido, grosso modo, entre os séculos IV e XV. O rótulo vem da historiografia europeia e organiza mal outras tradições: no mundo islâmico, na Índia e na China, os séculos estudados nesta disciplina não são uma «Idade Média» entre duas épocas de esplendor. Usamos o nome por convenção e, onde isso pesa na leitura, assinalamos as periodizações próprias de cada tradição.

### Agostinho

**Agostinho** (354–430), nascido em Tagaste, no norte da África romana, foi professor de retórica em Cartago, Roma e Milão e depois bispo de Hipona. Antes da conversão ao cristianismo, foi por cerca de nove anos ouvinte dos **maniqueus**, para quem o mundo resulta da luta entre dois princípios, um bom e outro mau. As *Confissões*, escritas por volta de 397–400, narram esse percurso em forma de prece.

### Os livros dos platônicos

No Livro VII, Agostinho conta que leu certos «livros dos platônicos», traduzidos para o latim (VII.9). A identificação exata (textos de Plotino, de Porfírio ou de ambos) é debatida. Neles, diz, encontrou a ideia de uma realidade imaterial e imutável, mas não a encarnação. Advertido por essas leituras a voltar a si mesmo (VII.10), voltou-se para dentro de si e, acima da própria mente, viu uma «luz imutável» (VII.10): uma ascensão interior de inspiração neoplatônica.

### O mal como privação

O problema que o prendia ao maniqueísmo era: de onde vem o mal? A resposta de VII.12–16 tem a forma de um argumento:

1. A corrupção prejudica; e prejudicar é diminuir um bem. Logo, só se corrompe o que tem algum bem.
2. Suponha que algo perdesse **todo** o bem e continuasse a existir.
3. Então já não poderia corromper-se e, sendo incorruptível, seria melhor do que antes, o que é absurdo para algo que perdeu todo o bem.
4. Logo, o que perde todo o bem deixa de existir: tudo o que existe, enquanto existe, é bom.
5. Logo, o mal não é uma substância, mas **privação** de bem.

O mal moral, por sua vez, é a perversidade da vontade que se desvia do bem superior para os bens inferiores (VII.16). A tese do mal como privação tem raízes em Plotino e seria retomada por muitos autores medievais, cristãos, judeus e muçulmanos (Maimônides a usa no m03).

### Questões abertas

Críticos perguntam se a dor de um animal é «só» ausência. A tese também depende de premissas sobre a criação que o argumento não prova: ela explica o que é o mal, mas não responde por si só por que um Deus bom o permitiria.
""",
[("maniqueismo","Maniqueísmo","Doutrina que explica o mundo pela luta entre dois princípios, um bom e outro mau."),
 ("privatio","Mal como privação","Tese de que o mal não é substância, mas falta de bem (*Confissões* VII.12). A fórmula «falta de um bem devido» é precisão escolástica posterior."),
 ("ascensao-interior","Ascensão interior","Movimento de voltar-se para dentro e, acima da mente, buscar o imutável (*Confissões* VII.10)."),
 ("periodizacao-medieval","Periodização «medieval»","Rótulo da historiografia europeia, usado por convenção, que não organiza bem outras tradições.")],
r"""
- A cegueira como privação: não é uma coisa que se acrescenta ao olho, mas a falta da visão que ele deveria ter. Uma pedra não é cega. O exemplo ajuda a ver a ideia, mais tarde formulada pelos escolásticos, de «bem devido».
- A ferrugem só ataca o ferro porque há ferro para atacar; se o corroesse inteiramente, não haveria mais ferro nem ferrugem do ferro. Agostinho usa um raciocínio desse tipo.
""",
["A dor é uma ausência? Que exemplo poria a tese em dificuldade?",
 "A tese do mal como privação depende de premissas religiosas? Quais?",
 "Que diferença há entre explicar o que é o mal e justificar a sua existência?"],
[("ref.agostinho.confissoes.7","REQUIRED","INTRODUTORIA"),("ref.plotino.1-6","COMPLEMENTARY","AVANCADA"),("ref.marenbon.medieval.integral","COMPLEMENTARY","INTERMEDIARIA")],
[("Que doutrina Agostinho abandona ao tratar do mal?","O maniqueísmo, com seus dois princípios."),
 ("Que livros Agostinho diz ter lido em Confissões VII.9?","«Livros dos platônicos» traduzidos para o latim."),
 ("O que é o mal, segundo Confissões VII.12?","Privação de bem, não substância."),
 ("O que é o mal moral, segundo VII.16?","A perversidade da vontade que se desvia do bem superior.")],
[T(uid,1,"READING","Ler Confissões VII, caps. 9–16","Leitura dos capítulos sobre os platônicos e o mal.","Conhecer o texto na fonte.",
 "- Leia *Confissões* VII.9–16.\n- No caderno, faça um resumo de leitura com o que Agostinho encontra nos platônicos, a ascensão e o argumento sobre o mal.",
 75,["ref.agostinho.confissoes.7"],"Resumo de leitura registrado.","Conhecimento do texto.",["c03","c01"],RS("READING_SUMMARY")),
 T(uid,2,"LOGIC_EXERCISE","Reconstruir o argumento do mal como privação","Reconstrução de VII.12–13.","Analisar um argumento metafísico.",
 "- Reconstrua o argumento em forma padrão e indique quais premissas dependem da doutrina da criação.\n- Proponha um contraexemplo e uma resposta possível de Agostinho.\n- Registre no caderno como argumento.",
 50,["ref.agostinho.confissoes.7"],"Argumento reconstruído.","Análise de argumento.",["c05","c10"],RS("ARGUMENT"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,3,"COMPARISON","Comparar Agostinho e Plotino sobre a ascensão","Comparação entre Confissões VII.10 e Enéadas I.6.","Reconhecer a recepção do neoplatonismo.",
 "- Compare a ascensão interior de *Confissões* VII.10 com a subida da alma em *Enéadas* I.6 (F02): o que é igual e o que Agostinho diz faltar nos platônicos.\n- Registre no caderno como comparação.",
 40,["ref.agostinho.confissoes.7","ref.plotino.1-6"],"Comparação registrada.","Comparação entre autores.",["c07","c02"],RS("COMPARISON"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação mista com interpretação de texto.","Verificar a compreensão e a interpretação.","- Faça a avaliação depois das atividades.",55,[],"Avaliação da unidade enviada.","Evidência de interpretação.",["c03","c10"],{"assessmentId":"asmt."+uid},pre(uid,2,"A avaliação pressupõe a reconstrução."))])
a01=A(uid,"Avaliação — Agostinho: o mal como privação",[
 SC(uid,1,"Para os maniqueus, o mal:",["É privação de bem","É um princípio real em luta com o bem","Não existe","É ilusão dos sentidos"],"b","Dois princípios.",["c02"],("KNOWLEDGE",)),
 SC(uid,2,"Sobre os «livros dos platônicos» lidos por Agostinho, é correto dizer que:",["Eram com certeza o Fédon e a República em tradução latina","A identificação exata é debatida; textos de Plotino ou Porfírio são as hipóteses usuais","Eram escritos de Aristóteles","Foram compostos pelo próprio Agostinho"],"b","VII.9; questão debatida.",["c01"],("KNOWLEDGE",)),
 SC(uid,3,"No argumento de VII.12, por que algo que perdesse todo o bem deixaria de existir?",["Porque seria destruído por Deus","Porque, se continuasse a existir sem bem a perder, seria incorruptível e assim melhor, o que é absurdo","Porque o mal é mais forte que o bem","Porque a matéria é má"],"b","Redução ao absurdo de VII.12.",["c05","c03"],("ARGUMENTATION",)),
 TF(uid,4,"A tese do mal como privação diz o que o mal é, mas não basta, sozinha, para justificar que um Deus bom o permita.",True,"Ela diz o que o mal é; a justificação exige outros argumentos.",["c10","c08"],("CRITICAL_ANALYSIS",)),
 DQ(uid,5,"TEXT_INTERPRETATION","Interprete *Confissões* VII.12–16: por que Agostinho conclui que o mal não é substância, e como distingue o mal em geral do mal moral? Use os localizadores e indique o que é interpretação sua.",
  ["Reconstrói o argumento de que tudo o que existe é bom e de que a corrupção só atinge o que tem bem.","Explica a conclusão: o mal como privação.","Apresenta a noção de mal moral como desvio da vontade (VII.16).","Usa localizadores e marca o que é interpretação."],
  "rub.interpretacao","Avalia-se a leitura do texto, não a adesão a qualquer posição religiosa.",["c03","c10"],("INTERPRETATION","CRITICAL_ANALYSIS"))],rubric="rub.interpretacao",instr=INT)
# ---------- u02
uid=MOD+".u02"
u02=U(MOD,2,"Agostinho: o que é o tempo?",1,
["Explicar a resposta de Agostinho à pergunta sobre o que Deus fazia antes de criar (*Confissões* XI.12–13).",
 "Reconstruir as dificuldades sobre a existência do passado, do presente e do futuro (XI.14–20).",
 "Interpretar a tese do tempo como «distensão da alma» (XI.26–28)."],
r"""
### Antes do tempo?

O Livro XI das *Confissões* começa por um comentário ao Gênesis e enfrenta uma objeção: o que Deus fazia antes de criar o céu e a terra? Agostinho recusa a resposta jocosa («preparava o inferno para quem pergunta essas coisas», XI.12) e responde que a pergunta não tem sentido: o tempo foi criado com o mundo, e não havia «antes» antes do tempo (XI.13).

### O que é o tempo?

Segue a frase famosa: «Que é, pois, o tempo? Se ninguém me pergunta, sei; se quero explicá-lo a quem pergunta, não sei» (XI.14). O passado já não é; o futuro ainda não é; e o presente, se fosse sempre presente, não seria tempo, mas eternidade. Como, então, medimos tempos longos e curtos?

### Três presentes

Agostinho propõe que talvez fosse mais exato dizer que há três tempos: o **presente do passado**, que é a memória; o **presente do presente**, que é a visão direta (*contuitus*), ligada à atenção; e o **presente do futuro**, que é a expectativa (XI.20). Eles estão na alma.

### Distensão da alma

Medimos o tempo na mente: o que medimos é a impressão que as coisas deixam ao passar (XI.27). Ao recitar um salmo conhecido, a expectativa se estende sobre o todo; à medida que avanço, o que passa vai para a memória; a atenção atravessa o presente (XI.28). Daí a definição tentativa do tempo como **distensão da alma** (distentio animi, XI.26).

### Leituras

Discute-se se Agostinho defende que o tempo é apenas subjetivo ou que apenas a **medida** do tempo depende da alma. A passagem foi retomada por Husserl e por muitos debates sobre a experiência do tempo.
""",
[("tempo-criado","Tempo criado com o mundo","Tese de que não havia «antes» antes da criação (*Confissões* XI.13)."),
 ("tres-presentes","Três presentes","Memória, atenção e expectativa como presentes do passado, do presente e do futuro (XI.20)."),
 ("distentio","Distentio animi","Definição tentativa do tempo como distensão da alma (XI.26).")],
r"""
- Ouvir uma melodia: a nota que soa agora só faz sentido porque lembramos das anteriores e esperamos as próximas. É a experiência que o exemplo do salmo descreve.
- Medir um silêncio: não medimos algo que existe agora, mas o intervalo guardado na memória.
""",
["É possível perguntar o que havia antes do tempo?",
 "Se o tempo está na alma, como pode haver tempo sem ninguém para medi-lo?",
 "A análise de Agostinho descreve bem a experiência de esperar?"],
[("ref.agostinho.confissoes.11","REQUIRED","INTERMEDIARIA"),("ref.marenbon.medieval.integral","COMPLEMENTARY","INTERMEDIARIA")],
[("Por que, para Agostinho, não faz sentido perguntar o que Deus fazia antes da criação?","Porque o tempo foi criado com o mundo."),
 ("Quais são os três presentes?","Memória, atenção e expectativa."),
 ("Como Agostinho define, tentativamente, o tempo?","Como distensão da alma (distentio animi)."),
 ("Que exemplo ilustra a medida do tempo na alma?","A recitação de um salmo conhecido.")],
[T(uid,1,"READING","Ler Confissões XI, caps. 12–28","Leitura da investigação sobre o tempo.","Conhecer o texto na fonte.",
 "- Leia *Confissões* XI.12–28.\n- No caderno, faça um resumo de leitura com as dificuldades e as respostas de Agostinho.",
 75,["ref.agostinho.confissoes.11"],"Resumo de leitura registrado.","Conhecimento do texto.",["c03","c04"],RS("READING_SUMMARY")),
 T(uid,2,"CONCEPT_STUDY","Estudar os três presentes","Estudo conceitual com exemplos próprios.","Dominar as noções centrais.",
 "- Explique os três presentes e a distensão da alma com um exemplo seu (uma música, uma conversa, uma espera).\n- Registre no caderno como nota.",
 40,["ref.agostinho.confissoes.11"],"Estudo registrado.","Domínio dos conceitos.",["c04","c03"],RS("NOTE"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,3,"REFLECTION","Refletir sobre a experiência do tempo","Reflexão sobre XI.14–28.","Testar a análise com a própria experiência.",
 "- Escreva meia página sobre se a análise de Agostinho descreve a sua experiência de esperar ou de lembrar, e onde ela falha.\n- Registre no caderno como reflexão.",
 35,["ref.agostinho.confissoes.11"],"Reflexão registrada.","Reflexão fundamentada.",["c15","c04"],RS("REFLECTION"),pre(uid,2,"Pressupõe o estudo.")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação objetiva.","Verificar a compreensão do texto.","- Faça a avaliação depois das atividades.",25,[],"Avaliação da unidade enviada.","Evidência de compreensão.",["c03"],{"assessmentId":"asmt."+uid},pre(uid,2,"A avaliação pressupõe o estudo."))])
a02=A(uid,"Avaliação — Agostinho: o tempo",[
 SC(uid,1,"À pergunta sobre o que Deus fazia antes da criação, Agostinho responde que:",["Preparava o inferno para os curiosos","Não havia «antes», pois o tempo foi criado com o mundo","Deus criava outros mundos","Deus descansava"],"b","XI.13; ele recusa a resposta jocosa.",["c03"],("INTERPRETATION",)),
 {**SC(uid,2,"Associe cada «presente» à faculdade correspondente.",[],"a","",["c04"]),"type":"MATCHING",
  "options":[{"id":"p1","text":"Presente do passado"},{"id":"p2","text":"Presente do presente"},{"id":"p3","text":"Presente do futuro"},{"id":"f1","text":"Memória"},{"id":"f2","text":"Atenção"},{"id":"f3","text":"Expectativa"}],
  "answerKey":{"p1":"f1","p2":"f2","p3":"f3"},"explanationMarkdown":"XI.20.","dimensions":["KNOWLEDGE"]},
 SC(uid,3,"Segundo XI.14, se o presente fosse sempre presente:",["Seria o passado","Não seria tempo, mas eternidade","Seria o futuro","Seria mensurável"],"b","Dificuldade sobre o ser do presente.",["c03","c05"],("ARGUMENTATION",)),
 TF(uid,4,"Discute-se se Agostinho põe na alma o próprio tempo ou apenas a sua medida.",True,"Discute-se se é o tempo ou a sua medida que depende da alma.",["c03"],("CRITICAL_ANALYSIS",)),
 SC(uid,5,"O exemplo do salmo mostra que:",["O tempo é uma coisa física","Expectativa, atenção e memória se distribuem ao longo da recitação","A música é eterna","Não se pode medir o tempo"],"b","XI.28.",["c03"],("INTERPRETATION",))],kind="OBJECTIVE",instr=OBJ)
# ---------- u03
uid=MOD+".u03"
u03=U(MOD,3,"Agostinho: livre-arbítrio, certeza e verdade",1,
["Apresentar o problema de *O livre-arbítrio*: Deus é autor do mal? (I.1).",
 "Reconstruir o argumento que parte da certeza de existir (II.3).",
 "Explicar o argumento da verdade imutável, comum a todas as mentes e superior a elas (II.8–15)."],
r"""
### O diálogo

*O livre-arbítrio* é um diálogo entre Agostinho e Evódio, escrito entre 388 e 395. Começa com a pergunta de Evódio: Deus não é o autor do mal? (I.1). A resposta do Livro I é que o mal moral vem da vontade livre; mas então, pergunta Evódio no Livro II, por que Deus deu uma vontade capaz de pecar?

### Da certeza de existir

Antes de responder, Agostinho propõe mostrar que Deus existe. Começa pelo mais evidente: «Você existe? Ou teme enganar-se?». Se você não existisse, não poderia enganar-se (II.3). Quem duvida, existe; e há três graus, ser, viver e entender, dos quais entender é o mais alto, pois inclui os outros.

### A verdade acima da mente

Cada um tem os seus próprios sentidos, mas várias pessoas podem ver e ouvir a mesma coisa; já o que se come ou bebe não pode ser o mesmo para duas (II.7). A verdade se parece com o que é comum: há coisas que todos os que raciocinam veem igualmente e que não mudam: as verdades dos números (sete mais três são dez) e as regras da sabedoria (II.8–12). Essa verdade não é propriedade de uma mente; é comum a todas e as julga, em vez de ser julgada por elas; logo, é superior à mente humana. Se houver algo ainda superior, isso é Deus; se não houver, a própria verdade é Deus (II.15).

### Comparação e leituras

O argumento da certeza de existir costuma ser comparado ao «penso, logo existo» de Descartes (F01, F04), mas tem outro papel: não é fundamento de todo o saber, e sim primeiro degrau de uma ascensão à verdade. Discute-se se a passagem da verdade imutável para Deus é válida e se as verdades matemáticas precisam ser algo existente acima das mentes.
""",
[("livre-arbitrio","Livre-arbítrio","Capacidade de escolha da vontade, que Agostinho considera um bem, embora possa ser mal usado."),
 ("si-fallor","Certeza de existir","Argumento de que quem se engana existe (*O livre-arbítrio* II.3)."),
 ("verdade-imutavel","Verdade imutável","Verdade comum a todas as mentes, que as julga e não é julgada por elas (II.8–15).")],
r"""
- Sete mais três são dez para qualquer pessoa, em qualquer época; o vermelho que vejo pode não ser exatamente o que você vê. O contraste entre o privado e o comum é a base de II.8.
- O argumento de II.3 é aplicado à dúvida: ao duvidar se existo, já existo como quem duvida.
""",
["A certeza de existir de Agostinho é a mesma de Descartes?",
 "Verdades matemáticas precisam de um lugar onde existir?",
 "Por que a verdade comum seria «superior» à mente?"],
[("ref.agostinho.livre-arbitrio.1-2","REQUIRED","INTERMEDIARIA"),("ref.descartes.meditacoes.m2","COMPLEMENTARY","INTRODUTORIA")],
[("Que pergunta abre O livre-arbítrio?","Se Deus é o autor do mal."),
 ("Por que quem se engana existe?","Porque, se não existisse, não poderia enganar-se."),
 ("Quais são os três graus de II.3?","Ser, viver e entender."),
 ("Que exemplo de verdade comum Agostinho usa?","As verdades dos números, como sete mais três são dez.")],
[T(uid,1,"READING","Ler O livre-arbítrio I.1 e II.3–15","Leitura das passagens indicadas.","Conhecer o texto na fonte.",
 "- Leia I.1 e II.3–15.\n- No caderno, faça um resumo de leitura com os passos do argumento.",
 75,["ref.agostinho.livre-arbitrio.1-2"],"Resumo de leitura registrado.","Conhecimento do texto.",["c03","c10"],RS("READING_SUMMARY")),
 T(uid,2,"LOGIC_EXERCISE","Reconstruir o argumento da verdade imutável","Reconstrução de II.8–15.","Analisar um argumento sobre Deus e a verdade.",
 "- Reconstrua o argumento em passos numerados, da certeza de existir até a conclusão de II.15.\n- Indique o passo mais discutível e uma objeção a ele.\n- Registre no caderno como argumento.",
 55,["ref.agostinho.livre-arbitrio.1-2"],"Argumento reconstruído.","Análise de argumento.",["c05","c10"],RS("ARGUMENT"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,3,"COMPARISON","Comparar Agostinho e Descartes","Comparação entre II.3 e a dúvida cartesiana.","Comparar o papel de um argumento em dois autores.",
 "- Compare o argumento de II.3 com a dúvida da segunda Meditação de Descartes: o que cada um quer provar e que lugar a certeza de existir ocupa.\n- Registre no caderno como comparação.",
 40,["ref.agostinho.livre-arbitrio.1-2","ref.descartes.meditacoes.m2"],"Comparação registrada.","Comparação entre autores.",["c07","c09"],RS("COMPARISON"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação objetiva.","Verificar a compreensão do argumento.","- Faça a avaliação depois das atividades.",25,[],"Avaliação da unidade enviada.","Evidência de compreensão.",["c03"],{"assessmentId":"asmt."+uid},pre(uid,2,"A avaliação pressupõe a reconstrução."))])
a03=A(uid,"Avaliação — O livre-arbítrio",[
 SC(uid,1,"O diálogo *O livre-arbítrio* começa com a pergunta:",["Se a alma é imortal","Se Deus é o autor do mal","O que é o tempo","Se o mundo é eterno"],"b","I.1.",["c03"],("KNOWLEDGE",)),
 SC(uid,2,"O ponto de partida da demonstração da existência de Deus no Livro II é que:",["Os sentidos são infalíveis","Quem se engana existe","A fé dispensa a razão","O mundo é eterno"],"b","II.3.",["c03","c09"],("INTERPRETATION",)),
 {**SC(uid,3,"Ordene os graus de II.3, do inferior ao superior.",[],"a","",["c04"]),"type":"ORDERING",
  "options":[{"id":"o1","text":"Ser"},{"id":"o2","text":"Viver"},{"id":"o3","text":"Entender"}],
  "answerKey":["o1","o2","o3"],"explanationMarkdown":"Entender inclui os outros graus.","dimensions":["KNOWLEDGE"]},
 SC(uid,4,"A verdade dos números é dita superior à mente porque:",["É inventada por cada mente","É comum a todas as mentes e as julga, sem ser julgada por elas","É percebida pelos sentidos","Muda com o tempo"],"b","II.8–12.",["c05","c09"],("ARGUMENTATION",)),
 SC(uid,5,"Uma objeção à conclusão de II.15 afirma que verdades matemáticas podem ser necessárias sem serem algo existente acima das mentes. Essa objeção ataca:",["A certeza de existir","A passagem da imutabilidade da verdade para a existência de algo superior à mente","A distinção entre ser e viver","A pergunta de Evódio"],"b","Passo discutido do argumento.",["c13","c10"],("CRITICAL_ANALYSIS",))],kind="OBJECTIVE",instr=OBJ)
# ---------- u04
uid=MOD+".u04"
u04=U(MOD,4,"Boécio: presciência, liberdade e eternidade",1,
["Situar Boécio e a *Consolação da filosofia*.",
 "Expor o problema da presciência divina e da liberdade (V, prosa 3).",
 "Explicar a solução pela eternidade e pela distinção entre necessidade simples e condicional (V, prosas 4–6)."],
r"""
### Boécio

**Boécio** (c. 475/480–c. 524), aristocrata romano a serviço do rei ostrogodo Teodorico, traduziu e comentou obras de lógica de Aristóteles e Porfírio, transmitindo-as ao Ocidente latino. Acusado de traição, escreveu na prisão, antes de ser executado, a *Consolação da filosofia*, em que a Filosofia, personificada como uma mulher, conversa com ele em prosa e verso.

### O problema

No Livro V, prosa 3, Boécio formula a dificuldade: se Deus sabe de antemão, sem erro, tudo o que acontecerá, então o que ele sabe acontecerá necessariamente; nesse caso, não há liberdade, e prêmios e castigos seriam injustos, e a prece, inútil.

### O conhecimento segundo quem conhece

A Filosofia responde com um princípio (prosa 4): tudo o que é conhecido é compreendido não segundo a natureza da coisa, mas segundo a capacidade de quem conhece. Os sentidos, a imaginação, a razão e a inteligência conhecem o mesmo homem de modos diferentes.

### Eternidade

A natureza de Deus é eterna, e a **eternidade** é «a posse inteira, simultânea e perfeita de uma vida sem fim» (prosa 6). Deus não prevê, como quem olha para o futuro: vê tudo num presente eterno. Seu conhecimento é antes uma «providência» (ver diante) do que uma «previdência».

### Duas necessidades

A Filosofia distingue a **necessidade simples** (todo homem é mortal; o sol nasce) da **necessidade condicional**: se vejo alguém caminhando, é necessário que caminhe enquanto o vejo, mas isso não torna o caminhar necessário por natureza (prosa 6). O conhecimento divino dos atos livres impõe apenas necessidade condicional.

### Leituras

A solução influenciou toda a discussão medieval e é ainda debatida em filosofia da religião: alguns julgam que ela resolve o problema; outros, que a noção de um presente eterno é obscura ou que a necessidade condicional não basta.
""",
[("presciencia","Presciência divina","Conhecimento prévio e infalível do futuro atribuído a Deus; origem do problema de V.3."),
 ("eternidade-boecio","Eternidade (Boécio)","Posse inteira, simultânea e perfeita de uma vida sem fim (V, prosa 6)."),
 ("necessidade-condicional","Necessidade simples e condicional","A primeira vem da natureza da coisa; a segunda, de uma condição acrescentada (V, prosa 6)."),
 ("principio-cognoscente","Princípio do conhecimento segundo quem conhece","O conhecido é compreendido segundo a capacidade do cognoscente (V, prosa 4).")],
r"""
- Ver alguém atravessando a rua: enquanto vejo, é necessário que a pessoa esteja atravessando, mas o meu ver não a obriga a atravessar. É o exemplo da necessidade condicional.
- Do alto de uma torre, vê-se de uma vez toda a estrada, com os que vêm e os que vão. Boécio já compara o olhar divino a quem vê tudo do alto (V, prosa 6); Tomás de Aquino desenvolve a imagem do observador que vê a estrada inteira.
""",
["O presente eterno é uma noção compreensível?",
 "A necessidade condicional preserva a liberdade?",
 "O princípio de que se conhece segundo a capacidade de quem conhece é plausível?"],
[("ref.boecio.consolacao.5","REQUIRED","INTERMEDIARIA"),("ref.aristoteles.interpretacao.7-9","COMPLEMENTARY","INTERMEDIARIA")],
[("Como Boécio formula o problema em V.3?","Se Deus sabe tudo de antemão sem erro, o que ele sabe acontece necessariamente, e não há liberdade."),
 ("Qual é a definição de eternidade em V.6?","Posse inteira, simultânea e perfeita de uma vida sem fim."),
 ("Que exemplo ilustra a necessidade condicional?","O de alguém que caminha enquanto o vejo."),
 ("Qual é o princípio de V.4?","O conhecido é compreendido segundo a capacidade de quem conhece.")],
[T(uid,1,"READING","Ler a Consolação, V, prosas 3–6","Leitura das prosas indicadas.","Conhecer o texto na fonte.",
 "- Leia o Livro V, prosas 3 a 6.\n- No caderno, faça um resumo de leitura com o problema e os passos da solução.",
 70,["ref.boecio.consolacao.5"],"Resumo de leitura registrado.","Conhecimento do texto.",["c03","c10"],RS("READING_SUMMARY")),
 T(uid,2,"LOGIC_EXERCISE","Reconstruir o problema e a solução","Reconstrução de V.3 e V.6.","Analisar um argumento clássico.",
 "- Reconstrua o argumento de V.3 em forma padrão e identifique a premissa que a distinção entre necessidade simples e condicional ataca.\n- Relacione com a confusão modal discutida a propósito de *Da interpretação* 9 (F07).\n- Registre no caderno como argumento.",
 55,["ref.boecio.consolacao.5","ref.aristoteles.interpretacao.7-9"],"Argumento reconstruído.","Análise de argumento modal.",["c05","c10"],RS("ARGUMENT"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,3,"REFLECTION","Refletir sobre a solução","Reflexão sobre a eternidade e a liberdade.","Avaliar a solução com razões próprias.",
 "- Escreva meia página dizendo se a solução de Boécio convence você e por quê.\n- Registre no caderno como reflexão.",
 30,["ref.boecio.consolacao.5"],"Reflexão registrada.","Reflexão fundamentada.",["c15","c13"],RS("REFLECTION"),pre(uid,2,"Pressupõe a reconstrução.")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação mista com interpretação de texto.","Verificar a interpretação.","- Faça a avaliação depois das atividades.",55,[],"Avaliação da unidade enviada.","Evidência de interpretação.",["c03","c10"],{"assessmentId":"asmt."+uid},pre(uid,2,"A avaliação pressupõe a reconstrução."))])
a04=A(uid,"Avaliação — Boécio",[
 SC(uid,1,"Segundo V, prosa 3, se Deus prevê tudo sem erro, parece que:",["Tudo é acaso","Tudo acontece necessariamente, e prêmios e castigos seriam injustos","Deus não existe","O passado muda"],"b","Formulação do problema.",["c03"],("INTERPRETATION",)),
 TF(uid,2,"Para a Filosofia, o conhecido é compreendido segundo a capacidade de quem conhece, e não apenas segundo a natureza da coisa.",True,"É a tese de V, prosa 4.",["c03"],("KNOWLEDGE",)),
 SC(uid,3,"«Se vejo alguém caminhando, é necessário que caminhe enquanto o vejo» é exemplo de:",["Necessidade simples","Necessidade condicional","Impossibilidade","Acaso"],"b","V, prosa 6.",["c04","c05"],("ARGUMENTATION",)),
 SC(uid,4,"A *Consolação da filosofia* foi escrita:",["Num mosteiro, depois da conversão","Na prisão, antes da execução de Boécio","Em Atenas, na Academia","Como comentário a Aristóteles"],"b","c. 524.",["c01"],("KNOWLEDGE",)),
 DQ(uid,5,"TEXT_INTERPRETATION","Interprete a solução de Boécio em *Consolação* V, prosas 4–6: como o princípio do conhecimento segundo quem conhece, a definição de eternidade e a distinção entre necessidade simples e condicional se combinam para responder ao problema de V.3? Use os localizadores e indique o que é interpretação sua.",
  ["Apresenta o problema de V.3.","Explica o princípio de V.4 e a definição de eternidade.","Explica a distinção entre necessidade simples e condicional e como ela responde ao problema.","Usa localizadores e marca o que é interpretação."],
  "rub.interpretacao","Avalia-se a leitura do texto, não a adesão a qualquer posição religiosa.",["c03","c10"],("INTERPRETATION","ARGUMENTATION"))],rubric="rub.interpretacao",instr=INT)
dump('disciplines/F03/modules/m01.json',M("f03",1,"Patrística e Agostinho; Boécio","Agostinho e os platônicos, o mal como privação, o tempo e o argumento da verdade imutável; Boécio e o problema da presciência e da liberdade.",[u01,u02,u03,u04]))
json.dump([a01,a02,a03,a04],open('/home/user/gen/asm_f03_m01.json','w'),ensure_ascii=False)
