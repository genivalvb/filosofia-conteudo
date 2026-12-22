from f14_common import *
MOD="f14.m02"
u1=unit(MOD,1,"Evidência e probabilidade",2,
["Distinguir a probabilidade de uma hipótese dada a evidência da probabilidade da evidência dada a hipótese.","Considerar a taxa de base.","Aplicar em casos simples."],
r"""
### Inverter não vale

A chance de um teste dar positivo **se** há doença não é a chance de haver doença **se** o teste deu positivo. Depende também de quão comum é a doença (**taxa de base**) e de quantos positivos são falsos.

### Um exemplo

Em 1.000 pessoas, 10 têm a condição. O teste acerta 9 delas e erra 5% das 990 sem a condição (cerca de 50). Entre 59 positivos, só 9 têm a condição: cerca de 15%.

### Evidência

Um dado apoia uma hipótese quando é mais esperado se ela for verdadeira do que se for falsa.
""",
[("taxa-de-base","Taxa de base","Frequência da condição antes da evidência particular."),
 ("razao-verossimilhanca","Força da evidência","Comparação entre quão esperado é o dado sob a hipótese e sob a sua negação.")],
"- Um alarme que dispara por vapor de chuveiro é pouco informativo sobre incêndio, mesmo que sempre dispare quando há fogo.",
["Por que a intuição erra nesses casos?","Uma evidência pode aumentar a probabilidade sem torná-la alta?"],
["ref.tversky.judgment.integral"],["ref.peirce.ilustracoes.3-6"],"ref.sep.bayes.sel",
[("Que é taxa de base?","A frequência antes da evidência."),("Quando um dado apoia uma hipótese?","Quando é mais esperado se ela for verdadeira.")],
"Leia o artigo de Tversky e Kahneman, com atenção à parte sobre representatividade. O cálculo com falsos positivos é desenvolvido na teoria e, como complemento, no verbete sobre Bayes.",
("LOGIC_EXERCISE","Calcular com frequências","- Refaça o exemplo com 100 casos em 1.000, mantendo a detecção de 90% e os 5% de falsos positivos, e explique a diferença.",["c06","c05"]),
[S("Em 1.000 pessoas, 10 têm a condição; o teste detecta 9 delas e dá positivo em 5% das demais. Entre os positivos, a proporção com a condição é baixa porque:",["a condição é rara e há muitos falsos positivos","o teste nunca acerta","não há taxa de base","o cálculo ignora os doentes"],"Cerca de 50 falsos positivos superam 9 verdadeiros.","c06","ARGUMENTATION"),
 S("Um dado apoia uma hipótese quando:",["é mais esperado se ela for verdadeira do que se for falsa","confirma o que já queríamos","é raro em qualquer caso","é citado por muitos"],"É a comparação entre as duas condições.","c13","ARGUMENTATION"),
 V("Um teste pode detectar 90% dos doentes e, ainda assim, a maioria dos positivos não ter a doença.",True,"Com condição rara, os falsos positivos podem superar os verdadeiros.","c06"),
 S("Julgar que alguém é bibliotecário só porque «parece bibliotecário», sem olhar quantos há, é:",["ignorar a taxa de base","aplicar o teorema corretamente","uma dedução válida","um argumento de autoridade"],"É o caso clássico da representatividade.","c06","CRITICAL_ANALYSIS")])
u2=unit(MOD,2,"Heurísticas e vieses",2,
["Descrever três heurísticas.","Reconhecer os vieses associados.","Discutir o alcance filosófico."],
r"""
### Três atalhos

Tversky e Kahneman descrevem a **representatividade** (julgar pela semelhança), a **disponibilidade** (pela facilidade de lembrar) e a **ancoragem** (ajustar pouco a partir de um número inicial).

### Úteis e falhos

Os atalhos costumam funcionar, mas produzem **erros sistemáticos**. Saber disso não nos imuniza.

Há debate (por exemplo, em Gerd Gigerenzer e colaboradores) sobre quando esses resultados revelam erro e quando refletem o formato do problema ou a adaptação do atalho ao ambiente.

### Cuidado

Chamar de «viés» a posição do adversário, sem examinar os argumentos, é também um atalho.
""",
[("heuristica","Heurística","Regra prática que simplifica um julgamento."),
 ("vies","Viés","Desvio sistemático do julgamento.")],
"- Depois de ver muitas notícias de um acidente, superestimar o seu risco (disponibilidade).",
["Há como reduzir o próprio viés?","Falar de vieses alheios refuta suas teses?"],
["ref.tversky.judgment.integral"],["ref.stebbing.pensar.integral"],"ref.sep.vieses.sel",
[("Quais as três heurísticas?","Representatividade, disponibilidade, ancoragem."),("Viés refuta um argumento?","Não por si.")],
"Releia o artigo, agora nas partes sobre disponibilidade e ancoragem.",
("REFLECTION","Observar um julgamento próprio","- Descreva um julgamento seu, o atalho provável e um procedimento para testá-lo.",["c15","c06"]),
[S("Julgar a frequência de algo pela facilidade com que exemplos vêm à mente é:",["disponibilidade","ancoragem","representatividade","dedução"],"A lembrança fácil substitui a contagem.","c06","KNOWLEDGE"),
 S("Estimar um preço depois de ouvir um número alto e ficar perto dele ilustra:",["ancoragem","disponibilidade","modus ponens","caridade"],"O ajuste a partir do ponto inicial é insuficiente.","c06"),
 V("Conhecer a existência de um viés garante que não se cairá nele.",False,"O conhecimento ajuda pouco sem procedimentos de checagem.","c13"),
 S("Dizer que o oponente «só pensa assim por viés» e parar aí:",["não examina as razões dele","refuta o argumento","é evidência direta","é caridade interpretativa"],"A origem de uma crença não decide, por si, sua verdade.","c13")],mins=(60,135))
u3=unit(MOD,3,"Demarcação: ciência, pseudociência e refutabilidade",2,
["Expor o critério de Popper.","Aplicá-lo a afirmações.","Examinar objeções."],
r"""
### Refutabilidade

Popper propõe que o que distingue uma teoria científica é que ela **proíbe** algo: há observações possíveis que a contradiriam. Uma teoria que acomoda qualquer resultado não arrisca nada.

### Não é verdade nem sentido

O critério separa científico de não científico, não verdadeiro de falso, nem com sentido de sem sentido.

### Objeções

Testes envolvem **hipóteses auxiliares** (ponto associado a Duhem e Quine): diante de um resultado contrário, pode-se rever uma delas. Discute-se se há um critério único.
""",
[("refutabilidade","Refutabilidade","Possibilidade de observações contradizerem a teoria."),
 ("hipotese-auxiliar","Hipótese auxiliar","Suposição adicional usada para extrair previsões.")],
"- «Vai chover ou não vai chover» nada proíbe e, por isso, nada arrisca.",
["O que é salvar uma teoria legitimamente?","Há conhecimento valioso não refutável?"],
["ref.popper.conjectures.1"],["ref.hume.investigacao.4-5"],"ref.sep.pseudociencia.sel",
[("O que o critério exige?","Que a teoria proíba algo."),("Que objeção há?","Hipóteses auxiliares.")],
"Leia o capítulo 1.",
("DEBATE","Debater o critério","- Um caso que ele decide bem e um que o complica.",["c13","c11"]),
[S("Segundo o critério de Popper, uma teoria é científica se:",["há observações possíveis que a contradiriam","já foi confirmada muitas vezes","é aceita pela maioria","não pode ser testada"],"Importa o que ela proíbe.","c11","KNOWLEDGE"),
 S("Uma previsão falha; o cientista revê o instrumento e não a teoria. Isso:",["pode ser legítimo, se a revisão puder ser testada","é sempre desonesto","prova a teoria","mostra que não há ciência"],"O problema é a revisão que apenas blinda a teoria.","c13"),
 V("Para Popper, o que não é científico é sem sentido.",False,"O critério é de demarcação, não de significado.","c13","INTERPRETATION"),
 S("Uma explicação que se ajusta a qualquer resultado:",["não arrisca ser refutada","é a mais forte possível","é demonstrativa","é necessariamente falsa"],"Sem proibir nada, não pode ser testada.","c06")])
u4=unit(MOD,4,"Incerteza e decisão: o que dizer quando não se sabe",2,
["Graduar a confiança.","Distinguir ignorância, risco e controvérsia.","Comunicar limites sem omitir o que se sabe."],
r"""
### Graus

Entre «certo» e «não sei nada» há graus. Uma boa afirmação diz **quão** confiante está e **por quê**.

### Três situações

**Risco**: conhecemos probabilidades. **Ignorância**: não as temos. **Controvérsia**: especialistas divergem, e é preciso saber sobre o quê.

A distinção entre risco e incerteza é costumeiramente associada a Frank Knight; o que aqui se chama ignorância corresponde à falta de probabilidades conhecidas.

### Clifford

Clifford conta o caso de um armador que abafa as próprias dúvidas sobre um navio e passa a crer que ele é seguro. Para Clifford, ele seria culpado mesmo que o navio chegasse ao destino, porque não tinha direito de crer com a evidência que tinha. A tese é debatida (William James a contesta em *A vontade de crer*).

### Honestidade

Fabricar dúvida sobre o que está bem estabelecido e afirmar com certeza o que é aberto são erros opostos.
""",
[("calibracao","Calibração","Ajuste entre a confiança declarada e a força das razões."),
 ("controversia-genuina","Controvérsia genuína","Divergência fundamentada entre quem domina o assunto.")],
"- «Os dados sugerem, com amostra pequena, que...» é mais informativo que «está provado» ou «ninguém sabe».",
["Quando suspender o juízo?","Dúvida pode ser usada como arma?"],
["ref.clifford.ethics.1"],["ref.arendt.truth.integral"],None,
[("Que é calibração?","Confiança proporcional às razões."),("Que erros opostos há?","Falsa dúvida e falsa certeza.")],
"Leia a primeira parte de Clifford.",
("SUMMARY","Reescrever afirmações","- Reescreva três afirmações categóricas indicando grau de confiança e razões.",["c11","c13"]),
[S("Uma afirmação bem calibrada:",["indica a força das razões que a sustentam","é sempre categórica","evita qualquer compromisso","depende do tom de voz"],"A confiança acompanha a evidência.","c11"),
 S("Há controvérsia genuína quando:",["quem domina o tema diverge com razões","alguém nega sem argumento","o assunto é popular","ninguém estudou"],"Nem toda negação é controvérsia.","c13"),
 V("Apresentar como aberta uma questão bem estabelecida pode enganar tanto quanto a falsa certeza.",True,"A dúvida fabricada distorce o estado das razões.","c13"),
 D("ARGUMENT_CONSTRUCTION","Tome uma afirmação incerta de interesse público (sem posicionar-se politicamente), diga o que a apoiaria, o que a enfraqueceria e com que grau de confiança você a sustentaria hoje.",
   ["Formula a afirmação com precisão.","Indica evidências pró e contra.","Declara grau de confiança.","Justifica o grau."],"rub.argumento",["c11","c15"])])
module(2,"Evidência, vieses e incerteza","Probabilidade, heurísticas, demarcação e calibração.",[u1,u2,u3,u4])
