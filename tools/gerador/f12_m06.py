from f12_common import *
MOD="f12.m06"
u1=unit(MOD,1,"Ateísmo, agnosticismo e a crítica da religião",2,
["Distinguir ateísmo e agnosticismo.","Explicar a projeção em Feuerbach.","Avaliar os argumentos de Russell."],
r"""### Termos

**Ateísmo** costuma designar a negação da existência de Deus; **agnosticismo**, a suspensão do juízo ou a tese de que não se pode saber. Huxley, que cunhou o termo «agnóstico», o descreveu como um método: não afirmar saber o que não se pode demonstrar. Há usos diferentes das duas palavras, e convém declará-los.

### Feuerbach

Em *A essência do cristianismo* (1841), sustenta que os atributos de Deus são atributos da essência humana projetados para fora: a consciência de Deus é consciência do homem. A tese é uma explicação da crença, e uma explicação da origem não demonstra por si a falsidade: seria uma **falácia genética** se o argumento parasse aí.

### Russell

Na conferência de 1927, Russell examina argumentos tradicionais (primeira causa, lei natural, desígnio, moral) e sustenta que nenhum prova; acrescenta uma crítica moral e histórica da religião instituída. A crítica das instituições e o exame dos argumentos são tarefas diferentes.

### Avaliação

As críticas modernas pedem razões, não insulto. A mesma exigência vale para as defesas.""",
[("agnosticismo","Agnosticismo","Não afirmar saber o que não se pode demonstrar."),
 ("projecao","Projeção","Atributos humanos atribuídos a um ser divino, em Feuerbach.")],
"Um amigo diz que Deus é só o ideal humano; isso basta para refutar?",
["Explicar uma crença a refuta?","Suspender o juízo é uma posição?"],
["ref.feuerbach.essence.intro","ref.russell.christian.integral","ref.huxley.agnosticism.integral"],[],"ref.sep.r-ateismo.sel",
[("Que método Huxley propõe?","Não afirmar saber o indemonstrável."),("O que é projeção em Feuerbach?","Atributos humanos postos em Deus.")],
"Leia os trechos de Feuerbach, a conferência de Russell e o ensaio de Huxley.",
("CONCEPT_STUDY","Origem e verdade","- Explique a falácia genética com um exemplo seu.\n- Diga se o argumento de Feuerbach cai nela.",["c13","c10"]),
[S("Huxley descreve o agnosticismo como:",["um método de não afirmar saber o indemonstrável","a certeza de que Deus não existe de modo algum","uma religião com ritos e dogmas próprios","a tese de que toda crença é falsa"],"1889.","c04","KNOWLEDGE"),
 S("A tese de Feuerbach é que os atributos divinos:",["são atributos humanos projetados para fora","são demonstrados pela lógica formal","nada têm a ver com a vida humana","são revelados sem mediação alguma"],"Introdução.","c04","INTERPRETATION"),
 V("Mostrar a origem de uma crença demonstra, por si só, que ela é falsa.",False,"Seria falácia genética.","c13","CRITICAL_ANALYSIS"),
 V("Russell examina argumentos tradicionais e critica a religião instituída.",True,"Conferência de 1927.","c04","KNOWLEDGE"),
 S("Examinar argumentos e criticar instituições são:",["tarefas diferentes, que pedem razões próprias","a mesma coisa sob dois nomes","incompatíveis em qualquer discussão","desnecessárias para quem já tem opinião"],"Delimitação.","c08","ARGUMENTATION"),
 D("ARGUMENT_CONSTRUCTION","A explicação de Feuerbach enfraquece o teísmo? Argumente.",["Expõe a projeção.","Distingue origem e verdade.","Objeção.","Conclui."],"rub.argumento",["c08","c13"])],mins=(180,90))
u2=unit(MOD,2,"Fideísmo, pragmatismo e a ética da crença",3,
["Reconstruir a aposta de Pascal.","Contrastar Clifford e James.","Avaliar razões práticas para crer."],
r"""### Pascal

No fragmento da aposta, Pascal supõe que a razão não decide se Deus existe e argumenta que é preciso apostar: se há ganho infinito no caso de Deus existir e perda finita no contrário, convém apostar que existe. O argumento é prático, não prova a existência; e a questão de como crer por decisão é tratada pelo próprio texto, que fala em hábitos.

### Objeções

A objeção dos **muitos deuses**: a mesma forma recomendaria apostar em divindades incompatíveis. A objeção da sinceridade: crer por interesse pode ser crer mal.

### Clifford e James

Clifford sustenta que é errado, sempre e em toda parte, crer em qualquer coisa sem evidência suficiente. James responde, em *A vontade de crer*, que há escolhas vivas, forçadas e momentosas que a evidência não decide e em que é legítimo decidir pela natureza passional. A discussão envolve o que conta como evidência e que riscos aceitamos. **Fideísmo**, em sentido amplo, é a tese de que a fé não depende da razão; há versões moderadas e radicais, e não é idêntico a irracionalismo.""",
[("aposta","Aposta de Pascal","Argumento prático a partir de ganhos e perdas."),
 ("evidencialismo","Evidencialismo","Só crer com evidência suficiente (Clifford).")],
"Quem precisa escolher sem provas não pode deixar de escolher ao adiar.",
["É errado crer sem evidência?","Posso decidir crer?"],
["ref.pascal.pensees.aposta","ref.clifford.ethics.1","ref.james.will.integral"],[],"ref.sep.r-pragmatico.sel",
[("O que a aposta não faz?","Não prova que Deus existe."),("Qual é a regra de Clifford?","Não crer sem evidência suficiente.")],
"Leia o fragmento da aposta, a primeira parte do ensaio de Clifford e o de James.",
("DEBATE","Clifford contra James","- Defenda cada um com o melhor argumento.\n- Diga em que condições James vale.",["c08","c13"]),
[S("A aposta de Pascal pretende:",["recomendar uma escolha quando a razão não decide","demonstrar pela lógica a existência de Deus","mostrar que nenhuma escolha é necessária","provar que a perda seria infinita ao crer"],"Fragmento.","c04","INTERPRETATION"),
 S("A objeção dos muitos deuses diz que:",["a mesma forma recomendaria apostas incompatíveis","há um número finito de deuses a contar","a aposta só vale em sociedades politeístas","ninguém jamais aposta sob incerteza"],"Objeção clássica.","c13","CRITICAL_ANALYSIS"),
 V("Para James, qualquer crença pode ser adotada por vontade, sem condições.",False,"Exige escolha viva, forçada e momentosa não decidida pela evidência.","c13","INTERPRETATION"),
 V("Clifford condena crer sem evidência suficiente.",True,"Máxima do ensaio.","c04","KNOWLEDGE"),
 S("Sobre o fideísmo, é correto dizer que:",["há versões distintas e não coincide com irracionalismo","é sempre idêntico à recusa de todo pensamento","nasce exclusivamente com Clifford em 1877","é a tese de que só a ciência produz fé"],"Delimitação.","c10","ARGUMENTATION"),
 D("ARGUMENT_CONSTRUCTION","É legítimo crer sem evidência suficiente? Argumente.",["Expõe Clifford.","Expõe James com suas condições.","Tese.","Objeção e resposta."],"rub.argumento",["c08","c13"])],mins=(180,90))
u3=unit(MOD,3,"Ensaio de síntese: sobre a existência de Deus",3,
["Formular uma tese própria sobre um problema de filosofia da religião.","Reconstruir com justiça a posição contrária.","Escrever o ensaio de síntese."],
r"""### A tarefa

Este é o ensaio sobre a existência de Deus previsto para a disciplina. **Qualquer posição** pode ser defendida: teísta, ateia, agnóstica, não teísta ou outra. Avalia-se a argumentação, e não a conclusão.

### O que um bom ensaio faz

Declara o problema em termos que um opositor aceitaria; delimita o conceito de Deus em jogo, pois o Deus de Anselmo, o Īśvara do Nyāya e o Céu dos moístas não são o mesmo; escolhe poucos argumentos e examina suas premissas; apresenta a melhor objeção em sua forma mais forte; responde, ou reconhece o que fica sem resposta.

### Erros a evitar

Atacar uma caricatura, misturar explicação da origem de uma crença com sua verdade, apoiar-se em autoridade no lugar de razão, e prometer mais do que o argumento entrega. A conclusão pode ser modesta.

### Uso das fontes

Cite com localizador e separe o que o autor diz do que você conclui. Revise o texto uma vez depois de um intervalo, respondendo à pergunta: qual premissa um leitor razoável rejeitaria?""",
[("conceito-deus","Delimitar o conceito","Dizer de que noção de Deus ou de realidade última se fala."),
 ("objecao-forte","Melhor objeção","A forma mais forte da posição contrária.")],
"Antes de perguntar se Deus existe, pergunte qual Deus.",
["Que premissa sua um adversário rejeitaria?","O que você ainda não sabe?"],
["ref.anselmo.proslogion.2-4","ref.tomas.st.1-2-3","ref.hume.dialogos.10-11","ref.russell.christian.integral","ref.udayana.kusumanjali.5","ref.dharmakirti.pramana.2"],[],"ref.sep.r-ateismo.sel",
[("Que se avalia no ensaio?","A argumentação, não a conclusão."),("Por que delimitar o conceito de Deus?","Porque as noções diferem entre tradições.")],
"Releia os argumentos que você escolher, com as fichas das unidades anteriores.",
("ESSAY","Ensaio sobre a existência de Deus","- Escolha uma tese sobre a existência de Deus ou sobre a realidade última.\n- Escreva 1.000 a 1.500 palavras com tese, argumento, localizadores, melhor objeção e resposta.\n- Registre no caderno.",["c14","c08"]),
[S("No ensaio desta unidade, o que se avalia é:",["a qualidade do argumento, qualquer que seja a posição","a adesão à posição predominante nos textos lidos","a quantidade de autores citados sem exame","a rejeição de toda a religião instituída"],"Regra de neutralidade.","c14","KNOWLEDGE"),
 S("Delimitar o conceito de Deus importa porque:",["argumentos diferentes falam de noções diferentes","todas as tradições usam a mesma definição","evita qualquer exame das premissas","torna desnecessária a objeção contrária"],"Método.","c08","ARGUMENTATION"),
 V("Atacar uma versão fraca da posição contrária fortalece o ensaio.",False,"É um erro a evitar.","c13","CRITICAL_ANALYSIS"),
 V("Uma conclusão modesta pode ser a adequada ao argumento.",True,"Não prometer demais.","c13","INTERPRETATION"),
 S("Uma boa resposta à objeção pode:",["reconhecer o que permanece sem solução","ignorar o que a objeção afirma","substituir a razão por autoridade","mudar a tese sem avisar o leitor"],"Honestidade intelectual.","c13","CRITICAL_ANALYSIS"),
 D("ESSAY","Ensaio (1.000 a 1.500 palavras): defenda uma posição sobre a existência de Deus ou sobre a realidade última. Delimite o conceito, reconstrua o argumento com localizadores, apresente a melhor objeção e responda.",["Delimita o conceito.","Apresenta a tese e o argumento com localizador.","Formula a melhor objeção em termos justos.","Responde ou reconhece o limite.","Não apoia a conclusão em autoridade."],"rub.ensaio-geral",["c14","c08"])],mins=(150,180))
module(6,"Ateísmo, fideísmo e ensaio de síntese","Crítica da religião, crença e evidência, ensaio.",[u1,u2,u3])
