from f13_common import *
MOD="f13.m04"
u1=unit(MOD,1,"Explicação: o modelo de Hempel e Oppenheim",2,
["Descrever o modelo dedutivo-nomológico.","Aplicá-lo a um caso.","Discutir contraexemplos."],
r"""### O modelo

Em *Estudos sobre a lógica da explicação* (1948), Hempel e Oppenheim propõem que explicar um fato é deduzi-lo de **leis gerais** e de **condições iniciais**. O que se explica é o *explanandum*; o que explica, o *explanans*. O argumento deve ser válido, conter pelo menos uma lei, ter conteúdo empírico e premissas verdadeiras.

### Explicar e prever

Uma consequência é a tese da simetria: um argumento que explica depois do fato poderia ter previsto antes dele.

### Contraexemplos

Um caso muito discutido é o do mastro e da sombra: a altura do mastro e a posição do sol permitem deduzir o comprimento da sombra, mas também o comprimento da sombra permite deduzir a altura do mastro. A segunda dedução não parece explicar. O exemplo, associado a críticas de Bromberger, sugere que a forma lógica não basta: a explicação tem uma **direção**, talvez causal.

### Estatística

Muitas explicações usam leis probabilísticas. Hempel tratou delas em escritos posteriores, em que o explanans confere alta probabilidade ao explanandum, o que também gerou objeções.""",
[("dn","Explicação dedutivo-nomológica","Dedução do fato a partir de leis e condições."),
 ("explanandum","Explanandum","Aquilo que se quer explicar.")],
"Por que o cano estourou? Porque a água congelada se expande e a temperatura caiu abaixo de zero.",
["Deduzir é sempre explicar?","Explicar e prever são iguais?"],
["ref.hempel.explanation.1-4"],[],"ref.sep.d-explicacao.sel",
[("O que é explicar, no modelo?","Deduzir o fato de leis e condições."),("O que o mastro e a sombra mostram?","Que a dedução não garante direção explicativa.")],
"Leia as seções 1 a 4.",
("LOGIC_EXERCISE","Montar uma explicação","- Escreva uma explicação dedutiva de um fato cotidiano.\n- Identifique leis, condições e explanandum.",["c09","c04"]),
[S("No modelo de 1948, o explanans deve conter:",["ao menos uma lei geral","somente condições particulares","uma narrativa sem premissas","a opinião de um especialista"],"Condição de adequação.","c04","KNOWLEDGE"),
 S("A tese da simetria afirma que:",["um argumento explicativo poderia ter previsto o fato","toda previsão é falsa","explicar dispensa leis","só o passado pode ser explicado"],"Explicação e previsão.","c04","INTERPRETATION"),
 V("No caso do mastro, deduzir a altura do mastro a partir do comprimento da sombra explica tão bem quanto a dedução inversa.",False,"A segunda direção não explica.","c10","ARGUMENTATION"),
 V("O explanandum é o que se quer explicar.",True,"Definição.","c04","KNOWLEDGE"),
 S("O contraexemplo do mastro sugere que:",["a explicação tem uma direção que a lógica não capta","a dedução é sempre inválida","as sombras não têm causa","não há leis na física"],"Assimetria explicativa.","c10","CRITICAL_ANALYSIS"),
 D("ARGUMENT_CONSTRUCTION","A explicação precisa ser causal? Argumente.",["Expõe o modelo.","Usa o contraexemplo.","Tese.","Objeção e resposta."],"rub.argumento",["c09","c10"])],mins=(180,90))
u2=unit(MOD,2,"Goodman: o novo enigma da indução",3,
["Formular o enigma de «verdul».","Distinguir o problema de Goodman do de Hume.","Avaliar o entrincheiramento como resposta."],
r"""### O predicado verdul

Goodman, em *Fato, ficção e previsão* (1955), inventa o predicado **«grue»** (em português, costuma-se dizer «verdul»): aplica-se às coisas observadas antes de um certo instante t e verdes, e às demais, se azuis. Toda esmeralda observada até t é verde e também verdul. A mesma evidência apoia, então, duas generalizações que divergem quanto ao futuro.

### O que muda em relação a Hume

Hume perguntava por que confiar em qualquer generalização. Goodman pergunta **quais** generalizações a evidência confirma. A forma lógica das duas hipóteses é igual; o critério não pode ser apenas formal.

### Entrincheiramento

A resposta de Goodman é que predicados como «verde» estão **entrincheirados**: foram projetados com êxito no passado. A escolha depende da história dos usos, não de uma propriedade intrínseca.

### Objeções

Pergunta-se se o entrincheiramento não apenas descreve o hábito, sem justificá-lo, e se um predicado novo nunca poderá ser projetado legitimamente. Outros apostam na noção de **espécies naturais**. Essa resposta precisa dizer como reconhecê-las sem já supor a indução.""",
[("verdul","Verdul","Predicado que se aplica às coisas examinadas antes de t, se forem verdes, e às demais, se forem azuis."),
 ("entrincheiramento","Entrincheiramento","Histórico de projeções bem-sucedidas de um predicado.")],
"A mesma amostra de esmeraldas apoia duas previsões incompatíveis.",
["O que torna um predicado projetável?","A história do uso é uma razão?"],
["ref.goodman.fact.3"],["ref.hume.investigacao.4-5"],"ref.sep.d-inducao.sel",
[("Que problema o verdul levanta?","Quais generalizações a evidência confirma."),("Qual é a resposta de Goodman?","O entrincheiramento.")],
"Leia os capítulos 3 e 4.",
("LOGIC_EXERCISE","Construir um predicado verdul","- Invente um predicado análogo para outro caso.\n- Mostre as duas generalizações e a previsão divergente.",["c09","c10"]),
[S("O enigma de Goodman mostra que:",["a mesma evidência pode apoiar hipóteses divergentes","nenhuma esmeralda é verde","a dedução é circular","o futuro é já observado"],"Verdul e verde.","c04","INTERPRETATION"),
 S("A diferença em relação a Hume é que Goodman pergunta:",["quais generalizações são projetáveis","se há generalizações em geral","se as ideias vêm de impressões","se a causalidade é uma substância"],"Novo enigma.","c09","INTERPRETATION"),
 V("Entrincheiramento remete ao histórico de projeções de um predicado.",True,"Resposta de Goodman.","c04","KNOWLEDGE"),
 V("A forma lógica das hipóteses basta para escolher entre verde e verdul.",False,"As duas têm a mesma forma.","c10","ARGUMENTATION"),
 S("Uma objeção ao entrincheiramento é que:",["pode apenas descrever o hábito sem justificá-lo","proíbe usar a palavra verde","torna impossível qualquer observação","confunde esmeraldas com safiras"],"Descritivo × normativo.","c10","CRITICAL_ANALYSIS"),
 D("TEXT_INTERPRETATION","Explique o enigma do capítulo 3 e avalie a resposta do entrincheiramento, do capítulo 4.",["Reconstrói o enigma com localizador.","Explica o entrincheiramento.","Objeção.","Julga."],"rub.interpretacao",["c09","c10"])],mins=(180,90))
u3=unit(MOD,3,"Leis, causalidade e intervenção",3,
["Distinguir regularidade e lei.","Explicar a causalidade por intervenção.","Comparar com a tradição humeana."],
r"""### Regularidade e lei

Que distingue uma **lei** de uma coincidência geral? «Todos os objetos de ouro têm massa menor que mil toneladas» pode ser verdadeiro por acaso; «nenhuma esfera de urânio tem essa massa» tem outra razão: a massa crítica. Diz-se que a lei sustenta contrafactuais (se houvesse tal esfera, ela não se manteria), e a coincidência não. A tradição inspirada em Hume descreve leis como regularidades (com refinamentos); outras atribuem a elas uma necessidade.

### Causalidade

Hume sustentou que só observamos conjunção constante e que a ideia de conexão necessária vem do hábito. Woodward, em *Fazendo as coisas acontecerem* (2003), propõe uma abordagem **intervencionista**: X é causa de Y se uma intervenção possível e adequada sobre X, que não atue sobre Y por outra via, mudaria o valor de Y.

### Ganhos e limites

A abordagem distingue correlação de causa: o barômetro cai antes da tempestade, mas mexer no ponteiro não a produz. Sua definição usa a noção de intervenção, que é causal; o autor responde que não pretende uma redução, mas uma elucidação. A circularidade, assim, é assumida e não é necessariamente viciosa.""",
[("lei","Lei da natureza","Generalização que sustenta contrafactuais, diferente da coincidência."),
 ("intervencao","Intervenção","Mudança em uma variável que isola seu efeito sobre outra.")],
"Forçar o ponteiro do barômetro não faz chover.",
["Uma regularidade perfeita é uma lei?","Explicar causa usando intervenção é circular?"],
["ref.woodward.making.cap2","ref.hume.investigacao.7"],[],"ref.sep.d-explicacao.sel",
[("Como Woodward define causa?","Por mudanças sob intervenção adequada."),("Que caso separa causa de correlação?","O barômetro e a tempestade.")],
"Leia os capítulos 2 e 3 de Woodward e a seção 7 de Hume.",
("COMPARISON","Conjunção e intervenção","- Compare as duas abordagens da causa.\n- Aplique ambas ao caso do barômetro.",["c09","c10"]),
[S("A abordagem intervencionista afirma que X causa Y quando:",["uma intervenção adequada em X mudaria Y","X sempre precede Y no tempo","X e Y são correlacionados","Y não pode ocorrer sem X"],"Definição de Woodward.","c04","KNOWLEDGE"),
 S("O barômetro ilustra que:",["correlação sem efeito sob intervenção não é causa","toda correlação é causal","a causalidade não existe","a pressão não se mede"],"Mexer no ponteiro não produz chuva.","c10","ARGUMENTATION"),
 V("Woodward pretende reduzir a causa a termos inteiramente não causais.",False,"Não pretende redução.","c09","INTERPRETATION"),
 V("Hume liga a ideia de conexão necessária ao hábito.",True,"Seção 7.","c04","INTERPRETATION"),
 S("A crítica de circularidade é respondida dizendo que:",["a análise elucida sem pretender reduzir","a intervenção não é causal de modo algum","a circularidade prova a tese de Hume","leis não existem"],"Posição do autor.","c10","CRITICAL_ANALYSIS"),
 D("ARGUMENT_CONSTRUCTION","A abordagem intervencionista responde ao desafio de Hume? Argumente.",["Expõe as duas posições.","Critério.","Objeção.","Conclusão."],"rub.argumento",["c09","c10"])],mins=(180,90))
module(4,"Explicação, leis e causalidade","Explicação, Goodman e causalidade.",[u1,u2,u3])
