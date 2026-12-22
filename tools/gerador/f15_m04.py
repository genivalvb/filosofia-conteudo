from f15_common import *
MOD="f15.m04"
u1=unit(MOD,1,"Revisão de estrutura e de argumento",3,
["Distinguir revisar de corrigir.","Fazer o esboço reverso.","Testar cada premissa."],
r"""### Revisar não é corrigir

**Corrigir** ajusta ortografia e pontuação. **Revisar** reexamina o que o texto faz: a tese ainda é a mesma? o argumento a sustenta? algo sobra ou falta?

### O esboço reverso

Depois de escrever, resuma cada parágrafo em uma frase e leia só essas frases. O que sobrar de plano é o plano real. Repetições, saltos e parágrafos sem função aparecem logo.

### O leitor hostil

Releia como quem discorda: onde pararia e por quê? Cada premissa merece a pergunta: que razão dou? O prefácio de Ibn al-Haytham às *Dúvidas sobre Ptolomeu* pede que o investigador seja crítico do que lê e suspeite também de si mesmo ao examiná-lo, para evitar preconceito ou indulgência. Estender essa vigilância à revisão do próprio texto é uma aplicação nossa.

### Intervalo

A distância ajuda: reler no dia seguinte permite ver o que o texto diz, e não o que se quis dizer. Guarde cada versão numerada e anote, em poucas linhas, o que mudou e por quê; é a evidência de que houve revisão, não só de que houve retoque.""",
[("esboco-reverso","Esboço reverso","Resumir cada parágrafo para ver o plano real."),
 ("versao","Versão registrada","Cópia numerada com nota sobre mudanças.")],
"Um parágrafo que não consegue ser resumido numa frase provavelmente tem duas ideias ou nenhuma.",
["Sua tese mudou durante a escrita?","Que parágrafo pode sair?"],
["ref.haytham.doubts.prefacio","ref.weston.rulebook.ensaio"],[],None,
[("Revisar e corrigir diferem como?","Revisar reexamina o argumento."),("Que faz o esboço reverso?","Mostra o plano real.")],
"Leia o prefácio das Dúvidas e releia os capítulos de Weston.",
("LOGIC_EXERCISE","Esboço reverso","- Aplique o esboço reverso a um texto seu.\n- Liste três mudanças de estrutura ou argumento.",["c14","c13"]),
[S("Revisar um ensaio, na unidade, é:",["reexaminar tese e argumento do texto","trocar apenas a tipografia e o espaçamento","acrescentar mais citações no final do texto","corrigir somente os erros de ortografia"],"Distinção.","c14","ARGUMENTATION"),
 V("O esboço reverso é feito depois de escrever, para revelar o plano que o texto de fato tem.",True,"Ele mostra o plano real.","c14","ARGUMENTATION"),
 S("Guardar versões numeradas serve para:",["mostrar o que mudou e por quê","aumentar o número de páginas entregues","esconder os erros das primeiras tentativas","impedir que se volte a mudar o texto"],"Evidência.","c15","INTERPRETATION"),
 S("Ler como leitor hostil significa:",["procurar onde alguém que discorda pararia","atacar o autor sem examinar as razões dadas","ler depressa para não perder a confiança","aceitar cada premissa sem perguntar o porquê"],"Método.","c13","CRITICAL_ANALYSIS"),
 D("SHORT_ANSWER","Descreva uma mudança de argumento que você faria num texto seu e por quê.",["Identifica o texto.","Diz o defeito.","Propõe a mudança.","Explica o efeito no argumento."],"rub.producao-curta",["c14","c13"]),
 D("ARGUMENT_CONSTRUCTION","Reconstrua o argumento principal de um texto seu e indique a premissa que você revisaria; formule a objeção que a atinge e responda.",["Objeção e resposta.","Premissas.","Conclusão.","Premissa fraca com razão.","Proposta de reforço."],"rub.argumento",["c05","c15"],("ARGUMENTATION","INTELLECTUAL_PRODUCTION")),
 D("ESSAY","Entregue o esboço reverso de um texto seu e a versão reestruturada de dois parágrafos.",["Frase por parágrafo.", "Problema identificado.", "Parágrafos revisados."],"rub.producao-curta",["c14","c15"])],mins=(300,600))
u2=unit(MOD,2,"Clareza de linguagem e autoavaliação por rubrica",3,
["Escrever com clareza.","Usar a rubrica de ensaio para avaliar o próprio texto.","Reconhecer os limites da autoavaliação."],
r"""### Clareza

George Orwell, em *A política e a língua inglesa* (1946), critica metáforas gastas, palavras pretensiosas e construções vagas que dispensam pensar. As recomendações valem com adaptação: prefira a palavra precisa à ornamental e a frase que diz quem faz o quê. Clareza não é simplificar o problema; é não esconder o que se afirma.

### A rubrica

A rubrica geral de ensaio do curso tem sete critérios, em quatro níveis: correção conceitual, compreensão histórica, coerência, fundamentação, capacidade argumentativa, análise crítica e produção intelectual (tese e clareza), este último com peso 3 no ensaio final desta disciplina. Aplique-a **citando trechos do seu texto** como evidência de cada nível, e não por impressão geral.

### Limites

A autoavaliação é útil para revisar, mas tem vieses: conhecemos a intenção e lemos o que quisemos dizer. Por isso o curso recomenda, no ensaio final, um **avaliador externo**, sem torná-lo obrigatório. Se houver um leitor, peça que reconstrua a sua tese antes de opinar; a diferença entre o que ele reconstrói e o que você pretendia é informação valiosa.""",
[("clareza","Clareza","Dizer o que se afirma sem esconder o pensamento."),
 ("rubrica","Rubrica","Critérios e níveis que descrevem a qualidade.")],
"«A problemática da questão em tela» pode significar apenas «a questão».",
["Que frase sua não diz quem faz o quê?","Que evidência mostra o nível que você se atribui?"],
["ref.orwell.politics.integral"],["ref.weston.rulebook.ensaio"],None,
[("O que Orwell critica?","Vagueza, clichês e pretensão."),("Qual é o risco da autoavaliação?","Ler a intenção no lugar do texto.")],
"Leia o ensaio de Orwell.",
("REFLECTION","Avaliar pela rubrica","- Aplique a rubrica de ensaio a um texto seu, citando evidência para cada critério.\n- Diga o que um leitor externo poderia ver que você não vê.",["c14","c15"]),
[S("Orwell critica sobretudo a linguagem que:",["encobre o que se pensa com vagueza e clichê","usa frases curtas e palavras concretas","declara com precisão quem faz o quê","explica os termos técnicos quando aparecem"],"Ensaio de 1946.","c14","INTERPRETATION"),
 V("Na autoavaliação, basta a impressão geral de qualidade, sem apontar trechos do próprio texto.",False,"A rubrica pede evidências.","c15","ARGUMENTATION"),
 S("Um limite da autoavaliação é que:",["lemos facilmente o que quisemos dizer","ela nunca pode ser registrada por escrito","rubricas só servem para textos de outros","o autor desconhece o próprio argumento"],"Viés.","c13","CRITICAL_ANALYSIS"),
 S("O avaliador externo, no curso, é:",["recomendado no ensaio final, sem ser obrigatório","obrigatório para toda unidade da disciplina","proibido por desfigurar o trabalho do autor","necessário apenas para questões objetivas"],"É recomendado pelo curso, mas não é condição para concluir.","c12","KNOWLEDGE"),
 D("SHORT_ANSWER","Reescreva um parágrafo obscuro e explique as mudanças.",["Original.","Versão clara.","Razões das mudanças.","Nada de conteúdo perdido."],"rub.producao-curta",["c14","c12"]),
 D("TEXT_INTERPRETATION","Aplique a rubrica de ensaio a um trecho seu, com evidência para cada critério.",["Cita trecho.","Julga cada critério.","Indica nível.","Diz o que melhorar."],"rub.producao-curta",["c14","c15"],("INTERPRETATION",)),
 D("ESSAY","Reescreva a conclusão de um texto seu para dizer com clareza o que ficou provado e o que ficou aberto.",["O que se ganhou.", "O que ficou aberto.", "Linguagem precisa."],"rub.producao-curta",["c14","c15"])],mins=(300,600))
module(4,"Revisão, clareza e autoavaliação","Revisar, reescrever e avaliar.",[u1,u2])
