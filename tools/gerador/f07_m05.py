import helpers  # F07 aprovada pela banca (R2 + conferência, 2026-12-21)
from helpers import *
import json
MOD="f07.m05"
# ---------- u01
uid=MOD+".u01"
u01=U(MOD,1,"Falácias formais e as Refutações sofísticas",1,
["Definir falácia e distinguir falácias formais e informais.",
 "Reconhecer a afirmação do consequente e a negação do antecedente.",
 "Apresentar a divisão de Aristóteles entre falácias dependentes e independentes da linguagem (*Refutações sofísticas* 4–5)."],
r"""
### O que é uma falácia

Chama-se **falácia** um argumento que parece bom sem ser. A tradição distingue as **falácias formais**, em que o defeito está na própria forma (qualquer argumento com aquela forma é inválido), das **informais**, em que o defeito está no conteúdo, na linguagem ou no contexto. Chamar algo de falácia é uma acusação que precisa ser justificada: o mesmo esquema pode ser falacioso num contexto e razoável em outro, sobretudo nas informais.

### Duas falácias formais clássicas

- **Afirmação do consequente**: «Se P, então Q; Q; logo, P.» Se chove, a rua fica molhada; a rua está molhada; logo, choveu. Mas um caminhão-pipa pode ter passado.
- **Negação do antecedente**: «Se P, então Q; não P; logo, não Q.» Se chove, a rua fica molhada; não choveu; logo, a rua não está molhada.

As duas imitam formas válidas (o *modus ponens* e o *modus tollens*), e por isso enganam. O teste é o de sempre: um contraexemplo com premissas verdadeiras e conclusão falsa.

### Aristóteles: as refutações aparentes

As *Refutações sofísticas* são o primeiro tratado sistemático sobre argumentos enganosos. Nos capítulos 4 e 5, Aristóteles divide as refutações aparentes em **dependentes da linguagem** (seis: homonímia, anfibolia, composição, divisão, acento e forma da expressão) e **independentes da linguagem** (sete: acidente, uso de uma expressão em sentido absoluto ou relativo, ignorância da refutação, consequente, petição de princípio, tomar como causa o que não é causa, e reunir várias perguntas numa só). A tradição indiana também classificou razões defeituosas: as pseudorrazões (*hetvābhāsa*) do *Nyāya-sūtra*, estudadas no módulo 6. Várias das categorias aristotélicas sobrevivem nos manuais, às vezes com o sentido mudado: a «falácia do consequente» de Aristóteles inclui a afirmação do consequente, mas não se reduz a ela.
""",
[("falacia","Falácia","Argumento que parece bom sem ser."),
 ("falacia-formal","Falácia formal","Defeito na forma: todo argumento com aquela forma é inválido."),
 ("afirmacao-consequente","Afirmação do consequente","Forma inválida: se P então Q; Q; logo P."),
 ("negacao-antecedente","Negação do antecedente","Forma inválida: se P então Q; não P; logo não Q."),
 ("refutacao-aparente","Refutação aparente","Na terminologia das *Refutações sofísticas*, argumento que parece refutar sem refutar.")],
r"""
- «Se ele fosse culpado, teria ficado nervoso no depoimento. Ficou nervoso; logo, é culpado.» (Afirmação do consequente: inocentes também ficam nervosos.)
- **Homonímia**: «O banco está cheio de dinheiro; sentei no banco; logo, sentei em algo cheio de dinheiro.»
""",
["Por que a afirmação do consequente engana tanto?",
 "Uma das categorias de Aristóteles ainda lhe parece útil hoje? Qual?",
 "Chamar um argumento de falácia encerra a discussão?"],
[("ref.aristoteles.refutacoes.4-5","REQUIRED","INTERMEDIARIA"),("ref.forallx.tfl","COMPLEMENTARY","INTRODUTORIA")],
[("O que distingue uma falácia formal de uma informal?","Na formal, o defeito está na forma; na informal, no conteúdo, linguagem ou contexto."),
 ("Qual é a forma da afirmação do consequente?","Se P então Q; Q; logo P."),
 ("Em que dois grupos Aristóteles divide as refutações aparentes?","Dependentes e independentes da linguagem."),
 ("Cite duas falácias dependentes da linguagem em Aristóteles.","Por exemplo, homonímia e anfibolia.")],
[T(uid,1,"READING","Ler Refutações sofísticas 4–5","Leitura dos capítulos sobre os tipos de refutação aparente.","Conhecer a primeira classificação das falácias.",
 "- Leia os capítulos 4 e 5.\n- No caderno, faça um resumo de leitura com as treze espécies e um exemplo, seu ou de Aristóteles, para cinco delas.",
 70,["ref.aristoteles.refutacoes.4-5"],"Resumo de leitura registrado.","Compreensão da classificação aristotélica.",["c03","c01"],RS("READING_SUMMARY")),
 T(uid,2,"LOGIC_EXERCISE","Testar formas condicionais","Exercício com dez argumentos condicionais.","Distinguir formas válidas e falaciosas.",
 "- Para dez argumentos condicionais, diga se a forma é *modus ponens*, *modus tollens*, afirmação do consequente ou negação do antecedente.\n- Para as inválidas, dê um contraexemplo.\n- Registre no caderno como nota.",
 45,[],"Nota com dez argumentos classificados e contraexemplos.","Domínio das falácias formais.",["c05","c06"],RS("NOTE")),
 T(uid,3,"LOGIC_EXERCISE","Caçar ambiguidades","Exercício com falácias de linguagem.","Reconhecer homonímia e anfibolia.",
 "- Encontre em jornais, propagandas ou conversas três argumentos que dependam de homonímia ou anfibolia.\n- Explique as duas leituras e mostre como a conclusão depende da troca de sentido.\n- Registre no caderno como nota.",
 40,["ref.aristoteles.refutacoes.4-5"],"Três exemplos analisados.","Sensibilidade às falácias de linguagem.",["c06","c04"],RS("NOTE"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação objetiva.","Verificar falácias formais e a classificação aristotélica.","- Faça a avaliação depois das atividades.",30,[],"Avaliação da unidade enviada.","Evidência de reconhecimento das falácias formais.",["c06"],{"assessmentId":"asmt."+uid},pre(uid,2,"A avaliação pressupõe o exercício."))])
a01=A(uid,"Avaliação — Falácias formais",[
 FI(uid,1,"«Se a empresa tivesse lucro, distribuiria dividendos. Distribuiu dividendos; logo, teve lucro.»",["Modus ponens","Afirmação do consequente","Negação do antecedente","Modus tollens"],"b","Dividendos podem vir de reservas.",["c06"]),
 FI(uid,2,"«Se estudar, passo. Não estudei; logo, não passo.»",["Modus tollens","Negação do antecedente","Afirmação do consequente","Válido"],"b","Pode-se passar sem ter estudado.",["c06"]),
 SC(uid,3,"Nas *Refutações sofísticas* 4–5, Aristóteles divide as refutações aparentes em:",["Formais e materiais","Dependentes e independentes da linguagem","Dedutivas e indutivas","Retóricas e dialéticas"],"b","Seis dependentes e sete independentes da linguagem.",["c03"],("KNOWLEDGE",)),
 TF(uid,4,"Um argumento com a forma da afirmação do consequente pode ter conclusão verdadeira.",True,"Inválido não quer dizer conclusão falsa; quer dizer que a verdade das premissas não a garante.",["c05"],("ARGUMENTATION",)),
 FI(uid,5,"«Toda estrela brilha; Fulano é uma estrela do futebol; logo, Fulano brilha no céu.» Qual é a falácia?",["Homonímia (equívoco)","Petição de princípio","Ataque à pessoa","Generalização apressada"],"a","«Estrela» muda de sentido.",["c06"])],kind="OBJECTIVE",instr=OBJ)
# ---------- u02
uid=MOD+".u02"
u02=U(MOD,2,"Falácias informais e os quatro argumentos de Locke",1,
["Reconhecer falácias informais frequentes: ataque à pessoa, espantalho, falso dilema, petição de princípio, apelo à autoridade, generalização apressada.",
 "Apresentar os quatro tipos de argumento de Locke (*Ensaio* IV.xvii.19–22) e o sentido original de *ad hominem*.",
 "Distinguir usos falaciosos e legítimos do apelo à autoridade."],
r"""
### Um catálogo mínimo

- **Ataque à pessoa** (*ad hominem*, no sentido atual): rejeitar uma tese pelas características de quem a defende.
- **Espantalho**: refutar uma versão distorcida da posição adversária.
- **Falso dilema**: apresentar duas opções como as únicas quando há outras.
- **Petição de princípio**: supor nas premissas o que se quer provar.
- **Apelo à autoridade**: tomar a palavra de alguém como prova. É falacioso quando a autoridade não é competente no assunto, quando os especialistas divergem ou quando a autoridade substitui a razão que poderia ser examinada.
- **Generalização apressada**: concluir sobre um grupo a partir de poucos casos ou de casos não representativos.

### Locke e os nomes latinos

No *Ensaio sobre o entendimento humano* (IV.xvii.19–22), Locke descreve quatro tipos de argumento que as pessoas usam para levar outras ao seu assentimento. O argumento *ad verecundiam* apela à reverência por pessoas de prestígio; o *ad ignorantiam* exige que o adversário aceite a tese ou apresente outra melhor; o *ad hominem* pressiona alguém com as consequências dos seus próprios princípios ou concessões; o *ad judicium* recorre às provas tiradas da natureza das coisas. Só o último, diz Locke, traz verdadeira instrução.

Note que o *ad hominem* de Locke não é o ataque à pessoa: é um argumento a partir das premissas do interlocutor, que pode ser legítimo para mostrar uma incoerência, mas não prova a tese. O sentido mudou ao longo da história, e é útil saber que o mesmo nome designa coisas diferentes.

### Falácia ou argumento razoável?

Muitos esquemas informais são razoáveis com ressalvas. Confiar no médico é um apelo à autoridade legítimo; mostrar que uma testemunha mentiu antes é relevante para avaliar o seu testemunho, sem ser ataque à pessoa. A pergunta certa é sempre: essa razão é relevante e suficiente para *esta* conclusão?
""",
[("ad-hominem","Ataque à pessoa","Rejeitar uma tese pelas características de quem a defende, em vez de examinar as razões."),
 ("espantalho","Espantalho","Refutar uma versão distorcida da posição adversária."),
 ("falso-dilema","Falso dilema","Apresentar duas alternativas como as únicas quando há outras."),
 ("peticao-principio","Petição de princípio","Pressupor nas premissas a conclusão que se pretende provar."),
 ("ad-judicium","Argumento ad judicium","Em Locke, argumento a partir das provas tiradas da natureza das coisas.")],
r"""
- **Espantalho**, nos dois sentidos de um mesmo debate: «Os defensores da redução da jornada querem que ninguém trabalhe» e «Os críticos da redução da jornada querem que ninguém descanse». Nos dois casos, a posição real do outro lado é outra.
- **Falso dilema**: «Ou você apoia este projeto do jeito que está, ou é contra a educação.»
- **Apelo legítimo à autoridade**: «A comunidade de climatologistas, em grande maioria, conclui X a partir de dados publicados.» A autoridade é competente, há consenso e as razões podem ser examinadas.
""",
["Por que mostrar a incoerência de alguém não prova que a tese dele é falsa?",
 "Quando confiar num especialista é racional?",
 "Por que o espantalho é tão eficaz em debates públicos?"],
[("ref.locke.ensaio.4-17","REQUIRED","INTERMEDIARIA"),("ref.aristoteles.refutacoes.4-5","COMPLEMENTARY","INTERMEDIARIA")],
[("Quais são os quatro argumentos de Locke?","Ad verecundiam, ad ignorantiam, ad hominem e ad judicium."),
 ("O que é o ad hominem em Locke?","Pressionar alguém com as consequências dos seus próprios princípios ou concessões."),
 ("Quando o apelo à autoridade é falacioso?","Quando a autoridade não é competente, há divergência entre especialistas ou ela substitui razões examináveis."),
 ("O que é a petição de princípio?","Supor nas premissas o que se quer provar.")],
[T(uid,1,"READING","Ler Locke, Ensaio IV.xvii.19–22","Leitura dos parágrafos sobre os quatro argumentos.","Conhecer a origem moderna dos nomes latinos.",
 "- Leia os §§ 19 a 22 do cap. XVII do Livro IV.\n- No caderno, faça um resumo de leitura: o que é cada argumento e por que só o ad judicium traz instrução.",
 40,["ref.locke.ensaio.4-17"],"Resumo de leitura registrado.","Compreensão dos quatro argumentos de Locke.",["c03","c01"],RS("READING_SUMMARY")),
 T(uid,2,"LOGIC_EXERCISE","Identificar falácias informais","Exercício com doze trechos.","Reconhecer falácias informais em textos reais.",
 "- Em doze trechos (debates, redes sociais, editoriais de posições variadas), identifique a falácia, se houver, e justifique.\n- Pelo menos dois trechos devem ser casos razoáveis que parecem falaciosos; explique a diferença.\n- Registre no caderno como nota.",
 70,[],"Nota com doze trechos analisados.","Reconhecimento crítico de falácias.",["c06","c13"],RS("NOTE")),
 T(uid,3,"LOGIC_EXERCISE","Reformular sem a falácia","Reescrita de argumentos falaciosos.","Transformar falácias em argumentos examináveis.",
 "- Escolha quatro trechos falaciosos do exercício anterior.\n- Reescreva cada um como o melhor argumento possível para a mesma conclusão, sem a falácia.\n- Registre no caderno como argumento.",
 45,[],"Quatro argumentos reformulados.","Uso do princípio de caridade na crítica.",["c05","c13"],RS("ARGUMENT"),pre(uid,2,"Pressupõe a identificação.")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação objetiva.","Verificar o reconhecimento de falácias informais.","- Faça a avaliação depois das atividades.",30,[],"Avaliação da unidade enviada.","Evidência de reconhecimento de falácias informais.",["c06"],{"assessmentId":"asmt."+uid},pre(uid,2,"A avaliação pressupõe a identificação."))])
a02=A(uid,"Avaliação — Falácias informais",[
 FI(uid,1,"«Não precisamos ouvir os argumentos dele sobre impostos; ele já foi multado por estacionar em local proibido.»",["Ataque à pessoa","Falso dilema","Petição de princípio","Apelo à autoridade"],"a","A multa não é relevante para a tese sobre impostos.",["c06"]),
 FI(uid,2,"«Ou proibimos totalmente os celulares nas escolas, ou aceitamos que os alunos não aprendam nada.»",["Espantalho","Falso dilema","Generalização apressada","Homonímia"],"b","Há outras opções (uso regulado, por exemplo).",["c06"]),
 FI(uid,3,"«Este jornal é confiável, porque o seu próprio editorial garante que ele só publica a verdade.» Qual é o problema?",["Petição de princípio","Espantalho","Apelo à força","Nenhum"],"a","A garantia só vale se o jornal já for confiável, que é o que se quer provar.",["c06"]),
 SC(uid,4,"O argumento *ad hominem*, no sentido de Locke, consiste em:",["Insultar o adversário","Pressionar alguém com as consequências dos seus próprios princípios ou concessões","Apelar à reverência por pessoas ilustres","Recorrer às provas tiradas das coisas"],"b","É o sentido do *Ensaio* IV.xvii.21.",["c03"],("INTERPRETATION",)),
 TF(uid,5,"Todo apelo à autoridade é falacioso.",False,"É legítimo quando a autoridade é competente, há consenso e as razões podem ser examinadas.",["c06"],("CRITICAL_ANALYSIS",))],kind="OBJECTIVE",instr=OBJ)
# ---------- u03
uid=MOD+".u03"
u03=U(MOD,3,"Susan Stebbing e o pensamento crítico na vida pública",1,
["Apresentar o projeto de *Thinking to Some Purpose* (1939), de L. Susan Stebbing.",
 "Analisar o uso de linguagem emotiva, slogans e «pensamento enlatado» em discursos públicos.",
 "Aplicar a análise lógica a um texto político ou publicitário real, de qualquer orientação.",
 "Construir um argumento sobre o papel do pensamento crítico na democracia."],
r"""
### Uma lógica para cidadãos

L. Susan Stebbing (1885–1943) foi uma das figuras centrais da filosofia analítica britânica e a primeira mulher a ocupar uma cátedra de filosofia no Reino Unido. Em *Thinking to Some Purpose* (Pensar com propósito), publicado pela Penguin em 1939, ela aplica as ferramentas da lógica a jornais, propaganda e discursos de políticos do seu tempo. O livro parte da convicção de que uma democracia depende de cidadãos capazes de pensar com clareza e de resistir à manipulação.

### Ferramentas de Stebbing

- **Linguagem emotiva**: palavras que carregam aprovação ou reprovação e que, usadas sem argumento, substituem a análise pela reação.
- **Pensamento enlatado** («potted thinking»): crenças resumidas em fórmulas prontas, cômodas para repetir e que dispensam o exame das razões.
- **Analogias enganosas** e **escolhas de palavras** que fazem o ouvinte aceitar uma conclusão sem perceber.

Stebbing examina jornais, propaganda e discursos de governantes britânicos da sua época, e insiste que o mesmo rigor deve ser aplicado às nossas próprias crenças. Seu alvo declarado não é uma posição, mas o modo de pensar que dispensa razões.

### Por que estudar Stebbing

Além do seu interesse lógico, o livro é um precursor do que hoje se chama **pensamento crítico** e da lógica informal. Sua autora lembra também que a história da lógica tem mulheres de peso, muitas vezes esquecidas nos manuais.
""",
[("linguagem-emotiva","Linguagem emotiva","Uso de palavras carregadas de aprovação ou reprovação no lugar de razões."),
 ("pensamento-enlatado","Pensamento enlatado","Expressão de Stebbing (potted thinking) para crenças reduzidas a fórmulas prontas que dispensam exame."),
 ("pensamento-critico","Pensamento crítico","Exame das razões de uma crença ou discurso, incluindo as próprias."),
 ("analogia-enganosa","Analogia enganosa","Comparação que transfere uma conclusão entre casos que não se parecem no aspecto relevante.")],
r"""
- «Esse projeto é uma **farra** com o dinheiro público» e «esse projeto é um **investimento** no futuro» podem descrever a mesma despesa. Nenhuma das duas frases é, sozinha, um argumento.
- Slogans como «Sempre foi assim» ou «Isso é coisa do passado» funcionam como pensamento enlatado: resumem uma posição complexa numa fórmula que parece dispensar razões.
""",
["Que slogans você repete sem ter examinado as razões?",
 "Por que Stebbing pede o mesmo rigor para as nossas próprias crenças?",
 "A linguagem emotiva é sempre um problema, ou tem um lugar legítimo?"],
[("ref.stebbing.pensar.integral","REQUIRED","INTERMEDIARIA"),("ref.locke.ensaio.4-17","COMPLEMENTARY","INTERMEDIARIA")],
[("O que Stebbing chama de pensamento enlatado?","Crenças reduzidas a fórmulas prontas que dispensam o exame das razões."),
 ("Qual é a convicção que move *Thinking to Some Purpose*?","Que a democracia depende de cidadãos capazes de pensar com clareza."),
 ("O que é linguagem emotiva?","Palavras carregadas de aprovação ou reprovação usadas no lugar de argumentos.")],
[T(uid,1,"READING","Ler Thinking to Some Purpose","Leitura de capítulos escolhidos do livro de Stebbing.","Conhecer a lógica aplicada de Stebbing na fonte.",
 "- Leia ao menos três capítulos do livro, incluindo o primeiro.\n- No caderno, faça um resumo de leitura com as ferramentas de análise que Stebbing usa e um exemplo de cada.",
 120,["ref.stebbing.pensar.integral"],"Resumo de leitura registrado.","Compreensão do projeto de Stebbing.",["c03","c01"],RS("READING_SUMMARY")),
 T(uid,2,"INTERPRETATION","Analisar um discurso público à maneira de Stebbing","Análise de discurso real.","Aplicar as ferramentas de Stebbing a um texto atual.",
 "- Escolha um discurso, propaganda ou editorial atual. Se possível, escolha um com o qual você concorda.\n- Identifique a linguagem emotiva, os slogans e as falácias, reconstrua o argumento central e avalie-o.\n- Registre no caderno como argumento.",
 80,["ref.stebbing.pensar.integral"],"Análise registrada.","Aplicação crítica e imparcial da análise lógica.",["c06","c13","c04"],RS("ARGUMENT"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,3,"LOGIC_EXERCISE","Traduzir linguagem emotiva em proposições neutras","Exercício de reescrita.","Separar avaliação e descrição.",
 "- Reescreva dez frases carregadas (de lados variados) em linguagem descritiva neutra.\n- Diga o que mudou e se a frase original continha algum argumento.\n- Registre no caderno como nota.",
 40,[],"Dez frases reescritas.","Sensibilidade à linguagem emotiva.",["c06","c04"],RS("NOTE")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação mista.","Verificar a compreensão de Stebbing e a construção de argumento.","- Faça a avaliação depois das atividades.",50,[],"Avaliação da unidade enviada.","Evidência de análise crítica e argumentação.",["c06","c13"],{"assessmentId":"asmt."+uid},pre(uid,2,"A avaliação pressupõe a análise do discurso."))])
a03=A(uid,"Avaliação — Stebbing e o pensamento crítico",[
 SC(uid,1,"*Thinking to Some Purpose* (1939) tem como alvo principal:",["Uma ideologia política específica","O modo de pensar que dispensa razões","A lógica formal matemática","A religião"],"b","Seu alvo declarado é o pensamento que dispensa razões; ela pede rigor também com as próprias crenças.",["c03"],("INTERPRETATION",)),
 FI(uid,2,"«Esse plano é uma farra irresponsável.» Como argumento contra o plano, o que falta?",["Nada; é um argumento completo","Razões: a frase só exprime reprovação com linguagem emotiva","Uma conclusão","Uma autoridade"],"b","Linguagem emotiva não substitui razões.",["c06"]),
 TF(uid,3,"Para Stebbing, o rigor crítico deve ser aplicado também às crenças com que concordamos.",True,"É um ponto central do livro.",["c13"],("CRITICAL_ANALYSIS",)),
 DQ(uid,4,"ARGUMENT_CONSTRUCTION","Construa um argumento sobre a tese de Stebbing de que a democracia depende da capacidade dos cidadãos de pensar com clareza. Você pode defendê-la, criticá-la ou qualificá-la. Use um exemplo concreto, apresente a objeção mais forte e responda a ela.",
  ["Reconstrói com fidelidade a tese de Stebbing.","Apresenta premissas explícitas e um exemplo pertinente.","Apresenta e responde a uma objeção relevante (por exemplo, sobre o papel das instituições ou das emoções na política).","Apoia em evidências os juízos sobre atores políticos; filiação partidária ou ideológica não é tratada como razão."],
  "rub.argumento","Qualquer posição pode obter o nível máximo; avalia-se o raciocínio.",["c13","c05","c12"],("ARGUMENTATION","CRITICAL_ANALYSIS"))],rubric="rub.argumento")
dump('disciplines/F07/modules/m05.json',M("f07",5,"Falácias e argumentação na vida pública","Falácias formais e informais, a classificação das *Refutações sofísticas*, os quatro argumentos de Locke e a lógica aplicada de Susan Stebbing aos discursos públicos.",[u01,u02,u03]))
json.dump([a01,a02,a03],open('/home/user/gen/asm_f07_m05.json','w'),ensure_ascii=False)
