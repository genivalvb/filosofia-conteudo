from helpers import *
MOD="f01.m02"
OBJ_INSTR="Questões objetivas, corrigidas pelo gabarito. Depois do envio, cada questão mostra a explicação e o trecho a revisar."
# ---------- u01
uid=MOD+".u01"
u01=U(MOD,1,"O mapa da filosofia: áreas e problemas",1,
["Nomear as principais áreas da filosofia e o tipo de problema de cada uma.",
 "Explicar, com o exemplo da mesa de Russell, a distinção entre aparência e realidade.",
 "Mostrar como um mesmo problema atravessa mais de uma área."],
r"""
### Por que um mapa

A filosofia costuma ser dividida em áreas. A divisão é uma convenção de ensino e de pesquisa, não uma fronteira natural: os problemas filosóficos se cruzam o tempo todo. Mesmo assim, conhecer o mapa ajuda a saber onde se está quando uma pergunta aparece e que tipo de razão ela pede.

### As grandes áreas

- **Metafísica**: pergunta pelo que existe e pelo que as coisas são. Há algo além do que é físico? O que faz uma pessoa ser a mesma ao longo do tempo? O que é uma causa?
- **Epistemologia** (teoria do conhecimento): pergunta pelo que é conhecer e pelo que justifica uma crença. Posso ter certeza de alguma coisa? Quando é razoável confiar no testemunho de outros?
- **Lógica**: estuda a forma dos raciocínios corretos. Quando uma conclusão se segue das premissas? O que torna um argumento falacioso?
- **Ética**: pergunta pelo que devemos fazer e pelo que é uma vida boa. Há deveres que valem para todos? As consequências bastam para julgar uma ação?
- **Filosofia política**: pergunta pela justiça e pela legitimidade do poder. Por que obedecer ao Estado? O que uma sociedade justa deve garantir?
- **Estética**: pergunta pela beleza, pela arte e pelo juízo de gosto.
- Há ainda as **filosofias de** um domínio: da mente, da linguagem, da ciência, da religião, do direito, da educação, da técnica. Cada uma examina os conceitos e pressupostos de uma prática ou de uma região da experiência.

Esse mapa é o das universidades europeias e americanas de hoje. Outras tradições organizaram o campo de outro modo: a escola indiana Nyāya, por exemplo, parte da distinção entre os meios de conhecimento válido (*pramāṇa*) e os objetos que se conhecem por eles (*prameya*), como você verá no módulo 4.

A **história da filosofia** não é uma área ao lado das outras, mas um modo de trabalhar todas: estudar como um problema foi formulado e discutido em diferentes épocas e tradições, e o que essa história ensina sobre o problema.

### Um problema que atravessa as áreas: a mesa de Russell

O primeiro capítulo de *Os problemas da filosofia* começa com uma pergunta que parece simples: existe algum conhecimento tão certo que nenhuma pessoa razoável possa duvidar dele? Russell examina a mesa à sua frente. Ela parece marrom e lisa, mas a cor muda conforme a luz e o lugar de onde se olha; ao microscópio, a superfície lisa mostra rugosidades; a forma retangular aparece, a cada ângulo, como uma figura diferente. Se a cor, a textura e a forma variam com o observador, qual é a cor «real» da mesa? Russell introduz aqui a distinção entre **aparência** (o que se mostra aos sentidos) e **realidade** (o que a coisa é), e a noção de **dado sensorial** (aquilo que é imediatamente conhecido na sensação: esta cor, esta dureza).

O exemplo mostra como as áreas se entrelaçam. A pergunta «o que podemos saber sobre a mesa?» é epistemológica; a pergunta «a mesa existe independentemente de ser percebida?» é metafísica; e a forma de responder exige cuidado lógico com as inferências que fazemos das aparências para a realidade. Russell não encerra a questão no capítulo; ele a usa para mostrar que até os objetos mais familiares levantam problemas difíceis.

### Como usar o mapa

Diante de uma pergunta, vale perguntar: ela trata do que existe, do que sabemos, de como raciocinar, do que devemos fazer, de como viver juntos ou do que é belo? Muitas vezes a resposta é «de mais de uma coisa», e separar as partes já é um avanço. Nas próximas disciplinas, cada área ganha estudo próprio (Lógica, Epistemologia, Metafísica, Ética, Filosofia Política, Filosofia da Religião, Filosofia da Ciência).
""",
[("metafisica","Metafísica","Área que pergunta pelo que existe e pela natureza das coisas (ser, identidade, causa, mente)."),
 ("epistemologia","Epistemologia","Área que estuda o conhecimento, a crença e a justificação."),
 ("aparencia-realidade","Aparência e realidade","Distinção entre o que se mostra aos sentidos e o que a coisa é; ponto de partida de Russell no cap. I."),
 ("dado-sensorial","Dado sensorial (sense-datum)","Em Russell, aquilo que é imediatamente conhecido na sensação, como uma cor ou uma dureza.")],
r"""
- «Um robô que conversa como uma pessoa pensa?» envolve filosofia da mente (o que é pensar), epistemologia (como saberíamos) e ética (que tratamento lhe devemos).
- «É justo cobrar impostos maiores de quem ganha mais?» é de filosofia política, mas depende de conceitos éticos (mérito, necessidade) e de dados econômicos.
""",
["Escolha uma notícia desta semana. Quais áreas da filosofia ela toca?",
 "A distinção entre aparência e realidade vale também para pessoas e instituições? Dê um exemplo.",
 "Que área lhe parece mais distante da vida cotidiana? Encontre um caso em que ela aparece."],
[("ref.russell.problemas.cap1","REQUIRED","INTRODUTORIA"),("ref.russell.problemas.cap15","COMPLEMENTARY","INTRODUTORIA")],
[("Que pergunta orienta a metafísica, e qual orienta a epistemologia?","Metafísica: o que existe e o que as coisas são. Epistemologia: o que é conhecer e o que justifica uma crença."),
 ("Por que a cor da mesa levanta, para Russell, a distinção entre aparência e realidade?","Porque a cor percebida varia com a luz e o ponto de vista, e não se sabe qual seria a cor «real»."),
 ("A história da filosofia é uma área como as outras?","Não: é um modo de estudar todas as áreas por meio da história de seus problemas.")],
[T(uid,1,"READING","Ler o primeiro capítulo de Russell","Leitura de «Appearance and Reality», cap. I de *Os problemas da filosofia*.","Acompanhar um texto que parte de um objeto comum e chega a um problema filosófico.",
 "- Leia o capítulo I.\n- No caderno, faça um resumo de leitura: a pergunta inicial, as três propriedades da mesa examinadas (cor, textura, forma) e a distinção que Russell introduz.",
 80,["ref.russell.problemas.cap1"],"Resumo de leitura registrado no caderno.","Reconstrução do percurso do capítulo, da pergunta à distinção entre aparência e realidade.",["c03","c09"],RS("READING_SUMMARY")),
 T(uid,2,"CONCEPT_STUDY","Montar o mapa das áreas","Quadro das áreas com perguntas típicas.","Fixar as áreas e seus problemas típicos com exemplos próprios.",
 "- Para cada área do texto, escreva uma pergunta típica com suas palavras e um exemplo da vida cotidiana em que ela aparece.\n- Registre no caderno como nota.",
 50,[],"Nota no caderno com as áreas, as perguntas e os exemplos.","Mapa pessoal das áreas da filosofia.",["c02","c04"],RS("NOTE")),
 T(uid,3,"REFLECTION","Decompor uma pergunta mista","Análise de uma pergunta que envolve várias áreas.","Praticar a separação das dimensões de um problema.",
 "- Escolha uma pergunta pública atual (por exemplo, sobre inteligência artificial, saúde ou meio ambiente).\n- Separe nela uma parte metafísica ou conceitual, uma epistemológica e uma ética ou política.\n- Registre no caderno como reflexão (150 a 300 palavras).",
 40,[],"Reflexão registrada com a pergunta e as três partes.","Capacidade de reconhecer as áreas da filosofia em problemas reais.",["c04","c08"],RS("REFLECTION"),pre(uid,2,"Usa o mapa construído na atividade anterior.")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação da unidade.","Verificar o conhecimento das áreas e da distinção de Russell.","- Faça a avaliação depois das atividades.",30,[],"Avaliação da unidade enviada.","Evidência de conhecimento das áreas da filosofia.",["c02","c04"],{"assessmentId":"asmt."+uid},pre(uid,1,"A avaliação pressupõe a leitura."))])
a01=A(uid,"Avaliação — O mapa da filosofia",[
 {**SC(uid,1,"Associe cada pergunta à área em que ela se situa principalmente.",[],"a","",["c02","c04"]),"type":"MATCHING",
  "options":[{"id":"m1","text":"O que justifica uma crença?"},{"id":"m2","text":"O que faz uma pessoa ser a mesma ao longo do tempo?"},{"id":"m3","text":"Por que obedecer ao Estado?"},{"id":"m4","text":"Quando uma conclusão se segue das premissas?"},
             {"id":"x1","text":"Epistemologia"},{"id":"x2","text":"Metafísica"},{"id":"x3","text":"Filosofia política"},{"id":"x4","text":"Lógica"}],
  "answerKey":{"m1":"x1","m2":"x2","m3":"x3","m4":"x4"},"explanationMarkdown":"Justificação é tema da epistemologia; identidade pessoal, da metafísica; legitimidade do poder, da filosofia política; consequência lógica, da lógica."},
 SC(uid,2,"No cap. I de Russell, o que mostra o exame da cor da mesa?",["Que a mesa não existe","Que a cor percebida varia com a luz e o ponto de vista, o que levanta a distinção entre aparência e realidade","Que a cor real é sempre marrom","Que os sentidos nunca enganam"],"b","Russell usa a variação da cor percebida para introduzir a distinção entre aparência e realidade, sem concluir que a mesa não existe.",["c03","c09"],("INTERPRETATION",)),
 TF(uid,3,"Para o texto desta unidade, a divisão da filosofia em áreas é uma fronteira natural que separa problemas sem relação entre si.",False,"A divisão é uma convenção; os problemas se cruzam, como mostra o exemplo da mesa.",["c04"]),
 SC(uid,4,"«Dado sensorial», em Russell, é:",["Um objeto físico independente","Aquilo que é imediatamente conhecido na sensação, como uma cor ou uma dureza","Uma crença justificada","Um conceito matemático"],"b","É a definição do cap. I.",["c04"]),
 SC(uid,5,"A pergunta «uma máquina que conversa como uma pessoa pensa?» envolve principalmente:",["Só estética","Filosofia da mente e epistemologia, entre outras","Só lógica formal","Só história da filosofia"],"b","Pergunta o que é pensar (filosofia da mente) e como saberíamos (epistemologia); questões éticas também podem surgir.",["c04","c08"])],kind="OBJECTIVE",instr=OBJ_INSTR)
# ---------- u02
uid=MOD+".u02"
u02=U(MOD,2,"Métodos da filosofia: argumento, análise, experimento mental e dúvida",1,
["Descrever os principais procedimentos da filosofia sem tomar um deles como o único legítimo.",
 "Reconstruir as etapas da dúvida na Primeira Meditação de Descartes.",
 "Explicar o que é um experimento mental e para que serve."],
r"""
### Não há um único método

A filosofia não tem um laboratório nem um procedimento único aceito por todas as escolas. Diferentes tradições privilegiam diferentes modos de trabalhar, e parte do debate filosófico é justamente sobre o método. Esta unidade apresenta alguns procedimentos recorrentes, sem hierarquia entre eles.

- **Argumentação**: apresentar razões (premissas) que sustentam uma conclusão, e examinar se a conclusão realmente se segue delas. É o procedimento mais difundido e será estudado em detalhe na disciplina de Lógica e Argumentação.
- **Análise conceitual**: buscar o sentido preciso de um conceito, propondo definições e testando-as com contraexemplos. Você verá isso em ação no *Eutífron* (módulo 3).
- **Dialética** (no sentido socrático): avançar por perguntas e respostas, expondo tensões nas opiniões de um interlocutor. A palavra tem outros sentidos na história da filosofia (em Aristóteles, raciocínio a partir de opiniões aceitas; em Hegel e em Marx, movimento do pensamento ou da história por contradições), que serão estudados nas disciplinas de história.
- **Experimento mental**: imaginar uma situação controlada para testar uma tese ou isolar um fator. Não prova nada sozinho; mostra o que se segue das nossas ideias.
- **Descrição da experiência**: descrever com rigor como algo se apresenta à consciência antes de teorizar (é o ponto de partida da fenomenologia, estudada na Filosofia Contemporânea).
- **Interpretação de textos e da história**: reconstruir o sentido de textos e conceitos no seu contexto (hermenêutica), ou investigar a origem histórica de valores e instituições.
- **Comparação entre tradições**: confrontar como tradições diferentes formulam e respondem ao mesmo problema, sem tomar uma como medida da outra.

### Um exemplo: a dúvida metódica de Descartes

A *Primeira Meditação* (1641) é um exemplo célebre de método usado de propósito. Descartes quer encontrar algo firme sobre que construir o conhecimento e, para isso, decide pôr em dúvida tudo aquilo de que seja possível duvidar, ainda que pouco. Em vez de examinar as opiniões uma a uma, ataca os **fundamentos** sobre os quais elas se apoiam. O texto avança em etapas:

1. **Os sentidos às vezes enganam**, por exemplo sobre coisas pequenas ou distantes; não é prudente confiar inteiramente em quem já nos enganou uma vez.
2. Mas há coisas de que parece loucura duvidar, como estar sentado junto ao fogo. Descartes responde com o **argumento do sonho**: já sonhou estar nessa situação, e não há sinais seguros que distingam vigília e sono.
3. Mesmo nos sonhos, porém, parecem valer verdades simples, como a de que dois mais três são cinco. Descartes então considera a hipótese de um Deus enganador e, por fim, a de um **gênio maligno** muito poderoso que empregasse toda a sua habilidade em enganá-lo (AT VII 22).

O gênio maligno é um experimento mental: não uma crença de Descartes, mas uma hipótese que ele usa para testar o que resiste à dúvida. O resultado só aparece na *Segunda Meditação*, que não é leitura desta unidade. O que interessa aqui é a forma do procedimento: uma regra explícita (suspender o assentimento ao que admite dúvida), aplicada de modo gradual aos fundamentos, com hipóteses imaginadas para ir mais longe.

### Avaliar um método

Todo método tem custos. A dúvida cartesiana foi criticada por pressupor que o conhecimento precisa de um fundamento único e indubitável; o experimento mental pode depender de intuições que nem todos compartilham; a análise conceitual pode ignorar que conceitos mudam com a história. Conhecer esses limites faz parte de usar bem cada procedimento.
""",
[("argumento","Argumento","Conjunto de afirmações em que algumas (premissas) são apresentadas como razões para outra (conclusão)."),
 ("analise-conceitual","Análise conceitual","Procedimento que busca o sentido preciso de um conceito propondo definições e testando-as com contraexemplos."),
 ("experimento-mental","Experimento mental","Situação imaginada para testar uma tese ou isolar um fator; mostra o que se segue das nossas ideias."),
 ("duvida-metodica","Dúvida metódica","Na *Primeira Meditação*, decisão de suspender o assentimento a tudo o que admite dúvida, atacando os fundamentos das opiniões.")],
r"""
- **Experimento mental** (a «máquina de experiências», proposta por Robert Nozick em *Anarquia, Estado e utopia*, 1974, cap. 3): imagine uma máquina que lhe desse, para sempre, as experiências mais agradáveis possíveis, sem que você soubesse que está ligado a ela. Você aceitaria? A resposta (de qualquer lado) revela se o que valorizamos é só a experiência agradável ou também o contato com a realidade.
- **Análise conceitual**: «mentir é dizer algo falso». Contraexemplo: quem diz algo falso acreditando ser verdade não mente. Nova proposta: «mentir é afirmar o que se acredita falso com intenção de enganar».
""",
["Que método você usa, sem perceber, quando discute com alguém sobre um tema difícil?",
 "O gênio maligno é uma hipótese razoável? Precisa ser razoável para cumprir sua função no argumento?",
 "Algum dos métodos apresentados lhe parece insuficiente sozinho? Por quê?"],
[("ref.descartes.meditacoes.m1","REQUIRED","INTERMEDIARIA"),("ref.russell.problemas.cap1","COMPLEMENTARY","INTRODUTORIA")],
[("Quais são as três etapas da dúvida na *Primeira Meditação*?","Sentidos que às vezes enganam; argumento do sonho; Deus enganador ou gênio maligno."),
 ("Por que o gênio maligno é um experimento mental e não uma crença de Descartes?","É uma hipótese imaginada para testar o que resiste à dúvida."),
 ("O que é análise conceitual?","Buscar o sentido preciso de um conceito propondo definições e testando-as com contraexemplos.")],
[T(uid,1,"READING","Ler a Primeira Meditação","Leitura da *Primeira Meditação* (AT VII 17–23).","Acompanhar um método filosófico aplicado de forma explícita e gradual.",
 "- Leia a *Primeira Meditação* inteira (é curta).\n- No caderno, faça um resumo de leitura com a regra que Descartes adota e as três etapas da dúvida, cada uma com o que ela coloca em dúvida.",
 80,["ref.descartes.meditacoes.m1"],"Resumo de leitura com a regra e as três etapas.","Reconstrução da sequência da dúvida.",["c03","c09"],RS("READING_SUMMARY")),
 T(uid,2,"LOGIC_EXERCISE","Reconstruir o argumento do sonho","Reconstrução em premissas e conclusão.","Praticar a reconstrução de um argumento em forma padrão.",
 "- Escreva o argumento do sonho em premissas numeradas e conclusão.\n- Indique qual premissa você acha mais discutível e por quê.\n- Registre no caderno como argumento.",
 40,["ref.descartes.meditacoes.m1"],"Argumento registrado com premissas, conclusão e a premissa discutível.","Primeira reconstrução formal de um argumento clássico.",["c05","c13"],RS("ARGUMENT"),pre(uid,1,"Depende da leitura.")),
 T(uid,3,"CONCEPT_STUDY","Criar um experimento mental","Construção de um experimento mental próprio.","Entender a função dos experimentos mentais construindo um.",
 "- Escolha uma tese (por exemplo, «o que importa numa ação são só as consequências»).\n- Imagine uma situação que a teste e descreva-a em até 150 palavras.\n- Diga o que a reação à situação mostraria sobre a tese, e um limite do seu experimento.\n- Registre no caderno como ideia própria.",
 40,[],"Experimento mental registrado com a tese testada e um limite.","Compreensão prática do que um experimento mental pode e não pode mostrar.",["c04","c11"],RS("OWN_IDEA")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação da unidade.","Verificar a compreensão dos métodos e da dúvida cartesiana.","- Faça a avaliação depois das atividades.",30,[],"Avaliação da unidade enviada.","Evidência de compreensão dos métodos.",["c03","c04"],{"assessmentId":"asmt."+uid},pre(uid,1,"A avaliação pressupõe a leitura."))])
a02=A(uid,"Avaliação — Métodos da filosofia",[
 {**SC(uid,1,"Ordene as etapas da dúvida na *Primeira Meditação*.",[],"a","",["c03"]),"type":"ORDERING",
  "options":[{"id":"s","text":"Os sentidos às vezes enganam"},{"id":"d","text":"Não há sinais seguros que distingam vigília e sonho"},{"id":"g","text":"Hipótese de um Deus enganador ou de um gênio maligno"}],
  "answerKey":["s","d","g"],"explanationMarkdown":"Descartes avança dos sentidos ao sonho e, para atingir até as verdades simples, à hipótese do enganador (AT VII 18–22).","dimensions":["INTERPRETATION"]},
 SC(uid,2,"Qual a função do gênio maligno no texto?",["É uma crença religiosa de Descartes","É uma hipótese usada para testar o que resiste à dúvida","É uma prova da existência do mundo","É uma crítica a Aristóteles"],"b","É um experimento mental a serviço do método.",["c03","c04"],("INTERPRETATION",)),
 SC(uid,3,"«Mentir é dizer algo falso.» Qual caso mostra que dizer algo falso **não basta** para mentir?",["Quem afirma algo verdadeiro sabendo que é verdadeiro","Quem diz algo falso acreditando sinceramente que é verdade","Quem fica em silêncio diante de uma pergunta","Quem faz uma pergunta a alguém"],"b","Quem afirma algo falso por engano diz algo falso e, mesmo assim, não mente: a condição «dizer algo falso» não é suficiente. (O caso de quem diz algo verdadeiro com intenção de enganar levanta outra questão, a de saber se a falsidade é necessária.) A definição precisa incluir a crença de quem fala e a intenção.",["c04","c06"],("CRITICAL_ANALYSIS",)),
 TF(uid,4,"O texto da unidade apresenta a argumentação como o único método legítimo da filosofia.",False,"O texto apresenta vários procedimentos sem hierarquia e diz que o método é ele mesmo objeto de debate.",["c04"]),
 SC(uid,5,"Na *Primeira Meditação*, por que Descartes ataca os fundamentos das opiniões em vez de examiná-las uma a uma?",["Porque não tinha tempo","Porque, abalados os fundamentos, cai tudo o que se apoia neles","Porque as opiniões eram todas falsas","Porque assim mandava a escolástica"],"b","É a estratégia anunciada no início do texto (AT VII 18).",["c03"],("INTERPRETATION",)),
 SC(uid,6,"No argumento do sonho, qual premissa sustenta a conclusão de que não se pode ter certeza de estar acordado?",["Os sentidos sempre enganam","Não há sinais seguros que distingam a vigília do sono","Dois mais três são cinco","Existe um gênio maligno"],"b","É a premissa central do argumento (AT VII 19). A opção (a) é forte demais: Descartes diz que os sentidos às vezes enganam; e o gênio maligno é uma etapa posterior, não premissa do argumento do sonho.",["c05","c03"],("ARGUMENTATION",))],kind="OBJECTIVE",instr=OBJ_INSTR)
# ---------- u03
uid=MOD+".u03"
u03=U(MOD,3,"Pensar por si mesmo: filosofia, esclarecimento, ciência e religião",1,
["Explicar a definição kantiana de esclarecimento e a distinção entre uso público e uso privado da razão.",
 "Apresentar as principais posições sobre a relação entre filosofia, ciência e religião sem pressupor qual é a correta.",
 "Relacionar a autonomia de pensamento com o uso de fontes e autoridades."],
r"""
### A pergunta de 1784

Em dezembro de 1784, a revista *Berlinische Monatsschrift* publicou a resposta de Immanuel Kant à pergunta «o que é esclarecimento?» (*Aufklärung*, também traduzido por «iluminismo» ou «ilustração»). A resposta começa com uma definição: esclarecimento é a saída do ser humano da sua **menoridade**, da qual ele próprio é culpado. Menoridade é a incapacidade de servir-se do próprio entendimento sem a direção de outro. Ela é culpa do próprio sujeito quando a causa não é falta de entendimento, mas falta de decisão e de coragem. Daí o lema que Kant toma de Horácio: *Sapere aude!*, «ousa saber», tem coragem de te servir do teu próprio entendimento.

Kant observa que é cômodo ser menor: se tenho um livro que pensa por mim, um diretor espiritual (*Seelsorger*, literalmente «quem cuida da alma») que tem consciência moral por mim, um médico que decide minha dieta, não preciso me esforçar. Por isso, diz ele, um público só se esclarece lentamente, e uma revolução pode derrubar um despotismo sem reformar o modo de pensar, apenas trocando velhos preconceitos por novos.

### Uso público e uso privado

A parte mais original do texto é uma distinção que surpreende o leitor atual. Kant chama de **uso público** da razão o que alguém faz como estudioso diante do público que lê, e de **uso privado** o que alguém faz num cargo ou função civil que lhe foi confiada. O uso público deve ser sempre livre; o privado pode ser limitado. Seu exemplo: um oficial deve obedecer a uma ordem em serviço, mas não pode ser impedido de, como estudioso, publicar observações sobre os erros do serviço militar. Um pastor ensina segundo a doutrina da sua igreja, mas como estudioso pode comunicar ao público suas reflexões críticas sobre ela.

A distinção é discutida até hoje: há quem a veja como defesa da liberdade de pensamento e há quem aponte que ela convive com uma obediência ampla na vida prática. O texto também deve ser lido no seu contexto, a Prússia de Frederico II, a quem Kant elogia.

### Filosofia, ciência e religião

Pensar por si mesmo não significa pensar sem fontes. Significa examinar as razões em vez de aceitar uma conclusão só porque alguém com autoridade a afirmou. Isso ajuda a situar a filosofia diante da ciência e da religião.

Como a filosofia se relaciona com a ciência e com a religião é, ela mesma, uma pergunta filosófica disputada, e a unidade não pretende resolvê-la. Sobre a relação entre ciência e religião, por exemplo, uma classificação muito usada, proposta pelo físico e teólogo Ian Barbour, distingue posições de **conflito**, de **independência**, de **diálogo** e de **integração**; cada uma tem defensores com argumentos, e a própria classificação também é criticada por simplificar uma história mais complexa.

- **Ciência**: as ciências empíricas respondem a perguntas por observação, experimento e teoria testável. A filosofia trabalha com elas (conceitos de causa, explicação, evidência) e sobre elas (o que torna uma teoria científica?), e Russell lembrava que muitas ciências nasceram dentro da filosofia. Há quem veja a filosofia como contínua com as ciências, sem método próprio, e há quem lhe atribua uma tarefa própria, o exame dos conceitos e pressupostos com que se pensa; essa discussão volta na Filosofia da Ciência.
- **Religião**: as tradições religiosas oferecem crenças, práticas e modos de vida, muitas vezes apoiados em revelação, tradição e experiência religiosa. A filosofia da religião examina os argumentos e conceitos envolvidos (Deus, fé, mal, milagre) **sem pressupor resposta**: há filósofos religiosos e não religiosos, e ambos podem argumentar com rigor. Este curso não toma partido; avalia a qualidade do raciocínio.

Seja qual for a posição adotada sobre essas relações, o que este curso pede ao estudante é a disposição de dar e pedir razões, inclusive para as próprias convicções.
""",
[("esclarecimento","Esclarecimento (Aufklärung)","Para Kant, a saída do ser humano da menoridade da qual ele próprio é culpado."),
 ("menoridade","Menoridade","Incapacidade de usar o próprio entendimento sem a direção de outro; autoimposta quando falta coragem e decisão, não entendimento."),
 ("uso-publico-razao","Uso público e uso privado da razão","Uso público: o do estudioso diante do público leitor, que deve ser livre. Uso privado: o exercido num cargo civil, que pode ser limitado.")],
r"""
- Um aplicativo de navegação escolhe o caminho por você todos os dias. Usar o aplicativo não é menoridade; deixar de saber, ou de querer saber, chegar a algum lugar sem ele poderia ser um exemplo atual da «comodidade» de que Kant fala.
- Uma servidora pública cumpre uma norma de que discorda e, fora do expediente, publica um artigo argumentando que a norma deveria mudar: é a distinção kantiana em ação.
""",
["Em que área da sua vida você deixa outros pensarem por você? Isso é razoável ou é menoridade no sentido de Kant?",
 "A distinção entre uso público e uso privado da razão lhe parece suficiente para proteger a liberdade de pensamento? Por quê?",
 "Que diferença há entre confiar numa fonte e abdicar do próprio juízo?"],
[("ref.kant.esclarecimento.integral","REQUIRED","INTERMEDIARIA"),("ref.russell.problemas.cap15","COMPLEMENTARY","INTRODUTORIA")],
[("Como Kant define esclarecimento?","Saída do ser humano da menoridade da qual ele próprio é culpado."),
 ("Quando a menoridade é culpa do próprio sujeito?","Quando a causa não é falta de entendimento, mas de decisão e coragem."),
 ("Qual a diferença entre uso público e uso privado da razão em Kant?","Público: como estudioso diante do público leitor, sempre livre. Privado: num cargo civil, pode ser limitado."),
 ("A filosofia da religião pressupõe uma resposta sobre a existência de Deus?","Não: examina argumentos e conceitos sem pressupor resposta.")],
[T(uid,1,"READING","Ler o texto de Kant sobre o esclarecimento","Leitura integral de *Resposta à pergunta: o que é esclarecimento?*.","Ler um texto curto e influente sobre a autonomia de pensamento.",
 "- Leia o texto inteiro.\n- No caderno, faça um resumo de leitura com: a definição inicial, o lema, as razões da comodidade da menoridade e os exemplos do uso público e privado.",
 90,["ref.kant.esclarecimento.integral"],"Resumo de leitura registrado com os quatro elementos.","Reconstrução das teses principais do texto.",["c03","c01"],RS("READING_SUMMARY")),
 T(uid,2,"INTERPRETATION","Interpretar a distinção entre uso público e privado","Interpretação de uma passagem central.","Entender uma distinção que contraria o uso corrente das palavras.",
 "- Explique com suas palavras a distinção, usando o exemplo do oficial ou do pastor.\n- Diga por que ela surpreende o leitor de hoje.\n- Proponha um exemplo atual e diga se a distinção resolve o caso.\n- Registre no caderno como nota.",
 50,["ref.kant.esclarecimento.integral"],"Nota com a explicação, a surpresa e o exemplo atual.","Interpretação fiel da distinção e sua aplicação.",["c03","c08"],RS("NOTE"),pre(uid,1,"Depende da leitura.")),
 T(uid,3,"REFLECTION","Mapear as próprias autoridades","Reflexão sobre fontes e autonomia.","Distinguir confiança razoável em fontes de abdicação do juízo.",
 "- Liste cinco fontes em que você confia (pessoas, instituições, meios).\n- Para cada uma, diga por que confia e em que situação deixaria de confiar.\n- Registre no caderno como reflexão (200 a 300 palavras).",
 40,[],"Reflexão registrada com as cinco fontes e os critérios.","Consciência dos critérios que o estudante usa para confiar.",["c09","c15"],RS("REFLECTION")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação da unidade.","Verificar a compreensão do texto de Kant e da relação entre filosofia, ciência e religião.","- Faça a avaliação depois das atividades.",30,[],"Avaliação da unidade enviada.","Evidência de compreensão do esclarecimento.",["c03","c10"],{"assessmentId":"asmt."+uid},pre(uid,1,"A avaliação pressupõe a leitura."))])
a03=A(uid,"Avaliação — Pensar por si mesmo",[
 SC(uid,1,"Para Kant, a menoridade é culpa do próprio sujeito quando:",["Ele não tem entendimento","A causa é falta de decisão e de coragem de usar o próprio entendimento","Ele é jovem","Ele obedece às leis"],"b","É a definição do início do texto.",["c03"],("INTERPRETATION",)),
 SC(uid,2,"No vocabulário de Kant, um professor que publica um artigo criticando uma lei, como estudioso diante do público leitor, faz:",["Uso privado da razão","Uso público da razão","Uso ilegítimo da razão","Uso religioso da razão"],"b","Uso público é o do estudioso diante do público leitor; para Kant, deve ser livre.",["c03","c04"],("INTERPRETATION",)),
 TF(uid,3,"Segundo o texto, uma revolução pode derrubar um despotismo sem reformar o modo de pensar.",True,"Kant diz que ela pode apenas trocar velhos preconceitos por novos.",["c03"],("INTERPRETATION",)),
 SC(uid,4,"Qual afirmação descreve a filosofia da religião como apresentada na unidade?",["Ela parte da tese de que Deus existe","Ela parte da tese de que Deus não existe","Ela examina argumentos e conceitos religiosos sem pressupor resposta","Ela substitui a teologia"],"c","A filosofia da religião avalia raciocínios em qualquer direção.",["c10"]),
 SC(uid,5,"*Sapere aude*, lema que Kant toma de Horácio, significa:",["Obedece e cala","Ousa saber","Conhece-te a ti mesmo","Duvida de tudo"],"b","Kant o glosa como «tem coragem de te servir do teu próprio entendimento».",["c01"])],kind="OBJECTIVE",instr=OBJ_INSTR)
dump('disciplines/F01/modules/m02.json',M("f01",2,"Áreas, problemas e métodos da filosofia","O mapa das áreas da filosofia, os principais procedimentos de investigação (sem hierarquia entre eles) e a atitude de pensar por si mesmo diante da ciência, da religião e das autoridades.",[u01,u02,u03]))
import json
json.dump([a01,a02,a03],open('/home/user/gen/asm_m02.json','w'),ensure_ascii=False)
