from helpers import *
MOD="f01.m01"
# ---------- u01
uid=MOD+".u01"
u01=U(MOD,1,"O espanto e a pergunta filosófica",1,
["Explicar o sentido da palavra «filosofia» e a origem que a tradição grega lhe atribui.",
 "Reconstruir o que Platão (Teeteto) e Aristóteles (Metafísica I, 2) dizem sobre o espanto como começo da filosofia.",
 "Distinguir uma pergunta conceitual de uma pergunta empírica ou de uma pergunta resolvida por autoridade."],
r"""
### De onde vem a palavra

«Filosofia» vem do grego *philosophía*, formada de *phílos* (amigo, quem ama) e *sophía* (sabedoria). Ao pé da letra, filósofo é quem ama a sabedoria, e não quem já a possui. Diógenes Laércio, que escreveu uma história dos filósofos gregos séculos depois deles, relata que Pitágoras teria sido o primeiro a se chamar «filósofo», porque ninguém é sábio senão o deus. Diógenes atribui o relato a Heraclides Pôntico, e os historiadores não o tomam como fato seguro. O que importa para nós é a ideia que ele guarda: a filosofia começa pela consciência de não saber.

### O espanto

Dois textos gregos clássicos ligam esse começo a uma experiência: o espanto (*thaumázein*, admirar-se, ficar perplexo). No *Teeteto*, Platão põe na boca de Sócrates que o espanto é a experiência própria de quem filosofa, e que a filosofia não tem outro começo (155c–d). A ocasião é concreta: o jovem Teeteto confessa que fica tonto diante de certos enigmas sobre o maior e o menor, e Sócrates lhe responde que essa tontura é bom sinal.

Aristóteles retoma a ideia no início da *Metafísica* (I, 2, 982b11–983a21). Os seres humanos, diz ele, começaram a filosofar por causa do espanto: primeiro diante das dificuldades mais à mão, depois, avançando pouco a pouco, diante de questões maiores, como os fenômenos da lua, do sol e das estrelas e a origem do todo. Quem fica perplexo julga ignorar; por isso busca saber para escapar da ignorância, e não por alguma utilidade. Aristóteles acrescenta que o amante dos mitos é, de certo modo, também amante da sabedoria, porque o mito é feito de coisas espantosas.

Uma leitura frequente vê entre os dois uma diferença de ênfase. Em Platão, o espanto aparece como o estado de quem é levado a uma aporia, isto é, a um impasse em que as próprias opiniões entram em conflito. Em Aristóteles, ele seria sobretudo o ponto de partida de um percurso que termina, idealmente, no conhecimento das causas: um pouco adiante (983a11–21), Aristóteles diz que quem chega a conhecer a causa deixa de se espantar com aquilo que antes o espantava. O contraste é uma interpretação e não deve ser exagerado: o próprio Aristóteles liga o espanto à perplexidade e à aporia (982b17–18).

### O que torna uma pergunta filosófica

Nem toda pergunta nascida da perplexidade é filosófica. Compare três perguntas:

- Quantas pessoas foram condenadas por um tribunal no ano passado?
- O que diz a lei sobre a pena para tal crime?
- O que torna justa uma punição?

A primeira se responde com dados; a segunda, com a consulta a um texto que tem autoridade naquele contexto. A terceira não se resolve nem com dados nem com autoridade: ela pergunta pelo sentido de um conceito (justiça, punição) e pelos critérios que usamos ao aplicá-lo. Perguntas assim costumam ser **gerais** (valem para muitos casos), **conceituais** (tratam do significado e dos critérios) e **normativas** quando perguntam o que deve ser. Isso não quer dizer que dados e textos sejam irrelevantes para a filosofia, mas que eles não encerram a discussão sozinhos.

Uma marca da pergunta filosófica é que ela resiste às respostas rápidas. Quando alguém responde «justa é a punição prevista em lei», logo aparece um caso que incomoda: e se a lei for injusta? A pergunta se reabre num nível mais fundo. Esse movimento, de uma resposta a uma dificuldade e da dificuldade a uma pergunta melhor, é o que os textos gregos chamam de espanto e aporia.

### Um cuidado

Os textos desta unidade são gregos, e a tese de que «a filosofia começa com o espanto» é uma tese, não um fato. No módulo 4 você verá que outras tradições formularam de outro modo o começo do pensar (pelo aprendizado e pela reflexão nos *Analectos*, pelo diálogo entre mestre e discípulo nas *Upaniṣads*, pela crítica às opiniões recebidas na filosofia da sagacidade africana), e que a própria pergunta sobre onde a filosofia começa é objeto de debate.
""",
[("philosophia","Filosofia (philosophía)","Literalmente, «amor à sabedoria»: a busca de saber por quem reconhece que ainda não sabe."),
 ("espanto","Espanto (thaumázein)","Perplexidade diante de algo que não se compreende e que leva a perguntar; para Platão e Aristóteles, começo da filosofia."),
 ("aporia","Aporia","Impasse em que as razões disponíveis levam a conclusões em conflito, e por isso a pergunta precisa ser reformulada."),
 ("pergunta-conceitual","Pergunta conceitual","Pergunta sobre o sentido de um conceito e os critérios para aplicá-lo, que não se resolve apenas com dados nem com autoridade.")],
r"""
- **Empírica**: «A temperatura média da Terra aumentou no último século?» Resolve-se com medições.
- **De autoridade**: «Qual é a idade mínima para votar no Brasil?» Resolve-se consultando a Constituição.
- **Conceitual e normativa**: «Temos deveres para com as gerações futuras, que ainda não existem?» Dados sobre o clima informam a discussão, mas não a encerram: é preciso saber o que é um dever e a quem ele pode ser devido.
""",
["Qual foi a última coisa que realmente o deixou perplexo? A pergunta que ela provocou é empírica, de autoridade ou conceitual?",
 "Aristóteles diz que se busca o saber «para escapar da ignorância e não por utilidade». Essa distinção ainda faz sentido hoje?",
 "Por que, segundo a etimologia, o filósofo não pode se dizer sábio?"],
[("ref.platao.teeteto.155d","REQUIRED","INTRODUTORIA"),("ref.aristoteles.metafisica.a2","REQUIRED","INTRODUTORIA"),
 ("ref.diogenes.vidas.prologo","COMPLEMENTARY","INTRODUTORIA"),("ref.hadot.filosofia-antiga.integral","COMPLEMENTARY","INTERMEDIARIA")],
[("O que significa *philosophía* ao pé da letra, e o que essa origem sugere sobre o filósofo?","«Amor à sabedoria»: o filósofo busca o saber porque reconhece não tê-lo."),
 ("Onde Platão e Aristóteles ligam o espanto ao começo da filosofia?","*Teeteto* 155c–d e *Metafísica* I, 2, 982b11–983a21."),
 ("Dê um exemplo de pergunta conceitual e explique por que dados não bastam para respondê-la.","Ex.: «o que torna justa uma punição?»; os dados dizem o que acontece, não o que torna algo justo."),
 ("Que diferença de ênfase uma leitura frequente vê entre o espanto em Platão e em Aristóteles, e por que ela é só uma leitura?","Platão: experiência da aporia; Aristóteles: ponto de partida de um percurso que termina no conhecimento das causas (983a11–21). É interpretação: Aristóteles também liga o espanto à aporia (982b17–18).")],
[T(uid,1,"READING","Ler os dois textos sobre o espanto","Leitura de *Teeteto* 155c–d e de *Metafísica* I, 2, 982b11–983a21.","Conhecer diretamente as duas formulações clássicas do espanto como começo da filosofia.",
 "- Leia *Teeteto* 155c–d, incluindo as linhas anteriores em que Teeteto fala da própria tontura.\n- Leia *Metafísica* I, 2, de 982b11 até 983a21.\n- No caderno, faça um resumo de leitura com: (1) a frase de cada autor sobre o espanto, com o localizador; (2) a ocasião em que cada frase aparece; (3) uma diferença entre os dois.",
 90,["ref.platao.teeteto.155d","ref.aristoteles.metafisica.a2"],"Resumo de leitura registrado no caderno com os três itens pedidos.","Resumo que identifica as duas passagens, sua ocasião e uma diferença de ênfase.",["c01","c03"],RS("READING_SUMMARY")),
 T(uid,2,"CONCEPT_STUDY","Classificar perguntas","Exercício de distinguir perguntas empíricas, de autoridade e conceituais.","Aplicar o critério de pergunta conceitual a casos concretos.",
 "- Escreva dez perguntas que você ouviu ou fez nesta semana (em casa, no trabalho, no noticiário).\n- Classifique cada uma como empírica, de autoridade ou conceitual, com uma frase de justificativa.\n- Escolha uma que pareça mista e explique que parte se resolve com dados e que parte não.",
 50,[],"Nota no caderno com as dez perguntas classificadas e a análise do caso misto.","Capacidade de reconhecer o componente conceitual de perguntas comuns.",["c04"],RS("NOTE")),
 T(uid,3,"REFLECTION","Registrar uma pergunta que espanta","Reflexão escrita sobre uma perplexidade própria.","Começar o caderno filosófico com uma pergunta autêntica, formulada com precisão.",
 "- Escolha uma pergunta que realmente o intriga.\n- Reescreva-a três vezes, cada vez mais precisa (quais conceitos ela usa? que caso a provoca?).\n- Registre no caderno como pergunta, com 150 a 300 palavras explicando por que ela não se resolve rapidamente.",
 40,[],"Pergunta registrada no caderno com as três versões e a explicação.","Uma pergunta filosófica bem formulada, que acompanhará o estudante ao longo da disciplina.",["c04","c15"],RS("QUESTION"),pre(uid,2,"O exercício de classificação ajuda a formular a pergunta.")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação com questões objetivas e uma interpretação de texto.","Verificar a compreensão dos conceitos e a leitura dos textos.",
 "- Faça a avaliação da unidade depois das leituras.\n- Na questão discursiva, escreva antes de ver os pontos esperados.",
 40,[],"Avaliação da unidade enviada.","Evidência de compreensão do espanto, da aporia e da pergunta conceitual.",["c01","c03","c04"],{"assessmentId":"asmt."+uid},pre(uid,1,"A avaliação pressupõe as leituras."))])
a01=A(uid,"Avaliação — O espanto e a pergunta filosófica",[
 SC(uid,1,"Segundo a etimologia, o filósofo é:",["Quem possui a sabedoria completa","Quem ama e busca a sabedoria","Quem ensina retórica","Quem interpreta oráculos"],"b","*Philosophía* une *phílos* (amigo) e *sophía* (sabedoria): o filósofo busca o saber que não tem.",["c01"]),
 SC(uid,2,"Em *Metafísica* I, 2, por que, segundo Aristóteles, os seres humanos começaram a filosofar?",["Por necessidade prática de medir terras","Por causa do espanto diante do que não compreendiam","Por ordem das autoridades religiosas","Para vencer debates públicos"],"b","Aristóteles diz que se começou a filosofar pelo espanto, buscando saber para escapar da ignorância e não por utilidade (982b11–28).",["c01","c03"],("KNOWLEDGE","INTERPRETATION")),
 SC(uid,3,"Qual destas perguntas é predominantemente conceitual?",["Quantos tribunais existem no estado?","Qual é a pena prevista em lei para o furto?","O que torna justa uma punição?","Em que ano foi promulgada a Constituição?"],"c","As outras se resolvem com dados ou consulta a texto de autoridade; a terceira pergunta pelos critérios do conceito de justiça.",["c04"]),
 TF(uid,4,"Para Aristóteles, quem fica perplexo julga ignorar, e por isso busca o saber.",True,"É o vínculo que ele estabelece entre espanto, reconhecimento da ignorância e busca do saber (982b17–21).",["c03"],("INTERPRETATION",)),
 TF(uid,5,"A história de que Pitágoras foi o primeiro a se chamar «filósofo» é tratada pelos historiadores como fato comprovado.",False,"Diógenes Laércio a transmite citando outro autor; os historiadores a tratam como tradição de valor histórico incerto.",["c01"]),
 DQ(uid,6,"TEXT_INTERPRETATION","Explique, com base em *Teeteto* 155c–d e *Metafísica* I, 2, o que os dois textos entendem por espanto e indique uma diferença de ênfase que se possa ler entre eles, dizendo em que passagens ela se apoia. Use ao menos um localizador.",
  ["Identifica o espanto como começo da filosofia nos dois textos.","Liga o espanto ao reconhecimento de não saber ou à aporia.","Aponta uma diferença sustentada pelos textos e a apresenta como leitura (por exemplo: em Platão, experiência da aporia; em Aristóteles, ponto de partida que termina no conhecimento das causas, 983a11–21), sem ignorar que Aristóteles também liga espanto e aporia (982b17–18).","Indica ao menos um localizador (155d ou 982b)."],
  "rub.interpretacao","A questão avalia a leitura dos dois textos, não a adesão à tese de que a filosofia começa pelo espanto.",["c03","c01"],("INTERPRETATION",))],rubric="rub.interpretacao")
# ---------- u02
uid=MOD+".u02"
u02=U(MOD,2,"Sócrates e a vida examinada",1,
["Situar o julgamento de Sócrates (399 a.C.) e as acusações contra ele.",
 "Reconstruir o episódio do oráculo de Delfos e a «sabedoria» de saber que não sabe.",
 "Explicar o que significa examinar a própria vida e as opiniões alheias.",
 "Reconhecer o problema de distinguir o Sócrates histórico do personagem de Platão."],
r"""
### O julgamento

Em 399 a.C., Sócrates, cidadão de Atenas, foi levado a julgamento sob a acusação de não reconhecer os deuses da cidade, de introduzir novas divindades e de corromper os jovens. Foi condenado e morreu bebendo o veneno que a tradição identifica como cicuta. A *Apologia de Sócrates*, de Platão, apresenta-se como a defesa que ele teria feito diante do júri. «Apologia», aqui, não quer dizer pedido de desculpas, mas discurso de defesa.

É preciso um cuidado desde o início. Sócrates não deixou escritos. O que sabemos dele vem principalmente de Platão, de Xenofonte e de Aristófanes, que o retratam de modos diferentes. A *Apologia* é uma obra de Platão, não uma transcrição do tribunal, e quanto ela reproduz do que Sócrates realmente disse é uma questão debatida (o chamado «problema socrático»). Quando dizemos «Sócrates afirma», queremos dizer «o Sócrates da *Apologia* afirma».

### O oráculo e a ignorância reconhecida

O núcleo filosófico da defesa é um relato (20e–23c). Um amigo de Sócrates, Querefonte, perguntou ao oráculo de Delfos se havia alguém mais sábio que Sócrates, e a resposta foi que não havia. Sócrates diz ter ficado perplexo, porque não se considerava sábio. Para entender o oráculo, foi examinar pessoas com fama de sábias: políticos, poetas e artesãos. Descobriu que os políticos julgavam saber o que não sabiam; que os poetas compunham belas obras sem saber explicá-las; e que os artesãos sabiam de fato o seu ofício, mas por isso se julgavam sábios também nas coisas mais importantes.

A conclusão que ele tira é que sua vantagem consiste numa coisa pequena: ele não pensa saber aquilo que não sabe (21d). A sabedoria humana, diz Sócrates, vale pouco ou nada diante da divina, e o oráculo teria usado o seu nome como exemplo. Note a estrutura: um enigma (o oráculo diz que sou o mais sábio, mas eu sei que não sou sábio), uma investigação (o exame dos outros) e uma reinterpretação do enigma (sou mais sábio só no sentido de reconhecer minha ignorância).

### O exame

O método que aparece no relato é o **exame por perguntas** (os estudiosos o chamam de *élenchos*, refutação): Sócrates pergunta a alguém o que ele pensa sobre um assunto importante e mostra, a partir das próprias respostas da pessoa, que elas não se sustentam juntas. O resultado não é uma doutrina pronta, mas a descoberta de que se precisa pensar melhor. Por isso o exame incomoda: expõe quem se julgava sábio, e a *Apologia* sugere que essa é uma das origens da hostilidade contra Sócrates.

Já na defesa, Sócrates diz que, se fosse absolvido com a condição de deixar de filosofar, não aceitaria a condição (29c–d). Depois da condenação, ao discutir que pena propor, ele considera a hipótese de ir para o exílio e viver calado, e a recusa (37e–38a): não pode calar, porque o maior bem para um ser humano é conversar todos os dias sobre a virtude e examinar a si mesmo e aos outros, e **a vida sem exame não é digna de ser vivida** por um ser humano (38a). A frase resume a ideia de filosofia desta unidade: não um saber acumulado, mas uma prática contínua de prestar contas das próprias opiniões.

### Escrever um raciocínio em passos

Nas atividades deste módulo você vai escrever raciocínios «em passos». Um roteiro mínimo basta por enquanto: (1) escreva primeiro a **conclusão**, isto é, o que o trecho quer estabelecer; (2) liste, numeradas e cada uma em frase própria, as **razões** dadas para ela (as premissas); (3) releia e pergunte se a conclusão se segue das razões ou se falta algum passo. O módulo 3 retoma esse roteiro com mais cuidado, incluindo as premissas que o texto não diz.

### Por que isso importa para um curso

A *Apologia* mostra que a filosofia tem consequências: ela pode entrar em conflito com crenças coletivas, com instituições e com quem tem poder. Mostra também uma atitude que este curso pede ao estudante: distinguir o que se sabe do que se presume saber, e aceitar que uma opinião só vale o que valem as razões que a sustentam. Essa atitude não exige concordar com Sócrates; exige apenas examinar, inclusive a ele.
""",
[("ignorancia-socratica","Ignorância reconhecida (socrática)","A consciência de não saber aquilo que não se sabe; na *Apologia*, é o que torna Sócrates «mais sábio» (21d)."),
 ("elenchos","Exame por refutação (élenchos)","Procedimento de perguntas que testa uma opinião mostrando que ela entra em conflito com outras opiniões da mesma pessoa."),
 ("vida-examinada","Vida examinada","Vida em que as próprias opiniões e escolhas são submetidas regularmente a exame racional (*Apologia* 38a)."),
 ("problema-socratico","Problema socrático","Dificuldade de reconstruir o pensamento do Sócrates histórico, que não escreveu e é conhecido por testemunhos divergentes.")],
r"""
- Um estudante tem certeza de que «todo mundo tem direito à sua opinião, então nenhuma opinião é melhor que outra». Um exame socrático perguntaria: essa própria afirmação é apenas uma opinião, ou é melhor que a opinião contrária? A pergunta não refuta a pessoa; mostra que ela precisa precisar o que quis dizer.
- Um médico competente na sua especialidade dá entrevistas sobre política externa com a mesma segurança. É a situação dos artesãos da *Apologia*: saber real numa área gerando confiança indevida em outra.
""",
["Em que assunto você se julga seguro sem ter examinado as razões? Como seria examiná-lo?",
 "O exame socrático é compatível com a convivência numa cidade? Por que ele incomoda?",
 "Que diferença há entre dizer «não sei nada» e dizer «não penso saber o que não sei»?"],
[("ref.platao.apologia.integral","REQUIRED","INTRODUTORIA"),("ref.platao.apologia.38a","REQUIRED","INTRODUTORIA"),("ref.hadot.filosofia-antiga.integral","COMPLEMENTARY","INTERMEDIARIA")],
[("Quais eram as acusações contra Sócrates em 399 a.C.?","Não reconhecer os deuses da cidade, introduzir novas divindades e corromper os jovens."),
 ("Como Sócrates reinterpreta a resposta do oráculo?","Ele é mais sábio apenas porque não pensa saber o que não sabe (21d)."),
 ("O que afirma a frase de *Apologia* 38a?","Que a vida sem exame não é digna de ser vivida por um ser humano."),
 ("Por que não se pode tomar a *Apologia* como transcrição do julgamento?","É obra de Platão; Sócrates não escreveu, e os testemunhos divergem (problema socrático).")],
[T(uid,1,"READING","Ler a Apologia de Sócrates","Leitura integral da *Apologia* (17a–42a).","Ler na íntegra um texto filosófico clássico curto e identificar suas partes.",
 "- Leia a obra inteira. Ela tem três partes: a defesa (17a–35d), a proposta de pena depois da condenação (35e–38b) e as palavras finais (38c–42a).\n- No caderno, faça um resumo de leitura com uma frase para cada parte e anote os localizadores do relato do oráculo (20e–23c) e da frase sobre a vida examinada (38a).",
 120,["ref.platao.apologia.integral"],"Resumo de leitura com as três partes e os dois localizadores.","Visão de conjunto da obra e localização das passagens centrais.",["c01","c03"],RS("READING_SUMMARY")),
 T(uid,2,"INTERPRETATION","Reconstruir o raciocínio do oráculo","Interpretação de 20e–23c.","Reconstruir a estrutura de enigma, investigação e reinterpretação no relato do oráculo.",
 "- Releia 20e–23c.\n- Escreva no caderno, como argumento, os passos do raciocínio: (1) o que o oráculo disse; (2) o que Sócrates acreditava sobre si; (3) o que encontrou em cada grupo examinado; (4) a conclusão de 21d.\n- Indique em que passo uma pessoa poderia discordar de Sócrates.",
 60,["ref.platao.apologia.integral"],"Argumento registrado no caderno com os quatro passos e o ponto de discordância.","Reconstrução fiel do relato, com os localizadores.",["c03","c05"],RS("ARGUMENT"),pre(uid,1,"Depende da leitura integral.")),
 T(uid,3,"REFLECTION","Examinar uma convicção própria","Exercício de exame socrático aplicado a si mesmo.","Praticar a atitude de prestar contas das próprias opiniões.",
 "- Escolha uma convicção sua sobre um tema importante (justiça, amizade, coragem, sucesso).\n- Escreva três perguntas que Sócrates lhe faria e responda a elas.\n- Registre no caderno como reflexão: a convicção saiu igual, mais precisa ou abalada? Por quê? (200 a 400 palavras).",
 50,["ref.platao.apologia.38a"],"Reflexão registrada no caderno com a convicção, as três perguntas e o balanço.","Experiência direta do exame e de seus efeitos sobre uma opinião própria.",["c13","c15"],RS("REFLECTION")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação com questões objetivas e uma interpretação de texto.","Verificar a compreensão do julgamento, do oráculo e do exame.",
 "- Faça a avaliação depois da leitura integral.",40,[],"Avaliação da unidade enviada.","Evidência de compreensão da *Apologia*.",["c01","c03"],{"assessmentId":"asmt."+uid},pre(uid,1,"A avaliação pressupõe a leitura."))])
a02=A(uid,"Avaliação — Sócrates e a vida examinada",[
 MC(uid,1,"Quais destas acusações foram feitas contra Sócrates segundo a *Apologia*? (marque todas as corretas)",["Corromper os jovens","Não reconhecer os deuses da cidade","Desviar dinheiro público","Introduzir novas divindades"],["a","b","d"],"As acusações registradas são impiedade (não reconhecer os deuses e introduzir novas divindades) e corrupção dos jovens; não há acusação de desvio de dinheiro.",["c01"]),
 SC(uid,2,"Como Sócrates interpreta, ao final de sua investigação, a resposta do oráculo de Delfos?",["Ele é o mais sábio porque sabe mais que todos sobre a natureza","Ele é mais sábio apenas porque não pensa saber o que não sabe","O oráculo errou, e ele o prova","Os artesãos são os verdadeiros sábios"],"b","É a conclusão de 21d: a vantagem de Sócrates é não pensar saber o que não sabe.",["c03"],("INTERPRETATION",)),
 SC(uid,3,"O que Sócrates encontrou ao examinar os artesãos?",["Que nada sabiam","Que sabiam seu ofício, mas por isso se julgavam sábios em coisas mais importantes","Que eram mais sábios que ele em tudo","Que se recusaram a conversar"],"b","Os artesãos tinham saber técnico real, mas estendiam indevidamente essa confiança a outros assuntos (22c–e).",["c03"],("INTERPRETATION",)),
 TF(uid,4,"A *Apologia* é uma transcrição oficial do julgamento, e por isso reproduz com certeza as palavras do Sócrates histórico.",False,"É uma obra de Platão; quanto ela reflete o Sócrates histórico é debatido (problema socrático).",["c01"]),
 SC(uid,5,"A frase «a vida sem exame não é digna de ser vivida» aparece em que momento da obra?",["Na abertura da defesa","No relato do oráculo","Depois da condenação, quando Sócrates explica por que não pode deixar de filosofar","No diálogo com Eutífron"],"c","Ela aparece em 38a, na parte em que, já condenado, Sócrates recusa abandonar a filosofia.",["c03"]),
 DQ(uid,6,"TEXT_INTERPRETATION","Reconstrua o relato do oráculo (20e–23c) como uma sequência de passos e explique em que sentido Sócrates passa a se considerar «mais sábio».",
  ["Apresenta a resposta do oráculo e a perplexidade de Sócrates.","Descreve o exame de políticos, poetas e artesãos e o resultado em cada grupo.","Explica a conclusão de 21d: a vantagem é não pensar saber o que não sabe.","Distingue isso de afirmar que nada se sabe."],
  "rub.interpretacao","A resposta é avaliada pela fidelidade ao texto; não se pede que o estudante concorde com Sócrates.",["c03","c05"],("INTERPRETATION","ARGUMENTATION")),
 SC(uid,7,"Reconstruído em passos, qual destas frases é a **conclusão** do relato do oráculo?",["O oráculo disse que ninguém era mais sábio que Sócrates","Sócrates não se considerava sábio","Os políticos julgavam saber o que não sabiam","A vantagem de Sócrates é não pensar saber o que não sabe"],"d","As três primeiras são premissas (o que o oráculo disse, o que Sócrates pensava de si, o que encontrou no exame); a conclusão é a de 21d.",["c05","c03"],("ARGUMENTATION","INTERPRETATION"))],rubric="rub.interpretacao")
# ---------- u03
uid=MOD+".u03"
u03=U(MOD,3,"Para que serve a filosofia? Valor, infraestrutura conceitual e o direito de pensar",1,
["Reconstruir o argumento de Russell sobre o valor da filosofia (cap. XV).",
 "Explicar a comparação de Mary Midgley entre filosofia e encanamento.",
 "Situar a defesa de Sor Juana Inés de la Cruz do direito de estudar e de pensar.",
 "Formular um argumento próprio sobre a utilidade da filosofia, considerando uma objeção."],
r"""
### A objeção do «homem prático»

Uma objeção antiga acompanha a filosofia: ela não serve para nada. Não produz remédios, pontes nem lucros, e discute há séculos as mesmas perguntas sem chegar a respostas aceitas por todos. Esta unidade apresenta três respostas diferentes a essa objeção, de três contextos diferentes. Nenhuma é apresentada como a resposta certa; o objetivo é compará-las e formular a sua.

### Russell: o valor da incerteza

No último capítulo de *Os problemas da filosofia* (1912), Bertrand Russell enfrenta a objeção do que chama de «homem prático», que reconhece apenas necessidades materiais. Seu argumento tem duas partes. Primeiro, ele reconhece que a filosofia tem poucas respostas definitivas e explica por quê: quando um campo de perguntas passa a admitir respostas seguras, ele tende a se separar da filosofia e virar ciência; o que permanece filosófico são justamente as perguntas que ainda não sabemos resolver.

Segundo, Russell sustenta que o valor da filosofia está em grande parte nessa incerteza. Quem nunca filosofou vive preso aos preconceitos do senso comum, de sua época e de seu país; a filosofia, mesmo sem dar respostas certas, mostra que as coisas mais familiares levantam problemas, amplia o leque do que se considera possível e livra da «tirania do costume». Além disso, a contemplação de questões amplas alarga o próprio pensamento, tirando-o do círculo estreito dos interesses privados. Note que o argumento não promete utilidade no sentido do homem prático; ele contesta o critério de valor que a objeção pressupõe.

### Midgley: filosofia como encanamento

Mary Midgley, num ensaio de 1992, propõe outra imagem. Toda cultura, diz ela, tem por baixo da vida cotidiana uma rede complexa de conceitos, como os edifícios têm uma rede de canos. Ninguém pensa nos canos enquanto eles funcionam; só se percebe que existem quando vazam, entopem ou exalam mau cheiro. Do mesmo modo, os conceitos com que pensamos (liberdade, natureza, pessoa, progresso) só chamam atenção quando produzem confusão ou conflito. A filosofia seria o trabalho de inspecionar e consertar essa rede conceitual.

A imagem de Midgley responde à objeção do homem prático de modo diferente do de Russell: a filosofia é útil, sim, mas como manutenção da infraestrutura conceitual, e o fato de ninguém notar esse trabalho quando dá certo não prova que ele seja desnecessário. Ela também afasta a ideia de que a filosofia seja um luxo para especialistas: os problemas conceituais aparecem na vida de todos.

### Sor Juana: quem pode pensar

A terceira resposta vem de outro ângulo. Em 1691, na Nova Espanha (atual México), a freira e escritora Sor Juana Inés de la Cruz respondeu a uma carta assinada com o pseudônimo «sóror Filoteia da Cruz», que a aconselhava a deixar os estudos profanos. Na *Resposta*, ela narra sua inclinação para o saber desde a infância, defende que as mulheres têm direito a estudar e lista mulheres sábias da história e das Escrituras. Uma de suas observações mais conhecidas é que até na cozinha se pode filosofar, observando como as coisas se transformam, e que, se Aristóteles tivesse cozinhado, teria escrito muito mais.

A *Resposta* desloca a pergunta: antes de saber para que serve a filosofia, é preciso perguntar **quem é admitido a fazê-la**. Uma atividade que se diz universal foi, por muito tempo, restrita por gênero, por condição social e por origem. Esse tema volta no módulo 4, quando se discute quem foi reconhecido como filósofo na história da filosofia.

### Comparando

As três respostas não se excluem. Russell valoriza a libertação do pensamento, Midgley a função de manutenção dos conceitos de uma cultura, Sor Juana o direito de cada pessoa ao exercício do entendimento. Um bom exercício é perguntar o que cada uma deixa de fora: Russell fala pouco de quem tem tempo e condições para filosofar; Midgley não diz como saber se um «conserto» conceitual foi bom; Sor Juana escreve num contexto religioso em que precisa justificar o estudo diante de autoridades, e isso molda seus argumentos.
""",
[("valor-da-incerteza","Valor da incerteza (Russell)","Tese de que a filosofia vale menos pelas respostas que dá do que por libertar do preconceito e ampliar o que se considera possível."),
 ("infraestrutura-conceitual","Infraestrutura conceitual (Midgley)","Rede de conceitos que sustenta o pensamento e a vida de uma cultura e que, como o encanamento, só é notada quando falha."),
 ("tirania-do-costume","Tirania do costume","Expressão de Russell para a aceitação não examinada das opiniões da própria época, classe ou país.")],
r"""
- **Encanamento conceitual em ação**: discussões públicas sobre «liberdade de expressão» muitas vezes travam porque os lados usam o conceito em sentidos diferentes (ausência de censura do Estado, direito de não ser punido socialmente, dever de tolerar). Distinguir os sentidos é trabalho filosófico, e ninguém o nota quando ele já foi feito.
- **Incerteza produtiva**: a pergunta «um animal pode ter direitos?» não tem resposta aceita por todos, mas discuti-la muda o modo como se pensa sobre direitos, mesmo para quem responde que não.
""",
["Qual das três respostas responde melhor à objeção de que a filosofia não serve para nada? Que objeção você faria a ela?",
 "Dê um exemplo de «vazamento» conceitual na vida pública brasileira recente.",
 "Por que a pergunta «quem pode filosofar?» é também uma pergunta filosófica?"],
[("ref.russell.problemas.cap15","REQUIRED","INTRODUTORIA"),("ref.midgley.encanamento.integral","REQUIRED","INTRODUTORIA"),("ref.sorjuana.resposta.integral","REQUIRED","INTERMEDIARIA")],
[("Por que, segundo Russell, a filosofia tem poucas respostas definitivas?","Porque perguntas que passam a ter respostas seguras tendem a se separar dela e virar ciência."),
 ("O que Midgley compara ao encanamento, e por quê?","A rede de conceitos de uma cultura: ninguém a nota até que falhe."),
 ("Que pergunta a *Resposta* de Sor Juana acrescenta ao debate sobre o valor da filosofia?","Quem é admitido a filosofar; ela defende o direito das mulheres ao estudo.")],
[T(uid,1,"READING","Ler Russell sobre o valor da filosofia","Leitura do cap. XV de *Os problemas da filosofia*.","Reconstruir um argumento clássico sobre o valor da filosofia.",
 "- Leia o capítulo XV («The Value of Philosophy»).\n- No caderno, faça um resumo de leitura com: a objeção do «homem prático», a explicação da falta de respostas definitivas e as razões pelas quais a incerteza teria valor.",
 70,["ref.russell.problemas.cap15"],"Resumo de leitura registrado com os três elementos.","Reconstrução do argumento de Russell em passos.",["c03"],RS("READING_SUMMARY")),
 T(uid,2,"COMPARISON","Comparar Midgley e Sor Juana com Russell","Leitura do ensaio de Midgley e da *Resposta* de Sor Juana, com comparação.","Comparar três justificativas da filosofia em contextos diferentes.",
 "- Leia o ensaio de Midgley e a *Resposta* de Sor Juana (se o tempo for curto, a parte em que ela narra sua formação e lista mulheres sábias).\n- No caderno, faça uma comparação: o que cada autor entende por valor da filosofia; a que objeção cada um responde; o que cada um deixa de fora.",
 150,["ref.midgley.encanamento.integral","ref.sorjuana.resposta.integral"],"Comparação registrada no caderno cobrindo os três autores.","Quadro comparativo com uma semelhança e uma diferença entre cada par de autores.",["c03","c07"],RS("COMPARISON"),pre(uid,1,"A comparação parte da leitura de Russell.")),
 T(uid,3,"REFLECTION","Argumentar sobre a utilidade da filosofia","Construção de um argumento próprio.","Praticar a construção de argumento com premissas explícitas e objeção.",
 "- Escreva um argumento, a favor ou contra a tese de que a filosofia é útil, com premissas numeradas e conclusão.\n- Formule a objeção mais forte que você conhece e responda a ela.\n- Registre no caderno como argumento (até 400 palavras). A posição escolhida não importa; importa a qualidade do raciocínio.",
 50,[],"Argumento registrado com premissas, conclusão, objeção e resposta.","Primeiro argumento estruturado do estudante no curso.",["c05","c12","c13","c14"],RS("ARGUMENT")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação com questões objetivas e construção de argumento.","Verificar a compreensão das três posições e a capacidade de argumentar.",
 "- Faça a avaliação depois das leituras e do exercício de argumentação.",40,[],"Avaliação da unidade enviada.","Evidência de compreensão e de argumentação.",["c03","c05"],{"assessmentId":"asmt."+uid},pre(uid,2,"A avaliação pressupõe as leituras."))])
a03=A(uid,"Avaliação — Para que serve a filosofia?",[
 SC(uid,1,"Segundo Russell, por que a filosofia parece ter poucas respostas definitivas?",["Porque os filósofos não usam argumentos","Porque, quando surgem respostas seguras, o campo tende a se tornar uma ciência separada","Porque toda pergunta filosófica é sem sentido","Porque a filosofia depende de revelação"],"b","É a explicação de Russell no capítulo XV: o que permanece filosófico é o que ainda não tem resposta segura.",["c03"],("INTERPRETATION",)),
 SC(uid,2,"Na imagem de Midgley, o que corresponde ao «vazamento» do encanamento?",["A falta de verbas para universidades","Conceitos que passam a gerar confusão ou conflito e por isso chamam atenção","O fim da filosofia","O excesso de leitura"],"b","Para Midgley, a rede conceitual de uma cultura só é notada quando falha, como o encanamento.",["c03","c04"],("INTERPRETATION",)),
 TF(uid,3,"Na *Resposta*, Sor Juana defende o direito das mulheres ao estudo e menciona mulheres sábias da história e das Escrituras.",True,"É um dos eixos da carta de 1691.",["c01"]),
 SC(uid,4,"Qual afirmação descreve corretamente a relação entre a tese de Russell e a objeção do «homem prático»?",["Russell aceita que a filosofia é inútil e por isso deve ser abandonada","Russell contesta o critério de valor da objeção, que só reconhece necessidades materiais","Russell promete que a filosofia gera riqueza","Russell diz que a objeção é verdadeira só para a ciência"],"b","O argumento não promete utilidade prática imediata; questiona o critério de valor pressuposto.",["c03","c06"],("CRITICAL_ANALYSIS",)),
 DQ(uid,5,"ARGUMENT_CONSTRUCTION","Construa um argumento, a favor ou contra a tese «a filosofia é útil», com premissas explícitas e conclusão. Apresente a objeção mais forte à sua posição e responda a ela. Você pode usar Russell, Midgley ou Sor Juana, indicando o texto.",
  ["Conclusão enunciada com clareza (a favor ou contra).","Premissas explícitas que sustentam a conclusão.","Esclarece em que sentido de «útil» o argumento é feito.","Apresenta e responde a uma objeção relevante."],
  "rub.argumento","A posição defendida não é avaliada, apenas a qualidade do raciocínio: os dois lados podem obter o nível máximo.",["c05","c12","c13"],("ARGUMENTATION","CRITICAL_ANALYSIS","INTELLECTUAL_PRODUCTION"))],rubric="rub.argumento")
dump('disciplines/F01/modules/m01.json',M("f01",1,"O que é filosofia e a atitude filosófica","O sentido da palavra filosofia, o espanto e a aporia como começo do pensar, a vida examinada de Sócrates e o debate sobre o valor da filosofia e sobre quem pode filosofar.",[u01,u02,u03]))
import json
json.dump([a01,a02,a03],open('/home/user/gen/asm_m01.json','w'),ensure_ascii=False)
