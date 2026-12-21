from f08_common import *
MOD="f08.m03"
u1=unit(MOD,1,"Fundacionismo",2,
["Formular o problema do regresso.","Explicar a ideia de crença básica.","Distinguir versões fortes e moderadas."],
r"""
### O regresso

Se toda crença justificada se apoia em outra, temos um regresso, um círculo ou um fim. O **fundacionismo** sustenta que há um fim: crenças **básicas**, justificadas sem inferência de outras.

### Versões

A versão forte exige que as básicas sejam infalíveis ou indubitáveis (modelo cartesiano). Versões moderadas pedem apenas justificação não inferencial e admitem revisão. Chisholm analisou o **diretamente evidente**, como estados presentes do próprio sujeito.

### Dificuldade

Das poucas crenças infalíveis é difícil reconstruir o mundo; e se as básicas podem falhar, pergunta-se o que as torna justificadas.
""",
[("crenca-basica","Crença básica","Justificada sem ser inferida de outras crenças."),
 ("regresso-epistemico","Regresso epistêmico","Cada razão pede outra razão.")],
"- «Parece-me ver vermelho» foi proposto como básico; «há um carro vermelho ali» vai além.",
["Há crenças que dispensam razões?","A versão moderada responde ao cético?"],
["ref.chisholm.theory.fundamentos"],["ref.descartes.meditacoes.m2"],"ref.sep.fundacionismo.sel",
[("O que é uma crença básica?","Uma justificada sem inferência."),("Qual a diferença entre forte e moderado?","Exigência ou não de infalibilidade.")],
"Leia o capítulo de Chisholm sobre o diretamente evidente.",
("LOGIC_EXERCISE","Construir o argumento do regresso","- Escreva o argumento do regresso em premissas e aponte cada saída.",["c05","c09"]),
[S("O fundacionismo responde ao regresso afirmando que:",["há crenças justificadas sem apoio inferencial em outras","o regresso infinito justifica","o círculo é a única saída","nenhuma crença é justificada"],"O fundacionismo interrompe o regresso com crenças justificadas sem inferência (seção «O regresso»).","c09","KNOWLEDGE"),
 S("Um fundacionismo moderado:",["admite crenças básicas falíveis e revisáveis","exige infalibilidade","dispensa crenças básicas","é o mesmo que coerentismo"],"A versão moderada pede justificação não inferencial, sem infalibilidade (seção «Versões»).","c04","INTERPRETATION"),
 V("Restringir as básicas a estados mentais presentes facilita reconstruir o conhecimento do mundo exterior.",False,"Torna a ponte mais difícil.","c05","CRITICAL_ANALYSIS"),
 S("«Se as básicas podem ser falsas, o que as justifica?» Essa pergunta:",["é o desafio a quem abandona a infalibilidade","refuta qualquer lógica","prova o ceticismo sem mais","não tem relação com o fundacionismo"],"Sem infalibilidade, resta explicar de onde vem a justificação das básicas (seção «Dificuldade»).","c13","ARGUMENTATION")])
u2=unit(MOD,2,"Coerentismo",2,
["Explicar a justificação por coerência.","Reconstruir a crítica à crença básica.","Examinar o problema do isolamento."],
r"""
### A alternativa

O **coerentismo** nega que haja crenças básicas: uma crença se justifica por sua posição num **sistema** coerente, onde as relações são de apoio mútuo, explicação e consistência. BonJour defendeu uma versão elaborada (e mais tarde a abandonou).

### Contra o dado

Se uma experiência justifica por ter conteúdo que afirma algo, ela própria parece precisar de justificação; se não afirma nada, como apoiaria uma crença? Eis o **dilema** contra as fundações.

### O isolamento

Um sistema coerente pode estar desligado do mundo, como uma fantasia bem construída. O coerentista precisa dar lugar à observação sem torná-la fundamento.
""",
[("coerentismo","Coerentismo","Justificação pela integração num sistema coerente."),
 ("isolamento","Objeção do isolamento","Coerência sem contato com o mundo não basta.")],
"- Um detetive aceita um depoimento porque se encaixa com pistas que, por sua vez, o depoimento ajuda a explicar.",
["Apoio mútuo é o mesmo que círculo vicioso?","Como a observação entra num sistema coerente?"],
["ref.bonjour.structure.regresso"],["ref.chisholm.theory.fundamentos"],"ref.sep.coerencia.sel",
[("O que justifica, para o coerentista?","A coerência do sistema."),("O que é o isolamento?","Sistema coerente sem ligação com o mundo.")],
"Leia os capítulos indicados de BonJour.",
("COMPARISON","Comparar fundações e coerência","- Compare as duas respostas ao regresso e a principal dificuldade de cada.",["c07","c09"]),
[S("A objeção do isolamento diz que:",["um sistema pode ser coerente e não dizer nada verdadeiro sobre o mundo","a coerência é impossível","toda crença é básica","o coerentista nega a lógica"],"Coerência interna não garante contato com o mundo (seção «O isolamento»).","c05","ARGUMENTATION"),
 S("Para o coerentista, a justificação é sobretudo:",["uma propriedade holística, do sistema","transmitida linearmente de um ponto sem apoio","a utilidade da crença","a autoridade de quem a afirma"],"O apoio é mútuo e a justificação pertence ao sistema (seção «A alternativa»).","c04"),
 V("BonJour sustentou a vida toda, sem revisão, a versão coerentista do livro de 1985.",False,"Mais tarde abandonou o coerentismo.","c13","KNOWLEDGE"),
 S("«Ou a experiência tem conteúdo afirmativo e pede justificação, ou não tem e não apoia crença.» Uma resposta fundacionista precisa:",["mostrar que há conteúdo que apoia sem precisar ele mesmo de justificação","negar que haja experiências","aceitar o regresso infinito como prova","dispensar o conceito de apoio"],"Para sair do dilema é preciso um conteúdo que apoie sem pedir apoio (seção «Contra o dado»; BonJour, cap. 4).","c13","CRITICAL_ANALYSIS")],mins=(180,75))
u3=unit(MOD,3,"Confiabilismo",2,
["Explicar a tese de Goldman sobre justificação.","Aplicar a noção de processo confiável.","Examinar contraexemplos."],
r"""
### Olhar para o processo

Goldman propõe que uma crença é justificada quando resulta de um **processo cognitivo confiável**, que tende a produzir crenças verdadeiras: percepção em boas condições, memória, inferência correta, e não adivinhação ou desejo.

### Sem acesso

O sujeito não precisa saber que o processo é confiável. Isso acomoda crianças e animais.

### Problemas

Um **clarividente** confiável que nada sabe sobre seu poder parece não ter crença justificada (caso de BonJour). Uma vítima do gênio enganador parece justificada com processos não confiáveis. E qual é o tipo de processo relevante (**problema da generalidade**)?
""",
[("confiabilismo","Confiabilismo","Justificação pela confiabilidade do processo que produz a crença."),
 ("generalidade","Problema da generalidade","Cada crença resulta de processos descritíveis em muitos tipos, com confiabilidades diferentes.")],
"- Um termômetro confiável indica certo sem saber que é confiável; a analogia ajuda e engana.",
["O clarividente está justificado?","Que tipo de processo é «ver um pássaro de longe, ao entardecer»?"],
["ref.goldman.justified.integral"],["ref.bonjour.structure.regresso"],"ref.sep.confiabilismo.sel",
[("O que torna uma crença justificada?","Ter sido produzida por processo confiável."),("O que é o problema da generalidade?","Saber qual tipo de processo avaliar.")],
"Leia o artigo de Goldman.",
("LOGIC_EXERCISE","Testar com casos","- Aplique a tese ao clarividente e à vítima do enganador e diga o que cada caso pressiona (suficiência ou necessidade).",["c05","c13"]),
[S("Para Goldman, a justificação depende:",["da confiabilidade do processo que gerou a crença","de o sujeito ter demonstrado a crença","da coerência apenas","da utilidade"],"Goldman liga a justificação à confiabilidade do processo (seção «Olhar para o processo»).","c09","KNOWLEDGE"),
 S("O caso do clarividente pretende mostrar que a confiabilidade:",["não é suficiente para a justificação","não é possível","é a mesma coisa que acesso reflexivo","refuta o fundacionismo"],"O processo é confiável e, mesmo assim, o sujeito parece não ter justificação (seção «Problemas»).","c05","ARGUMENTATION"),
 S("A vítima do enganador, com experiências como as nossas, pressiona:",["a necessidade da confiabilidade para a justificação","a existência da memória","a definição de verdade","a validade lógica"],"A vítima parece justificada embora seus processos não sejam confiáveis (seção «Problemas»).","c05","ARGUMENTATION"),
 V("No confiabilismo, o sujeito precisa saber que seu processo é confiável para estar justificado.",False,"A confiabilidade justifica sem que o sujeito precise conhecê-la (seção «Sem acesso»).","c04")])
u4=unit(MOD,4,"Internalismo, externalismo e virtudes",2,
["Distinguir internalismo e externalismo.","Apresentar a proposta de Sosa.","Avaliar o que cada posição capta."],
r"""
### Dentro ou fora

O **internalismo** exige que o que justifica esteja acessível ao sujeito; o **externalismo** admite fatores que ele pode ignorar, como a confiabilidade.

### A jangada e a pirâmide

Sosa usa as imagens da jangada (de Neurath) e da pirâmide para opor coerentismo e fundacionismo e sugere olhar para as **virtudes intelectuais**: disposições estáveis que, em certo ambiente, levam à verdade. A crença se avalia pela excelência de quem crê.

### Balanço

Cada lado capta uma exigência: responsabilidade pelas próprias razões e contato efetivo com a verdade.
""",
[("internalismo","Internalismo","O que justifica é acessível ao sujeito."),
 ("virtude-intelectual","Virtude intelectual","Disposição estável e apta a alcançar a verdade.")],
"- Um arqueiro acerta por habilidade, não por sorte: a imagem das virtudes.",
["Posso ser responsável por uma crença falsa sem culpa?","Que virtudes intelectuais você reconhece?"],
["ref.sosa.raft.integral"],["ref.goldman.justified.integral"],"ref.sep.confiabilismo.sel",
[("Que separa internalismo e externalismo?","A exigência de acesso às razões."),("Que propõe Sosa?","Avaliar pela virtude intelectual.")],
"Leia o artigo de Sosa.",
("REFLECTION","Situar-se no debate","- Diga o que exigiria de uma crença sua para chamá-la justificada e que posição isso aproxima.",["c09","c13"]),
[S("O externalismo admite que:",["fatores não acessíveis ao sujeito contribuam para justificar","só razões conscientes justifiquem","nenhuma crença seja verdadeira","a justificação dispense a verdade sempre"],"A diferença está na exigência de acesso (seção «Dentro ou fora»).","c04","KNOWLEDGE"),
 S("Na proposta das virtudes, avalia-se primeiro:",["a disposição de quem crê, em certo ambiente","a forma silogística da frase","o número de pessoas que concordam","o prazer que a crença dá"],"A avaliação parte da virtude intelectual de quem crê (seção «A jangada e a pirâmide»; Sosa 1980).","c09","INTERPRETATION"),
 V("A vítima do enganador é o tipo de caso que costuma favorecer intuições internalistas.",True,"A vítima parece razoável apesar de enganada, o que sugere que a justificação depende do que lhe é acessível.","c13","CRITICAL_ANALYSIS"),
 D("ARGUMENT_CONSTRUCTION","Defenda uma posição sobre a justificação (fundacionismo, coerentismo, confiabilismo ou virtudes), com argumento explícito, uma objeção forte e resposta.",
   ["Formula a tese com clareza.","Dá argumento com premissas identificáveis.","Apresenta objeção forte.","Responde sem caricaturar."],"rub.argumento",["c05","c09"],("INTELLECTUAL_PRODUCTION","ARGUMENTATION"))])
module(3,"Justificação","Fundacionismo, coerentismo, confiabilismo, internalismo e virtudes.",[u1,u2,u3,u4])
