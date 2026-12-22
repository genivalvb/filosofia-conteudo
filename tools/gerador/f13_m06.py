from f13_common import *
MOD="f13.m06"
u1=unit(MOD,1,"Longino: valores e objetividade social",2,
["Distinguir valores constitutivos e contextuais.","Explicar a objetividade como crítica comunitária.","Avaliar riscos da tese."],
r"""### A pergunta

Se valores influenciam a pesquisa, a ciência deixa de ser objetiva? Longino, em *Ciência como conhecimento social* (1990), distingue valores **constitutivos**, que derivam do que conta como boa prática, e valores **contextuais**, sociais e culturais, que podem orientar hipóteses e o que se toma como evidência.

### A tese

A relação entre dado e hipótese depende de **pressupostos de fundo**. Por isso, o caminho não é negar a influência de valores, mas submeter os pressupostos à crítica. A objetividade é uma propriedade da **comunidade**: exige vias públicas de crítica, resposta à crítica, critérios partilhados e certa igualdade de autoridade intelectual.

### Riscos

Objeções: a proposta pode tornar o consenso critério de verdade, ou abrir espaço a crítica sem competência. Longino responde que o objetivo é melhorar o exame, não decidir por maioria. Outros autores pedem critérios sobre quais valores são legítimos.

### O que não se segue

Reconhecer valores não transforma qualquer crença em ciência, nem autoriza falsificar dados.""",
[("contextual","Valor contextual","Valor social ou cultural que pode orientar a pesquisa."),
 ("critica","Objetividade social","Crítica pública e responsiva na comunidade.")],
"Pressupostos sobre papéis sexuais podem orientar o que se conta como evidência num estudo.",
["Que pressupostos podem passar sem exame?","Quem pode criticar?"],
["ref.longino.social.cap4"],[],"ref.sep.d-social.sel",
[("O que é objetividade para Longino?","Uma propriedade da crítica comunitária."),("Reconhecer valores autoriza inventar dados?","Não.")],
"Leia os capítulos 1, 3 e 4.",
("REFLECTION","Pressupostos de fundo","- Escolha um estudo ou notícia sobre ciência.\n- Indique um pressuposto de fundo e como ele poderia ser criticado.",["c10","c09"]),
[S("Valores contextuais são:",["sociais e culturais, e podem orientar hipóteses","regras lógicas de inferência válida","medidas de instrumentos","constantes físicas"],"Distinção de Longino.","c04","KNOWLEDGE"),
 S("Para Longino, a objetividade é sobretudo:",["propriedade de práticas de crítica da comunidade","ausência total de qualquer pessoa","decisão por maioria simples","intuição de um único pesquisador"],"Cap. 4.","c04","INTERPRETATION"),
 V("A tese de Longino autoriza falsificar dados quando o valor é bom.",False,"Nada disso se segue.","c10","ARGUMENTATION"),
 V("Pressupostos de fundo mediam a relação entre dado e hipótese.",True,"Tese central.","c09","INTERPRETATION"),
 S("Uma objeção discutida é o risco de:",["fazer do consenso o critério de verdade","negar que existam comunidades","proibir qualquer experimento","eliminar a linguagem"],"Objeção clássica.","c10","CRITICAL_ANALYSIS"),
 D("ARGUMENT_CONSTRUCTION","A presença de valores compromete a objetividade? Argumente.",["Distingue os dois tipos de valor.","Usa a condição de crítica.","Objeção.","Resposta."],"rub.argumento",["c09","c10"])],mins=(180,90))
u2=unit(MOD,2,"Ibn al-Haytham: crítica das autoridades e método",3,
["Contextualizar Ibn al-Haytham.","Explicar o ideal do buscador da verdade.","Avaliar o risco de anacronismo."],
r"""### Contexto

Ibn al-Haytham (c. 965 – c. 1040), ativo no Cairo sob os fatímidas, escreveu o *Livro de óptica* e, entre outros trabalhos, *Dúvidas sobre Ptolomeu*. Sua óptica combina geometria, observação e experimento controlado para explicar a visão pela luz que chega aos olhos.

### O buscador da verdade

No prefácio das *Dúvidas*, o investigador é descrito como quem não confia sem exame nos escritos dos antigos, mas se faz crítico do que lê, e também de si próprio, para não cair em preconceito ou indulgência. A crítica das autoridades é uma tarefa dirigida inclusive contra as próprias conclusões.

### Método e anacronismo

É comum chamá-lo de «pai do método científico». A fórmula projeta uma categoria posterior sobre seu contexto e pode apagar antecessores e colegas. Vale descrever o que ele de fato faz: raciocínio demonstrativo, verificação empírica em arranjos controlados e exame de hipóteses.

### Por que estudá-lo aqui

O caso mostra que o ideal de crítica não nasceu em uma única tradição, e permite comparar, com prudência, as exigências de prova em épocas diferentes.""",
[("buscador","Buscador da verdade","Ideal de quem examina criticamente os textos e a si mesmo."),
 ("anacronismo","Anacronismo","Projeção de categorias posteriores sobre um autor antigo.")],
"Ler um mestre com respeito não é aceitar tudo o que ele diz.",
["Criticar a si mesmo é possível?","O que é «método» antes da ciência moderna?"],
["ref.haytham.doubts.prefacio","ref.haytham.optics.1-prefacio"],[],None,
[("Que atitude o buscador da verdade deve ter?","Examinar os antigos e a si mesmo."),("Por que evitar «pai do método»?","É um rótulo anacrônico.")],
"Leia o prefácio das Dúvidas sobre Ptolomeu e o prefácio do livro I da Óptica.",
("COMPARISON","Crítica das autoridades","- Compare o ideal do prefácio com a falseabilidade de Popper.\n- Marque o que a comparação não autoriza concluir.",["c09","c10"]),
[S("No prefácio das Dúvidas, o buscador da verdade é quem:",["examina criticamente o que lê, inclusive as próprias ideias","aceita os antigos por serem antigos","rejeita toda leitura","depende apenas da revelação"],"Ideal de crítica.","c04","INTERPRETATION"),
 S("A óptica de Ibn al-Haytham combina:",["geometria, observação e experimento","somente autoridade dos textos","apenas especulação sobre o belo","astrologia e poesia"],"Método do Livro de óptica.","c04","KNOWLEDGE"),
 V("Chamá-lo de «pai do método científico» é uma descrição sem risco de anacronismo.",False,"A fórmula projeta categorias posteriores.","c10","CRITICAL_ANALYSIS"),
 V("Ibn al-Haytham esteve ativo no Cairo sob os fatímidas.",True,"Contexto histórico.","c04","KNOWLEDGE"),
 S("Comparar Ibn al-Haytham e Popper é legítimo se:",["se declara o critério e os limites da analogia","se supõe que disseram o mesmo","se ignora o contexto","se usa só o título das obras"],"Prudência comparativa.","c10","CRITICAL_ANALYSIS"),
 D("TEXT_INTERPRETATION","Interprete o ideal do buscador da verdade e diga o que ele exige do leitor.",["Localiza a passagem.","Explica a autocrítica.","Aponta um limite.","Relaciona com a disciplina."],"rub.interpretacao",["c09","c10"])],mins=(180,90))
u3=unit(MOD,3,"Ciência fora da Europa: a pergunta de Needham",3,
["Formular a pergunta de Needham.","Identificar os pressupostos da pergunta.","Escrever uma síntese sobre ciência e tradições."],
r"""### A pergunta

Joseph Needham, historiador da ciência e tecnologia na China, formulou a questão: por que a revolução científica moderna surgiu na Europa e não na China, que por séculos esteve à frente em várias técnicas? Ensaios como os de *A grande titulação* (1969) discutem fatores sociais e econômicos.

### Pressupostos

A pergunta vale ser examinada. Ela supõe que há um percurso único rumo à «ciência moderna» e que a ausência de um resultado exige explicação. Alguns historiadores sugerem perguntar o que cada tradição buscava, sem medi-las apenas pela semelhança com a europeia. Também se discute o peso da circulação de saberes entre regiões, como na astronomia e na matemática.

### Uso crítico da fonte

Aqui a leitura é **secundária**: trabalhamos com o que um historiador do século XX afirma, não com textos chineses antigos. Isso limita o que se pode concluir sobre pensadores chineses. O estudante deve separar a descrição dos fatos, a explicação proposta e a avaliação do próprio enquadramento.""",
[("pergunta-needham","Pergunta de Needham","Por que a ciência moderna surgiu na Europa e não na China."),
 ("secundaria","Fonte secundária","Texto que interpreta fontes, não a própria fonte.")],
"Perguntar «por que não houve X» já supõe que X era o destino esperado.",
["A pergunta é justa?","Que evidência mudaria sua resposta?"],
["ref.needham.titration.sel","ref.haytham.doubts.prefacio"],[],None,
[("Qual é a pergunta de Needham?","Por que a ciência moderna surgiu na Europa e não na China."),("Qual é o limite de ler só Needham?","Não se lê diretamente os textos chineses.")],
"Leia os ensaios indicados de A grande titulação.",
("ESSAY","Ensaio: a pergunta bem posta","- Releia os ensaios de Needham, o prefácio de Ibn al-Haytham e suas fichas.\n- Separe, num ensaio de Needham, descrição, explicação e enquadramento, com localizador.\n- Escreva um ensaio de 1.000 a 1.500 palavras sobre como se deve perguntar pela ciência em diferentes tradições, com tese, objeção e resposta.",["c14","c10"]),
[S("A pergunta de Needham é:",["por que a ciência moderna surgiu na Europa e não na China","quando a China deixou de ter técnica","quem inventou a matemática","como medir a Terra"],"Formulação clássica.","c04","KNOWLEDGE"),
 S("Um pressuposto da pergunta que se pode contestar é:",["que há um único percurso rumo à ciência moderna","que a China existiu","que havia técnicas na Europa","que os historiadores leem textos"],"Enquadramento.","c10","CRITICAL_ANALYSIS"),
 V("Constatar que a China esteve à frente em várias técnicas basta para explicar por que a revolução científica moderna não ocorreu lá.",False,"Descrever o fato não o explica.","c09","INTERPRETATION"),
 V("Discute-se o papel da circulação de saberes entre regiões.",True,"Astronomia e matemática.","c09","INTERPRETATION"),
 S("Separar fato, explicação e enquadramento serve para:",["avaliar cada passo com o critério próprio","evitar toda afirmação histórica","dar a última palavra a um autor","reduzir a história à biografia"],"Uso crítico.","c10","ARGUMENTATION"),
 D("ESSAY","Ensaio (1.000 a 1.500 palavras): a pergunta de Needham é bem formulada? Defenda uma tese, identifique o pressuposto em jogo, considere a melhor objeção e responda.",["Formula a pergunta com localizador.","Identifica o pressuposto.","Tese.","Melhor objeção.","Resposta e limite da fonte secundária."],"rub.ensaio-geral",["c14","c10"])],mins=(150,180))
module(6,"Ciência, valores e tradições","Objetividade social, ciência árabe e a pergunta de Needham.",[u1,u2,u3])
