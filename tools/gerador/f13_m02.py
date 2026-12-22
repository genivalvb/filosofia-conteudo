from f13_common import *
MOD="f13.m02"
u1=unit(MOD,1,"Popper: falseabilidade e demarcação",2,
["Explicar o critério de falseabilidade.","Distinguir falseabilidade e verdade.","Avaliar objeções ao critério."],
r"""### O problema da demarcação

Como distinguir teorias científicas de afirmações que não o são? Popper, em *A lógica da pesquisa científica* (1934), rejeita que a indução seja o método da ciência e propõe como critério a **falseabilidade**: uma teoria é científica se proíbe algum acontecimento observável, de modo que se possa conceber uma observação que a contradiga.

### Assimetria

Enunciados universais não são verificáveis por número finito de casos, mas uma única ocorrência contrária os contradiz dedutivamente (*modus tollens*). A ciência progride por conjecturas ousadas e tentativas severas de refutá-las. Uma teoria que sobrevive não fica provada; fica **corroborada** até aqui.

### O que o critério não é

Falseável não quer dizer falsa, nem refutada, nem importante. Uma afirmação não falseável pode ter sentido e interesse; Popper não a considera, por isso, sem significado. Ele recusava o rótulo de positivista nesse ponto.

### Objeções

Na prática, uma observação contrária atinge um conjunto de hipóteses (a teoria, as auxiliares, os instrumentos), não uma afirmação isolada: é a questão que se liga aos nomes de Duhem e Quine. Popper responde com regras metodológicas que proíbem salvar a teoria por ajustes feitos só para isso. A suficiência dessas regras é discutida.""",
[("falseabilidade","Falseabilidade","Propriedade de proibir alguma observação possível."),
 ("corroboracao","Corroboração","Sobrevivência a testes severos, sem prova.")],
"«Todo metal se dilata ao ser aquecido» pode ser contrariado por um único caso.",
["Uma teoria pode ser científica e falsa?","O que fazer diante de uma anomalia?"],
["ref.popper.logic.1-4","ref.popper.conjectures.1"],[],"ref.sep.d-popper.sel",
[("O que torna uma teoria falseável?","Ela proíbe alguma observação possível."),("Sobreviver a testes prova a teoria?","Não; apenas a corrobora.")],
"Leia os capítulos 1 e 4 de A lógica da pesquisa científica e o capítulo 1 de Conjecturas e refutações.",
("CONCEPT_STUDY","Falseável, falso, refutado","- Dê um exemplo de cada um dos três.\n- Explique por que os conceitos não coincidem.",["c09","c04"]),
[S("Segundo Popper, uma teoria é científica quando:",["proíbe alguma observação possível","foi verificada por muitos casos","é aceita por uma comunidade","explica tudo o que possa ocorrer"],"Critério de demarcação.","c04","KNOWLEDGE"),
 S("A assimetria entre verificar e falsear está em que:",["um caso contrário contradiz a universal, muitos favoráveis não a provam","um caso favorável basta para provar a universal","nenhuma observação tem valor lógico","a verificação é mais simples que a refutação"],"Modus tollens.","c10","ARGUMENTATION"),
 V("Para Popper, uma afirmação não falseável é necessariamente sem significado.",False,"Ele distingue demarcação de significado.","c09","INTERPRETATION"),
 V("Uma teoria falseável pode ainda não ter sido refutada.",True,"Falseável não é refutado.","c04","KNOWLEDGE"),
 S("A dificuldade ligada a Duhem e Quine é que:",["a observação contrária atinge um conjunto de hipóteses","nenhuma teoria usa instrumentos","todo enunciado universal é verdadeiro","a lógica dedutiva não vale na ciência"],"Holismo do teste.","c10","CRITICAL_ANALYSIS"),
 D("ARGUMENT_CONSTRUCTION","O critério de falseabilidade basta para demarcar a ciência? Argumente.",["Formula o critério.","Usa a objeção do holismo.","Considera a réplica metodológica.","Conclui."],"rub.argumento",["c09","c10"])],mins=(180,90))
u2=unit(MOD,2,"Verificacionismo, testabilidade e o debate da demarcação",3,
["Expor o programa de testabilidade de Carnap.","Comparar verificação, confirmação e falseamento.","Avaliar se a demarcação é um problema legítimo."],
r"""### O empirismo lógico

Membros do Círculo de Viena buscaram separar os enunciados com conteúdo empírico dos que não o têm. Uma versão forte exigia **verificação** conclusiva, o que excluiria as próprias leis científicas, universais demais para serem verificadas por casos.

### Carnap

Em *Testabilidade e significado* (1936–1937), Carnap substitui a verificação pela **confirmação**: um enunciado pode ser mais ou menos apoiado pela observação, mesmo sem prova. Distingue testabilidade de confirmabilidade e trata a escolha da linguagem como proposta, sujeita a avaliação por sua utilidade.

### Contraste com Popper

Para Popper, o problema é demarcar a ciência, não definir significado; e o que importa não é o grau de confirmação, mas a severidade dos testes. Para Carnap, a pergunta era sobretudo sobre linguagem e conhecimento empírico.

### A demarcação hoje

Alguns autores, como Laudan em escritos dos anos 1980, duvidaram de que exista um critério único e sugeriram avaliar teorias caso a caso. Outros mantêm que distinguir ciência de pseudociência continua tendo relevância pública. A questão é aberta: a dificuldade de um critério necessário e suficiente não implica que tudo seja igualmente confiável.""",
[("confirmacao","Confirmação","Apoio gradual da observação a um enunciado, sem prova."),
 ("demarcacao","Demarcação","Distinção entre o que é ciência e o que não é.")],
"Um horóscopo que se ajusta a qualquer resultado não corre risco de ser contrariado.",
["Há um critério único de ciência?","A ciência precisa de certeza?"],
["ref.carnap.testability.intro"],["ref.popper.logic.1-4"],"ref.sep.d-popper.sel",
[("O que Carnap põe no lugar da verificação?","A confirmação gradual."),("A dificuldade da demarcação implica relativismo?","Não necessariamente.")],
"Leia a introdução e a primeira parte de Testabilidade e significado.",
("DEBATE","Há um critério de ciência?","- Defenda que sim e que não, com as melhores razões.\n- Diga o que sobra do problema se não houver critério único.",["c09","c10"]),
[S("A verificação conclusiva é problemática para as leis científicas porque:",["elas são universais e não se esgotam em casos","elas nunca usam linguagem","elas são todas matemáticas","elas dispensam a observação"],"Universalidade.","c04","KNOWLEDGE"),
 S("Carnap substitui a verificação por:",["confirmação em graus","certeza matemática","intuição intelectual","consenso popular"],"Proposta de 1936–1937.","c04","KNOWLEDGE"),
 V("Para Popper, o problema central é a demarcação, mais que o significado.",True,"Distinção de propósitos.","c09","INTERPRETATION"),
 V("Da falta de um critério único segue-se que toda afirmação tem o mesmo crédito.",False,"A inferência não é válida.","c10","ARGUMENTATION"),
 S("Um motivo para manter a questão da demarcação é:",["sua relevância pública para distinguir pseudociência","sua solução definitiva pela lógica","o fim da observação nas ciências","a irrelevância de testes"],"Razão invocada.","c09","CRITICAL_ANALYSIS"),
 D("SHORT_ANSWER","Explique com um exemplo seu a diferença entre confirmar e falsear.",["Define confirmação.","Define falseamento.","Exemplo próprio.","Mostra a assimetria ou seu limite."],"rub.interpretacao",["c04","c09"])],mins=(180,90))
module(2,"Demarcação e falsificacionismo","Falseabilidade, confirmação e demarcação.",[u1,u2])
