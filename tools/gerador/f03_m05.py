import helpers  # F03 aprovada pela banca (R1, R2 e conferência, 2026-12-21)
from helpers import *
from f03_common import READ, AV, INT, P1
import json
MOD="f03.m05"
# ---------- u01
uid=MOD+".u01"
u01=U(MOD,1,"Śaṅkara: superposição e não dualidade",2,
["Situar o Advaita Vedānta e o comentário aos *Brahmasūtras*.","Explicar a noção de superposição (*adhyāsa*).","Reconstruir o papel do conhecimento na libertação."],
r"""
### Periodização

A divisão europeia em «Antiguidade» e «Idade Média» não se aplica sem mais à Índia; o que reúne este módulo com os anteriores é a contemporaneidade aproximada, não uma história comum.

### O Vedānta

O **Vedānta** interpreta as *Upaniṣads* (F01), a *Bhagavadgītā* e os **Brahmasūtras**, aforismos muito concisos que pedem comentário. **Śaṅkara** (séc. VIII ou VIII–IX, datas discutidas) é o principal autor da escola **Advaita**, «não dual».

### A superposição

A introdução do seu comentário começa pelo problema da **adhyāsa**: confundimos sujeito e objeto, atribuindo ao si mesmo o que é do corpo e da mente («sou magro», «sou cego») e ao corpo o que é do si. A superposição é explicada como a apresentação, em algo, de outra coisa antes percebida, como a madrepérola que parece prata. Ela é a condição de toda a vida comum, inclusive do uso dos meios de conhecimento.

### Brahman e o si

A tese central é que o si (*ātman*) não é diferente de **Brahman**, a realidade única, consciência sem partes. A libertação não é produzida por uma ação: é o conhecimento que remove a ignorância (*avidyā*). Em 1.1.1, o desejo de conhecer Brahman supõe disposições prévias, como o discernimento entre o permanente e o impermanente e o desapego.

A tradição posterior distingue níveis de realidade (o ilusório, o empírico e o absoluto) para explicar como o mundo pode não ser nem real em sentido último nem um puro nada.
""",
[("advaita","Advaita","Não dualidade: o si não é diferente de Brahman."),
 ("adhyasa","Adhyāsa","Superposição: atribuir a uma coisa as propriedades de outra."),
 ("avidya","Avidyā","Ignorância que sustenta a superposição e que o conhecimento remove.")],
r"""
- A madrepérola vista como prata: há algo real (a concha) e algo atribuído (a prata). Depois do exame, a prata não é «destruída»: reconhece-se que nunca esteve ali.
""",
["Quem é o sujeito da ignorância?","É possível usar a razão para mostrar os limites da razão comum?","Que tipo de conhecimento poderia libertar sem agir?"],
[("ref.sankara.bsbh.intro","REQUIRED","AVANCADA"),("ref.upanisad.chandogya.6","COMPLEMENTARY","INTERMEDIARIA"),("ref.deutsch.advaita.integral","COMPLEMENTARY","AVANCADA")],
[("O que é adhyāsa?","A superposição das propriedades de uma coisa em outra."),("Que exemplo ilustra a superposição?","A madrepérola que parece prata."),("Qual é a relação entre ātman e Brahman no Advaita?","Não são diferentes."),("O que remove a avidyā?","O conhecimento.")],
[READ(uid,"Ler a introdução do comentário de Śaṅkara",["ref.sankara.bsbh.intro"],90,"Leia a introdução sobre a superposição e o comentário ao sūtra 1.1.1."),
 T(uid,2,"CONCEPT_STUDY","Estudar a superposição","Estudo conceitual com exemplos.","Distinguir erro perceptivo e erro sobre si.",
  "- Explique a superposição com um exemplo perceptivo e um exemplo sobre si mesmo.\n- Diga o que os dois casos têm em comum e o que não têm.\n- Registre no caderno como nota.",40,["ref.sankara.bsbh.intro"],"Estudo registrado.","Domínio do conceito.",["c03","c02"],RS("NOTE"),pre(uid,1,P1)),
 AV(uid,3,55,2,["c03"])])
a01=A(uid,"Avaliação — Śaṅkara",[
 SC(uid,1,"A superposição (adhyāsa) consiste em:",["Confundir duas palavras de som semelhante","Atribuir a uma coisa as propriedades de outra","Negar a percepção","Recitar os Vedas"],"b","Introdução do comentário.",["c03"]),
 SC(uid,2,"No Advaita, o si (ātman):",["É uma parte separada de Brahman","Não é diferente de Brahman","É o corpo","Não existe"],"b","Tese central.",["c03"]),
 SC(uid,3,"A libertação é obtida, segundo Śaṅkara, principalmente:",["Pela suspensão de toda atividade mental, sem necessidade de conhecimento","Pelo conhecimento que remove a ignorância","Pela devoção a um Senhor realmente distinto do si","Pelo prazer"],"b","O conhecimento não produz; remove.",["c04"],("INTERPRETATION",)),
 TF(uid,4,"Śaṅkara considera a superposição irrelevante para a vida cotidiana.",False,"Ela é condição da vida comum.",["c03"],("INTERPRETATION",)),
 DQ(uid,5,"TEXT_INTERPRETATION","Interprete a introdução do comentário de Śaṅkara: o que é a superposição, que exemplos a esclarecem e por que ela importa para o projeto da libertação. Indique o que é interpretação sua.",
  ["Define a superposição como atribuição a uma coisa do que é de outra.","Usa um exemplo e diz o seu limite.","Liga a superposição à ignorância e ao conhecimento que liberta.","Distingue texto e interpretação."],
  "rub.interpretacao","Avalia-se a leitura, não a adesão à doutrina.",["c03","c09"],("INTERPRETATION","CRITICAL_ANALYSIS"))],rubric="rub.interpretacao",instr=INT)
# ---------- u02
uid=MOD+".u02"
u02=U(MOD,2,"Rāmānuja contra a doutrina da ignorância",2,
["Explicar a não dualidade qualificada de Rāmānuja.","Reconstruir duas objeções à doutrina da *avidyā*.","Comparar Śaṅkara e Rāmānuja sobre o si e o mundo."],
r"""
### Rāmānuja

**Rāmānuja** (datas tradicionais 1017–1137, debatidas), teólogo e filósofo da tradição vaiṣṇava do sul da Índia, comenta os mesmos *Brahmasūtras* no *Śrībhāṣya* e funda a leitura **Viśiṣṭādvaita**, «não dualidade do qualificado»: há uma só realidade, Brahman, mas Brahman é qualificado pelas almas e pela matéria, que são reais e dependem dele como o corpo depende da alma.

### Objeções à ignorância

No longo comentário a 1.1.1, ataca a doutrina advaita. Entre as objeções que a tradição posterior agrupou como sete «impossibilidades»:

- **onde reside a ignorância?** Não em Brahman, que é puro conhecimento; não na alma individual, que o Advaita diz ser produto dela;
- **como ela encobre?** Encobrir uma consciência que se manifesta por si seria destruí-la;
- **qual é a sua natureza?** Chamá-la nem real nem irreal a torna ininteligível.

Sustenta também que todo conhecimento tem um objeto distinguido por propriedades, de modo que não haveria consciência sem nenhuma diferença.

### Balanço

Os advaitins responderam, e o debate atravessou séculos. Não há vencedor consensual; o que se pode avaliar é a força de cada objeção e de cada resposta.
""",
[("visistadvaita","Viśiṣṭādvaita","Não dualidade do qualificado: Brahman é uno, com almas e matéria reais."),
 ("corpo-alma","Relação corpo e alma","Analogia para a dependência das almas e da matéria em relação a Brahman."),
 ("locus-ignorancia","Sede da ignorância","Problema de saber a quem pertence a avidyā.")],
r"""
- Um organismo é um, com partes e propriedades distintas: a unidade não exige que as diferenças sejam ilusórias.
""",
["A objeção sobre a sede da ignorância tem resposta?","Uma unidade com diferenças reais é ainda não dualidade?","Todo conhecimento tem de distinguir o seu objeto?"],
[("ref.ramanuja.sribhasya.1-1-1","REQUIRED","AVANCADA"),("ref.sankara.bsbh.intro","COMPLEMENTARY","AVANCADA"),("ref.lipner.face.integral","COMPLEMENTARY","AVANCADA")],
[("Como Rāmānuja chama sua posição?","Não dualidade do qualificado (Viśiṣṭādvaita)."),("Que analogia explica a dependência do mundo?","A do corpo em relação à alma."),("Enuncie a objeção da sede da ignorância.","Não pode residir em Brahman nem na alma que é produto dela."),("O que ele diz sobre a consciência sem diferença?","Que não há; todo conhecimento distingue o objeto.")],
[READ(uid,"Ler trechos do Śrībhāṣya sobre a ignorância",["ref.ramanuja.sribhasya.1-1-1"],90,"No comentário a 1.1.1, leia apenas a parte que critica a doutrina da ignorância (avidyā); o restante do comentário é muito extenso e não é exigido."),
 T(uid,2,"DEBATE","Responder pelo Advaita","Debate escrito.","Exercitar a caridade interpretativa.",
  "- Escolha uma objeção de Rāmānuja e escreva a melhor resposta advaita que conseguir.\n- Diga se ela basta.\n- Registre no caderno como discordância.",45,["ref.ramanuja.sribhasya.1-1-1","ref.sankara.bsbh.intro"],"Debate registrado.","Exame de objeção e resposta.",["c13","c05"],RS("DISAGREEMENT"),pre(uid,1,P1)),
 T(uid,3,"COMPARISON","Comparar Śaṅkara e Rāmānuja","Comparação sobre si, mundo e Brahman.","Comparar duas leituras dos mesmos textos.",
  "- Compare as duas posições quanto ao si, ao mundo, à ignorância e à libertação.\n- Registre no caderno como comparação.",50,["ref.sankara.bsbh.intro","ref.ramanuja.sribhasya.1-1-1"],"Comparação registrada.","Comparação fiel aos textos.",["c07","c03"],RS("COMPARISON"),pre(uid,1,P1)),
 AV(uid,4,60,3,["c07"],"A avaliação pressupõe a comparação.")])
a02=A(uid,"Avaliação — Rāmānuja e Śaṅkara",[
 SC(uid,1,"Para Rāmānuja, as almas e a matéria são:",["Ilusões","Reais e dependentes de Brahman","Independentes de Brahman","Idênticas entre si"],"b","Viśiṣṭādvaita.",["c03"]),
 SC(uid,2,"A objeção da sede da ignorância pergunta:",["Quando ela começou","A quem ela pertence","Quantas espécies tem","Se é boa"],"b","Āśraya.",["c05"],("ARGUMENTATION",)),
 SC(uid,3,"Contra uma consciência sem diferenças, Rāmānuja sustenta que:",["Todo conhecimento distingue o seu objeto","Só há conhecimento sem objeto","Só a tradição conhece","A percepção é sempre falsa"],"a","Epistemologia do qualificado.",["c04"],("ARGUMENTATION",)),
 DQ(uid,4,"AUTHOR_COMPARISON","Compare Śaṅkara e Rāmānuja sobre a relação entre Brahman, o si e o mundo. Trate do papel da ignorância, apresente uma objeção formulada a partir de uma das posições contra a outra e a resposta possível, e indique o que é interpretação sua.",
  ["Expõe a não dualidade de Śaṅkara com a superposição.","Expõe a não dualidade qualificada e a dependência corpo–alma.","Apresenta uma objeção e uma resposta.","Compara sob critérios explícitos e marca a interpretação."],
  "rub.comparacao","Não se pede escolher uma escola; avalia-se a fidelidade e o raciocínio.",["c07","c03"],("INTERPRETATION","CRITICAL_ANALYSIS"))],rubric="rub.comparacao",instr=INT)
# ---------- u03
uid=MOD+".u03"
u03=U(MOD,3,"Neoconfucionismo: li, qi e a investigação das coisas",2,
["Situar o neoconfucionismo da dinastia Song e o *Jinsilu*.","Distinguir *li* (princípio) e *qi* (força vital).","Explicar a «investigação das coisas» como caminho de formação."],
r"""
### A retomada confuciana

Na dinastia **Song** (960–1279), pensadores confucianos reformularam a tradição (F01) em diálogo e disputa com o budismo e o daoísmo. **Zhu Xi** (1130–1200) e **Lü Zuqian** organizaram em 1175 as *Reflexões sobre coisas à mão* (*Jinsilu*), antologia em 14 capítulos de Zhou Dunyi, Zhang Zai e dos irmãos Cheng Hao e Cheng Yi. Os textos do *Jinsilu* são desses mestres; a síntese própria de Zhu Xi aparece sobretudo em outras obras e conversas.

### Li e qi

**Li** (理), traduzido como princípio ou padrão, é a ordem que faz cada coisa ser o que é; **qi** (氣), força ou matéria-energia, é aquilo de que as coisas são feitas e que se condensa e dispersa. Na síntese associada a Zhu Xi, não há li sem qi nem qi sem li, e discute-se se o li tem prioridade lógica.

### Investigar as coisas

A fórmula «investigar as coisas» (格物, *gewu*), do *Grande aprendizado*, é entendida como estudo exaustivo do princípio nas coisas, nos textos clássicos e nas relações humanas. Não é ciência experimental no sentido moderno: é formação moral e intelectual gradual.

### Comparar com cuidado

Aproximar li de «forma» e qi de «matéria» (Aristóteles, F02) ajuda no primeiro contato e pode enganar: o li é também norma do agir e o qi é dinâmico, não um substrato passivo.
""",
[("li","Li (princípio)","Ordem ou padrão que faz cada coisa ser o que é e orienta a conduta."),
 ("qi","Qi","Força ou matéria-energia de que as coisas são constituídas."),
 ("gewu","Investigação das coisas","Estudo exaustivo do princípio como caminho de formação.")],
r"""
- Um barco anda na água e não na terra: há um padrão que diz como usá-lo. O exemplo sugere como li é descritivo e normativo.
""",
["O li descreve como as coisas são ou como devem ser?","Estudar um objeto pode tornar alguém melhor?","Que se perde ao traduzir li por «forma»?"],
[("ref.jinsilu.1-3","REQUIRED","AVANCADA"),("ref.confucio.analectos.sel","COMPLEMENTARY","INTERMEDIARIA"),("ref.graham.two.li","COMPLEMENTARY","AVANCADA")],
[("Quem organizou o Jinsilu e quando?","Zhu Xi e Lü Zuqian, em 1175."),("O que são li e qi?","Princípio ou padrão; força ou matéria-energia."),("O que é gewu?","A investigação das coisas, estudo do princípio."),("Por que a comparação com forma e matéria pode enganar?","Li é também norma e qi é dinâmico.")],
[READ(uid,"Ler os capítulos 1 e 3 do Jinsilu",["ref.jinsilu.1-3"],100,"Leia os capítulos 1 e 3 numa tradução; como é uma antologia, registre quem fala em cada sentença que usar.",note="No caderno, faça um resumo de leitura com as teses, quem as enuncia e como se ligam."),
 T(uid,2,"COMPARISON","Comparar li e qi com forma e matéria","Comparação entre tradições com atenção aos limites.","Comparar sem reduzir um vocabulário ao outro.",
  "- Aponte duas semelhanças e duas diferenças entre li/qi e forma/matéria em Aristóteles.\n- Diga o que a comparação esconde.\n- Registre no caderno como comparação.",50,["ref.jinsilu.1-3","ref.aristoteles.fisica.2"],"Comparação registrada.","Comparação crítica.",["c07","c08"],RS("COMPARISON"),pre(uid,1,P1)),
 AV(uid,3,25,2,["c03"])])
a03=A(uid,"Avaliação — Neoconfucionismo",[
 SC(uid,1,"O *Jinsilu* é:",["Um tratado sistemático escrito só por Zhu Xi","Uma antologia de mestres Song organizada por Zhu Xi e Lü Zuqian","Um diálogo budista","Um comentário dos Analectos escrito na dinastia Han"],"b","1175.",["c01"]),
 SC(uid,2,"Qi designa principalmente:",["A norma moral apenas","A força ou matéria-energia de que as coisas são feitas","O soberano","A prece"],"b","Par li–qi.",["c04"]),
 SC(uid,3,"«Investigar as coisas» é, neste contexto:",["Experimentação de laboratório","Estudo do princípio como formação moral e intelectual","Meditação que dispensa o estudo dos textos","Adivinhação"],"b","Gewu.",["c03"],("INTERPRETATION",)),
 TF(uid,4,"A aproximação entre *li* e a «forma» aristotélica é limitada, pois os dois conceitos não se equivalem.",True,"A comparação é limitada.",["c07"],("CRITICAL_ANALYSIS",))],kind="OBJECTIVE",instr=OBJ)
# ---------- u04
uid=MOD+".u04"
u04=U(MOD,4,"Zhang Zai: a Inscrição do Ocidente",2,
["Situar Zhang Zai entre os mestres do neoconfucionismo Song.","Interpretar a *Inscrição do Ocidente* e a sua imagem do parentesco universal.","Explicar a resposta «o princípio é um, suas manifestações são distintas» à objeção de que isso seria o amor indistinto moísta."],
r"""
### Zhang Zai

**Zhang Zai** (1020–1077) sustenta que o **qi** é a realidade de tudo: no estado disperso, que chama de Grande Vazio, ele não é um nada; ao condensar-se forma as coisas, e ao dispersar-se elas retornam. A tese recusa tanto o vazio budista quanto uma origem a partir do não ser daoísta.

### A Inscrição do Ocidente

O breve texto, incluído no *Jinsilu*, começa dizendo que o Céu é o pai e a Terra é a mãe, e que mesmo um ser pequeno como o autor encontra neles um lugar. Daí segue que as pessoas são irmãs e irmãos e que as coisas são companheiras. O mesmo texto conserva ordem e hierarquia: o soberano é apresentado como o filho mais velho dos pais comuns, e os deveres são pensados no modelo da piedade filial. O texto converte essa cosmologia em deveres: cuidar dos idosos, dos doentes, dos sós.

### Uma objeção

Um discípulo dos irmãos Cheng, Yang Shi, perguntou se isso não levava ao «cuidado inclusivo» (*jian ai*) de Mozi (F02), que os confucianos recusavam por apagar a diferença entre o próprio pai e o de um estranho. Cheng Yi respondeu que a *Inscrição* mostra que **o princípio é um, mas as suas manifestações são distintas** (理一分殊): há uma mesma humanidade, exercida de modos diferentes conforme as relações. A fórmula foi muito retomada depois.

### O que discutir

Pergunta-se se a resposta concilia universalidade e parcialidade ou apenas as justapõe, e como ler hoje o parentesco com todas as coisas sem transformá-lo em programa ecológico que o texto não formula.
""",
[("taixu","Grande Vazio","O qi em estado disperso, segundo Zhang Zai."),
 ("ximing","Inscrição do Ocidente","Texto de Zhang Zai sobre o parentesco entre os seres e os deveres que dele decorrem."),
 ("li-um-fen-shu","O princípio é um, as manifestações são distintas","Fórmula de Cheng Yi para unir humanidade comum e deveres diferenciados.")],
r"""
- Cuidar da própria mãe e de uma idosa desconhecida: o mesmo princípio de humanidade, com deveres de intensidade diferente.
""",
["Universalidade e deveres especiais são compatíveis?","Uma cosmologia pode fundar deveres?","Que diferença há entre a resposta de Cheng Yi e o moísmo?"],
[("ref.jinsilu.1-3","REQUIRED","AVANCADA"),("ref.mozi.14-16","COMPLEMENTARY","INTERMEDIARIA"),("ref.chan.reflections.intro","COMPLEMENTARY","AVANCADA")],
[("O que é o Grande Vazio para Zhang Zai?","O qi em estado disperso, não um nada."),("Que imagem abre a Inscrição do Ocidente?","O Céu como pai e a Terra como mãe."),("Que objeção Yang Shi levantou?","Que o texto levaria ao amor indistinto de Mozi."),("Qual foi a resposta de Cheng Yi?","O princípio é um, as manifestações são distintas.")],
[READ(uid,"Ler a Inscrição do Ocidente no Jinsilu",["ref.jinsilu.1-3"],60,"No capítulo 2, localize e leia a Inscrição do Ocidente e os comentários próximos sobre ela. Reveja, no capítulo 1, as passagens de Zhang Zai sobre o qi e o Grande Vazio. Se a troca entre Yang Shi e Cheng Yi aparecer apenas nas notas do tradutor, registre isso.",note="No caderno, faça um resumo de leitura com as teses, quem as enuncia e como se ligam."),
 T(uid,2,"DEBATE","Debater parentesco universal e deveres especiais","Debate escrito.","Examinar uma objeção e sua resposta.",
  "- Escreva a objeção de Yang Shi com as suas palavras, a resposta de Cheng Yi e uma réplica moísta.\n- Diga qual posição lhe parece mais forte.\n- Registre no caderno como discordância.",45,["ref.jinsilu.1-3","ref.mozi.14-16"],"Debate registrado.","Exame de objeção.",["c13","c07"],RS("DISAGREEMENT"),pre(uid,1,P1)),
 AV(uid,3,25,2,["c03"])])
a04=A(uid,"Avaliação — Zhang Zai",[
 SC(uid,1,"Para Zhang Zai, o Grande Vazio é:",["Um nada do qual tudo surge","O qi em estado disperso","Um deus pessoal","O espaço geométrico"],"b","Cosmologia do qi.",["c04"]),
 SC(uid,2,"A *Inscrição do Ocidente* apresenta o Céu e a Terra como:",["Soberano e ministro","Pai e mãe","Irmão mais velho e irmão mais novo","Ilusões"],"b","Abertura do texto.",["c03"]),
 SC(uid,3,"A fórmula «o princípio é um, as manifestações são distintas» responde à suspeita de que o texto:",["Negava a existência do qi","Apagava a diferença entre deveres próximos e distantes","Recusava o estudo","Defendia a lei penal"],"b","Objeção sobre o amor indistinto.",["c07","c05"],("ARGUMENTATION",)),
 TF(uid,4,"Zhang Zai identifica o seu Grande Vazio com o vazio budista.",False,"Ele recusa essa identificação.",["c07"],("CRITICAL_ANALYSIS",))],kind="OBJECTIVE",instr=OBJ)
dump('disciplines/F03/modules/m05.json',M("f03",5,"Filosofia indiana e neoconfuciana","Śaṅkara e a superposição; Rāmānuja e a crítica à ignorância; li, qi e a investigação das coisas; Zhang Zai e a Inscrição do Ocidente.",[u01,u02,u03,u04]))
json.dump([a01,a02,a03,a04],open('/home/user/gen/asm_f03_m05.json','w'),ensure_ascii=False)
