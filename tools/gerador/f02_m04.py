import helpers  # F02 aprovada pela banca (R1, R2 e conferência, 2026-12-21)
from helpers import *
import json
MOD="f02.m04"
INT="Responda primeiro às questões objetivas. Na questão discursiva, escreva sem consultar os pontos esperados; eles aparecem depois do envio, com a rubrica, para a sua autoavaliação."
# ---------- u01
uid=MOD+".u01"
u01=U(MOD,1,"Upaniṣads: Yājñavalkya, Maitreyī e Gārgī",2,
["Situar as Upaniṣads na tradição védica e indicar as dificuldades de datação.",
 "Interpretar o diálogo de Yājñavalkya e Maitreyī sobre o ātman (*Bṛhadāraṇyaka* 2.4).",
 "Interpretar as perguntas de Gārgī (3.6 e 3.8) e a noção do imperecível."],
r"""
### Uma nota de periodização

Estudamos o pensamento indiano em Filosofia Antiga por um critério temático: são os textos fundadores das tradições clássicas da Índia. As datas, porém, não coincidem com a «Antiguidade» europeia. As Upaniṣads mais antigas e o Buda costumam ser situados no primeiro milênio a.C., com cronologias debatidas; o cânone páli foi transmitido oralmente e posto por escrito séculos depois da época do Buda; a *Sāṃkhyakārikā* (u04) é geralmente datada dos séculos IV–V d.C. A distância entre a época de um pensador e a fixação escrita do texto que o transmite deve ser lembrada em todo o módulo.

Há também uma nota sobre autoria: são escassos os textos antigos conservados de autoria feminina, na Índia como na Grécia e na China. Neste módulo, as *Therīgāthā* (u03) e os versos da monja Vajirā (u05) são apresentados como de autoria feminina **atribuída pela tradição**, uma atribuição debatida; personagens como Maitreyī e Gārgī, embora decisivas no diálogo, não são autoras dos textos em que aparecem.

### Os textos

As **Upaniṣads** são textos da fase final da literatura védica, compostos ao longo de séculos por autores anônimos. A *Bṛhadāraṇyaka* e a *Chāndogya* (lida em F01) estão entre as mais antigas e costumam ser situadas antes do surgimento do budismo, mas as datas são incertas. Nelas, a reflexão desloca-se do ritual para a pergunta pelo **ātman** (o si, o eu) e pelo **brahman** (o fundamento de tudo).

### Maitreyī

Em 2.4, o sábio Yājñavalkya vai deixar a vida doméstica e propõe dividir os bens entre as suas duas esposas. Maitreyī pergunta se, possuindo a terra inteira cheia de riquezas, ela seria imortal. Não, responde ele: a vida dela seria como a dos ricos. «Que farei com o que não me torna imortal?», diz ela, e pede o conhecimento dele. Yājñavalkya ensina que não é por amor ao marido que o marido é querido, mas por amor ao **si**; o si deve ser visto, ouvido, refletido e meditado. Quando há dualidade, um vê o outro; mas quando tudo se tornou o si, com que se veria o quê? E como se conheceria **o conhecedor**?

### Gārgī

No livro 3, num debate na corte do rei Janaka, Gārgī Vācaknavī interroga Yājñavalkya. Em 3.6, ela pergunta sobre o que a água está tecida, depois o vento, e assim sucessivamente, até que ele a adverte: não pergunte demais, ou a sua cabeça vai estourar. Em 3.8, ela volta com duas perguntas que compara a flechas: sobre o que está tecido o que está acima do céu e abaixo da terra, o passado, o presente e o futuro? No espaço, responde ele; e o espaço está tecido no **imperecível** (akṣara), que os brâmanes descrevem por negações: nem grosso nem fino, nem curto nem longo. Gārgī reconhece então que ninguém o vencerá no debate.

### Duas vozes femininas

Maitreyī e Gārgī são personagens de um texto anônimo, transmitido por linhagens bramânicas, e é discutido quanto refletem mulheres reais. Ainda assim, o texto as apresenta como interlocutoras que fazem as perguntas decisivas, e elas são lembradas na tradição indiana como exemplos de mulheres filósofas.
""",
[("atman","Ātman","O si ou eu, objeto central da investigação das Upaniṣads."),
 ("brahman","Brahman","O fundamento de tudo, nas Upaniṣads."),
 ("akshara","Akṣara (imperecível)","Aquilo em que o espaço está tecido, descrito por negações (*Bṛhadāraṇyaka* 3.8)."),
 ("conhecedor","O conhecedor","O sujeito do conhecimento, que não pode ser conhecido como objeto (2.4).")],
r"""
- «Como se conheceria o conhecedor?»: o olho que vê tudo não vê a si mesmo diretamente. A imagem é muitas vezes usada para explicar a passagem.
- A série de Gārgī (água, vento, céu...) tem a forma de uma pergunta pelo fundamento último que gera um regresso. Compare com a pergunta pela arkhé dos milésios (m01).
""",
["Por que Maitreyī recusa a riqueza? Que concepção de valor está em jogo?",
 "Faz sentido dizer que o sujeito do conhecimento não pode ser conhecido como objeto?",
 "O que se ganha e o que se perde ao descrever o fundamento só por negações?"],
[("ref.brhadaranyaka.2-4-3","REQUIRED","INTERMEDIARIA"),("ref.upanisad.chandogya.6","COMPLEMENTARY","INTERMEDIARIA"),("ref.olivelle.upanisads.introducao","COMPLEMENTARY","INTERMEDIARIA")],
[("O que Maitreyī pergunta a Yājñavalkya?","Se a riqueza a tornaria imortal."),
 ("Por que, segundo Yājñavalkya, o marido é querido?","Por amor ao si (ātman)."),
 ("Em que está tecido o espaço, segundo 3.8?","No imperecível (akṣara)."),
 ("Como o imperecível é descrito?","Por negações: nem grosso nem fino, nem curto nem longo.")],
[T(uid,1,"READING","Ler Bṛhadāraṇyaka 2.4, 3.6 e 3.8","Leitura dos diálogos com Maitreyī e Gārgī.","Conhecer os textos na fonte.",
 "- Leia as seções indicadas numa tradução com numeração.\n- No caderno, faça um resumo de leitura com as perguntas e respostas principais.",
 60,["ref.brhadaranyaka.2-4-3"],"Resumo de leitura registrado.","Conhecimento dos diálogos.",["c03","c02"],RS("READING_SUMMARY")),
 T(uid,2,"INTERPRETATION","Interpretar «como se conheceria o conhecedor?»","Interpretação de 2.4.","Ler com cuidado uma passagem difícil.",
 "- Explique em uma página o argumento sobre a dualidade e o conhecedor no fim de 2.4.\n- Registre no caderno como nota.",
 45,["ref.brhadaranyaka.2-4-3"],"Interpretação registrada.","Interpretação fundamentada.",["c03","c04"],RS("NOTE"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,3,"COMPARISON","Comparar Gārgī e os milésios","Comparação entre perguntas pelo fundamento.","Comparar tradições sobre um mesmo tipo de pergunta.",
 "- Compare a série de perguntas de Gārgī com a busca da arkhé dos milésios (m01): o que se pergunta, que tipo de resposta é aceita e onde a pergunta para.\n- Registre no caderno como comparação.",
 40,["ref.brhadaranyaka.2-4-3","ref.dk.milesios"],"Comparação registrada.","Comparação entre tradições.",["c07","c02"],RS("COMPARISON"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,4,"RESEARCH","Pesquisar a datação e o contexto das Upaniṣads","Leitura secundária sobre datação e transmissão.","Situar os textos com apoio de um especialista.",
 "- Na introdução de Olivelle às primeiras Upaniṣads, localize o que ele diz sobre a datação da *Bṛhadāraṇyaka* e sobre a transmissão oral.\n- Resuma em meia página, distinguindo o que é dado do texto e o que é hipótese do intérprete.\n- Registre no caderno como nota.",
 45,["ref.olivelle.upanisads.introducao"],"Pesquisa registrada.","Uso crítico de fonte secundária.",["c01","c02"],RS("NOTE"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,5,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação mista com interpretação de texto.","Verificar a compreensão e a interpretação.","- Faça a avaliação depois das atividades.",55,[],"Avaliação da unidade enviada.","Evidência de interpretação.",["c03","c04"],{"assessmentId":"asmt."+uid},pre(uid,2,"A avaliação pressupõe a interpretação."))])
a01=A(uid,"Avaliação — Upaniṣads",[
 SC(uid,1,"Por que Maitreyī recusa a parte dos bens?",["Porque prefere a vida doméstica","Porque a riqueza não a tornaria imortal","Porque Yājñavalkya é pobre","Porque Kātyāyanī ficaria com tudo"],"b","«Que farei com o que não me torna imortal?»",["c03"],("INTERPRETATION",)),
 SC(uid,2,"Segundo Yājñavalkya (2.4), o marido é querido:",["Por amor ao marido","Por amor ao si (ātman)","Por dever ritual","Por interesse econômico"],"b","O argumento conduz ao si.",["c03"],("INTERPRETATION",)),
 TF(uid,3,"Em 3.8, o imperecível é descrito por negações.",True,"Nem grosso nem fino, nem curto nem longo.",["c03"],("KNOWLEDGE",)),
 SC(uid,4,"Sobre a datação das Upaniṣads antigas, é correto dizer que:",["São todas do século I d.C.","Costumam ser situadas antes do budismo, mas as datas são incertas","Têm data exata conhecida","Foram escritas por Yājñavalkya"],"b","Textos anônimos de datação debatida.",["c01"],("KNOWLEDGE",)),
 SC(uid,5,"Segundo a leitura apresentada na unidade, a pergunta «como se conheceria o conhecedor?» aponta para:",["A impossibilidade de qualquer conhecimento","A ideia de que o sujeito do conhecimento não é conhecido como um objeto entre outros","A tese de que o ātman é idêntico ao corpo","A recusa de Yājñavalkya em ensinar Maitreyī"],"b","Leitura apresentada na unidade (a imagem do olho que não vê a si mesmo); outras leituras são possíveis.",["c03","c04"],("CRITICAL_ANALYSIS",)),
 DQ(uid,6,"TEXT_INTERPRETATION","Interprete o fim do diálogo entre Yājñavalkya e Maitreyī (*Bṛhadāraṇyaka* 2.4.12–14): o que significa dizer que, quando há dualidade, um vê o outro, mas quando tudo se tornou o si não há com que ver o quê? Que dificuldade isso cria para conhecer o «conhecedor»? Use os localizadores e indique o que é interpretação sua.",
  ["Reconstrui o argumento sobre a dualidade e o fim da relação entre sujeito e objeto.","Explica a pergunta sobre o conhecedor e a sua dificuldade.","Relaciona a passagem à pergunta de Maitreyī sobre a imortalidade.","Usa localizadores e marca o que é interpretação."],
  "rub.interpretacao","Avalia-se a leitura do texto, não a adesão à doutrina do ātman.",["c03","c04"],("INTERPRETATION","CRITICAL_ANALYSIS"))],rubric="rub.interpretacao",instr=INT)
# ---------- u02
uid=MOD+".u02"
u02=U(MOD,2,"O Buda: as Quatro Nobres Verdades e o não-eu",2,
["Expor as Quatro Nobres Verdades e o caminho do meio (*Saṃyutta Nikāya* 56.11).",
 "Reconstruir o argumento do não-eu a partir dos cinco agregados (SN 22.59).",
 "Comparar o ātman das Upaniṣads com a doutrina do não-eu."],
r"""
### O primeiro discurso

Segundo a tradição, o primeiro discurso do Buda, Siddhattha Gotama (datas debatidas: a cronologia longa situa a sua morte no séc. V a.C. ou antes; a curta, por volta de 400 a.C.), foi feito em Sarnath, perto de Benares. Ele está conservado no cânone páli, transmitido oralmente por séculos antes de ser escrito. O discurso começa com o **caminho do meio**, que evita os dois extremos: a busca dos prazeres dos sentidos e a mortificação de si. Seguem as **Quatro Nobres Verdades**:

1. O **sofrimento** (dukkha): nascimento, velhice, doença, morte, união com o que não se quer, separação do que se quer, não obter o que se deseja.
2. A **origem** do sofrimento: a sede (taṇhā), o desejo que leva a renascer.
3. A **cessação** do sofrimento: o desaparecimento completo dessa sede.
4. O **caminho** que leva à cessação: o Nobre Caminho Óctuplo (entendimento correto, intenção correta, fala correta, ação correta, meio de vida correto, esforço correto, atenção correta, concentração correta).

### O não-eu

No *Anattalakkhaṇa Sutta* (SN 22.59), o Buda examina os cinco **agregados** (khandha) que compõem uma pessoa: forma material, sensação, percepção, formações mentais e consciência. Se a forma fosse o eu, não levaria à aflição, e poderíamos dizer «que a minha forma seja assim, que não seja assim». Como isso não acontece, a forma não é o eu; o mesmo vale para os outros agregados. Além disso, cada um é impermanente; o que é impermanente é insatisfatório; e o que é impermanente e insatisfatório não é adequado considerar «isto é meu, isto sou eu, isto é o meu eu».

### Ātman e anattā

A doutrina do **não-eu** (anattā) é muitas vezes lida como resposta às concepções do ātman das Upaniṣads. Se o Buda nega qualquer eu, ou só nega que algum dos agregados seja um eu permanente, é discutido tanto na tradição budista quanto entre os estudiosos modernos.
""",
[("dukkha","Dukkha","Sofrimento ou insatisfatoriedade, objeto da primeira nobre verdade."),
 ("tanha","Taṇhā","Sede ou desejo, origem do sofrimento."),
 ("caminho-meio","Caminho do meio","Via que evita os prazeres dos sentidos e a mortificação de si."),
 ("khandha","Cinco agregados","Forma material, sensação, percepção, formações mentais e consciência."),
 ("anatta","Anattā (não-eu)","Doutrina de que nenhum dos agregados é um eu permanente.")],
r"""
- O argumento do controle, em forma padrão: (1) se X fosse o eu, eu poderia determinar como X é; (2) não posso determinar como a minha forma é (ela adoece, envelhece); logo, (3) a forma não é o eu. Avalie a premissa 1.
- O argumento da impermanência: (1) o que é impermanente é insatisfatório; (2) o que é impermanente e insatisfatório não deve ser considerado «meu eu»; (3) cada agregado é impermanente; logo, (4) nenhum agregado deve ser considerado «meu eu».
""",
["A premissa do controle é plausível? Há algo em mim que eu controle inteiramente?",
 "Negar que algum agregado seja um eu é o mesmo que negar qualquer eu?",
 "Por que o desejo seria a origem do sofrimento?"],
[("ref.sutta.sn56-11","REQUIRED","INTERMEDIARIA"),("ref.sutta.sn22-59","REQUIRED","INTERMEDIARIA"),("ref.brhadaranyaka.2-4-3","COMPLEMENTARY","INTERMEDIARIA"),("ref.siderits.budismo.integral","COMPLEMENTARY","INTERMEDIARIA")],
[("Quais são as Quatro Nobres Verdades?","Sofrimento, origem, cessação e caminho."),
 ("Quais são os dois extremos evitados pelo caminho do meio?","Busca dos prazeres dos sentidos e mortificação de si."),
 ("Quais são os cinco agregados?","Forma material, sensação, percepção, formações mentais e consciência."),
 ("Por que a forma não é o eu, segundo SN 22.59?","Porque, se fosse, não levaria à aflição e poderíamos controlá-la.")],
[T(uid,1,"READING","Ler SN 56.11 e SN 22.59","Leitura dos dois discursos.","Conhecer os ensinamentos na fonte.",
 "- Leia os dois discursos numa tradução com a numeração do cânone.\n- No caderno, faça um resumo de leitura com as Quatro Verdades e os passos do argumento do não-eu.",
 60,["ref.sutta.sn56-11","ref.sutta.sn22-59"],"Resumo de leitura registrado.","Conhecimento dos discursos.",["c03","c02"],RS("READING_SUMMARY")),
 T(uid,2,"LOGIC_EXERCISE","Reconstruir os argumentos do não-eu","Reconstrução dos argumentos do controle e da impermanência.","Aplicar a reconstrução lógica a um texto budista.",
 "- Reconstrua os dois argumentos em forma padrão e avalie a premissa mais discutível de cada um.\n- Registre no caderno como argumento.",
 45,["ref.sutta.sn22-59"],"Argumentos reconstruídos.","Análise de argumentos budistas.",["c05","c03"],RS("ARGUMENT"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,3,"COMPARISON","Comparar ātman e anattā","Comparação com Bṛhadāraṇyaka 2.4.","Preparar a comparação avaliada.",
 "- Compare o que Yājñavalkya diz do si em 2.4 com o que SN 22.59 diz dos agregados: o que cada texto afirma ou nega, e se há contradição direta.\n- Registre no caderno como comparação.",
 50,["ref.sutta.sn22-59","ref.brhadaranyaka.2-4-3"],"Comparação registrada.","Comparação entre tradições indianas.",["c07","c02"],RS("COMPARISON"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação mista com comparação.","Verificar a compreensão e a comparação.","- Faça a avaliação depois das atividades.",55,[],"Avaliação da unidade enviada.","Evidência de comparação.",["c07","c03"],{"assessmentId":"asmt."+uid},pre(uid,3,"A avaliação pressupõe a comparação."))])
a02=A(uid,"Avaliação — Quatro Verdades e não-eu",[
 {**SC(uid,1,"Ordene as Quatro Nobres Verdades.",[],"a","",["c02"]),"type":"ORDERING",
  "options":[{"id":"o1","text":"Sofrimento"},{"id":"o2","text":"Origem do sofrimento"},{"id":"o3","text":"Cessação do sofrimento"},{"id":"o4","text":"Caminho para a cessação"}],
  "answerKey":["o1","o2","o3","o4"],"explanationMarkdown":"Ordem de SN 56.11.","dimensions":["KNOWLEDGE"]},
 SC(uid,2,"Segundo SN 56.11, a origem do sofrimento é:",["O destino","A sede (taṇhā)","Os deuses","A ignorância dos ritos"],"b","Segunda verdade.",["c03"],("KNOWLEDGE",)),
 SC(uid,3,"No argumento do controle (SN 22.59), se a forma fosse o eu:",["Ela seria eterna","Não levaria à aflição, e poderíamos dizer «que seja assim»","Não existiria","Seria consciência"],"b","Como não é assim, a forma não é o eu.",["c03","c05"],("ARGUMENTATION",)),
 TF(uid,4,"Há consenso de que o Buda negou a existência de qualquer eu em qualquer sentido.",False,"É discutido se nega todo eu ou só que algum agregado seja um eu permanente.",["c03"],("CRITICAL_ANALYSIS",)),
 DQ(uid,5,"AUTHOR_COMPARISON","Compare a concepção do si em *Bṛhadāraṇyaka* 2.4 com a doutrina do não-eu em SN 22.59. O que cada texto afirma ou nega? Há contradição direta entre eles? Justifique com os textos.",
  ["Apresenta com fidelidade o ensinamento de Yājñavalkya sobre o si.","Apresenta com fidelidade o argumento dos agregados e da impermanência.","Discute se há contradição direta, considerando que SN 22.59 examina os agregados.","Usa localizadores e descreve cada tradição nos seus termos."],
  "rub.comparacao","Qualquer conclusão fundamentada pode obter o nível máximo; não se pede adesão a nenhuma das doutrinas.",["c07","c03"],("INTERPRETATION","CRITICAL_ANALYSIS"))],rubric="rub.comparacao",instr=INT)
# ---------- u03
uid=MOD+".u03"
u03=U(MOD,3,"Dhammapada e Therīgāthā: ética e vozes das monjas",2,
["Interpretar os versos iniciais do *Dhammapada* sobre a mente e o ódio.",
 "Conhecer as *Therīgāthā*, coletânea de poemas atribuídos a monjas budistas antigas.",
 "Distinguir o texto canônico das histórias que a tradição comentarial acrescentou."],
r"""
### O Dhammapada

O *Dhammapada* reúne 423 versos em 26 capítulos. O primeiro («Os pares») começa: a mente precede os estados; se alguém fala ou age com mente impura, o sofrimento o segue como a roda segue a pata do boi; se age com mente pura, a felicidade o segue como a sombra (vv. 1–2). O verso 5 diz que o ódio nunca se apazigua pelo ódio neste mundo, mas pelo não ódio: esta é uma lei antiga. Os versos 19–20 contrastam quem recita muito sem praticar com quem recita pouco e vive o ensinamento.

### As Therīgāthā

As *Therīgāthā* («versos das monjas anciãs») são uma coletânea de poemas atribuídos a monjas (therī) da primeira comunidade budista. Estão entre as mais antigas coletâneas de poesia atribuída a mulheres. A atribuição de cada poema é tradicional e não pode ser confirmada; os poemas falam de perda, de libertação e da vida na comunidade.

- No poema atribuído a **Paṭācārā**, a monja conta que, depois de lavar os pés e observar a água que escorria, foi ao seu quarto com uma lâmpada; quando puxou o pavio e a chama se apagou, a sua mente se libertou. A imagem da chama que se apaga é a do nibbāna.
- No longo poema atribuído a **Subhā** de Jīvakambavana (Thig 14.1, vv. 366–399), um homem barra o caminho da monja num bosque e a convida aos prazeres, elogiando os seus olhos. Ela responde com um argumento sobre o corpo, composto, impermanente e comparável a um boneco; como ele insiste nos olhos, ela arranca um deles e o entrega, e o desejo dele se desfaz. O poema termina com a restauração do olho diante do Buda. É um diálogo sobre desejo, corpo e liberdade de escolha, conduzido pela personagem feminina.
- O poema atribuído a **Kisāgotamī** fala da perda dos filhos e do valor da boa amizade espiritual. A conhecida história da semente de mostarda (o Buda pede que ela traga uma semente de uma casa onde ninguém tenha morrido) vem dos comentários posteriores, não do poema.

### Por que ler as monjas

A atribuição individual dos poemas é tradicional e debatida, e há quem leia a coletânea como obra de várias gerações de monjas e monges. Mesmo com essa cautela, é uma das raras coleções antigas de textos apresentados como de autoria feminina.


As *Therīgāthā* mostram que a libertação era apresentada como acessível às mulheres e preservam vozes que a história da filosofia raramente escuta. Também mostram como a filosofia budista se expressa em poesia, não só em discursos argumentativos.
""",
[("dhammapada","Dhammapada","Coletânea de 423 versos do cânone páli sobre a ética e o caminho."),
 ("therigatha","Therīgāthā","Poemas atribuídos a monjas da primeira comunidade budista."),
 ("nibbana","Nibbāna","Extinção do desejo e do sofrimento; imagem da chama que se apaga."),
 ("comentario","Tradição comentarial","Narrativas e explicações acrescentadas aos textos canônicos por comentadores posteriores.")],
r"""
- O verso 5 em situações cotidianas: responder a uma ofensa com outra ofensa prolonga o conflito. Não é o mesmo que tolerar injustiça; o verso fala do estado da mente.
- Distinguir texto e comentário: o poema de Kisāgotamī e a história da semente de mostarda pertencem a camadas diferentes da tradição.
""",
["O que significa dizer que a mente «precede» os estados?",
 "Por que a poesia pode ser um meio de filosofia?",
 "Que cuidados devemos ter com atribuições tradicionais de autoria?"],
[("ref.dhammapada.1-20","REQUIRED","INTRODUTORIA"),("ref.therigatha.sel","REQUIRED","INTRODUTORIA"),("ref.siderits.budismo.integral","COMPLEMENTARY","INTERMEDIARIA")],
[("O que diz o verso 5 do Dhammapada?","O ódio não se apazigua pelo ódio, mas pelo não ódio."),
 ("O que são as Therīgāthā?","Poemas atribuídos a monjas da primeira comunidade budista."),
 ("Que imagem aparece no poema de Paṭācārā?","A chama da lâmpada que se apaga, imagem do nibbāna."),
 ("De onde vem a história da semente de mostarda?","Dos comentários posteriores, não do poema.")],
[T(uid,1,"READING","Ler o Dhammapada, vv. 1–20","Leitura do primeiro capítulo.","Conhecer o texto na fonte.",
 "- Leia os versos 1 a 20.\n- No caderno, faça um resumo de leitura com os pares de versos e o que cada par contrasta.",
 35,["ref.dhammapada.1-20"],"Resumo de leitura registrado.","Conhecimento dos versos.",["c03","c02"],RS("READING_SUMMARY")),
 T(uid,2,"READING","Ler poemas das Therīgāthā","Leitura dos poemas de Paṭācārā, Kisāgotamī e Subhā.","Conhecer as vozes das monjas.",
 "- Leia os poemas atribuídos a Paṭācārā (Thig 5.10), a Kisāgotamī (Thig 10.1) e a Subhā (Thig 14.1) numa tradução.\n- No caderno, faça um resumo de leitura com as imagens e o que dizem sobre a libertação.",
 75,["ref.therigatha.sel"],"Resumo de leitura registrado.","Conhecimento das Therīgāthā.",["c03","c02"],RS("READING_SUMMARY")),
 T(uid,3,"INTERPRETATION","Interpretar a imagem da chama","Interpretação do poema de Paṭācārā.","Ler filosofia em forma poética.",
 "- Explique em meia página a imagem da lâmpada que se apaga e relacione-a com a terceira nobre verdade.\n- Registre no caderno como nota.",
 35,["ref.therigatha.sel","ref.sutta.sn56-11"],"Interpretação registrada.","Interpretação de poesia filosófica.",["c03","c04"],RS("NOTE"),pre(uid,2,"Pressupõe a leitura.")),
 T(uid,4,"INTERPRETATION","Interpretar o diálogo de Subhā","Interpretação de Thig 14.1.","Analisar um argumento em forma poética.",
 "- Reconstrua o argumento de Subhā sobre o corpo e diga que papel o gesto final tem no poema.\n- Registre no caderno como nota.",
 45,["ref.therigatha.sel"],"Interpretação registrada.","Interpretação de poesia filosófica.",["c03","c05"],RS("NOTE"),pre(uid,2,"Pressupõe a leitura.")),
 T(uid,5,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação mista com interpretação de texto.","Verificar a compreensão e a interpretação.","- Faça a avaliação depois das atividades.",55,[],"Avaliação da unidade enviada.","Evidência de interpretação.",["c03"],{"assessmentId":"asmt."+uid},pre(uid,4,"A avaliação pressupõe a interpretação."))])
a03=A(uid,"Avaliação — Dhammapada e Therīgāthā",[
 SC(uid,1,"Segundo os versos 1–2 do *Dhammapada*:",["Os estados precedem a mente","A mente precede os estados; mente impura leva ao sofrimento, pura à felicidade","A felicidade depende da riqueza","O sofrimento é aleatório"],"b","Imagens da roda e da sombra.",["c03"],("INTERPRETATION",)),
 TF(uid,2,"O verso 5 diz que o ódio se apazigua pelo não ódio.",True,"«Esta é uma lei antiga.»",["c03"],("KNOWLEDGE",)),
 SC(uid,3,"As *Therīgāthā* são:",["Discursos do Buda aos reis","Poemas atribuídos a monjas da primeira comunidade budista","Comentários medievais","Hinos védicos"],"b","Atribuição tradicional.",["c02"],("KNOWLEDGE",)),
 SC(uid,4,"A história da semente de mostarda associada a Kisāgotamī:",["Está no poema dela nas Therīgāthā","Vem dos comentários posteriores","Foi inventada no século XX","Está no Dhammapada, v. 5"],"b","Texto e comentário são camadas diferentes.",["c03","c01"],("CRITICAL_ANALYSIS",)),
 SC(uid,5,"No poema de Paṭācārā, a chama que se apaga simboliza:",["A morte física","A libertação da mente (nibbāna)","A volta à vida doméstica","O renascimento num céu"],"b","Imagem do nibbāna.",["c03"],("INTERPRETATION",)),
 DQ(uid,6,"TEXT_INTERPRETATION","Interprete o poema atribuído a Subhā (Thig 14.1, vv. 366–399): qual é o argumento dela sobre o corpo e o desejo, que papel tem o gesto de entregar o olho e o que o poema mostra sobre a relação entre Subhā e o homem que a aborda? Distinga o que está no poema do que é interpretação sua.",
  ["Reconstrui o argumento de Subhā (corpo composto, impermanente, comparado a um boneco).","Interpreta o gesto do olho em relação ao argumento.","Propõe uma leitura, apoiada no texto, da relação entre a monja e o homem (por exemplo, escolha e autonomia, ou desapego e impermanência).","Usa localizadores e marca o que é interpretação."],
  "rub.interpretacao","Avalia-se a leitura do poema, não a adesão à doutrina budista.",["c03","c04"],("INTERPRETATION","CRITICAL_ANALYSIS"))],rubric="rub.interpretacao",instr=INT)
# ---------- u04
uid=MOD+".u04"
u04=U(MOD,4,"As primeiras escolas darśana: o Sāṃkhya",2,
["Apresentar a noção de darśana e as escolas clássicas indianas.",
 "Explicar o dualismo de puruṣa e prakṛti e as três qualidades (guṇa) na *Sāṃkhyakārikā*.",
 "Reconstruir o argumento da preexistência do efeito na causa (satkāryavāda)."],
r"""
### As darśanas

**Darśana** («visão») designa as escolas filosóficas clássicas da Índia. A doxografia tradicional lista seis escolas que aceitam a autoridade dos Vedas (Nyāya, Vaiśeṣika, Sāṃkhya, Yoga, Mīmāṃsā e Vedānta) e escolas que não a aceitam (budistas, jainas e o materialismo Cārvāka). A Nyāya foi estudada em F07; aqui estudamos o Sāṃkhya, uma das mais antigas.

### A Sāṃkhyakārikā

A *Sāṃkhyakārikā* de Īśvarakṛṣṇa, em cerca de 70 estrofes (72 na versão usual; o número varia na transmissão), geralmente datada dos séculos IV–V d.C., é o texto mais antigo conservado da escola, que é bem anterior a ele. É, portanto, um texto «clássico» no sentido temático deste módulo, mas contemporâneo do fim do Império Romano. Começa pelo **sofrimento** em três formas (estrofe 1) e propõe o conhecimento discriminativo como saída. Aceita três meios de conhecimento: percepção, inferência e testemunho confiável (estrofe 4).

### Satkāryavāda

Na estrofe 9, o texto argumenta que o **efeito preexiste na causa**: o que não existe não pode ser produzido; cada efeito exige uma causa material apropriada; nem tudo nasce de tudo; só o que é capaz produz o que pode produzir; e o efeito tem a natureza da causa. O óleo já está no gergelim; o oleiro não cria o pote do nada.

### Puruṣa e prakṛti

O mundo se explica por dois princípios. A **prakṛti** (natureza material primordial) é composta de três **guṇa** (qualidades): sattva (leveza, clareza), rajas (atividade) e tamas (inércia, peso). Quando o equilíbrio delas se rompe, a prakṛti se desenvolve em tudo o que existe, inclusive o intelecto e o ego. O **puruṣa** (consciência) é puro testemunho, inativo, e há muitos puruṣa, um para cada ser (estrofe 18). A união dos dois, diz a estrofe 21, é como a do coxo e do cego: um enxerga, o outro anda.

### Uma comparação

O Sāṃkhya separa consciência e matéria de modo que alguns comparam com dualismos ocidentais, como o de Descartes, mas há diferenças importantes: para o Sāṃkhya, o intelecto e o ego pertencem à matéria, e não à consciência.
""",
[("darsana","Darśana","«Visão»; nome das escolas filosóficas clássicas da Índia."),
 ("purusha","Puruṣa","Consciência pura, testemunha inativa, uma para cada ser."),
 ("prakriti","Prakṛti","Natureza material primordial, da qual se desenvolve tudo o que existe, inclusive o intelecto."),
 ("gunas","Guṇa","As três qualidades da prakṛti: sattva, rajas e tamas."),
 ("satkaryavada","Satkāryavāda","Tese de que o efeito preexiste na causa material.")],
r"""
- O gergelim e o óleo (exemplo clássico da tradição comentarial do Sāṃkhya, não da própria estrofe 9): para o Sāṃkhya, extrair o óleo não cria algo novo, torna manifesto o que estava latente. Compare com a tese de Parmênides de que nada nasce do nada (m01).
- O coxo e o cego: dois incapazes de agir sozinhos que, juntos, atravessam a floresta. A imagem quer explicar como uma consciência inativa e uma matéria inconsciente produzem a experiência.
""",
["O satkāryavāda é convincente? Que objeção você faria?",
 "Por que o Sāṃkhya coloca o intelecto do lado da matéria?",
 "Em que o dualismo do Sāṃkhya difere de um dualismo entre mente e corpo?"],
[("ref.samkhyakarika.1-21","REQUIRED","INTERMEDIARIA"),("ref.nyaya.sutra.1-1","COMPLEMENTARY","INTERMEDIARIA")],
[("O que significa darśana?","«Visão»; escola filosófica clássica indiana."),
 ("O que é o satkāryavāda?","A tese de que o efeito preexiste na causa."),
 ("Quais são as três guṇa?","Sattva, rajas e tamas."),
 ("Que imagem a estrofe 21 usa para a união de puruṣa e prakṛti?","A do coxo e do cego.")],
[T(uid,1,"READING","Ler a Sāṃkhyakārikā, estrofes 1–21","Leitura das estrofes iniciais.","Conhecer o Sāṃkhya na fonte.",
 "- Leia as estrofes 1 a 21.\n- No caderno, faça um resumo de leitura com os meios de conhecimento, o satkāryavāda e os dois princípios.",
 60,["ref.samkhyakarika.1-21"],"Resumo de leitura registrado.","Conhecimento do texto.",["c03","c02"],RS("READING_SUMMARY")),
 T(uid,2,"LOGIC_EXERCISE","Reconstruir o satkāryavāda","Reconstrução dos argumentos da estrofe 9.","Analisar um argumento da tradição indiana.",
 "- Reconstrua em forma padrão ao menos dois dos cinco argumentos da estrofe 9.\n- Proponha uma objeção (por exemplo, a novidade real de propriedades) e uma resposta possível do Sāṃkhya.\n- Registre no caderno como argumento.",
 45,["ref.samkhyakarika.1-21"],"Argumentos reconstruídos.","Análise de argumentos indianos.",["c05","c13"],RS("ARGUMENT"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,3,"COMPARISON","Comparar o Sāṃkhya e Parmênides","Comparação sobre o nascimento a partir do nada.","Comparar tradições sobre um mesmo princípio.",
 "- Compare o satkāryavāda com a tese de Parmênides de que nada nasce do que não é: premissas, conclusões e como cada um explica a mudança.\n- Registre no caderno como comparação.",
 40,["ref.samkhyakarika.1-21","ref.dk.parmenides-zenao"],"Comparação registrada.","Comparação entre tradições.",["c07","c02"],RS("COMPARISON"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação objetiva.","Verificar a compreensão do Sāṃkhya.","- Faça a avaliação depois das atividades.",25,[],"Avaliação da unidade enviada.","Evidência de compreensão.",["c03"],{"assessmentId":"asmt."+uid},pre(uid,2,"A avaliação pressupõe a reconstrução."))])
a04=A(uid,"Avaliação — O Sāṃkhya",[
 SC(uid,1,"O satkāryavāda afirma que:",["O efeito é inteiramente novo","O efeito preexiste na causa material","Não há causas","A causa é sempre divina"],"b","Estrofe 9.",["c03"],("KNOWLEDGE",)),
 {**SC(uid,2,"Associe cada guṇa à sua característica.",[],"a","",["c02"]),"type":"MATCHING",
  "options":[{"id":"g1","text":"Sattva"},{"id":"g2","text":"Rajas"},{"id":"g3","text":"Tamas"},{"id":"x1","text":"Leveza, clareza"},{"id":"x2","text":"Atividade"},{"id":"x3","text":"Inércia, peso"}],
  "answerKey":{"g1":"x1","g2":"x2","g3":"x3"},"explanationMarkdown":"As três qualidades da prakṛti.","dimensions":["KNOWLEDGE"]},
 SC(uid,3,"No Sāṃkhya, o intelecto e o ego pertencem:",["Ao puruṣa","À prakṛti","A nenhum dos dois","Aos deuses"],"b","Diferença importante em relação a dualismos de mente e corpo.",["c03","c07"],("CRITICAL_ANALYSIS",)),
 TF(uid,4,"Para o Sāṃkhya, há muitos puruṣa, e não um único para todos os seres.",True,"Há muitos puruṣa (estrofe 18).",["c03"],("INTERPRETATION",)),
 SC(uid,5,"«O óleo já está no gergelim», exemplo clássico da tradição do Sāṃkhya, ilustra:",["O satkāryavāda","A doutrina do não-eu","O caminho do meio","A teoria das Formas"],"a","O efeito latente na causa.",["c03","c05"],("ARGUMENTATION",))],kind="OBJECTIVE",instr=OBJ)
# ---------- u05
uid=MOD+".u05"
u05=U(MOD,5,"O carro de Nāgasena: o não-eu em debate",2,
["Reconstruir o argumento do carro no *Milindapañha* (Livro II, cap. 1, § 1) e nos versos de Vajirā (SN 5.10).",
 "Distinguir designação convencional e o que é encontrado na análise, e situar a distinção posterior entre duas verdades.",
 "Avaliar objeções do rei Milinda e comparar a posição de Nāgasena com o ātman das Upaniṣads."],
r"""
### Os textos

O *Milindapañha* (*As perguntas de Milinda*) apresenta um diálogo entre o rei indo-grego Milinda, geralmente identificado com Menandro I, e o monge Nāgasena. A historicidade do encontro e a data de composição são debatidas; o texto cresceu em camadas. A passagem do carro é uma das mais conhecidas da filosofia budista. Ela retoma os versos atribuídos à monja **Vajirā** no *Saṃyutta Nikāya* (SN 5.10).

### Vajirā

Em SN 5.10, Māra pergunta à monja quem criou o «ser», onde está o criador, de onde o ser surge e onde cessa. Vajirā responde: por que você supõe um «ser»? Isto é um amontoado de formações; aqui não se encontra um ser. Assim como, com a reunião das partes, se usa a palavra «carro», quando existem os agregados há a convenção «um ser». O que surge, permanece e cessa é só sofrimento.

### Nāgasena e o rei

Ao se apresentar, Nāgasena diz que é chamado assim, mas que isso é só uma designação: nenhuma pessoa é encontrada aqui. O rei objeta: então quem observa os preceitos, quem pratica o bem e o mal? Se alguém matasse Nāgasena, não haveria assassinato. E pergunta: Nāgasena é o cabelo? Os ossos? A sensação? A consciência? O conjunto deles? Algo à parte? A cada pergunta, Nāgasena responde que não. O rei conclui que «Nāgasena» é uma palavra vazia.

Nāgasena então pergunta como o rei veio: de carro. O carro é a lança? O eixo? As rodas? A caixa? O conjunto? Algo à parte? Não. Onde está o carro, então? O rei responde que «carro» é a designação usada em dependência da lança, do eixo, das rodas e das outras partes. Assim também, diz Nāgasena, «Nāgasena» é a designação usada em dependência dos agregados, e cita os versos de Vajirā.

### Leituras

A própria passagem já contrapõe a designação ao que se encontra «em sentido último» (verificar o termo exato na edição); a sistematização das **duas verdades**, convencional (o carro, a pessoa) e última (os elementos que a análise encontra), vem da literatura Abhidhamma e dos comentários. Uma leitura influente na filosofia contemporânea (Siderits) aproxima a posição de um reducionismo sobre pessoas; outras leituras resistem a essa aproximação. Também se discute se o argumento só mostra que a pessoa não é uma parte nem algo à parte, ou se mostra que ela não existe em nenhum sentido.
""",
[("designacao","Designação convencional","Nome usado em dependência de partes, sem que haja uma coisa a mais além delas (*Milindapañha*, o carro)."),
 ("duas-verdades","Duas verdades","Distinção entre verdade convencional e verdade última, já esboçada na passagem do carro e sistematizada no Abhidhamma e nos comentários."),
 ("argumento-carro","Argumento do carro","O carro não é nenhuma parte, nem o conjunto, nem algo à parte; é designação dependente das partes."),
 ("vajira","Versos de Vajirā","Resposta da monja a Māra em SN 5.10, citada por Nāgasena.")],
r"""
- Uma orquestra: não é nenhum músico, nem algo além dos músicos; mas falamos dela, contratamos e aplaudimos «a orquestra». O exemplo ajuda a ver a força e o limite do argumento.
- A objeção do rei em situações comuns: se não há pessoa, quem é responsável por uma promessa? Nāgasena precisa explicar como a responsabilidade funciona com designações convencionais.
""",
["O argumento do carro mostra que não há pessoas ou que pessoas não são coisas a mais além das partes?",
 "A objeção moral do rei (quem é responsável?) tem resposta na posição de Nāgasena?",
 "Há oposição entre a posição de Nāgasena e o ātman de Yājñavalkya? Em quê?"],
[("ref.milindapanha.2-1-1","REQUIRED","INTERMEDIARIA"),("ref.sutta.sn5-10","REQUIRED","INTRODUTORIA"),("ref.sutta.sn22-59","COMPLEMENTARY","INTERMEDIARIA"),("ref.siderits.budismo.integral","COMPLEMENTARY","INTERMEDIARIA")],
[("O que Nāgasena diz sobre o próprio nome?","Que é só uma designação; nenhuma pessoa é encontrada aqui."),
 ("Que opções o rei examina para o carro?","Cada parte, o conjunto e algo à parte."),
 ("O que é o carro, segundo a conclusão do rei?","Uma designação usada em dependência das partes."),
 ("Quem é a autora atribuída dos versos citados por Nāgasena?","A monja Vajirā (SN 5.10).")],
[T(uid,1,"READING","Ler SN 5.10 e o Milindapañha, II.1.1","Leitura dos versos de Vajirā e do diálogo do carro.","Conhecer os textos na fonte.",
 "- Leia SN 5.10 e a passagem do carro no *Milindapañha*.\n- No caderno, faça um resumo de leitura com as objeções do rei e as respostas de Nāgasena.",
 60,["ref.sutta.sn5-10","ref.milindapanha.2-1-1"],"Resumo de leitura registrado.","Conhecimento dos textos.",["c03","c02"],RS("READING_SUMMARY")),
 T(uid,2,"LOGIC_EXERCISE","Reconstruir o argumento do carro","Reconstrução em forma padrão.","Analisar um argumento sobre a identidade pessoal.",
 "- Reconstrua o argumento em forma padrão, com a disjunção (parte, conjunto, algo à parte) explícita.\n- Indique a premissa mais discutível e uma objeção a ela.\n- Registre no caderno como argumento.",
 60,["ref.milindapanha.2-1-1"],"Argumento reconstruído.","Análise de argumento budista.",["c05","c13"],RS("ARGUMENT"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,3,"COMPARISON","Comparar Nāgasena e Yājñavalkya","Comparação entre o não-eu e o ātman.","Comparar tradições indianas sobre o eu.",
 "- Compare a posição de Nāgasena com o que Yājñavalkya ensina sobre o si em *Bṛhadāraṇyaka* 2.4: o que cada um afirma ou nega e se discordam sobre a mesma coisa.\n- Registre no caderno como comparação.",
 45,["ref.milindapanha.2-1-1","ref.brhadaranyaka.2-4-3"],"Comparação registrada.","Comparação entre tradições.",["c07","c03"],RS("COMPARISON"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,4,"RESEARCH","Pesquisar leituras do não-eu","Leitura secundária sobre o não-eu.","Conhecer uma interpretação contemporânea.",
 "- No livro de Siderits, localize o capítulo sobre o não-eu e resuma em meia página como ele lê o argumento do carro.\n- Indique o que é do texto e o que é do intérprete.\n- Registre no caderno como nota.",
 45,["ref.siderits.budismo.integral","ref.milindapanha.2-1-1"],"Pesquisa registrada.","Uso crítico de fonte secundária.",["c03","c01"],RS("NOTE"),pre(uid,2,"Pressupõe a reconstrução.")),
 T(uid,5,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação objetiva.","Verificar a compreensão do argumento.","- Faça a avaliação depois das atividades.",30,[],"Avaliação da unidade enviada.","Evidência de compreensão.",["c03","c05"],{"assessmentId":"asmt."+uid},pre(uid,2,"A avaliação pressupõe a reconstrução."))])
a05=A(uid,"Avaliação — O carro de Nāgasena",[
 SC(uid,1,"No diálogo, o rei conclui que «carro» é:",["Uma das partes, o eixo","Uma designação usada em dependência das partes","Algo à parte das partes","Uma palavra sem uso"],"b","Conclusão que Nāgasena aplica a si mesmo.",["c03"],("INTERPRETATION",)),
 SC(uid,2,"Os versos que Nāgasena cita são atribuídos:",["Ao rei Milinda","À monja Vajirā, em SN 5.10","A Yājñavalkya","A Īśvarakṛṣṇa"],"b","SN 5.10.",["c02","c01"],("KNOWLEDGE",)),
 SC(uid,3,"A objeção moral do rei afirma que, se não há pessoa:",["Não haveria carro","Ninguém praticaria o bem e o mal, e matar Nāgasena não seria assassinato","Os agregados seriam eternos","O rei não existiria"],"b","Objeção sobre a responsabilidade.",["c13","c03"],("ARGUMENTATION",)),
 TF(uid,4,"A distinção entre verdade convencional e verdade última foi sistematizada na literatura Abhidhamma e nos comentários.",True,"A passagem do carro já esboça o contraste e foi lida à luz da distinção sistematizada.",["c01"],("KNOWLEDGE",)),
 SC(uid,5,"Uma crítica ao argumento do carro diz que ele mostra apenas que a pessoa não é uma coisa a mais além das partes, não que ela não exista. Essa crítica ataca:",["A premissa de que o carro tem partes","A passagem da análise das partes para a conclusão de que não há pessoa em nenhum sentido","A historicidade de Milinda","A autoria dos versos de Vajirā"],"b","Questão debatida sobre o alcance do argumento.",["c13","c05"],("CRITICAL_ANALYSIS",))],kind="OBJECTIVE",instr=OBJ)
dump('disciplines/F02/modules/m04.json',M("f02",4,"Pensamento clássico indiano","As Upaniṣads (Yājñavalkya, Maitreyī e Gārgī), o primeiro discurso do Buda e a doutrina do não-eu, o *Dhammapada* e as *Therīgāthā*, o Sāṃkhya entre as primeiras escolas darśana, e o debate sobre o eu no *Milindapañha*.",[u01,u02,u03,u04,u05]))
json.dump([a01,a02,a03,a04,a05],open('/home/user/gen/asm_f02_m04.json','w'),ensure_ascii=False)
