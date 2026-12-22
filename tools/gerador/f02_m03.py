import helpers  # F02 aprovada pela banca (R1, R2 e conferência, 2026-12-21)
from helpers import *
import json
MOD="f02.m03"
INT="Responda primeiro às questões objetivas. Na questão discursiva, escreva sem consultar os pontos esperados; eles aparecem depois do envio, com a rubrica, para a sua autoavaliação."
# ---------- u01
uid=MOD+".u01"
u01=U(MOD,1,"Confúcio: humanidade, ritual e governo pela virtude",2,
["Explicar as noções de ren (humanidade), li (ritual) e junzi (pessoa exemplar) nos *Analectos*.",
 "Interpretar a tese do governo pela virtude e pelos ritos (2.1, 2.3) e a retificação dos nomes (13.3).",
 "Discutir o caso do pai que furta uma ovelha (13.18) como problema de lealdade familiar e justiça pública."],
r"""
### Uma nota de periodização

Chamamos este pensamento de «clássico» e o estudamos em Filosofia Antiga porque os seus textos fundadores foram compostos, em grande parte, entre os séculos VI e III a.C., na mesma época da filosofia grega clássica. A divisão europeia em «Antiguidade» e «Idade Média», porém, não organiza a história chinesa, que costuma ser periodizada por dinastias e por períodos como o das Primaveras e Outonos e o dos Reinos Combatentes. Os textos também foram compilados e editados ao longo de séculos.

### Um texto de conversas

Os *Analectos* (*Lunyu*) reúnem falas atribuídas a Confúcio (Kongzi, tradicionalmente 551–479 a.C.) e a discípulos, compiladas por gerações posteriores; quanto reflete o Confúcio histórico e quando cada parte foi composta são questões discutidas. O texto não argumenta como um tratado: oferece respostas curtas, muitas vezes diferentes conforme o interlocutor.

### Ren, li e junzi

- **Ren**, traduzido por humanidade, benevolência ou bondade autoritativa, é a virtude central. Em 12.1, Confúcio diz a Yan Hui que ren é «vencer a si mesmo e retornar ao ritual»; em 12.2, a Zhonggong, entre outras coisas, que é não impor aos outros o que não se deseja para si.
- **Li**, o ritual, abrange cerimônias religiosas, etiqueta e formas de respeito na família e na vida pública. Para Confúcio, os ritos educam o sentimento e dão forma às relações.
- O **junzi**, a pessoa exemplar (literalmente «filho de senhor»), é definido pela virtude, não pelo nascimento: uma mudança de sentido que o próprio texto promove.

### Governar pela virtude

Em 2.1, quem governa pela virtude é como a estrela polar, que fica no seu lugar enquanto as outras giram ao redor. Em 2.3: se o povo for conduzido por ordens e mantido em linha por castigos, evitará as punições, mas sem senso de vergonha; se for conduzido pela virtude e mantido em linha pelos ritos, terá vergonha e se corrigirá. Em 13.3, governar começa por **retificar os nomes**: se os nomes não correspondem às coisas, a linguagem falha, os ritos e a música não florescem e os castigos não são justos.

### Um caso difícil

Em 13.18, o duque de She conta que na sua terra há um homem tão íntegro que, quando o pai furtou uma ovelha, testemunhou contra ele. Confúcio responde que na sua terra os íntegros são diferentes: o pai encobre o filho, o filho encobre o pai, e a integridade está nisso. A passagem é discutida até hoje: defesa de uma ética de relações próximas, conflito com a imparcialidade da lei, ou observação sobre o que a lei pode exigir das famílias.
""",
[("ren","Ren","Humanidade ou benevolência, a virtude central dos *Analectos*."),
 ("li","Li","Ritual: cerimônias, etiqueta e formas de respeito que educam o sentimento."),
 ("junzi","Junzi","Pessoa exemplar, definida pela virtude e não pelo nascimento."),
 ("retificacao-nomes","Retificação dos nomes","Fazer os nomes corresponderem às coisas e às funções, condição do bom governo (13.3).")],
r"""
- 2.3 aplicado hoje: uma escola que só multa os alunos por atraso pode reduzir os atrasos sem criar respeito pelo horário; uma que cultiva o hábito e o exemplo busca outra coisa. A comparação é nossa, não do texto.
- Retificar os nomes: chamar de «consulta pública» uma reunião em que nada pode ser mudado seria um caso de nomes que não correspondem às coisas (aplicação nossa de 13.3, não do texto).
""",
["Governar pela virtude é uma alternativa à lei ou um complemento dela?",
 "Como você responderia ao caso de 13.18? Que valores estão em conflito?",
 "O ritual educa ou apenas conforma?"],
[("ref.confucio.analectos.f02","REQUIRED","INTERMEDIARIA"),("ref.vannorden.introducao.integral","COMPLEMENTARY","INTRODUTORIA")],
[("O que é ren?","A virtude da humanidade ou benevolência."),
 ("O que diz 2.3 sobre leis e castigos?","Evitam as punições, mas sem senso de vergonha; a virtude e os ritos geram vergonha e correção."),
 ("O que é a retificação dos nomes?","Fazer os nomes corresponderem às coisas e funções."),
 ("Como se define o junzi?","Pela virtude, não pelo nascimento.")],
[T(uid,1,"READING","Ler passagens dos Analectos","Leitura de 2.1, 2.3, 4.15, 12.1, 12.2, 13.3 e 13.18.","Conhecer as noções centrais na fonte.",
 "- Leia as passagens indicadas.\n- No caderno, faça um resumo de leitura com uma frase sua para cada passagem e as noções que ela usa.",
 60,["ref.confucio.analectos.f02"],"Resumo de leitura registrado.","Conhecimento das noções confucianas.",["c03","c02"],RS("READING_SUMMARY")),
 T(uid,2,"INTERPRETATION","Interpretar 2.3 e 13.3","Interpretação da teoria do governo.","Ler duas passagens em conjunto.",
 "- Explique em uma página como 2.3 e 13.3 se relacionam numa teoria do governo.\n- Registre no caderno como nota.",
 45,["ref.confucio.analectos.f02"],"Interpretação registrada.","Leitura sistemática de passagens curtas.",["c03","c04"],RS("NOTE"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,3,"REFLECTION","Discutir o caso de 13.18","Reflexão sobre lealdade familiar e justiça.","Examinar um caso moral difícil.",
 "- Apresente duas leituras de 13.18 e diga qual lhe parece mais forte e por quê.\n- Registre no caderno como reflexão.",
 40,["ref.confucio.analectos.f02"],"Reflexão registrada.","Exame imparcial de um caso difícil.",["c04","c13"],RS("REFLECTION")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação objetiva.","Verificar as noções confucianas.","- Faça a avaliação depois das atividades.",25,[],"Avaliação da unidade enviada.","Evidência de compreensão.",["c03"],{"assessmentId":"asmt."+uid},pre(uid,2,"A avaliação pressupõe a interpretação."))])
a01=A(uid,"Avaliação — Confúcio",[
 {**SC(uid,1,"Associe cada noção ao seu sentido.",[],"a","",["c02"]),"type":"MATCHING",
  "options":[{"id":"n1","text":"Ren"},{"id":"n2","text":"Li"},{"id":"n3","text":"Junzi"},{"id":"x1","text":"Humanidade, benevolência"},{"id":"x2","text":"Ritual"},{"id":"x3","text":"Pessoa exemplar"}],
  "answerKey":{"n1":"x1","n2":"x2","n3":"x3"},"explanationMarkdown":"Noções centrais dos *Analectos*.","dimensions":["KNOWLEDGE"]},
 SC(uid,2,"Segundo 2.3, governar por ordens e castigos leva o povo a:",["Ter vergonha e se corrigir","Evitar as punições sem senso de vergonha","Revoltar-se","Estudar os ritos"],"b","A virtude e os ritos geram vergonha e correção.",["c03"],("INTERPRETATION",)),
 SC(uid,3,"A retificação dos nomes (13.3) é condição de:",["Uma boa poesia","Linguagem eficaz, ritos, música e castigos justos","Riqueza do Estado","Vitória na guerra"],"b","A cadeia de 13.3.",["c03"],("INTERPRETATION",)),
 TF(uid,4,"Há consenso de que os *Analectos* reproduzem fielmente as palavras do Confúcio histórico.",False,"São uma compilação posterior; autoria e datação de partes são discutidas.",["c01","c03"],("CRITICAL_ANALYSIS",)),
 SC(uid,5,"Em 13.18, Confúcio afirma que, na sua terra, os íntegros:",["Denunciam os pais","Encobrem-se mutuamente pai e filho","Fogem da justiça","Pagam a ovelha"],"b","A passagem é objeto de leituras divergentes.",["c03"],("KNOWLEDGE",))],kind="OBJECTIVE",instr=OBJ)
# ---------- u02
uid=MOD+".u02"
u02=U(MOD,2,"Mozi e o cuidado inclusivo",2,
["Reconstruir o argumento moísta de que a desordem nasce da parcialidade (*Mozi* 14–16).",
 "Explicar o critério do benefício e a proposta do cuidado inclusivo (jian ai).",
 "Comparar a crítica moísta ao confucionismo com a resposta confuciana."],
r"""
### Contra a parcialidade

A escola moísta, fundada por Mo Di no século V a.C., foi a principal rival dos confucianos durante séculos. Nos capítulos 14 a 16 do *Mozi*, que chegaram até nós em três versões, o argumento começa como o de um médico: para curar a desordem do mundo, é preciso saber a sua causa. Ladrões roubam outras casas porque amam a sua e não a dos outros; senhores atacam outros Estados porque amam o seu e não os outros. A causa da desordem é a **parcialidade** (bie).

### Cuidado inclusivo

A solução é substituir a parcialidade pelo **cuidado inclusivo** (jian ai, às vezes traduzido por «amor universal»): considerar os outros Estados como o próprio, as outras famílias como a própria. O critério para avaliar doutrinas e práticas é o **benefício** (li 利) para o mundo: o que traz ordem, riqueza e população. Os moístas defendem também a frugalidade e criticam os ritos fúnebres prolongados e a música caríssima dos nobres, que gastam o que o povo precisa.

### Objeções e respostas

O próprio texto discute objeções: o cuidado inclusivo seria impossível ou contrário à piedade filial. A resposta (no cap. 16) é que um filho que quer o bem dos pais deve desejar que os outros também cuidem dos seus pais, e isso se consegue cuidando dos pais dos outros. Os confucianos responderam que o cuidado deve ter graus, começando pela família: Mêncio acusa os moístas de, ao não reconhecer pai, comportarem-se como animais. Se jian ai exige igual intensidade de afeto ou só igual consideração é questão de interpretação.
""",
[("bie","Parcialidade (bie)","Distinção entre os próprios e os outros, apontada pelos moístas como causa da desordem."),
 ("jian-ai","Cuidado inclusivo (jian ai)","Considerar os outros como a si mesmo e aos seus, proposta central do moísmo."),
 ("li-beneficio","Benefício (li 利)","Critério moísta de avaliação: o que traz ordem, riqueza e população ao mundo."),
 ("frugalidade","Frugalidade","Crítica moísta ao gasto com ritos fúnebres e música dos nobres.")],
r"""
- Políticas públicas que tratam com o mesmo peso os interesses de pessoas desconhecidas e conhecidas lembram o cuidado inclusivo; a resposta confuciana lembra os deveres especiais que temos com família e amigos. O paralelo é nosso.
- O argumento médico em forma padrão: (1) para curar a desordem, é preciso conhecer a causa; (2) a causa é a parcialidade; (3) a parcialidade se cura com o cuidado inclusivo; logo, (4) deve-se praticar o cuidado inclusivo.
""",
["Temos deveres especiais para com a família? Como eles se conciliam com a imparcialidade?",
 "O benefício é um bom critério para avaliar ritos e costumes?",
 "A resposta moísta à objeção da piedade filial é convincente?"],
[("ref.mozi.14-16","REQUIRED","INTERMEDIARIA"),("ref.graham.disputers.integral","COMPLEMENTARY","INTERMEDIARIA")],
[("Qual é a causa da desordem segundo os capítulos 14–16?","A parcialidade."),
 ("O que é jian ai?","Cuidado inclusivo: considerar os outros como os seus."),
 ("Qual é o critério moísta de avaliação?","O benefício para o mundo."),
 ("Como os moístas respondem à objeção da piedade filial?","Quem quer o bem dos pais deve cuidar dos pais dos outros para que cuidem dos seus.")],
[T(uid,1,"READING","Ler Mozi 14–16","Leitura das três versões sobre o cuidado inclusivo.","Conhecer o argumento moísta.",
 "- Leia ao menos duas das três versões (caps. 14, 15 e 16).\n- No caderno, faça um resumo de leitura com o argumento e as objeções discutidas.",
 60,["ref.mozi.14-16"],"Resumo de leitura registrado.","Conhecimento do argumento.",["c03","c02"],RS("READING_SUMMARY")),
 T(uid,2,"LOGIC_EXERCISE","Reconstruir o argumento do cuidado inclusivo","Reconstrução e avaliação.","Aplicar a reconstrução a um texto chinês clássico.",
 "- Reconstrua o argumento em forma padrão e avalie a premissa causal (a desordem vem só da parcialidade?).\n- Registre no caderno como argumento.",
 40,["ref.mozi.14-16"],"Argumento reconstruído.","Análise de um argumento moísta.",["c05","c03"],RS("ARGUMENT"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,3,"COMPARISON","Comparar moístas e confucianos","Comparação sobre a parcialidade.","Comparar duas escolas sobre o mesmo problema.",
 "- Compare a posição moísta e a confuciana sobre os deveres especiais com a família, com base nesta unidade e na anterior.\n- Registre no caderno como comparação.",
 40,["ref.mozi.14-16","ref.confucio.analectos.f02"],"Comparação registrada.","Comparação entre escolas.",["c07","c02"],RS("COMPARISON"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação objetiva.","Verificar a compreensão do moísmo.","- Faça a avaliação depois das atividades.",25,[],"Avaliação da unidade enviada.","Evidência de compreensão.",["c02"],{"assessmentId":"asmt."+uid},pre(uid,2,"A avaliação pressupõe a reconstrução."))])
a02=A(uid,"Avaliação — Mozi",[
 SC(uid,1,"Segundo os capítulos 14–16, a desordem do mundo nasce:",["Da falta de ritos","Da parcialidade","Da pobreza","Da vontade do céu"],"b","Ladrões e senhores amam o seu e não o dos outros.",["c03"],("INTERPRETATION",)),
 SC(uid,2,"O critério moísta para avaliar doutrinas é:",["A tradição dos antigos reis apenas","O benefício para o mundo","A beleza dos ritos","A opinião dos sábios"],"b","Ordem, riqueza e população.",["c02"],("KNOWLEDGE",)),
 TF(uid,3,"Os moístas criticavam os ritos fúnebres prolongados e a música elaborada em nome da frugalidade.",True,"Criticavam esses gastos em nome da frugalidade.",["c02"],("KNOWLEDGE",)),
 SC(uid,4,"Qual objeção ao cuidado inclusivo o cap. 16 discute?",["Que é contrário à piedade filial","Que é contrário à lógica","Que ofende os deuses","Que é caro"],"a","E responde que cuidar dos pais dos outros favorece os próprios.",["c03","c13"],("INTERPRETATION",)),
 SC(uid,5,"A crítica confuciana ao jian ai insiste que:",["O cuidado deve ter graus, começando pela família","Ninguém deve cuidar de ninguém","O benefício é o único critério","Os ritos devem ser abolidos"],"a","Mêncio é especialmente duro com os moístas.",["c07","c02"],("CRITICAL_ANALYSIS",))],kind="OBJECTIVE",instr=OBJ)
# ---------- u03 (E)
uid=MOD+".u03"
u03=U(MOD,3,"A natureza humana: Mêncio e Xunzi",2,
["Explicar os quatro brotos de Mêncio (2A6) e o debate com Gaozi (6A1–6A6).",
 "Explicar a tese de Xunzi de que a natureza humana é má e de que o bem é obra do esforço (cap. 23).",
 "Escrever um ensaio que compare as duas posições com fidelidade aos textos."],
r"""
### Mêncio: os quatro brotos

Mêncio (Mengzi, século IV a.C.) defende que a natureza humana é **boa**. Em 2A6, pede que imaginemos alguém que, de repente, vê uma criança prestes a cair num poço: sentirá alarme e compaixão, não para ganhar o favor dos pais nem fama, nem por não suportar os gritos. Todos têm um coração que não suporta o sofrimento dos outros. Daí os **quatro brotos**: a compaixão é o broto da humanidade (ren); a vergonha, da retidão (yi); a deferência, do ritual (li); o senso de certo e errado, da sabedoria (zhi). Os brotos precisam ser cultivados, como plantas.

### O debate com Gaozi

No livro 6A, Gaozi compara a natureza a madeira de salgueiro, da qual se fazem taças: a moral seria imposta à natureza. Mêncio responde que, nesse caso, fazer alguém moral seria violentá-lo. Gaozi compara a natureza à água que corre para leste ou oeste conforme se abre a passagem; Mêncio replica que a água não tem preferência entre leste e oeste, mas tem entre cima e baixo, e a natureza humana tende ao bem como a água para baixo (6A2). Se alguém faz o mal, não é culpa da sua natureza.

### Xunzi: o bem é obra humana

Xunzi (século III a.C.), também confuciano, responde explicitamente a Mêncio no capítulo 23: **a natureza humana é má**, e o bem é resultado do **esforço deliberado** (wei, «artifício»). Desde o nascimento, os humanos amam o lucro e têm desejos dos sentidos; seguir a natureza leva a disputa e desordem. Como a madeira torta precisa da prensa para ficar reta, as pessoas precisam de mestres, ritos e regras criados pelos sábios. Xunzi acusa Mêncio de não distinguir o que é natural do que é adquirido.

### Mais perto do que parece?

Os dois concordam sobre a importância da educação, dos ritos e dos mestres. A diferença está em onde o bem tem a sua fonte: em brotos naturais que se desenvolvem ou numa forma imposta a uma matéria resistente. Se Xunzi entende «natureza» no mesmo sentido que Mêncio é discutido pelos intérpretes.
""",
[("quatro-brotos","Quatro brotos","Compaixão, vergonha, deferência e senso de certo e errado, inícios das virtudes em Mêncio (2A6)."),
 ("xing","Natureza (xing)","O que é inato no ser humano, objeto do debate entre Mêncio, Gaozi e Xunzi."),
 ("wei","Esforço deliberado (wei)","Em Xunzi, o artifício humano que produz o bem a partir de uma natureza má."),
 ("cultivo","Cultivo","Desenvolvimento das disposições morais pela prática e pela educação.")],
r"""
- A criança no poço é um experimento mental: Mêncio não pergunta o que a pessoa fará, mas o que sentirá de imediato.
- A prensa que endireita a madeira (Xunzi) e a planta que cresce (Mêncio): duas metáforas de educação que você pode reconhecer em debates pedagógicos atuais.
""",
["A reação imediata diante da criança no poço prova que a natureza humana é boa?",
 "Se a natureza humana é má, de onde vem o desejo dos sábios de criar os ritos? É uma objeção clássica a Xunzi.",
 "As duas posições têm consequências diferentes para a educação?"],
[("ref.mengzi.2a6-6a","REQUIRED","INTERMEDIARIA"),("ref.xunzi.23","REQUIRED","INTERMEDIARIA"),("ref.vannorden.introducao.integral","COMPLEMENTARY","INTRODUTORIA")],
[("Quais são os quatro brotos de Mêncio?","Compaixão, vergonha, deferência e senso de certo e errado."),
 ("O que mostra o exemplo da criança no poço?","Que todos têm um coração que não suporta o sofrimento dos outros."),
 ("Qual é a tese de Xunzi no cap. 23?","A natureza humana é má; o bem é obra do esforço deliberado."),
 ("Que imagem Xunzi usa para a educação?","A prensa que endireita a madeira torta.")],
[T(uid,1,"READING","Ler Mêncio 2A6 e 6A1–6A6","Leitura do argumento dos brotos e do debate com Gaozi.","Conhecer a posição de Mêncio.",
 "- Leia as passagens indicadas.\n- No caderno, faça um resumo de leitura com o exemplo da criança, os quatro brotos e as analogias do debate com Gaozi.",
 60,["ref.mengzi.2a6-6a"],"Resumo de leitura registrado.","Conhecimento da posição de Mêncio.",["c03","c02"],RS("READING_SUMMARY")),
 T(uid,2,"READING","Ler Xunzi, cap. 23","Leitura de «A natureza humana é má».","Conhecer a posição de Xunzi e a sua crítica a Mêncio.",
 "- Leia o capítulo 23.\n- No caderno, faça um resumo de leitura com a tese, os argumentos e as críticas a Mêncio.",
 70,["ref.xunzi.23"],"Resumo de leitura registrado.","Conhecimento da posição de Xunzi.",["c03","c02"],RS("READING_SUMMARY")),
 T(uid,3,"ESSAY","Planejar o ensaio comparativo","Plano do ensaio sobre a natureza humana.","Preparar um ensaio com tese, estrutura e fontes.",
 "- Escreva no caderno o plano do ensaio: a tese (uma frase), os passos do argumento, os trechos de Mêncio e de Xunzi que usará com localizadores, e a objeção principal que responderá.\n- Registre no caderno como ideia própria.",
 60,["ref.mengzi.2a6-6a","ref.xunzi.23"],"Plano registrado.","Planejamento de um ensaio.",["c14","c07"],RS("OWN_IDEA"),pre(uid,2,"Pressupõe as duas leituras.")),
 T(uid,4,"ASSESSMENT","Escrever o ensaio e fazer a avaliação","Avaliação com ensaio de 1.000 a 1.500 palavras.","Produzir um ensaio comparativo e avaliá-lo pela rubrica.","- Faça as questões objetivas e escreva o ensaio a partir do seu plano.\n- Depois do envio, faça a autoavaliação com a rubrica de ensaio.",180,[],"Avaliação e ensaio enviados.","Ensaio comparativo avaliado pela rubrica.",["c14","c07","c03"],{"assessmentId":"asmt."+uid},pre(uid,3,"O ensaio parte do plano."))])
a03=A(uid,"Avaliação — Mêncio e Xunzi (com ensaio)",[
 SC(uid,1,"No exemplo da criança à beira do poço (2A6), a compaixão que sentimos **não** vem:",["De um coração que não suporta o sofrimento alheio","Do desejo de ganhar o favor dos pais ou fama","De uma reação imediata","De algo comum a todos os humanos"],"b","Mêncio exclui explicitamente esses motivos.",["c03"],("INTERPRETATION",)),
 {**SC(uid,2,"Associe cada broto à virtude que ele inicia, segundo Mêncio.",[],"a","",["c02"]),"type":"MATCHING",
  "options":[{"id":"b1","text":"Compaixão"},{"id":"b2","text":"Vergonha"},{"id":"b3","text":"Deferência"},{"id":"b4","text":"Senso de certo e errado"},{"id":"v1","text":"Humanidade (ren)"},{"id":"v2","text":"Retidão (yi)"},{"id":"v3","text":"Ritual (li)"},{"id":"v4","text":"Sabedoria (zhi)"}],
  "answerKey":{"b1":"v1","b2":"v2","b3":"v3","b4":"v4"},"explanationMarkdown":"2A6.","dimensions":["KNOWLEDGE"]},
 SC(uid,3,"Na resposta à analogia da água (6A2), Mêncio argumenta que:",["A água não tem direção","A água tende para baixo como a natureza tende ao bem","A água corre para leste ou oeste conforme a passagem","A natureza é como madeira"],"b","Não há preferência entre leste e oeste, mas há entre cima e baixo.",["c03","c05"],("ARGUMENTATION",)),
 SC(uid,4,"Para Xunzi (cap. 23), o bem humano resulta:",["Da natureza","Do esforço deliberado (wei), com mestres e ritos","Do acaso","Da vontade do céu"],"b","A natureza é má; o bem é artifício.",["c03"],("INTERPRETATION",)),
 DQ(uid,5,"ESSAY","Ensaio (1.000 a 1.500 palavras): a natureza humana é boa, má ou nenhuma das duas? Compare as posições de Mêncio (2A6, 6A1–6A6) e de Xunzi (cap. 23), defenda uma tese própria e responda à objeção mais forte contra ela.",
  ["Apresenta com fidelidade as posições de Mêncio e de Xunzi, com localizadores.","Identifica o que os dois compartilham (importância da educação e dos ritos) e onde divergem (fonte do bem; sentido de «natureza»).","Defende uma tese própria explícita, com argumentos.","Apresenta e responde à objeção mais forte.","Escreve com clareza, sem atribuir aos autores teses que os textos não sustentam."],
  "rub.ensaio-geral","Qualquer tese pode obter o nível máximo; avalia-se a fidelidade aos textos e a argumentação.",["c14","c07","c03"],("INTELLECTUAL_PRODUCTION","INTERPRETATION","ARGUMENTATION"))],rubric="rub.ensaio-geral",kind="MIXED",instr="Responda primeiro às questões objetivas. Depois escreva o ensaio, a partir do plano que você fez; os pontos esperados e a rubrica aparecem depois do envio, para a autoavaliação.")
# ---------- u04
uid=MOD+".u04"
u04=U(MOD,4,"Daodejing e Zhuangzi: o dao, a não ação e a perspectiva",2,
["Interpretar passagens do *Daodejing* sobre o dao inominável, os opostos, o vazio e a não ação (wuwei).",
 "Apresentar a crítica de Zhuangzi às pretensões de certeza e a sua defesa da espontaneidade.",
 "Discutir os problemas de autoria e datação dos textos daoístas."],
r"""
### O Daodejing

O *Daodejing* é tradicionalmente atribuído a Laozi, figura sobre cuja existência histórica pouco se sabe. Manuscritos descobertos em Mawangdui (século II a.C.) e Guodian (por volta de 300 a.C.) mostram que o texto circulou em versões diferentes da recebida, com 81 capítulos. O capítulo 1 começa: o dao que pode ser dito não é o dao constante; o nome que pode ser nomeado não é o nome constante. O **dao** (caminho) é a fonte de todas as coisas e escapa às nossas distinções.

- Os opostos geram-se uns aos outros (cap. 2): reconhecer o belo como belo já cria o feio; difícil e fácil, longo e curto completam-se.
- O vazio é útil (cap. 11): trinta raios convergem no cubo da roda, mas é o vazio do centro que a faz útil; o mesmo vale para o pote e a casa.
- O dao segue o que é espontâneo, **ziran**, «assim por si mesmo» (cap. 25), e não faz nada, mas nada deixa de ser feito (cap. 37, na versão recebida; os manuscritos de Guodian e Mawangdui trazem formulações diferentes, um exemplo da variação textual discutida acima). A **não ação** (wuwei) não é inércia: é agir sem forçar, sem impor planos artificiais, também no governo.

### Zhuangzi

O *Zhuangzi* reúne textos atribuídos a Zhuangzi (século IV a.C.) nos sete «capítulos internos» e textos posteriores de vários autores. O capítulo 1 abre com a imagem do grande pássaro Peng, que voa milhares de li, e das pequenas criaturas que riem dele: cada perspectiva mede o mundo pelo próprio tamanho. No capítulo 2 («Qiwulun», sobre igualar as coisas), Zhuangzi mostra que confucianos e moístas afirmam o que o outro nega, e cada um julga a partir do seu ponto de vista. O capítulo termina com o sonho da borboleta: Zhuangzi não sabe se é Zhuangzi que sonhou ser borboleta ou a borboleta que sonha ser Zhuangzi.

Se Zhuangzi é cético, relativista ou defensor de uma forma de sabedoria prática que se liberta das disputas é uma das questões mais discutidas pelos intérpretes.
""",
[("dao","Dao","Caminho; fonte de todas as coisas, que escapa às nossas distinções (*Daodejing* 1)."),
 ("wuwei","Não ação (wuwei)","Agir sem forçar nem impor planos artificiais; não é inércia."),
 ("ziran","Ziran","Espontaneidade, o que é «assim por si mesmo», seguido pelo dao (cap. 25)."),
 ("qiwulun","Qiwulun","Capítulo 2 do *Zhuangzi*, sobre igualar as coisas e as opiniões.")],
r"""
- A roda, o pote e a casa (cap. 11) mostram que o que «não é» também tem função: um argumento por exemplos concretos.
- Um professor que intervém só quando necessário e deixa o aluno descobrir pode ser uma imagem do wuwei; um governo que multiplica leis, segundo o *Daodejing*, multiplica os infratores (cap. 57, fora do trecho indicado).
""",
["Um texto que diz que o dao não pode ser dito pode ensinar algo sobre o dao?",
 "O sonho da borboleta é um argumento cético? Compare com a dúvida de Descartes, lida em F01.",
 "A não ação é uma boa política?"],
[("ref.daodejing.sel","REQUIRED","INTERMEDIARIA"),("ref.zhuangzi.1-2","REQUIRED","INTERMEDIARIA")],
[("O que diz o início do cap. 1 do Daodejing?","O dao que pode ser dito não é o dao constante."),
 ("O que é wuwei?","Agir sem forçar; não ação que não é inércia."),
 ("Qual é a lição do cap. 11?","O vazio é útil: o cubo da roda, o pote, a casa."),
 ("O que questiona o sonho da borboleta?","Se é Zhuangzi que sonha ser borboleta ou a borboleta que sonha ser Zhuangzi.")],
[T(uid,1,"READING","Ler o Daodejing (seleção)","Leitura dos caps. 1, 2, 11, 25 e 37.","Conhecer o texto na fonte.",
 "- Leia os capítulos indicados, se possível em duas traduções diferentes.\n- No caderno, faça um resumo de leitura e anote onde as traduções divergem.",
 50,["ref.daodejing.sel"],"Resumo de leitura registrado.","Conhecimento do texto e da variação das traduções.",["c03","c02"],RS("READING_SUMMARY")),
 T(uid,2,"READING","Ler o Zhuangzi, caps. 1 e 2","Leitura dos dois primeiros capítulos internos.","Conhecer Zhuangzi na fonte.",
 "- Leia os capítulos 1 e 2.\n- No caderno, faça um resumo de leitura com as imagens principais e o que cada uma sugere.",
 80,["ref.zhuangzi.1-2"],"Resumo de leitura registrado.","Conhecimento dos capítulos internos.",["c03","c02"],RS("READING_SUMMARY")),
 T(uid,3,"INTERPRETATION","Interpretar o Qiwulun","Interpretação do capítulo 2.","Discutir leituras rivais de Zhuangzi.",
 "- Apresente duas leituras do capítulo 2 (por exemplo, cética e de sabedoria prática), com trechos que apoiam cada uma.\n- Diga qual lhe parece mais fiel.\n- Registre no caderno como nota.",
 50,["ref.zhuangzi.1-2"],"Interpretação registrada.","Interpretação fundamentada de um texto difícil.",["c03","c13"],RS("NOTE"),pre(uid,2,"Pressupõe a leitura.")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação objetiva.","Verificar a compreensão dos textos daoístas.","- Faça a avaliação depois das atividades.",25,[],"Avaliação da unidade enviada.","Evidência de compreensão.",["c03"],{"assessmentId":"asmt."+uid},pre(uid,3,"A avaliação pressupõe a interpretação."))])
a04=A(uid,"Avaliação — Daodejing e Zhuangzi",[
 SC(uid,1,"O cap. 11 do *Daodejing* ilustra que:",["O vazio é útil","O dao pode ser nomeado","O governo deve ter muitas leis","Os opostos não se relacionam"],"a","Roda, pote e casa.",["c03"],("INTERPRETATION",)),
 SC(uid,2,"Wuwei significa:",["Inércia total","Agir sem forçar nem impor planos artificiais","Agir sempre com esforço máximo","Recusar governar"],"b","Não ação não é inércia.",["c02"],("KNOWLEDGE",)),
 TF(uid,3,"Os manuscritos de Guodian e Mawangdui mostram que o *Daodejing* circulou em versões diferentes da recebida.",True,"Por isso autoria e datação são discutidas.",["c01"],("KNOWLEDGE",)),
 SC(uid,4,"No cap. 2 do *Zhuangzi*, a disputa entre confucianos e moístas é apresentada como:",["Vencida pelos confucianos","Um caso em que cada um julga a partir do seu ponto de vista","Resolvida pela lógica","Sem importância"],"b","Cada escola afirma o que a outra nega.",["c03","c07"],("CRITICAL_ANALYSIS",)),
 SC(uid,5,"Sobre a interpretação de Zhuangzi, é correto dizer que:",["Há consenso de que ele é relativista","Há leituras céticas, relativistas e de sabedoria prática em debate","Ele é um lógico moísta","Ele defende os ritos confucianos"],"b","A questão é discutida.",["c03"],("CRITICAL_ANALYSIS",))],kind="OBJECTIVE",instr=OBJ)
# ---------- u05
uid=MOD+".u05"
u05=U(MOD,5,"Han Feizi e o governo pela lei",2,
["Apresentar a síntese legista de lei (fa), técnica (shu) e posição (shi).",
 "Interpretar a crítica de Han Fei aos que imitam os antigos (cap. 49).",
 "Comparar o governo pela lei de Han Fei com o governo pela virtude de Confúcio."],
r"""
### Contexto

Han Fei (século III a.C.), segundo a tradição aluno de Xunzi, escreveu no fim do período dos Reinos Combatentes, pouco antes da unificação da China pelo Estado de Qin, que adotou políticas legistas. O *Han Feizi* reúne 55 capítulos, nem todos do mesmo autor.

### Lei, técnica e posição

A tradição atribui a Han Fei a síntese de três ideias de pensadores anteriores: a **lei** (fa), pública, clara e aplicada igualmente com recompensas e castigos; a **técnica** (shu), os métodos pelos quais o governante controla os ministros, comparando o que eles prometem com o que fazem; e a **posição** (shi), a autoridade que vem do cargo, e não das qualidades pessoais de quem o ocupa. O capítulo 5 descreve o governante que se mantém vazio e quieto, sem revelar preferências que os ministros possam explorar.

### Contra a imitação dos antigos

No capítulo 49 («Os cinco parasitas»), Han Fei conta a história do lavrador de Song que viu uma lebre bater num toco e morrer, e passou a esperar junto ao toco em vez de arar. Quem quer governar o presente com os métodos dos antigos reis faz o mesmo: as circunstâncias mudaram, a população cresceu e os bens são escassos. O capítulo critica cinco tipos de pessoas que enfraquecem o Estado, entre elas os letrados que elogiam os antigos (os confucianos) e os oradores.

### Virtude ou lei?

Han Fei não confia na virtude dos governantes nem dos governados: um sistema bom funciona com pessoas comuns. Para os confucianos, ao contrário, o exemplo moral e os ritos formam pessoas que não precisam ser vigiadas (lembre *Analectos* 2.3). O debate entre governo pelas pessoas e governo pelas regras atravessa a história do pensamento político, em muitas tradições.
""",
[("fa","Lei (fa)","Norma pública e clara, aplicada igualmente com recompensas e castigos."),
 ("shu","Técnica (shu)","Métodos do governante para controlar os ministros comparando promessas e resultados."),
 ("shi","Posição (shi)","Autoridade que vem do cargo, não das qualidades pessoais."),
 ("lebre-toco","A lebre e o toco","Parábola de Han Fei contra quem governa o presente com os métodos dos antigos.")],
r"""
- O lavrador de Song: alguém que repete uma estratégia que deu certo uma vez por acaso, como se fosse regra.
- Um sistema de avaliação que compara o que um gestor prometeu com o que entregou lembra a técnica (shu); a comparação é nossa.
""",
["Um sistema de regras pode dispensar a virtude das pessoas?",
 "A parábola da lebre e do toco é um argumento contra toda tradição ou só contra a imitação cega?",
 "Que riscos tem um governo baseado só em recompensas e castigos?"],
[("ref.hanfeizi.5-49","REQUIRED","INTERMEDIARIA"),("ref.confucio.analectos.f02","COMPLEMENTARY","INTERMEDIARIA")],
[("Quais são os três elementos da síntese legista?","Lei (fa), técnica (shu) e posição (shi)."),
 ("O que ensina a parábola da lebre e do toco?","Não se deve governar o presente com os métodos dos antigos."),
 ("Por que Han Fei não confia na virtude?","Um bom sistema deve funcionar com pessoas comuns."),
 ("Que Estado adotou políticas legistas?","Qin, que unificou a China.")],
[T(uid,1,"READING","Ler Han Feizi, caps. 5 e 49","Leitura dos capítulos indicados.","Conhecer o legismo na fonte.",
 "- Leia os capítulos 5 e 49.\n- No caderno, faça um resumo de leitura com a parábola da lebre e os cinco parasitas.",
 70,["ref.hanfeizi.5-49"],"Resumo de leitura registrado.","Conhecimento do legismo.",["c03","c02"],RS("READING_SUMMARY")),
 T(uid,2,"COMPARISON","Comparar Confúcio e Han Fei","Comparação sobre virtude e lei.","Comparar duas teorias do governo.",
 "- Compare *Analectos* 2.3 com os caps. 5 e 49 de Han Fei: concepção da natureza humana, meios de governo e papel da tradição.\n- Registre no caderno como comparação.",
 60,["ref.hanfeizi.5-49","ref.confucio.analectos.f02"],"Comparação registrada.","Comparação entre escolas.",["c07","c03"],RS("COMPARISON"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,3,"REFLECTION","Regras ou pessoas","Reflexão sobre o debate em instituições atuais.","Aplicar o debate a um caso atual.",
 "- Escolha uma instituição (escola, empresa, clube) e discuta se ela deve confiar mais em regras ou no caráter das pessoas.\n- Registre no caderno como reflexão.",
 35,[],"Reflexão registrada.","Aplicação de categorias clássicas.",["c04","c13"],RS("REFLECTION")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação mista com comparação.","Verificar a compreensão e a comparação.","- Faça a avaliação depois das atividades.",55,[],"Avaliação da unidade enviada.","Evidência de comparação.",["c07"],{"assessmentId":"asmt."+uid},pre(uid,2,"A avaliação pressupõe a comparação."))])
a05=A(uid,"Avaliação — Han Feizi",[
 {**SC(uid,1,"Associe cada noção legista ao seu sentido.",[],"a","",["c02"]),"type":"MATCHING",
  "options":[{"id":"n1","text":"Fa"},{"id":"n2","text":"Shu"},{"id":"n3","text":"Shi"},{"id":"x1","text":"Lei pública com recompensas e castigos"},{"id":"x2","text":"Técnicas de controle dos ministros"},{"id":"x3","text":"Autoridade do cargo"}],
  "answerKey":{"n1":"x1","n2":"x2","n3":"x3"},"explanationMarkdown":"A síntese atribuída a Han Fei.","dimensions":["KNOWLEDGE"]},
 SC(uid,2,"A parábola do lavrador de Song (cap. 49) critica:",["Quem trabalha demais","Quem governa o presente com os métodos dos antigos","Os caçadores","Os legistas"],"b","As circunstâncias mudaram.",["c03"],("INTERPRETATION",)),
 SC(uid,4,"Na síntese atribuída a Han Fei, o governante deve manter-se:",["Visível e próximo dos ministros, guiando-os pelo exemplo","Discreto e impenetrável, controlando os ministros pela correspondência entre nome e desempenho","Fiel aos ritos dos reis antigos","Ausente, entregando o poder aos letrados"],"b","Cap. 5 (o caminho do governante).",["c03"],("INTERPRETATION",)),
 TF(uid,3,"Para Han Fei, um bom sistema de governo depende da virtude excepcional do governante.",False,"Deve funcionar com pessoas comuns, pela lei, técnica e posição.",["c03"],("INTERPRETATION",)),
 DQ(uid,5,"AUTHOR_COMPARISON","Compare a concepção de governo de Confúcio (*Analectos* 2.1, 2.3, 13.3) com a de Han Fei (caps. 5 e 49). Trate da natureza humana pressuposta, dos meios de governo e do papel da tradição, e aponte as semelhanças e diferenças que importam para o problema do governo.",
  ["Apresenta com fidelidade a posição de Confúcio, com localizadores.","Apresenta com fidelidade a posição de Han Fei (fa, shu, shi; crítica aos antigos).","Compara os três aspectos pedidos.","Aponta semelhanças e diferenças que importam para o problema do governo, sem tomar uma posição como medida da outra."],
  "rub.comparacao","Qualquer avaliação pode obter o nível máximo; avalia-se a fidelidade e a argumentação.",["c07","c03","c12"],("INTERPRETATION","CRITICAL_ANALYSIS"))],rubric="rub.comparacao",instr=INT)
dump('disciplines/F02/modules/m03.json',M("f02",3,"Pensamento clássico chinês","Confúcio, Mozi, o debate entre Mêncio e Xunzi sobre a natureza humana, o *Daodejing* e o *Zhuangzi*, e o legismo de Han Fei, em grande parte contemporâneos da filosofia grega clássica.",[u01,u02,u03,u04,u05]))
json.dump([a01,a02,a03,a04,a05],open('/home/user/gen/asm_f02_m03.json','w'),ensure_ascii=False)
