import helpers  # F07 aprovada pela banca (R2 + conferência, 2026-12-21)
from helpers import *
import json
MOD="f07.m06"
# ---------- u01
uid=MOD+".u01"
u01=U(MOD,1,"Nyāya: a inferência em cinco membros",2,
["Apresentar a inferência (anumāna) como meio de conhecimento (pramāṇa) na escola Nyāya.",
 "Identificar os cinco membros da inferência segundo o *Nyāya-sūtra* 1.1.32–39.",
 "Reconstruir uma inferência nyāya com o exemplo clássico da fumaça e do fogo."],
r"""
### Inferência como meio de conhecimento

A escola **Nyāya**, uma das tradições clássicas da filosofia indiana, reconhece quatro meios de conhecimento válido (*pramāṇa*): percepção, **inferência** (*anumāna*), comparação e testemunho. O *Nyāya-sūtra*, atribuído a Gautama (ou Akṣapāda) e de datação debatida, examina a inferência tanto como raciocínio quanto como parte do debate público.

### Os cinco membros

Nos sūtras 1.1.32–39, a inferência apresentada a outra pessoa tem cinco **membros** (*avayava*):

1. **Tese** (*pratijñā*): o que se quer provar.
2. **Razão** (*hetu*): a marca que justifica a tese.
3. **Exemplo** (*udāharaṇa*): no sūtra (1.1.36–37), um caso familiar semelhante, em que a marca e a propriedade a provar aparecem juntas, ou dessemelhante, em que ambas faltam.
4. **Aplicação** (*upanaya*): a marca está presente no caso em discussão.
5. **Conclusão** (*nigamana*): a tese reafirmada como provada.

O exemplo que a tradição posterior tornou clássico é o do fogo na montanha:

- A montanha tem fogo.
- Porque tem fumaça.
- Onde há fumaça há fogo, como na cozinha.
- A montanha tem fumaça (do tipo que acompanha o fogo).
- Logo, a montanha tem fogo.

Note que esta versão já é posterior ao sūtra. No *Nyāya-sūtra*, o terceiro membro é um **caso** (a cozinha) que se parece com o caso em discussão. A forma «onde há fumaça há fogo, como na cozinha», que junta ao exemplo uma regra geral, consolidou-se na Nyāya posterior, em diálogo com a lógica budista. Os comentadores chamam o lugar da inferência (a montanha) de *pakṣa*, a propriedade a provar (o fogo) de *sādhya* e a marca (a fumaça) de *hetu*. A relação de acompanhamento invariável entre marca e propriedade, que essa formulação posterior torna explícita, foi chamada de **pervasão** (*vyāpti*) e se tornou o centro da teoria da inferência.

A tradição posterior ao sūtra distinguiu também a **inferência para si** (*svārtha*), o raciocínio privado, da **inferência para outrem** (*parārtha*), apresentada a outra pessoa com os cinco membros.
""",
[("pramana","Pramāṇa","Meio de conhecimento válido; a Nyāya aceita percepção, inferência, comparação e testemunho."),
 ("anumana","Anumāna","Inferência: conhecimento obtido a partir de uma marca ligada à propriedade a provar."),
 ("cinco-membros","Cinco membros (avayava)","Tese, razão, exemplo, aplicação e conclusão da inferência apresentada a outrem."),
 ("paksa-sadhya-hetu","Pakṣa, sādhya, hetu","Lugar da inferência, propriedade a provar e marca que a indica."),
 ("vyapti","Vyāpti (pervasão)","Relação de acompanhamento invariável entre a marca e a propriedade a provar.")],
r"""
- Na forma do sūtra, com exemplo por semelhança: «O som é impermanente (tese), porque é produzido (razão); como um pote, que é produzido e impermanente (exemplo); o som também é produzido (aplicação); logo, o som é impermanente (conclusão).» Na formulação posterior, o exemplo viria acompanhado da regra «tudo o que é produzido é impermanente».
- Um caso cotidiano: «Choveu no bairro, porque as ruas estão molhadas; onde as ruas ficam molhadas assim choveu, como ontem...» Note como a qualidade da pervasão decide a força da inferência.
""",
["Por que a inferência apresentada a outra pessoa precisa de mais membros que a inferência feita para si?",
 "Qual é a função do exemplo? Ele é só ilustração ou faz parte da prova?",
 "A fumaça é sempre sinal de fogo? O que isso diz sobre a pervasão?"],
[("ref.nyaya.sutra.1-1-32","REQUIRED","INTERMEDIARIA"),("ref.sep.gangesa","COMPLEMENTARY","INTERMEDIARIA")],
[("Quais são os cinco membros da inferência nyāya?","Tese, razão, exemplo, aplicação e conclusão."),
 ("O que é a vyāpti?","A relação de acompanhamento invariável entre a marca e a propriedade a provar."),
 ("No exemplo clássico, qual é o pakṣa, o sādhya e o hetu?","A montanha, o fogo e a fumaça."),
 ("Quais são os quatro pramāṇa da Nyāya?","Percepção, inferência, comparação e testemunho.")],
[T(uid,1,"READING","Ler Nyāya-sūtra 1.1.32–39","Leitura dos sūtras sobre os cinco membros.","Conhecer a teoria dos membros na fonte.",
 "- Leia os sūtras 1.1.32 a 1.1.39 numa tradução com comentário, se possível.\n- No caderno, faça um resumo de leitura com a definição de cada membro e o exemplo usado.",
 60,["ref.nyaya.sutra.1-1-32"],"Resumo de leitura registrado.","Compreensão dos cinco membros.",["c03","c02"],RS("READING_SUMMARY")),
 T(uid,2,"LOGIC_EXERCISE","Escrever inferências em cinco membros","Exercício de formalização.","Praticar a forma nyāya.",
 "- Reescreva quatro argumentos do cotidiano na forma de cinco membros, identificando pakṣa, sādhya e hetu.\n- Para cada um, diga se a pervasão é confiável e dê um contraexemplo possível.\n- Registre no caderno como argumento.",
 50,[],"Quatro inferências em cinco membros.","Domínio da forma nyāya.",["c05","c02"],RS("ARGUMENT"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,3,"CONCEPT_STUDY","Estudar os conceitos técnicos","Estudo de pakṣa, sādhya, hetu e vyāpti.","Fixar a terminologia técnica.",
 "- Monte um glossário com os termos técnicos da unidade e uma frase de exemplo para cada um.\n- Registre no caderno como nota.",
 30,["ref.sep.gangesa"],"Glossário registrado.","Domínio da terminologia.",["c04","c02"],RS("NOTE")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação objetiva.","Verificar a teoria dos cinco membros.","- Faça a avaliação depois das atividades.",30,[],"Avaliação da unidade enviada.","Evidência de domínio da forma nyāya.",["c02","c05"],{"assessmentId":"asmt."+uid},pre(uid,2,"A avaliação pressupõe o exercício."))])
a01=A(uid,"Avaliação — Inferência em cinco membros",[
 {**SC(uid,1,"Ordene os membros da inferência nyāya.",[],"a","",["c02"]),"type":"ORDERING",
  "options":[{"id":"o1","text":"Tese (pratijñā)"},{"id":"o2","text":"Razão (hetu)"},{"id":"o3","text":"Exemplo (udāharaṇa)"},{"id":"o4","text":"Aplicação (upanaya)"},{"id":"o5","text":"Conclusão (nigamana)"}],
  "answerKey":["o1","o2","o3","o4","o5"],"explanationMarkdown":"Ordem de *Nyāya-sūtra* 1.1.32.","dimensions":["KNOWLEDGE"]},
 SC(uid,2,"Em «a montanha tem fogo, porque tem fumaça», o hetu é:",["A montanha","O fogo","A fumaça","A cozinha"],"c","A marca que indica a propriedade a provar.",["c02","c05"],("ARGUMENTATION",)),
 SC(uid,3,"A vyāpti é:",["Um tipo de percepção","A relação de acompanhamento invariável entre marca e propriedade","O nome do exemplo","Uma regra de debate"],"b","É a pervasão.",["c02"],("KNOWLEDGE",)),
 TF(uid,4,"Na inferência nyāya, o exemplo é um caso conhecido em que marca e propriedade aparecem juntas (ou faltam juntas).",True,"É a função do udāharaṇa.",["c02"],("INTERPRETATION",)),
 SC(uid,5,"Suponha que se encontrasse fumaça genuína sem fogo. O que ficaria comprometido? (Antes de concluir isso diante de um caso real, a tradição perguntaria se a marca foi bem identificada: a névoa do gelo-seco, por exemplo, não é fumaça.)",["A tese, mas não a razão","A pervasão entre fumaça e fogo","O pakṣa","Nada"],"b","Um caso genuíno de marca sem propriedade desfaz a pervasão. Por isso a tradição exige identificar bem a marca, como faz a unidade ao falar em fumaça «do tipo que acompanha o fogo».",["c06","c02"],("CRITICAL_ANALYSIS",))],kind="OBJECTIVE",instr=OBJ)
# ---------- u02
uid=MOD+".u02"
u02=U(MOD,2,"Nyāya: debate e pseudorrazões",2,
["Distinguir vāda, jalpa e vitaṇḍā (*Nyāya-sūtra* 1.2.1–3).",
 "Conhecer as cinco pseudorrazões (hetvābhāsa) de 1.2.4–9.",
 "Comparar as pseudorrazões com falácias da tradição ocidental."],
r"""
### Três espécies de debate

O *Nyāya-sūtra* trata a argumentação também como prática pública. Nos sūtras 1.2.1–3, distingue o **vāda**, a discussão em que os participantes buscam a verdade e usam meios de conhecimento e argumentos corretos; o **jalpa**, a disputa em que se busca vencer, inclusive com artifícios; e a **vitaṇḍā**, a crítica que só ataca a posição do outro sem defender uma tese própria. A distinção entre discutir para entender e discutir para ganhar é uma das contribuições mais duráveis do texto.

### As cinco pseudorrazões

Nos sūtras 1.2.4–9, o texto classifica as **pseudorrazões** (*hetvābhāsa*), razões que parecem sustentar a tese e não sustentam. As traduções variam; uma versão comum é:

1. **Errática** (*savyabhicāra*): a marca aparece também onde a propriedade falta.
2. **Contraditória** (*viruddha*): a marca contradiz a tese que deveria provar.
3. **Equivalente à questão** (*prakaraṇasama*): a razão deixa a questão tão aberta quanto antes, porque também serve à tese oposta.
4. **Igual ao que se quer provar** (*sādhyasama*): a razão precisa ela mesma de prova.
5. **Fora de tempo** (*kālātīta*): a razão é apresentada quando já não vale; a interpretação deste item varia entre os comentadores.

### Comparação

Algumas pseudorrazões lembram falácias ocidentais: a *sādhyasama* aproxima-se da petição de princípio; a errática lembra a generalização com contraexemplos conhecidos. A comparação ajuda, mas tem limites: as pseudorrazões são defeitos da **marca** em relação à pervasão, e não um catálogo de truques retóricos.
""",
[("vada","Vāda","Discussão em que os participantes buscam a verdade com meios corretos."),
 ("jalpa","Jalpa","Disputa voltada à vitória, inclusive com artifícios."),
 ("vitanda","Vitaṇḍā","Crítica que só ataca a posição do outro, sem defender tese própria."),
 ("hetvabhasa","Hetvābhāsa","Pseudorrazão: razão que parece sustentar a tese e não sustenta."),
 ("sadhyasama","Sādhyasama","Pseudorrazão que precisa ela mesma de prova.")],
r"""
- **Errática**: «O som é eterno, porque é intangível.» O intangível inclui coisas eternas e não eternas (por exemplo, o conhecimento, que é intangível e passageiro).
- **Vāda × jalpa** hoje: um seminário em que se procura entender o problema e um debate televisivo em que se procura ganhar a audiência.
""",
["Em quais discussões da sua vida você pratica vāda, e em quais jalpa?",
 "A vitaṇḍā tem algum valor filosófico?",
 "Por que a tradição classifica os defeitos pela relação da marca com a pervasão?"],
[("ref.nyaya.sutra.1-2","REQUIRED","INTERMEDIARIA"),("ref.aristoteles.refutacoes.4-5","COMPLEMENTARY","INTERMEDIARIA")],
[("O que distingue vāda de jalpa?","No vāda busca-se a verdade; no jalpa, a vitória."),
 ("O que é a vitaṇḍā?","Crítica que não defende tese própria."),
 ("O que é uma pseudorrazão errática?","Uma marca que aparece também onde a propriedade falta."),
 ("A que falácia ocidental se aproxima a sādhyasama?","À petição de princípio.")],
[T(uid,1,"READING","Ler Nyāya-sūtra 1.2.1–9","Leitura dos sūtras sobre debate e pseudorrazões.","Conhecer a teoria do debate e das pseudorrazões na fonte.",
 "- Leia os sūtras 1.2.1 a 1.2.9.\n- No caderno, faça um resumo de leitura com as três espécies de debate e as cinco pseudorrazões, com um exemplo de cada.",
 60,["ref.nyaya.sutra.1-2"],"Resumo de leitura registrado.","Compreensão da teoria do debate.",["c03","c02"],RS("READING_SUMMARY")),
 T(uid,2,"LOGIC_EXERCISE","Classificar pseudorrazões","Exercício com oito argumentos.","Aplicar a classificação das pseudorrazões.",
 "- Para oito argumentos defeituosos, identifique a pseudorrazão e explique o defeito em relação à pervasão.\n- Para dois deles, diga que falácia ocidental seria a mais próxima e onde a comparação falha.\n- Registre no caderno como nota.",
 50,["ref.nyaya.sutra.1-2"],"Oito argumentos classificados.","Domínio das pseudorrazões.",["c06","c02"],RS("NOTE"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,3,"REFLECTION","Avaliar um debate pelos critérios da Nyāya","Análise de um debate real.","Aplicar a distinção vāda, jalpa e vitaṇḍā.",
 "- Assista a ou leia um debate (acadêmico, político ou esportivo).\n- Diga em que momentos ele foi vāda, jalpa ou vitaṇḍā e justifique.\n- Registre no caderno como reflexão.",
 40,[],"Reflexão registrada.","Aplicação crítica das categorias.",["c02","c13"],RS("REFLECTION")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação objetiva.","Verificar debate e pseudorrazões.","- Faça a avaliação depois das atividades.",30,[],"Avaliação da unidade enviada.","Evidência de domínio da teoria do debate.",["c02"],{"assessmentId":"asmt."+uid},pre(uid,2,"A avaliação pressupõe a classificação."))])
a02=A(uid,"Avaliação — Debate e pseudorrazões",[
 {**SC(uid,1,"Associe cada espécie de debate à sua descrição.",[],"a","",["c02"]),"type":"MATCHING",
  "options":[{"id":"d1","text":"Vāda"},{"id":"d2","text":"Jalpa"},{"id":"d3","text":"Vitaṇḍā"},
             {"id":"x1","text":"Busca da verdade com meios corretos"},{"id":"x2","text":"Busca da vitória, inclusive com artifícios"},{"id":"x3","text":"Ataque sem tese própria"}],
  "answerKey":{"d1":"x1","d2":"x2","d3":"x3"},"explanationMarkdown":"*Nyāya-sūtra* 1.2.1–3.","dimensions":["KNOWLEDGE"]},
 FI(uid,2,"«O som é eterno, porque é intangível.» Qual pseudorrazão?",["Errática","Contraditória","Fora de tempo","Nenhuma"],"a","Há coisas intangíveis não eternas.",["c06","c02"]),
 SC(uid,3,"A pseudorrazão sādhyasama aproxima-se de qual falácia ocidental?",["Ataque à pessoa","Petição de princípio","Falso dilema","Espantalho"],"b","A razão precisa ela mesma de prova.",["c02","c06"],("CRITICAL_ANALYSIS",)),
 TF(uid,4,"Na Nyāya, as pseudorrazões são defeitos da marca em relação à pervasão.",True,"Não são um catálogo de truques retóricos.",["c02"],("INTERPRETATION",)),
 SC(uid,5,"Uma razão que serve igualmente para provar a tese e a tese oposta é:",["Errática","Equivalente à questão (prakaraṇasama)","Fora de tempo","Contraditória"],"b","Deixa a questão tão aberta quanto antes.",["c02"],("ARGUMENTATION",))],kind="OBJECTIVE",instr=OBJ)
# ---------- u03
uid=MOD+".u03"
u03=U(MOD,3,"Gaṅgeśa e a teoria da pervasão na Navya-Nyāya",2,
["Situar Gaṅgeśa e a *Tattvacintāmaṇi* na história da lógica indiana.",
 "Explicar por que a definição de pervasão se tornou o problema central da Navya-Nyāya.",
 "Reconhecer a ideia de uma linguagem técnica para tornar precisas as relações lógicas."],
r"""
### Gaṅgeśa e a «nova Nyāya»

Gaṅgeśa, que viveu em Mithilā, no nordeste da Índia, por volta do século XIV, é considerado o fundador da **Navya-Nyāya** («nova Nyāya»). Sua obra, a *Tattvacintāmaṇi* (*Joia do pensamento sobre a realidade*), organiza-se pelos quatro meios de conhecimento: percepção, inferência, comparação e testemunho. A parte sobre a inferência dedica longas discussões à **pervasão** (*vyāpti*).

### O problema da definição

Para que a fumaça prove o fogo, é preciso que a fumaça nunca ocorra sem fogo. Mas como definir com precisão essa relação? Gaṅgeśa examina e rejeita várias definições propostas antes dele, mostrando contraexemplos para cada uma, até propor a sua. Um dos problemas é que a definição precisa funcionar também em casos-limite, como propriedades que estão presentes em tudo (e que, por isso, não têm casos de ausência para comparar).

### Uma linguagem técnica

A Navya-Nyāya desenvolveu um vocabulário técnico para especificar exatamente **sob qual aspecto** uma coisa é qualificada por outra (por exemplo, o que «delimita» uma relação). Alguns estudiosos modernos comparam esse esforço à formalização da lógica contemporânea; outros advertem que a comparação pode distorcer os objetivos próprios da tradição. Os debates sobre a pervasão e sobre o conhecimento da pervasão (como sabemos que ela vale, se nunca observamos todos os casos?) continuaram por séculos na escola.
""",
[("navya-nyaya","Navya-Nyāya","«Nova Nyāya», escola fundada a partir da obra de Gaṅgeśa, com linguagem técnica refinada."),
 ("tattvacintamani","Tattvacintāmaṇi","Obra de Gaṅgeśa organizada pelos quatro meios de conhecimento."),
 ("definicao-vyapti","Definição da pervasão","Problema de formular com precisão a relação invariável entre marca e propriedade."),
 ("caso-limite","Caso-limite","Situação extrema, como uma propriedade presente em tudo, que testa uma definição.")],
r"""
- Uma definição como «a marca nunca está onde a propriedade falta» não funciona bem quando a propriedade a provar está presente em tudo: não há lugar onde ela falte para servir de teste. É o tipo de dificuldade que Gaṅgeśa discute.
- A pergunta «como sabemos que onde há fumaça há fogo?» conecta a pervasão ao problema da indução estudado no módulo 4.
""",
["Que semelhanças você vê entre o problema da pervasão e o problema da indução de Hume?",
 "Por que uma tradição filosófica investiria tanto na precisão das definições?",
 "Quais os riscos de comparar a Navya-Nyāya à lógica formal moderna?"],
[("ref.gangesa.joia.vyapti","REQUIRED","AVANCADA"),("ref.sep.gangesa","REQUIRED","INTERMEDIARIA")],
[("Quem fundou a Navya-Nyāya?","Gaṅgeśa, por volta do século XIV."),
 ("Como se organiza a Tattvacintāmaṇi?","Pelos quatro meios de conhecimento."),
 ("Por que a definição de pervasão é difícil?","Porque precisa resistir a contraexemplos e a casos-limite."),
 ("Que problema epistemológico acompanha a pervasão?","Como sabemos que ela vale sem observar todos os casos.")],
[T(uid,1,"READING","Ler o verbete sobre Gaṅgeśa","Leitura do verbete da Stanford Encyclopedia of Philosophy.","Ter uma introdução confiável a Gaṅgeśa.",
 "- Leia as seções do verbete sobre a inferência e a pervasão.\n- No caderno, faça um resumo de leitura com o problema da definição e as razões que levam Gaṅgeśa a rejeitar definições anteriores.",
 70,["ref.sep.gangesa"],"Resumo de leitura registrado.","Compreensão do problema da pervasão.",["c03","c02"],RS("READING_SUMMARY")),
 T(uid,2,"READING","Ler a seção sobre a pervasão na Tattvacintāmaṇi","Leitura do capítulo da inferência (em tradução).","Contato com a fonte primária.",
 "- Leia, numa tradução acadêmica (a bibliografia do verbete da SEP indica traduções), o trecho do capítulo da inferência com as cinco definições de pervasão que Gaṅgeśa examina e rejeita (*vyāptipañcaka*).\n- Anote no caderno uma definição discutida e o contraexemplo que a derruba.",
 60,["ref.gangesa.joia.vyapti"],"Definição e contraexemplo registrados.","Contato direto com o método de Gaṅgeśa.",["c03","c02"],RS("NOTE"),pre(uid,1,"O verbete prepara a leitura.")),
 T(uid,3,"COMPARISON","Comparar pervasão e indução","Comparação com Hume.","Relacionar tradições diante de um mesmo problema.",
 "- Compare, em uma página, o problema do conhecimento da pervasão com o problema da indução de Hume.\n- Indique uma semelhança, uma diferença e o que cada tradição pode aprender com a outra.\n- Registre no caderno como comparação.",
 50,["ref.hume.investigacao.4-5","ref.sep.gangesa"],"Comparação registrada.","Capacidade de comparar tradições com rigor.",["c02","c07"],RS("COMPARISON"),pre(uid,1,"Pressupõe o verbete.")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação objetiva.","Verificar a compreensão de Gaṅgeśa.","- Faça a avaliação depois das atividades.",30,[],"Avaliação da unidade enviada.","Evidência de compreensão da Navya-Nyāya.",["c02"],{"assessmentId":"asmt."+uid},pre(uid,3,"A avaliação pressupõe a comparação."))])
a03=A(uid,"Avaliação — Gaṅgeśa e a pervasão",[
 SC(uid,1,"Gaṅgeśa é considerado o fundador da:",["Escola Mīmāṃsā","Navya-Nyāya","Lógica moísta","Escola Madhyamaka"],"b","A «nova Nyāya».",["c02"],("KNOWLEDGE",)),
 SC(uid,2,"A *Tattvacintāmaṇi* organiza-se:",["Por ordem cronológica dos debates","Pelos quatro meios de conhecimento","Por diálogos","Por aforismos sem ordem"],"b","Percepção, inferência, comparação e testemunho.",["c02"],("KNOWLEDGE",)),
 TF(uid,3,"Gaṅgeśa aceita sem discussão a primeira definição de pervasão que examina.",False,"Ele rejeita várias definições com contraexemplos antes de propor a sua.",["c02"],("INTERPRETATION",)),
 SC(uid,4,"Por que propriedades presentes em tudo são um problema para algumas definições de pervasão?",["Porque não existem","Porque não há casos de ausência para servir de teste","Porque são sempre falsas","Porque não podem ser percebidas"],"b","A definição por ausência fica sem aplicação.",["c06","c02"],("CRITICAL_ANALYSIS",)),
 SC(uid,5,"O problema do conhecimento da pervasão aproxima-se de qual problema estudado no módulo 4?",["Os paradoxos do condicional","O problema da indução","A falácia do apostador","A completude"],"b","Como saber que a relação vale sem observar todos os casos.",["c02","c07"],("CRITICAL_ANALYSIS",))],kind="OBJECTIVE",instr=OBJ)
# ---------- u04
uid=MOD+".u04"
u04=U(MOD,4,"Os cânones moístas: disputa, tipos e adequação",2,
["Situar os cânones moístas (livros 40–45 do *Mozi*) na China do período dos Reinos Combatentes.",
 "Explicar a noção de disputa (bian) como distinção entre o que é (shi) e o que não é (fei) de um tipo.",
 "Relacionar a teoria moísta dos tipos (lei) com a lógica de predicados."],
r"""
### Os textos

O *Mozi*, coletânea associada a Mo Di e à escola moísta (séculos V a III a.C.), contém nos livros 40 a 45 um conjunto de textos dialéticos: os **Cânones** e as **Explicações** (40–43) e as Seleções Maior e Menor (44–45). Chegaram até nós em estado muito corrompido, e sua reconstrução é obra de estudiosos modernos; leituras de passagens específicas variam.

### Disputa e tipos

Para os moístas tardios, a **disputa** (*bian*) é a atividade de distinguir se uma coisa é ou não é de certo tipo: se é *shi* (isto, o caso) ou *fei* (não isto). Segundo os Cânones, quando duas pessoas disputam se algo é um boi ou não, uma das duas afirmações deve ser adequada (*dang*), e a que é adequada vence. Os nomes aplicam-se a coisas segundo **tipos** (*lei*), e distinguir bem é reconhecer semelhanças e diferenças relevantes.

### Uma lógica diferente

A teoria moísta não se organiza em torno da forma das proposições, como a silogística, mas em torno de **nomes**, **tipos** e da adequação entre nomes e coisas. Segundo Chris Fraser, isso reflete uma concepção do raciocínio como distinção e analogia, e não como dedução a partir de premissas. Comparar as duas abordagens é um bom exercício: em que sentido «x é shi em relação a boi» se parece com «B(x)» na lógica de predicados, e em que sentido não?
""",
[("bian","Bian (disputa)","Atividade de distinguir se algo é ou não é de um tipo."),
 ("shi-fei","Shi e fei","«Isto» e «não isto»: o caso e o não caso de um tipo."),
 ("lei","Lei (tipo)","Classe de coisas a que um nome se aplica por semelhança relevante."),
 ("dang","Dang (adequação)","Correspondência entre a afirmação e a coisa, que decide a disputa.")],
r"""
- Duas pessoas discutem se um animal ao longe é um cavalo. Uma diz «é cavalo», a outra «não é cavalo». Para os moístas, uma das afirmações será adequada; a disputa termina quando se examina o animal.
- Discutir se um tomate é «fruta» ou «legume» é uma disputa sobre tipos: depende de que semelhanças contam (botânicas ou culinárias).
""",
["Disputas sobre tipos (é ou não é arte, é ou não é esporte) têm sempre uma resposta adequada?",
 "Que vantagens e limites tem pensar a lógica a partir de nomes e tipos?",
 "Por que a corrupção dos textos torna a interpretação dos cânones especialmente cautelosa?"],
[("ref.mozi.canones.sel","REQUIRED","AVANCADA"),("ref.sep.mohist-canons","REQUIRED","INTERMEDIARIA")],
[("Onde estão os cânones moístas?","Nos livros 40 a 45 do *Mozi*."),
 ("O que é bian?","A disputa sobre se algo é ou não é de um tipo."),
 ("O que decide a disputa, segundo os Cânones?","A afirmação adequada (dang) vence."),
 ("Em torno de quais noções se organiza a teoria moísta?","Nomes, tipos e adequação entre nomes e coisas.")],
[T(uid,1,"READING","Ler o verbete sobre os cânones moístas","Leitura do verbete de Chris Fraser.","Ter uma introdução confiável aos cânones.",
 "- Leia as seções do verbete sobre disputa, nomes e tipos.\n- No caderno, faça um resumo de leitura.",
 70,["ref.sep.mohist-canons"],"Resumo de leitura registrado.","Compreensão da teoria moísta da disputa.",["c03","c02"],RS("READING_SUMMARY")),
 T(uid,2,"READING","Ler cânones selecionados","Leitura de cânones e explicações em tradução.","Contato com a fonte primária.",
 "- Leia, numa tradução acadêmica (a bibliografia do verbete de Fraser indica traduções), os cânones e explicações sobre disputa (bian) e tipos (lei).\n- Anote no caderno dois cânones com a sua interpretação e a explicação correspondente.",
 50,["ref.mozi.canones.sel"],"Dois cânones interpretados.","Contato direto com a fonte.",["c03","c02"],RS("NOTE"),pre(uid,1,"O verbete prepara a leitura.")),
 T(uid,3,"LOGIC_EXERCISE","Analisar disputas sobre tipos","Exercício com seis disputas.","Aplicar a noção de bian.",
 "- Para seis disputas sobre classificação (jurídicas, científicas, culturais), diga o que está em jogo, que semelhanças contam e se há uma afirmação adequada.\n- Registre no caderno como nota.",
 45,[],"Seis disputas analisadas.","Aplicação da teoria moísta.",["c06","c02"],RS("NOTE")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação objetiva.","Verificar a compreensão dos cânones.","- Faça a avaliação depois das atividades.",30,[],"Avaliação da unidade enviada.","Evidência de compreensão dos cânones.",["c02"],{"assessmentId":"asmt."+uid},pre(uid,2,"A avaliação pressupõe a leitura."))])
a04=A(uid,"Avaliação — Cânones moístas",[
 SC(uid,1,"Para os moístas tardios, a disputa (bian) consiste em:",["Vencer pela retórica","Distinguir se algo é ou não é de um tipo","Deduzir de axiomas","Interpretar textos sagrados"],"b","Distinguir shi e fei.",["c02"],("KNOWLEDGE",)),
 SC(uid,2,"Segundo os Cânones, numa disputa sobre se algo é boi:",["As duas afirmações podem ser adequadas","Uma das afirmações deve ser adequada, e ela vence","Nenhuma pode ser adequada","Vence quem fala por último"],"b","A adequação (dang) decide.",["c02"],("INTERPRETATION",)),
 TF(uid,3,"Os textos dialéticos moístas chegaram até nós em bom estado e sem divergências de leitura.",False,"Estão muito corrompidos e foram reconstruídos por estudiosos modernos.",["c02","c03"],("KNOWLEDGE",)),
 SC(uid,4,"Qual é a diferença central entre a teoria moísta e a silogística aristotélica, segundo a leitura de Fraser?",["Os moístas não raciocinavam","A teoria moísta organiza-se em torno de nomes, tipos e analogia, não da forma das proposições","A silogística não usa termos","Não há diferença"],"b","Raciocínio como distinção e analogia.",["c02","c07"],("CRITICAL_ANALYSIS",)),
 SC(uid,5,"Discutir se o tomate é fruta é, em termos moístas, uma disputa sobre:",["Lei (tipos)","Pi (ilustração)","Pervasão","Modo do silogismo"],"a","É uma disputa sobre a que tipo algo pertence.",["c02","c05"],("ARGUMENTATION",))],kind="OBJECTIVE",instr=OBJ)
# ---------- u05
uid=MOD+".u05"
u05=U(MOD,5,"A Seleção Menor: analogia, paralelismo e seus perigos",2,
["Conhecer os métodos de argumentação da Seleção Menor (*Xiaoqu*, livro 45 do *Mozi*), como pi, mou, yuan e tui.",
 "Explicar por que o paralelismo pode falhar, com o caso «matar ladrões não é matar pessoas».",
 "Avaliar argumentos por analogia."],
r"""
### Métodos de argumentação

A **Seleção Menor** (*Xiaoqu*) apresenta métodos usados na argumentação, entre eles:

- **Pi** (ilustração): usar outra coisa para esclarecer esta.
- **Mou** (paralelização): pôr frases lado a lado, de modo que ambas «andem» juntas.
- **Yuan** (citação): «você diz isso; por que eu não posso dizer o mesmo?»
- **Tui** (extensão): atribuir ao adversário o que ele não aceita por ser do mesmo tipo do que ele aceita.

### Quando o paralelo falha

O texto observa que o paralelismo nem sempre funciona: às vezes «isto é assim, e aquilo também é assim», às vezes «isto é assim, e aquilo não é assim». Um exemplo célebre: um cavalo branco é cavalo, e montar um cavalo branco é montar um cavalo. Mas, diz o texto, ladrões são pessoas, e no entanto **matar ladrões não é matar pessoas**. O argumento serve à doutrina moísta do «cuidado com todos» (*jian ai*) e a sua coerência é debatida pelos intérpretes, que discutem se ele revela um ponto semântico sutil ou uma manobra para conciliar a doutrina com a punição.

### Lição para a lógica

O caso mostra que a forma superficial de uma frase não basta para garantir a validade de uma inferência por paralelismo: «A é B; logo, fazer X a A é fazer X a B» depende do que X significa. Na lógica moderna, problemas parecidos aparecem em contextos intensionais (como «querer», «procurar») e nos debates sobre descrições.
""",
[("pi","Pi (ilustração)","Uso de outra coisa para esclarecer o ponto em discussão."),
 ("mou","Mou (paralelização)","Colocar frases lado a lado para que a inferência avance em paralelo."),
 ("tui","Tui (extensão)","Atribuir ao adversário o que ele rejeita por ser do mesmo tipo do que ele aceita."),
 ("paralelismo-falho","Paralelismo falho","Inferência por paralelo que falha porque o contexto muda o sentido.")],
r"""
- **Paralelo que funciona**: «Um carro elétrico é um carro; dirigir um carro elétrico é dirigir um carro.»
- **Paralelo que falha com premissa verdadeira**: «Jocasta é a mãe de Édipo; Édipo quis casar com Jocasta; logo, Édipo quis casar com a mãe.» A premissa é verdadeira, mas «querer» é sensível à descrição: Édipo não sabia quem Jocasta era. Lida *de re* (quis casar com a pessoa que, de fato, é sua mãe), a conclusão é verdadeira; lida *de dicto* (quis casar com alguém que ele sabia ser sua mãe), é falsa, e é nessa leitura que o paralelo falha. Como no caso dos ladrões, embora por outro motivo, a forma superficial não basta.
""",
["Em que se parecem a extensão (tui) moísta e a redução ao absurdo?",
 "O argumento «matar ladrões não é matar pessoas» lhe parece um ponto lógico ou uma manobra? Por quê?",
 "Dê um exemplo de analogia que convence sem ser boa."],
[("ref.mozi.xiaoqu","REQUIRED","AVANCADA"),("ref.sep.mohist-canons","REQUIRED","INTERMEDIARIA")],
[("O que é o método mou?","Pôr frases lado a lado para que a inferência avance em paralelo."),
 ("Qual exemplo da Seleção Menor mostra um paralelo que falha?","«Ladrões são pessoas, mas matar ladrões não é matar pessoas.»"),
 ("O que é tui?","Atribuir ao adversário o que ele rejeita por ser do mesmo tipo do que aceita."),
 ("Que lição lógica o caso ensina?","A forma superficial não garante a validade de um paralelo.")],
[T(uid,1,"READING","Ler a Seleção Menor","Leitura do livro 45 do Mozi em tradução.","Conhecer a fonte.",
 "- Leia a Seleção Menor numa tradução acadêmica (a bibliografia do verbete de Fraser indica traduções), com o apoio do próprio verbete.\n- No caderno, faça um resumo de leitura com os métodos e os exemplos de paralelo que funciona e que falha.",
 60,["ref.mozi.xiaoqu","ref.sep.mohist-canons"],"Resumo de leitura registrado.","Compreensão da Seleção Menor.",["c03","c02"],RS("READING_SUMMARY")),
 T(uid,2,"LOGIC_EXERCISE","Testar paralelos","Exercício com dez pares de frases.","Distinguir paralelos válidos e falhos.",
 "- Para dez pares do tipo «A é B; fazer X a A é fazer X a B», diga se o paralelo funciona e explique por quê.\n- Registre no caderno como nota.",
 45,[],"Dez pares analisados.","Sensibilidade ao contexto nas inferências por paralelo.",["c05","c06"],RS("NOTE"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,3,"LOGIC_EXERCISE","Avaliar argumentos por analogia","Exercício com seis analogias.","Avaliar analogias por semelhanças relevantes.",
 "- Para seis argumentos por analogia (jurídicos, éticos, científicos), liste as semelhanças e as diferenças relevantes e diga se a analogia é forte ou fraca.\n- Registre no caderno como argumento.",
 45,[],"Seis analogias avaliadas.","Avaliação crítica de analogias.",["c06","c13"],RS("ARGUMENT")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação objetiva.","Verificar métodos e paralelos.","- Faça a avaliação depois das atividades.",30,[],"Avaliação da unidade enviada.","Evidência de domínio dos paralelos.",["c02","c06"],{"assessmentId":"asmt."+uid},pre(uid,2,"A avaliação pressupõe o exercício."))])
a05=A(uid,"Avaliação — A Seleção Menor",[
 SC(uid,1,"O exemplo «ladrões são pessoas, mas matar ladrões não é matar pessoas» mostra que:",["Todo paralelo é válido","A forma superficial não garante a validade de um paralelo","Ladrões não são pessoas","A lógica moísta é contraditória por consenso dos estudiosos"],"b","O texto distingue paralelos que funcionam e que falham.",["c02","c06"],("CRITICAL_ANALYSIS",)),
 SC(uid,2,"«Você aceita X; Y é do mesmo tipo que X; logo, deve aceitar Y.» Qual método moísta?",["Pi","Mou","Tui","Yuan"],"c","Extensão.",["c02"],("ARGUMENTATION",)),
 TF(uid,3,"A coerência do argumento «matar ladrões não é matar pessoas» é debatida pelos intérpretes.",True,"Há leituras semânticas e leituras que veem nele uma manobra doutrinária.",["c02","c03"],("INTERPRETATION",)),
 FI(uid,4,"«Jocasta é a mãe de Édipo. Édipo quis casar com Jocasta. Logo, Édipo quis casar com a mãe (isto é, com alguém que ele sabia ser sua mãe).» Qual é o problema?",["Paralelo que falha com premissa verdadeira: «querer» depende da descrição sob a qual se pensa o objeto","Premissa falsa","Ataque à pessoa","Nenhum: a inferência é válida"],"a","Com a conclusão lida *de dicto*, como o enunciado fixa, a premissa é verdadeira e a conclusão é falsa: «querer» depende da descrição. Como em «ladrões são pessoas, mas matar ladrões não é matar pessoas», embora por outro motivo, a forma superficial não garante o paralelo.",["c06"]),
 SC(uid,5,"Uma analogia é forte quando:",["Os casos se parecem em muitos aspectos quaisquer","Os casos se parecem nos aspectos relevantes para a conclusão","Quem a usa é uma autoridade","Ela é vívida"],"b","Só as semelhanças relevantes contam.",["c06","c05"],("ARGUMENTATION",))],kind="OBJECTIVE",instr=OBJ)
# ---------- u06
uid=MOD+".u06"
u06=U(MOD,6,"Comparação: a inferência nyāya e o silogismo aristotélico",2,
["Comparar a inferência em cinco membros e o silogismo categórico quanto à estrutura, ao papel do exemplo e ao contexto de uso.",
 "Discutir criticamente o rótulo «silogismo indiano».",
 "Produzir uma comparação escrita entre tradições com fidelidade a ambas."],
r"""
### Pontos de contato

Tanto Aristóteles quanto o *Nyāya-sūtra* procuram distinguir inferências confiáveis das que só parecem confiáveis. Nos dois casos, há um termo médio ou uma marca que liga o sujeito à propriedade: a fumaça liga a montanha ao fogo como «animal» liga «cão» a «mortal». Na formulação **posterior** da Nyāya, a terceira etapa (onde há fumaça há fogo, como na cozinha) faz um papel semelhante ao da premissa maior universal. No *Nyāya-sūtra*, porém, o terceiro membro é um caso familiar, e não uma regra: a aproximação com a premissa maior só funciona plenamente depois da reformulação que a tradição fez em diálogo com a lógica budista. Comparar exige dizer de qual Nyāya se fala.

### Diferenças

- **O exemplo**: a inferência nyāya exige um **caso concreto** conhecido (a cozinha). Para alguns intérpretes, isso mostra que a prova repousa em parte sobre a experiência, e que a inferência nyāya mistura elementos dedutivos e indutivos; outros veem o exemplo como apoio da regra geral.
- **O contexto**: os cinco membros servem à inferência **apresentada a outra pessoa**, num debate; a repetição da tese e da conclusão tem função dialógica. A silogística de Aristóteles, nos *Analíticos*, estuda a validade em abstrato.
- **O objeto**: a Nyāya trata a inferência como meio de **conhecimento** (epistemologia); a silogística estuda a forma das proposições e a validade (lógica formal), embora Aristóteles também ligue a demonstração ao conhecimento científico.

### O rótulo «silogismo indiano»

Estudiosos europeus do século XIX chamaram a inferência nyāya de «silogismo indiano». O rótulo ajudou a tornar a tradição conhecida, mas é criticado por medir a lógica indiana com a régua aristotélica e esconder o que nela é próprio. Comparar tradições com rigor exige descrever cada uma nos seus termos antes de aproximá-las.
""",
[("comparacao-tradicoes","Comparação entre tradições","Análise que descreve cada tradição nos seus termos antes de aproximá-las."),
 ("silogismo-indiano","«Silogismo indiano»","Rótulo do século XIX para a inferência nyāya, hoje criticado."),
 ("inferencia-para-outrem","Inferência para outrem","Inferência apresentada a outra pessoa, com os cinco membros, em contexto de debate.")],
r"""
- Lado a lado: «Todo animal é mortal; todo cão é animal; logo, todo cão é mortal» e «A montanha tem fogo; porque tem fumaça; onde há fumaça há fogo, como na cozinha; a montanha tem fumaça; logo, tem fogo».
- Pergunta-guia para a comparação: se retirarmos o exemplo da inferência nyāya, o que se perde?
""",
["O que se perde e o que se ganha ao chamar a inferência nyāya de «silogismo»?",
 "O exemplo concreto torna a inferência mais fraca ou mais honesta?",
 "Como descrever uma tradição «nos seus termos» sem deixar de compará-la?"],
[("ref.nyaya.sutra.1-1-32","REQUIRED","INTERMEDIARIA"),("ref.aristoteles.analiticos.a1-7","REQUIRED","INTERMEDIARIA"),("ref.sep.gangesa","COMPLEMENTARY","INTERMEDIARIA")],
[("Em que medida a terceira etapa nyāya corresponde à premissa maior?","Só na formulação posterior, que junta ao exemplo a regra geral; no sūtra, ela é um caso familiar."),
 ("Qual é a principal diferença quanto ao exemplo?","A Nyāya exige um caso concreto conhecido."),
 ("Por que o rótulo «silogismo indiano» é criticado?","Porque mede a lógica indiana com a régua aristotélica."),
 ("Em que contexto servem os cinco membros?","Na inferência apresentada a outra pessoa, num debate.")],
[T(uid,1,"REVIEW","Revisar as duas teorias","Revisão do silogismo e dos cinco membros.","Preparar a comparação.",
 "- Revise as unidades sobre o silogismo (módulo 3) e sobre os cinco membros (unidade 1 deste módulo).\n- Faça no caderno uma tabela em lista com estrutura, função do termo médio ou da marca, e contexto de uso em cada tradição.",
 40,["ref.nyaya.sutra.1-1-32","ref.aristoteles.analiticos.a1-7"],"Lista comparativa registrada.","Base para a comparação.",["c02","c04"],RS("NOTE")),
 T(uid,2,"COMPARISON","Escrever a comparação","Comparação escrita entre as duas teorias.","Produzir uma comparação fiel às duas tradições.",
 "- Escreva de uma a duas páginas comparando a inferência nyāya e o silogismo aristotélico.\n- Trate da estrutura, do papel do exemplo, do contexto de uso e do rótulo «silogismo indiano».\n- Registre no caderno como comparação.",
 90,["ref.nyaya.sutra.1-1-32","ref.aristoteles.analiticos.a1-7"],"Comparação registrada.","Comparação rigorosa entre tradições.",["c02","c07","c12"],RS("COMPARISON"),pre(uid,1,"Pressupõe a revisão.")),
 T(uid,3,"DEBATE","Defender as duas leituras do exemplo","Exercício de debate consigo mesmo.","Exercitar a apresentação imparcial de posições.",
 "- Escreva o melhor argumento para a leitura de que o exemplo torna a inferência nyāya parcialmente indutiva, e o melhor argumento para a leitura de que ele só apoia a regra geral.\n- Diga qual lhe parece mais forte e por quê.\n- Registre no caderno como discordância.",
 45,[],"As duas leituras registradas.","Capacidade de apresentar posições rivais com justiça.",["c13","c02"],RS("DISAGREEMENT"),pre(uid,2,"Pressupõe a comparação.")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação mista.","Verificar a comparação entre tradições.","- Faça a avaliação depois das atividades.",50,[],"Avaliação da unidade enviada.","Evidência de comparação rigorosa.",["c02","c07"],{"assessmentId":"asmt."+uid},pre(uid,2,"A avaliação pressupõe a comparação."))])
a06=A(uid,"Avaliação — Nyāya e Aristóteles",[
 SC(uid,1,"Qual elemento da inferência nyāya não tem correspondente direto no silogismo categórico?",["A tese","A razão","O exemplo concreto","A conclusão"],"c","O silogismo não exige um caso concreto.",["c02","c07"],("CRITICAL_ANALYSIS",)),
 TF(uid,2,"O rótulo «silogismo indiano» foi criado pelos próprios autores do *Nyāya-sūtra*.",False,"É um rótulo de estudiosos europeus do século XIX.",["c02"],("KNOWLEDGE",)),
 SC(uid,3,"A repetição da tese na conclusão da inferência nyāya se explica sobretudo:",["Por erro de cópia","Pela função dialógica da inferência apresentada a outrem","Porque a Nyāya desconhecia a validade","Por exigência métrica"],"b","Os cinco membros servem ao debate.",["c02"],("INTERPRETATION",)),
 DQ(uid,4,"AUTHOR_COMPARISON","Compare a inferência em cinco membros do *Nyāya-sūtra* (1.1.32–39) com o silogismo categórico dos *Analíticos anteriores*. Trate da estrutura, do papel do exemplo e do contexto de uso, e avalie se o rótulo «silogismo indiano» é adequado.",
  ["Descreve corretamente os cinco membros e a estrutura do silogismo.","Identifica a correspondência entre a marca e o termo médio e discute em que medida a terceira etapa corresponde à premissa maior, distinguindo a formulação do sūtra e a formulação posterior.","Discute o papel do exemplo, apresentando as leituras em debate.","Avalia o rótulo «silogismo indiano» com argumentos, descrevendo cada tradição nos seus termos."],
  "rub.comparacao","Qualquer avaliação do rótulo pode obter o nível máximo; avalia-se a fidelidade às duas tradições e o raciocínio.",["c02","c07","c12"],("INTERPRETATION","CRITICAL_ANALYSIS","ARGUMENTATION"))],rubric="rub.comparacao")
dump('disciplines/F07/modules/m06.json',M("f07",6,"Lógica e argumentação nas tradições indiana e chinesa","A inferência e o debate na Nyāya, a teoria da pervasão de Gaṅgeśa, os cânones moístas e a Seleção Menor, e uma comparação entre a inferência nyāya e o silogismo aristotélico.",[u01,u02,u03,u04,u05,u06]))
json.dump([a01,a02,a03,a04,a05,a06],open('/home/user/gen/asm_f07_m06.json','w'),ensure_ascii=False)
