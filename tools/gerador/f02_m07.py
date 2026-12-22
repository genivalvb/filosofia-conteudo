import helpers  # F02 aprovada pela banca (R1, R2 e conferência, 2026-12-21)
from helpers import *
import json
MOD="f02.m07"
INT="Responda primeiro às questões objetivas. Na questão discursiva, escreva sem consultar os pontos esperados; eles aparecem depois do envio, com a rubrica, para a sua autoavaliação."
# ---------- u01
uid=MOD+".u01"
u01=U(MOD,1,"Epicuro: prazer, desejos e a morte",2,
["Situar as escolas helenísticas e a filosofia como cuidado da vida.",
 "Explicar a classificação dos desejos e a concepção de prazer na *Carta a Meneceu*.",
 "Reconstruir e avaliar o argumento de que a morte não é nada para nós."],
r"""
### O período helenístico

Depois da morte de Alexandre (323 a.C.), surgem em Atenas novas escolas: o Jardim de **Epicuro** (341–270 a.C.), o Pórtico dos estoicos e, mais tarde, a retomada do ceticismo. Embora divirjam, elas compartilham a ideia de que a filosofia é um modo de viver e um remédio para as perturbações da alma.

### A carta

A *Carta a Meneceu* foi conservada por Diógenes Laércio (Livro X, 122–135). Ela começa dizendo que nunca é cedo nem tarde para filosofar, pois nunca é cedo nem tarde para cuidar da saúde da alma (122). Os deuses existem, imortais e bem-aventurados, mas não como a multidão os imagina (123–124).

### A morte

«Acostuma-te a pensar que a morte não é nada para nós»: todo bem e todo mal estão na sensação, e a morte é a privação da sensação (124). Assim, a morte não diz respeito nem aos vivos nem aos mortos: quando nós somos, a morte não é; quando a morte é, nós não somos (125). Temer a morte pela dor que causará quando vier é tolice: o que não perturba quando está presente aflige em vão quando esperado.

### Desejos e prazer

Entre os desejos, uns são **naturais e necessários** (para a felicidade, para o bem-estar do corpo, para a vida), outros **naturais apenas**, outros **vazios** (127). O **prazer** é princípio e fim da vida feliz (128), mas não os prazeres dos devassos: é não sofrer no corpo nem ser perturbado na alma (131). Os nomes técnicos desses estados, ausência de perturbação (ataraxía) e ausência de dor (aponía), aparecem em outros lugares: *ataraxía* já em 128; e Diógenes Laércio, logo depois da carta (X 136), relata a distinção de Epicuro entre prazeres estáveis, como ataraxía e aponía, e prazeres em movimento. Por isso nem todo prazer deve ser escolhido, e o cálculo de vantagens e desvantagens cabe à **prudência**, maior bem e origem das demais virtudes (132). A fórmula do «quádruplo remédio» (os deuses não são de temer, a morte não é de temer, o bem é fácil de obter, o mal é fácil de suportar) é um resumo posterior da tradição epicurista, não uma frase da carta.
""",
[("ataraxia","Ataraxía","Ausência de perturbação na alma (*Carta a Meneceu* 128); com a aponía, o prazer epicurista."),
 ("aponia","Aponía","Ausência de dor no corpo."),
 ("desejos-epicuro","Classificação dos desejos","Naturais e necessários, naturais apenas e vazios (*Carta a Meneceu* 127)."),
 ("morte-nada","A morte não é nada para nós","Tese de que a morte, privação da sensação, não é bem nem mal para quem morre (124–125).")],
r"""
- Desejos: beber água quando se tem sede é natural e necessário; preferir um vinho caro é natural, mas não necessário; desejar fama ilimitada é vazio.
- O argumento da simetria, atribuído a Lucrécio, compara o tempo depois da morte com o tempo antes do nascimento. Ele é um desenvolvimento da tradição epicurista, não está na carta.
""",
["O argumento de 124–125 mostra que é irracional temer a morte?",
 "Ausência de dor e de perturbação é o mesmo que felicidade?",
 "Por que a prudência seria maior que a própria filosofia (132)?"],
[("ref.epicuro.meneceu","REQUIRED","INTRODUTORIA"),("ref.hadot.filosofia-antiga.integral","COMPLEMENTARY","INTERMEDIARIA")],
[("Por que, segundo Epicuro, a morte não é nada para nós?","Porque todo bem e mal está na sensação, e a morte é privação da sensação."),
 ("Quais são os três tipos de desejo?","Naturais e necessários, naturais apenas e vazios."),
 ("O que é o prazer para Epicuro?","Ausência de dor no corpo e de perturbação na alma."),
 ("O «quádruplo remédio» está na Carta a Meneceu?","Não; é um resumo posterior da tradição epicurista.")],
[T(uid,1,"READING","Ler a Carta a Meneceu","Leitura integral da carta.","Conhecer o texto na fonte.",
 "- Leia a carta (Diógenes Laércio X, 122–135).\n- No caderno, faça um resumo de leitura com as teses sobre os deuses, a morte, os desejos e o prazer.",
 60,["ref.epicuro.meneceu"],"Resumo de leitura registrado.","Conhecimento do texto.",["c03","c01"],RS("READING_SUMMARY")),
 T(uid,2,"LOGIC_EXERCISE","Reconstruir o argumento sobre a morte","Reconstrução de 124–125.","Analisar um argumento clássico.",
 "- Reconstrua o argumento em forma padrão.\n- Avalie a premissa de que todo bem e todo mal estão na sensação, com um contraexemplo possível.\n- Registre no caderno como argumento.",
 60,["ref.epicuro.meneceu"],"Argumento reconstruído.","Análise de argumento.",["c05","c13"],RS("ARGUMENT"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,3,"REFLECTION","Classificar os próprios desejos","Reflexão a partir de 127–132.","Aplicar a classificação dos desejos.",
 "- Liste alguns desejos comuns (sem dados pessoais sensíveis) e classifique-os segundo Epicuro.\n- Diga se a classificação ajuda a decidir o que fazer.\n- Registre no caderno como reflexão.",
 40,["ref.epicuro.meneceu"],"Reflexão registrada.","Reflexão fundamentada.",["c15","c08"],RS("REFLECTION"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação mista com construção de argumento.","Verificar a compreensão e a argumentação.","- Faça a avaliação depois das atividades.",60,[],"Avaliação da unidade enviada.","Evidência de argumentação.",["c05","c08"],{"assessmentId":"asmt."+uid},pre(uid,2,"A avaliação pressupõe a reconstrução."))])
a01=A(uid,"Avaliação — Epicuro",[
 SC(uid,1,"Segundo a carta, o prazer que é fim da vida feliz é:",["O dos banquetes e da devassidão","A ausência de dor no corpo e de perturbação na alma","A fama","O poder político"],"b","131.",["c03"],("INTERPRETATION",)),
 {**SC(uid,2,"Associe cada desejo à classe da *Carta a Meneceu*.",[],"a","",["c04"]),"type":"MATCHING",
  "options":[{"id":"d1","text":"Beber água quando se tem sede"},{"id":"d2","text":"Preferir um prato refinado"},{"id":"d3","text":"Desejar fama ilimitada"},{"id":"k1","text":"Natural e necessário"},{"id":"k2","text":"Natural apenas"},{"id":"k3","text":"Vazio"}],
  "answerKey":{"d1":"k1","d2":"k2","d3":"k3"},"explanationMarkdown":"127.","dimensions":["INTERPRETATION"]},
 TF(uid,3,"A fórmula do «quádruplo remédio» é uma frase da *Carta a Meneceu*.",False,"É um resumo posterior da tradição epicurista.",["c01"],("KNOWLEDGE",)),
 SC(uid,4,"A premissa central do argumento sobre a morte é que:",["Os deuses punem os mortos","Todo bem e todo mal estão na sensação","A alma é imortal","A vida é sofrimento"],"b","124.",["c05"],("ARGUMENTATION",)),
 DQ(uid,5,"ARGUMENT_CONSTRUCTION","É racional temer a morte? Construa um argumento para a sua resposta, com premissas explícitas, levando em conta o argumento de Epicuro (*Carta a Meneceu* 124–125). Você pode aceitá-lo, rejeitá-lo ou reformulá-lo; apresente a objeção mais forte à sua posição e responda a ela.",
  ["Reconstrui corretamente o argumento de Epicuro.","Enuncia uma tese clara e premissas explícitas.","Apresenta a objeção mais forte e responde a ela.","Distingue temer a morte de temer o morrer (a dor que o acompanha), ou discute essa distinção."],
  "rub.argumento","Qualquer posição pode obter o nível máximo; avalia-se o raciocínio, não a concordância com Epicuro nem com qualquer crença sobre a morte.",["c05","c13","c12"],("ARGUMENTATION","CRITICAL_ANALYSIS"))],rubric="rub.argumento",instr=INT)
# ---------- u02
uid=MOD+".u02"
u02=U(MOD,2,"Estoicismo: as partes da filosofia e a lógica",2,
["Expor a divisão estoica da filosofia em lógica, física e ética e as imagens que a ilustram (Diógenes Laércio VII 39–41).",
 "Reconhecer os cinco indemonstráveis de Crisipo (VII 79–81).",
 "Distinguir a lógica proposicional estoica da silogística de termos de Aristóteles."],
r"""
### O Pórtico

O estoicismo nasce com **Zenão de Cítio** (c. 334–262 a.C.), que ensinava no Pórtico Pintado (Stoá Poikílē) de Atenas. **Crisipo** (c. 280–206 a.C.) sistematizou a doutrina. Das obras dos primeiros estoicos restam só fragmentos e relatos, como os de Diógenes Laércio, que é uma fonte tardia (séc. III d.C.) e deve ser lida com cuidado.

### Três partes

Segundo Diógenes Laércio (VII 39–41), os estoicos dividiam a filosofia em **física**, **ética** e **lógica**, e as comparavam a um animal (a lógica são os ossos e os nervos; a ética, as carnes; a física, a alma), a um ovo (a lógica é a casca; a ética, a clara; a física, a gema) e a um campo fértil (a lógica é a cerca; a ética, o fruto; a física, a terra ou as árvores). Havia divergência entre eles sobre a ordem de ensino, e alguns diziam que as partes estavam misturadas.

Na física, os estoicos sustentavam que só os corpos existem propriamente e que o mundo é penetrado por uma razão (lógos) divina, que alguns identificavam com o destino. Esses temas reaparecem na ética (próxima unidade).

### A lógica de Crisipo

A lógica estoica trata de **proposições** inteiras ligadas por conectivos («se», «e», «ou»), enquanto a silogística de Aristóteles (estudada em F07) trata de relações entre **termos** («todo A é B»). Diógenes Laércio (VII 79–81) relata cinco esquemas de argumento que não precisam de demonstração, os **indemonstráveis**:

1. Se o primeiro, o segundo; o primeiro; logo, o segundo.
2. Se o primeiro, o segundo; não o segundo; logo, não o primeiro.
3. Não ao mesmo tempo o primeiro e o segundo; o primeiro; logo, não o segundo.
4. Ou o primeiro ou o segundo; o primeiro; logo, não o segundo.
5. Ou o primeiro ou o segundo; não o primeiro; logo, o segundo.

O exemplo clássico é «se é dia, há luz; é dia; logo, há luz». Em 4 e 5, o «ou» é exclusivo. Os dois primeiros correspondem ao que hoje se chama modus ponens e modus tollens. A avaliação da lógica estoica como antecessora da lógica proposicional moderna é do século XX; no século XIX predominou um juízo hostil, e por muito tempo ela foi conhecida só por relatos indiretos.
""",
[("tres-partes","Três partes da filosofia","Lógica, física e ética, na divisão estoica (Diógenes Laércio VII 39–41)."),
 ("indemonstraveis","Indemonstráveis","Cinco esquemas de argumento que, para os estoicos, não precisam de demonstração (VII 79–81)."),
 ("logica-proposicional","Lógica proposicional","Lógica das proposições inteiras e dos conectivos; os estoicos a desenvolveram na Antiguidade."),
 ("logos-estoico","Lógos estoico","Razão divina que penetra o mundo, na física estoica.")],
r"""
- Indemonstrável 3: «não é ao mesmo tempo dia e noite; é dia; logo, não é noite».
- Indemonstrável 4: «ou é dia ou é noite; é dia; logo, não é noite». Aqui o «ou» exclusivo é essencial: com o «ou» inclusivo, este esquema deixaria de ser válido.
- Indemonstrável 5: «ou é dia ou é noite; não é dia; logo, é noite». Este esquema é válido tanto com o «ou» exclusivo quanto com o inclusivo.
""",
["Por que a lógica seria a «cerca» do campo da filosofia?",
 "Que vantagem a lógica de proposições tem sobre a de termos? E desvantagem?",
 "Por que esses esquemas dispensariam demonstração?"],
[("ref.diogenes.vidas.7-39","REQUIRED","INTERMEDIARIA"),("ref.diogenes.vidas.7-79","REQUIRED","INTERMEDIARIA")],
[("Quais são as três partes da filosofia para os estoicos?","Lógica, física e ética."),
 ("Na imagem do ovo, o que é a lógica?","A casca."),
 ("Qual é o primeiro indemonstrável?","Se o primeiro, o segundo; o primeiro; logo, o segundo."),
 ("Em que a lógica estoica difere da silogística?","Trata de proposições e conectivos, não de relações entre termos.")],
[T(uid,1,"READING","Ler Diógenes Laércio VII 39–41 e 79–81","Leitura dos relatos sobre as partes da filosofia e os indemonstráveis.","Conhecer as fontes.",
 "- Leia os parágrafos indicados.\n- No caderno, faça um resumo de leitura com as três imagens e os cinco esquemas.",
 40,["ref.diogenes.vidas.7-39","ref.diogenes.vidas.7-79"],"Resumo de leitura registrado.","Conhecimento das fontes.",["c03","c01"],RS("READING_SUMMARY")),
 T(uid,2,"LOGIC_EXERCISE","Exercitar os indemonstráveis","Exercícios de reconhecimento e formalização.","Aplicar a lógica proposicional estoica.",
 "- Escreva dois exemplos seus para cada indemonstrável.\n- Formalize cada esquema com letras (p, q) e conectivos e verifique por tabela de verdade que é válido.\n- Mostre por que o 4.º deixa de ser válido com o «ou» inclusivo.\n- Registre no caderno como argumento.",
 90,["ref.diogenes.vidas.7-79"],"Exercícios registrados.","Domínio dos esquemas.",["c05","c06"],RS("ARGUMENT"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,3,"COMPARISON","Comparar a lógica estoica e a silogística","Comparação entre lógica de proposições e de termos.","Comparar duas lógicas antigas.",
 "- Escolha um argumento que se formule melhor na silogística e outro que se formule melhor nos indemonstráveis, e explique por quê.\n- Registre no caderno como comparação.",
 45,["ref.diogenes.vidas.7-79"],"Comparação registrada.","Comparação entre sistemas lógicos.",["c07","c05"],RS("COMPARISON"),pre(uid,2,"Pressupõe os exercícios.")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação objetiva.","Verificar o reconhecimento dos esquemas.","- Faça a avaliação depois das atividades.",30,[],"Avaliação da unidade enviada.","Evidência de compreensão.",["c05"],{"assessmentId":"asmt."+uid},pre(uid,2,"A avaliação pressupõe os exercícios."))])
a02=A(uid,"Avaliação — Partes da filosofia e lógica estoica",[
 {**SC(uid,1,"Associe, na imagem do ovo, cada parte da filosofia à parte do ovo.",[],"a","",["c02"]),"type":"MATCHING",
  "options":[{"id":"p1","text":"Lógica"},{"id":"p2","text":"Ética"},{"id":"p3","text":"Física"},{"id":"o1","text":"Casca"},{"id":"o2","text":"Clara"},{"id":"o3","text":"Gema"}],
  "answerKey":{"p1":"o1","p2":"o2","p3":"o3"},"explanationMarkdown":"Diógenes Laércio VII 40.","dimensions":["KNOWLEDGE"]},
 SC(uid,2,"«Se é dia, há luz; não há luz; logo, não é dia» é um exemplo do:",["Primeiro indemonstrável","Segundo indemonstrável","Terceiro indemonstrável","Quinto indemonstrável"],"b","Corresponde ao modus tollens.",["c05"],("ARGUMENTATION",)),
 SC(uid,3,"«Não é ao mesmo tempo dia e noite; é dia; logo, não é noite» é um exemplo do:",["Terceiro indemonstrável","Quarto indemonstrável","Primeiro indemonstrável","Segundo indemonstrável"],"a","Negação de conjunção.",["c05"],("ARGUMENTATION",)),
 TF(uid,4,"No quarto e no quinto indemonstráveis, o «ou» é exclusivo.",True,"Com o «ou» inclusivo, o quarto deixaria de ser válido.",["c05"],("CRITICAL_ANALYSIS",)),
 SC(uid,5,"A diferença central entre a lógica estoica e a silogística de Aristóteles é que a estoica:",["Não admite argumentos válidos","Trata de proposições ligadas por conectivos, não de relações entre termos","É posterior ao século XIX","Usa só exemplos matemáticos"],"b","Lógica proposicional × lógica de termos.",["c07","c02"],("KNOWLEDGE",))],kind="OBJECTIVE",instr=OBJ)
# ---------- u03
uid=MOD+".u03"
u03=U(MOD,3,"Estoicismo: Epicteto e o que depende de nós",2,
["Explicar a distinção entre o que depende e o que não depende de nós (*Manual* 1).",
 "Interpretar a tese de que nos perturbam os juízos, não as coisas (*Manual* 5) e a aceitação dos acontecimentos (*Manual* 8).",
 "Comparar a ética de Epicteto com o diagnóstico budista do sofrimento."],
r"""
### Epicteto

**Epicteto** (c. 50–c. 135 d.C.) nasceu escravo, estudou com o estoico Musônio Rufo e, depois de liberto, ensinou em Nicópolis, no Épiro. Não escreveu: o *Manual* (Encheirídion) e as *Diatribes* foram registrados por seu aluno Arriano.

### O que depende de nós

O *Manual* começa (cap. 1): das coisas, umas dependem de nós, outras não. Dependem de nós o juízo, o impulso, o desejo, a aversão: em suma, as nossas próprias ações. Não dependem de nós o corpo, os bens, a reputação, os cargos. As primeiras são por natureza livres; as segundas, fracas, servis, alheias. Quem toma o alheio por próprio será impedido, se lamentará e culpará deuses e homens.

### Os juízos

No cap. 5: não são as coisas que perturbam as pessoas, mas os **juízos** sobre as coisas. A morte não é terrível, pois do contrário também teria parecido assim a Sócrates; terrível é o juízo de que a morte é terrível. Quando estamos perturbados, devemos culpar os nossos juízos, não os outros.

### Querer o que acontece

No cap. 8: não procure que os acontecimentos aconteçam como você quer, mas queira que aconteçam como acontecem, e a sua vida fluirá bem. A frase supõe a física estoica: o curso do mundo é ordenado pela razão (lógos), e concordar com ele é viver segundo a natureza.

### Leituras

Críticos antigos e modernos perguntam se a distinção não leva à passividade política e se uma pessoa escravizada deveria aceitar a escravidão. Defensores lembram que, para os estoicos, as próprias ações (inclusive a de agir contra a injustiça) dependem de nós. A questão permanece debatida.
""",
[("eph-hemin","O que depende de nós","Juízo, impulso, desejo e aversão: as nossas próprias ações (*Manual* 1)."),
 ("juizos","Juízos (dógmata)","Opiniões sobre as coisas que, segundo Epicteto, são a fonte da perturbação (*Manual* 5)."),
 ("viver-natureza","Viver segundo a natureza","Ideal estoico de concordar com a ordem racional do mundo.")],
r"""
- Um voo atrasado: o atraso não depende de nós; o juízo «é uma catástrofe» e o que fazemos com o tempo dependem.
- A morte segundo Sócrates: Epicteto usa o comportamento de Sócrates no *Fédon* como evidência de que a morte não é terrível por si mesma.
""",
["A distinção entre o que depende e o que não depende de nós é nítida?",
 "Aceitar o que acontece é o mesmo que resignar-se?",
 "Os juízos são mesmo a única fonte da perturbação?"],
[("ref.epicteto.manual.1-8","REQUIRED","INTRODUTORIA"),("ref.sutta.sn56-11","COMPLEMENTARY","INTERMEDIARIA")],
[("O que depende de nós, segundo Manual 1?","Juízo, impulso, desejo e aversão: as nossas próprias ações."),
 ("O que perturba as pessoas, segundo Manual 5?","Os juízos sobre as coisas, não as coisas."),
 ("Que exemplo Epicteto usa para mostrar que a morte não é terrível?","Sócrates, para quem a morte não pareceu terrível."),
 ("O que aconselha Manual 8?","Querer que os acontecimentos aconteçam como acontecem.")],
[T(uid,1,"READING","Ler o Manual, caps. 1, 5 e 8","Leitura dos capítulos indicados.","Conhecer o texto na fonte.",
 "- Leia os capítulos 1, 5 e 8 e, de modo corrido, os capítulos 1 a 10.\n- No caderno, faça um resumo de leitura com as três teses.",
 45,["ref.epicteto.manual.1-8"],"Resumo de leitura registrado.","Conhecimento do texto.",["c03","c08"],RS("READING_SUMMARY")),
 T(uid,2,"INTERPRETATION","Interpretar «não as coisas, mas os juízos»","Interpretação de *Manual* 5.","Ler com cuidado uma tese central.",
 "- Explique em meia página a tese do cap. 5 e o papel do exemplo de Sócrates.\n- Registre no caderno como nota.",
 40,["ref.epicteto.manual.1-8"],"Interpretação registrada.","Interpretação fundamentada.",["c03","c04"],RS("NOTE"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,3,"COMPARISON","Comparar Epicteto e as Quatro Nobres Verdades","Comparação entre o estoicismo e o budismo sobre a perturbação.","Comparar tradições sobre o sofrimento e a sua origem.",
 "- Compare *Manual* 1, 5 e 8 com SN 56.11: o que causa a perturbação ou o sofrimento, e qual é o remédio em cada texto.\n- Registre no caderno como comparação.",
 50,["ref.epicteto.manual.1-8","ref.sutta.sn56-11"],"Comparação registrada.","Comparação entre tradições.",["c07","c08"],RS("COMPARISON"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,4,"DEBATE","Debater o risco de passividade","Debate escrito sobre a crítica à ética de Epicteto.","Examinar uma objeção e as respostas.",
 "- Escreva a objeção de que a distinção do cap. 1 leva à passividade diante da injustiça e a melhor resposta estoica que você conseguir formular.\n- Diga qual das duas lhe parece mais forte.\n- Registre no caderno como discordância.",
 45,["ref.epicteto.manual.1-8"],"Debate registrado.","Exame de objeção e resposta.",["c13","c12"],RS("DISAGREEMENT"),pre(uid,2,"Pressupõe a interpretação.")),
 T(uid,5,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação mista com comparação.","Verificar a compreensão e a comparação.","- Faça a avaliação depois das atividades.",55,[],"Avaliação da unidade enviada.","Evidência de comparação.",["c07","c03"],{"assessmentId":"asmt."+uid},pre(uid,3,"A avaliação pressupõe a comparação."))])
a03=A(uid,"Avaliação — Epicteto",[
 SC(uid,1,"Segundo *Manual* 1, depende de nós:",["A reputação","O juízo","O corpo","Os cargos"],"b","Juízo, impulso, desejo e aversão.",["c03"],("KNOWLEDGE",)),
 SC(uid,2,"A tese de *Manual* 5 é que:",["As coisas perturbam as pessoas","Os juízos sobre as coisas perturbam as pessoas","Os deuses perturbam as pessoas","Nada perturba ninguém"],"b","Exemplo da morte e de Sócrates.",["c03"],("INTERPRETATION",)),
 TF(uid,3,"O *Manual* de Epicteto não foi escrito de próprio punho por ele, mas vem do registro de Arriano.",True,"Foi registrado por Arriano.",["c01"],("KNOWLEDGE",)),
 SC(uid,4,"O conselho de *Manual* 8 pressupõe, na doutrina estoica:",["Que o mundo é caótico","Que o curso do mundo é ordenado pela razão","Que o prazer é o bem","Que nada existe"],"b","Ligação entre ética e física.",["c03","c02"],("CRITICAL_ANALYSIS",)),
 DQ(uid,5,"AUTHOR_COMPARISON","Compare o diagnóstico da perturbação em Epicteto (*Manual* 1, 5 e 8) com o diagnóstico do sofrimento nas Quatro Nobres Verdades (SN 56.11). Qual é a causa e qual é o remédio em cada texto? Onde se aproximam e onde divergem? Justifique com os textos.",
  ["Apresenta com fidelidade as teses de Epicteto, com localizadores.","Apresenta com fidelidade a segunda e a quarta verdades.","Identifica convergências (papel do desejo e do juízo) e divergências (física estoica, caminho óctuplo, metas diferentes).","Descreve cada tradição nos seus termos, sem reduzir uma à outra."],
  "rub.comparacao","Qualquer conclusão fundamentada pode obter o nível máximo; não se pede adesão a nenhuma das doutrinas.",["c07","c08"],("INTERPRETATION","CRITICAL_ANALYSIS"))],rubric="rub.comparacao",instr=INT)
# ---------- u04
uid=MOD+".u04"
u04=U(MOD,4,"Ceticismo pirrônico: Sexto Empírico",2,
["Explicar a classificação de Sexto dos filósofos (dogmáticos, acadêmicos e céticos) e a definição de ceticismo (*HP* I 1–10).",
 "Explicar a relação entre equipolência, suspensão do juízo e tranquilidade.",
 "Reconstruir os cinco modos de Agripa (I 164–177) e compará-los com o capítulo 2 do *Zhuangzi*."],
r"""
### Sexto Empírico

**Sexto Empírico** (séc. II–III d.C., datação aproximada), médico, é a principal fonte do ceticismo pirrônico, que se reportava a **Pirro de Élis** (c. 360–270 a.C.). As *Hipotiposes pirrônicas* (*Esboços do pirronismo*) apresentam o ceticismo como uma prática, não como uma doutrina.

### Três tipos de filósofos

Quem investiga, diz Sexto, ou encontra o que procura, ou nega que se possa encontrar, ou continua procurando (I 1–4). Os **dogmáticos** (como Aristóteles e os estoicos) dizem ter encontrado; os **acadêmicos** dizem que não se pode apreender; os **céticos** continuam investigando.

### Equipolência e suspensão

O ceticismo é a capacidade de opor aparências e pensamentos de todas as maneiras, de modo que, pela **equipolência** (isosthéneia) dos argumentos opostos, chegamos à **suspensão do juízo** (epokhḗ) e, depois, à **tranquilidade** (ataraxía) (I 8–10). Sexto conta que o pintor Apeles, não conseguindo pintar a espuma de um cavalo, atirou a esponja contra o quadro, e a marca da esponja produziu a espuma (I 28–29): a tranquilidade veio por acaso, depois da suspensão, não como resultado de encontrar a verdade.

### Como vive o cético

O cético não fica paralisado: vive seguindo as **aparências**, sem afirmar que são verdadeiras, guiado pela natureza, pela necessidade das afecções, pelas leis e costumes e pelas artes (I 21–24).

### Os cinco modos de Agripa

Sexto apresenta cinco modos atribuídos a Agripa (I 164–177): **desacordo** (sobre qualquer questão há divergência sem solução), **regresso ao infinito** (toda prova exige outra prova), **relatividade** (algo aparece de certo modo em relação a quem julga e ao que o acompanha), **hipótese** (o dogmático parte de algo sem prova) e **círculo** (o que deveria provar precisa ser provado pelo que se quer provar). Os modos formam um sistema: diante de qualquer tese, o dogmático cai em regresso, em hipótese ou em círculo. O problema reaparece na epistemologia moderna como trilema da justificação.

### Uma comparação

No capítulo 2 do *Zhuangzi* (estudado no m03), as disputas entre confucianos e moístas mostram que cada um afirma o que o outro nega, e o texto pergunta quem poderia arbitrar. O texto chinês e Sexto se aproximam no uso do desacordo, mas se o *Zhuangzi* é cético, e em que sentido, é discutido.
""",
[("isostheneia","Isosthéneia (equipolência)","Igual força de argumentos opostos."),
 ("epoche","Epokhḗ (suspensão do juízo)","Estado em que não se afirma nem se nega (*HP* I 8–10)."),
 ("modos-agripa","Cinco modos de Agripa","Desacordo, regresso ao infinito, relatividade, hipótese e círculo (*HP* I 164–177)."),
 ("aparencias","Viver segundo as aparências","Critério prático do cético, sem afirmar a verdade do que aparece (I 21–24).")],
r"""
- Regresso: «por que você acredita nisso?» — «por causa disso» — «e por que acredita nisso?»... Em algum momento ou se para sem razão (hipótese), ou se volta ao começo (círculo), ou não se para (regresso).
- Apeles e a esponja: a tranquilidade aparece quando se desiste de forçar o resultado, não quando se o obtém.
""",
["O ceticismo pirrônico é coerente consigo mesmo?",
 "Viver segundo as aparências basta para agir?",
 "Os modos de Agripa têm resposta?"],
[("ref.sexto.hp.1","REQUIRED","INTERMEDIARIA"),("ref.zhuangzi.1-2","COMPLEMENTARY","INTERMEDIARIA")],
[("Quais são os três tipos de filósofos segundo Sexto?","Dogmáticos, acadêmicos e céticos."),
 ("O que leva à suspensão do juízo?","A equipolência dos argumentos opostos."),
 ("O que ilustra a história de Apeles?","Que a tranquilidade vem por acaso depois da suspensão."),
 ("Quais são os cinco modos de Agripa?","Desacordo, regresso ao infinito, relatividade, hipótese e círculo.")],
[T(uid,1,"READING","Ler as Hipotiposes I 1–30 e 164–177","Leitura das passagens indicadas.","Conhecer o texto na fonte.",
 "- Leia *HP* I 1–30 e 164–177.\n- No caderno, faça um resumo de leitura com a definição de ceticismo, o modo de vida e os cinco modos.",
 75,["ref.sexto.hp.1"],"Resumo de leitura registrado.","Conhecimento do texto.",["c03","c09"],RS("READING_SUMMARY")),
 T(uid,2,"LOGIC_EXERCISE","Aplicar os modos de Agripa","Aplicação dos modos a uma tese.","Testar o trilema da justificação.",
 "- Escolha uma tese comum (por exemplo, «a Terra gira em torno do Sol») e simule a cadeia de justificações até cair em regresso, hipótese ou círculo.\n- Diga se há saída e qual.\n- Registre no caderno como argumento.",
 60,["ref.sexto.hp.1"],"Exercício registrado.","Análise de justificação.",["c05","c09"],RS("ARGUMENT"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,3,"COMPARISON","Comparar Sexto e o Zhuangzi","Comparação sobre o desacordo e a suspensão.","Comparar tradições sobre o ceticismo.",
 "- Compare o modo do desacordo em Sexto com a discussão das disputas no cap. 2 do *Zhuangzi*: de onde parte cada um e aonde quer chegar.\n- Registre no caderno como comparação.",
 50,["ref.sexto.hp.1","ref.zhuangzi.1-2"],"Comparação registrada.","Comparação entre tradições.",["c07","c09"],RS("COMPARISON"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação objetiva.","Verificar a compreensão do ceticismo.","- Faça a avaliação depois das atividades.",30,[],"Avaliação da unidade enviada.","Evidência de compreensão.",["c09"],{"assessmentId":"asmt."+uid},pre(uid,2,"A avaliação pressupõe o exercício."))])
a04=A(uid,"Avaliação — Ceticismo pirrônico",[
 SC(uid,1,"Segundo Sexto, os céticos se distinguem dos acadêmicos porque:",["Dizem ter encontrado a verdade","Continuam investigando, sem afirmar nem negar que se possa encontrar","Negam que algo exista","Afirmam dogmaticamente que nada pode ser apreendido"],"b","I 1–4.",["c02"],("KNOWLEDGE",)),
 {**SC(uid,2,"Ordene as etapas do caminho cético segundo *HP* I 8–10.",[],"a","",["c03"]),"type":"ORDERING",
  "options":[{"id":"o1","text":"Opor aparências e pensamentos"},{"id":"o2","text":"Equipolência"},{"id":"o3","text":"Suspensão do juízo"},{"id":"o4","text":"Tranquilidade"}],
  "answerKey":["o1","o2","o3","o4"],"explanationMarkdown":"I 8–10.","dimensions":["INTERPRETATION"]},
 SC(uid,3,"«Para provar A uso B, e para provar B uso A» corresponde ao modo:",["Da hipótese","Do círculo","Do desacordo","Da relatividade"],"b","I 169.",["c05","c06"],("ARGUMENTATION",)),
 TF(uid,4,"Para Sexto, o cético vive sem nenhum critério de ação.",False,"Vive segundo as aparências (I 21–24).",["c03"],("INTERPRETATION",)),
 SC(uid,5,"Uma objeção clássica ao ceticismo pirrônico afirma que ele é autorrefutante. A resposta de Sexto que melhor se apoia no texto é que o cético:",["Afirma dogmaticamente que nada se sabe","Relata o que lhe aparece, sem afirmar que é verdade","Aceita a objeção e abandona o ceticismo","Recorre à autoridade de Pirro"],"b","O cético não faz asserções dogmáticas.",["c13","c09"],("CRITICAL_ANALYSIS",))],kind="OBJECTIVE",instr=OBJ)
# ---------- u05
uid=MOD+".u05"
u05=U(MOD,5,"Plotino: o Belo e o Uno",2,
["Situar o neoplatonismo e as *Enéadas*.",
 "Interpretar a crítica à beleza como simetria e o retorno da alma ao Belo (*Enéadas* I.6).",
 "Explicar as três hipóstases (Uno, Intelecto, Alma) em *Enéadas* V.1 e compará-las com o *Banquete*."],
r"""
### Plotino

**Plotino** (c. 204/5–270 d.C.), nascido no Egito segundo a tradição, estudou em Alexandria com Amônio Sacas e ensinou em Roma. Os seus tratados foram organizados por seu aluno **Porfírio** em seis grupos de nove, as *Enéadas*. Plotino se via como intérprete de Platão; a palavra «neoplatonismo» é uma classificação moderna.

### Sobre o belo (I.6)

O tratado I.6, provavelmente o primeiro que Plotino escreveu, começa criticando a tese corrente de que a beleza é **simetria** das partes: se fosse, as coisas simples (uma cor, a luz, o ouro, um relâmpago) não seriam belas, e são (I.6.1). As coisas são belas por participarem de uma **forma** (I.6.2). E há belezas mais altas, das ações, das ciências e das virtudes. Para vê-las, a alma precisa purificar-se: o tratado convida a uma «fuga» para a pátria, como a de Ulisses (I.6.8), e a esculpir a própria estátua, tirando o supérfluo até brilhar a virtude (I.6.9). Pois nunca um olho viu o sol sem tornar-se semelhante ao sol, nem uma alma veria o belo sem tornar-se bela (I.6.9).

### As três hipóstases (V.1)

Em V.1, Plotino pergunta por que as almas esqueceram o seu pai, o deus: por **audácia** (tólma), pelo desejo de pertencer a si mesmas, afastaram-se e passaram a admirar as coisas daqui (V.1.1). Para fazê-las voltar, ele expõe três realidades primeiras (hipóstases): o **Uno**, princípio além do ser e do pensamento; o **Intelecto** (noûs), que contém as Formas e pensa a si mesmo; e a **Alma**, que anima e ordena o mundo sensível. Plotino sustenta que essa doutrina não é nova, mas já estava em Platão (V.1.8).

### Uma herança

A relação entre o Uno e o Bem «além do ser» da *República* (509b) e entre a subida de I.6 e a escada de Diotima é explícita nos textos de Plotino. Quanto ele interpreta Platão fielmente e quanto o transforma é uma questão debatida.
""",
[("uno","O Uno","Primeiro princípio de Plotino, além do ser e do pensamento."),
 ("nous-plotino","Intelecto (noûs)","Segunda hipóstase, que contém as Formas e pensa a si mesma."),
 ("alma-mundo","Alma","Terceira hipóstase, que anima e ordena o mundo sensível."),
 ("tolma","Tólma (audácia)","Desejo da alma de pertencer a si mesma, causa do afastamento (V.1.1).")],
r"""
- A objeção à simetria em termos atuais: uma única nota musical ou uma cor intensa podem parecer belas sem ter partes proporcionais.
- «Esculpir a própria estátua»: imagem de um trabalho de si sobre si, que Hadot relaciona com os exercícios espirituais da filosofia antiga.
""",
["A crítica à simetria é convincente?",
 "O que significa tornar-se belo para ver o belo?",
 "Plotino interpreta ou transforma Platão?"],
[("ref.plotino.1-6","REQUIRED","AVANCADA"),("ref.plotino.5-1","REQUIRED","AVANCADA"),("ref.platao.banquete.201-212","COMPLEMENTARY","INTERMEDIARIA"),("ref.hadot.filosofia-antiga.integral","COMPLEMENTARY","INTERMEDIARIA")],
[("Por que, para Plotino, a beleza não é só simetria?","Porque coisas simples (uma cor, a luz, o ouro) seriam excluídas, e são belas."),
 ("Que imagem I.6.9 usa para o trabalho sobre si?","Esculpir a própria estátua."),
 ("Quais são as três hipóstases?","O Uno, o Intelecto e a Alma."),
 ("Por que as almas esqueceram o pai, segundo V.1.1?","Por audácia (tólma), desejo de pertencer a si mesmas.")],
[T(uid,1,"READING","Ler as Enéadas I.6 e V.1","Leitura dos tratados indicados.","Conhecer os textos na fonte.",
 "- Leia I.6 integralmente e V.1, caps. 1–7.\n- No caderno, faça um resumo de leitura com a crítica à simetria, a subida da alma e as três hipóstases.",
 90,["ref.plotino.1-6","ref.plotino.5-1"],"Resumo de leitura registrado.","Conhecimento dos textos.",["c03","c01"],RS("READING_SUMMARY")),
 T(uid,2,"INTERPRETATION","Interpretar o argumento contra a simetria","Interpretação de I.6.1–2.","Ler com cuidado um argumento estético.",
 "- Reconstrua o argumento contra a simetria e explique a alternativa da participação na forma.\n- Registre no caderno como nota.",
 45,["ref.plotino.1-6"],"Interpretação registrada.","Interpretação fundamentada.",["c03","c05"],RS("NOTE"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,3,"COMPARISON","Comparar Plotino e Diotima","Comparação entre a subida de I.6 e a escada do *Banquete*.","Comparar um autor com a sua fonte.",
 "- Compare a subida ao Belo em I.6 com a escada de *Banquete* 210a–212a: etapas, papel do corpo e o que se encontra no fim.\n- Registre no caderno como comparação.",
 50,["ref.plotino.1-6","ref.platao.banquete.201-212"],"Comparação registrada.","Comparação entre autores.",["c07","c03"],RS("COMPARISON"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação mista com interpretação de texto.","Verificar a interpretação.","- Faça a avaliação depois das atividades.",60,[],"Avaliação da unidade enviada.","Evidência de interpretação.",["c03"],{"assessmentId":"asmt."+uid},pre(uid,2,"A avaliação pressupõe a interpretação."))])
a05=A(uid,"Avaliação — Plotino",[
 SC(uid,1,"As *Enéadas* foram organizadas:",["Pelo próprio Plotino, em ordem cronológica","Por Porfírio, em seis grupos de nove tratados","Por Amônio Sacas","Por editores do século XIX"],"b","Organização de Porfírio.",["c01"],("KNOWLEDGE",)),
 SC(uid,2,"O argumento de I.6.1 contra a beleza como simetria apoia-se em que:",["Nada é simétrico","Coisas simples, sem partes, também são belas","A simetria é feia","Só a alma é bela"],"b","Cor, luz, ouro, relâmpago.",["c05","c03"],("ARGUMENTATION",)),
 {**SC(uid,3,"Ordene as hipóstases de Plotino, da primeira à terceira.",[],"a","",["c02"]),"type":"ORDERING",
  "options":[{"id":"o1","text":"O Uno"},{"id":"o2","text":"O Intelecto"},{"id":"o3","text":"A Alma"}],
  "answerKey":["o1","o2","o3"],"explanationMarkdown":"*Enéadas* V.1.","dimensions":["KNOWLEDGE"]},
 TF(uid,4,"«Neoplatonismo» é o nome que Plotino dava à sua própria escola.",False,"É uma classificação moderna; ele se via como intérprete de Platão.",["c01"],("KNOWLEDGE",)),
 DQ(uid,5,"TEXT_INTERPRETATION","Interprete *Enéadas* I.6.9: o que significa a imagem de esculpir a própria estátua e a afirmação de que nenhum olho veria o sol sem tornar-se semelhante a ele? Relacione a passagem com a escada de Diotima no *Banquete* e indique o que é interpretação sua.",
  ["Explica a imagem da estátua como purificação e trabalho sobre si.","Explica a exigência de semelhança entre quem vê e o que é visto.","Relaciona com a escada de Diotima, indicando semelhanças e diferenças.","Usa localizadores e marca o que é interpretação."],
  "rub.interpretacao","Qualquer leitura fundamentada pode obter o nível máximo; não se pede adesão à doutrina de Plotino.",["c03","c07"],("INTERPRETATION",))],rubric="rub.interpretacao",instr=INT)
dump('disciplines/F02/modules/m07.json',M("f02",7,"Filosofias helenísticas e neoplatonismo","Epicuro e a morte, as partes da filosofia e a lógica proposicional estoica, a ética de Epicteto, o ceticismo pirrônico de Sexto Empírico e Plotino.",[u01,u02,u03,u04,u05]))
json.dump([a01,a02,a03,a04,a05],open('/home/user/gen/asm_f02_m07.json','w'),ensure_ascii=False)
