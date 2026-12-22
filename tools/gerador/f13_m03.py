from f13_common import *
MOD="f13.m03"
u1=unit(MOD,1,"Kuhn: ciência normal, crise e revolução",2,
["Explicar paradigma e ciência normal.","Descrever a passagem de anomalia a crise.","Avaliar a tese da incomensurabilidade."],
r"""### A ciência normal

Kuhn, em *A estrutura das revoluções científicas* (1962), descreve a maior parte da pesquisa como **ciência normal**: trabalho dentro de um quadro partilhado, que fixa problemas, métodos e critérios de solução. Seu principal nome para esse quadro é **paradigma**, termo usado em sentidos diversos; no posfácio de 1969 ele distingue a matriz disciplinar e o exemplo compartilhado.

### Anomalia e crise

A ciência normal resolve enigmas e, por isso mesmo, encontra o que não se encaixa. Uma anomalia isolada é comum e geralmente adiada; o acúmulo e a centralidade delas podem gerar **crise** e a disputa entre candidatos a novo quadro.

### Revolução

A mudança de paradigma não se decide só por um teste: envolve critérios como precisão, consistência, alcance, simplicidade e fecundidade, que os cientistas podem ponderar de modos diferentes. Kuhn desenvolve essa lista em «Objetividade, juízo de valor e escolha de teoria» (conferência de 1973, publicada em *A tensão essencial*, 1977). A **incomensurabilidade** indica que os conceitos de quadros rivais não se traduzem ponto por ponto.

### Leituras

Críticos como Lakatos viram aí um convite ao irracionalismo, a «psicologia das massas»; Kuhn rejeitou essa interpretação e sustentou que há boas razões, embora não um algoritmo. Também se discute o que o exemplo histórico permite concluir sobre como se deveria proceder.""",
[("paradigma","Paradigma","Quadro partilhado que orienta a ciência normal."),
 ("incomensurabilidade","Incomensurabilidade","Falta de medida comum ponto por ponto entre quadros rivais.")],
"A mecânica newtoniana guiou gerações de enigmas antes de ser posta em questão.",
["Uma anomalia basta para abandonar um quadro?","Há progresso entre paradigmas?"],
["ref.kuhn.structure.normal","ref.kuhn.structure.revolucao","ref.kuhn.structure.debate"],[],"ref.sep.d-kuhn.sel",
[("O que é ciência normal?","Pesquisa dentro de um quadro partilhado."),("O que é uma crise?","Situação em que anomalias abalam o quadro.")],
"Leia os capítulos 2 a 4, 6 a 10, 12, 13 e o posfácio de 1969.",
("CONCEPT_STUDY","Paradigma em dois sentidos","- Explique a matriz disciplinar e o exemplo compartilhado.\n- Dê um exemplo escolar de cada.",["c09","c10"]),
[S("A ciência normal se caracteriza por:",["resolver enigmas dentro de um quadro partilhado","refutar o quadro a cada experimento","rejeitar qualquer pressuposto teórico","decidir tudo por voto público"],"Descrição do cap. 2 a 4.","c04","KNOWLEDGE"),
 S("Uma crise se instala sobretudo quando:",["anomalias centrais resistem e se acumulam","surge qualquer resultado inesperado","um cientista muda de opinião","acaba o financiamento de um laboratório"],"Caps. 6 a 8.","c09","INTERPRETATION"),
 V("Kuhn aceitava a leitura de que a escolha entre paradigmas é irracional.",False,"Rejeitou a acusação.","c10","ARGUMENTATION"),
 V("No posfácio de 1969, Kuhn distingue sentidos do termo paradigma.",True,"Matriz e exemplo.","c04","KNOWLEDGE"),
 S("Os critérios de escolha que Kuhn menciona:",["podem ser ponderados de modo diferente por cientistas","formam um algoritmo que decide sem juízo","são exclusivamente experimentais","são apenas preferências estéticas"],"Há razões sem algoritmo.","c10","CRITICAL_ANALYSIS"),
 D("ARGUMENT_CONSTRUCTION","A incomensurabilidade impede que se fale em progresso? Argumente.",["Explica incomensurabilidade.","Distingue tradução de comparação.","Objeção em termos justos.","Conclui."],"rub.argumento",["c09","c10"])],mins=(360,90))
u2=unit(MOD,2,"Lakatos e Feyerabend: programas e método",3,
["Explicar núcleo duro e cinturão protetor.","Contrastar programas progressivos e degenerativos.","Avaliar o «tudo vale» de Feyerabend."],
r"""### Lakatos

Lakatos propõe avaliar não teorias isoladas, mas **programas de pesquisa** ao longo do tempo. Cada um tem um **núcleo duro**, protegido por decisão metodológica, e um **cinturão protetor** de hipóteses auxiliares que se ajusta às dificuldades. O programa é **progressivo** quando os ajustes preveem fatos novos que se confirmam, e **degenerativo** quando apenas acomodam o que já se sabia.

### Uma dificuldade

Como um programa degenerativo pode se recuperar, não há prazo fixo para abandoná-lo. O próprio Lakatos admite que a avaliação é retrospectiva, o que alguns julgam enfraquecer a força normativa do critério.

### Feyerabend

Em *Contra o método* (1975), Feyerabend argumenta, com casos como o de Galileu, que as regras metodológicas propostas foram violadas em momentos de avanço. A fórmula «tudo vale» é apresentada como o que restaria a quem quisesse um princípio que não inibisse o progresso, não como receita para aceitar qualquer afirmação.

### Leitura cuidadosa

O argumento pode ser lido como anarquismo epistemológico ou como crítica ao dogmatismo metodológico. Os casos históricos escolhidos são discutidos pelos historiadores da ciência.""",
[("nucleo","Núcleo duro","Hipóteses centrais de um programa, não postas à prova diretamente."),
 ("progressivo","Programa progressivo","Programa cujos ajustes antecipam fatos novos.")],
"Uma nova auxiliar que prevê um planeta desconhecido pesa mais que uma inventada depois do fato.",
["Quando abandonar um programa?","Nenhuma regra vale sempre: o que se segue?"],
["ref.lakatos.research.sel","ref.feyerabend.method.intro"],["ref.sep.d-feyerabend.sel"],"ref.sep.d-lakatos.sel",
[("Quando um programa é degenerativo?","Quando só acomoda o já sabido."),("O que Feyerabend contesta?","Regras metodológicas universais.")],
"Leia as seções indicadas de Lakatos e, de Feyerabend, a introdução, os capítulos iniciais e um dos capítulos sobre Galileu.",
("COMPARISON","Popper, Kuhn, Lakatos","- Compare como cada um trata uma anomalia.\n- Aponte o que Lakatos herda de cada um.",["c09","c10"]),
[S("Um programa progressivo é aquele cujos ajustes:",["preveem fatos novos que se confirmam","apenas acomodam o já conhecido","mudam o núcleo duro a cada teste","proíbem qualquer hipótese auxiliar"],"Critério de Lakatos.","c04","KNOWLEDGE"),
 S("O «núcleo duro» é:",["o conjunto central protegido por decisão metodológica","o cinturão de hipóteses auxiliares","o registro de dados experimentais","a opinião da comunidade externa"],"Estrutura do programa.","c04","KNOWLEDGE"),
 V("Para Feyerabend, «tudo vale» é uma receita para aceitar qualquer afirmação.",False,"É crítica a regras universais.","c09","INTERPRETATION"),
 V("A avaliação de programas em Lakatos tem caráter em parte retrospectivo.",True,"Ele o admite.","c10","ARGUMENTATION"),
 S("Uma objeção recorrente ao critério de Lakatos é que:",["não há prazo fixo para abandonar um programa","ele exige abandonar o núcleo à primeira anomalia","ele nega que haja fatos novos","ele proíbe comparar programas"],"Força normativa.","c10","CRITICAL_ANALYSIS"),
 D("AUTHOR_COMPARISON","Compare Lakatos e Feyerabend quanto à possibilidade de regras metodológicas.",["Pergunta comum.","Fidelidade a cada autor.","Critério.","Limite."],"rub.comparacao",["c09","c10"])],mins=(180,90))
u3=unit(MOD,3,"Bachelard e Canguilhem: obstáculo e norma",3,
["Explicar obstáculo epistemológico.","Distinguir norma e média em Canguilhem.","Comparar a epistemologia histórica com Kuhn."],
r"""### Bachelard

Em *A formação do espírito científico* (1938), Bachelard sustenta que o conhecimento avança contra um conhecimento anterior. O **obstáculo epistemológico** não é a falta de informação, mas algo interior ao próprio ato de conhecer: a experiência primeira, o fascínio pelas imagens, as generalizações fáceis. O espírito científico começa por formular **problemas** claramente.

### Canguilhem

Em *O normal e o patológico* (tese de 1943, depois incorporada ao livro de 1966), Canguilhem questiona que o patológico seja apenas variação quantitativa do normal. A norma não se confunde com a média estatística: o ser vivo estabelece normas em relação com o ambiente, e saúde é a capacidade de instituir novas normas diante das mudanças. A distinção importa para a biologia e a medicina.

### Uma tradição

Bachelard e Canguilhem praticam uma **epistemologia histórica**: estudam como conceitos se formam e se corrigem, com atenção à história das ciências e sem supor um método único. Há afinidades com Kuhn, como a ideia de ruptura, mas os contextos e os objetivos diferem; a comparação não deve supor influência que não esteja documentada.""",
[("obstaculo","Obstáculo epistemológico","Entrave interno ao ato de conhecer que precisa ser superado."),
 ("normatividade","Normatividade vital","Capacidade do ser vivo de instituir normas.")],
"Chamar o calor de fluido por parecer «óbvio» pode travar a pergunta certa.",
["Que imagem sua atrapalha um conceito?","Uma média define saúde?"],
["ref.bachelard.formation.cap1","ref.canguilhem.normal.sel"],["ref.kuhn.structure.normal"],None,
[("O que é um obstáculo epistemológico?","Um entrave interior ao conhecer."),("Norma é o mesmo que média?","Não, para Canguilhem.")],
"Leia o discurso preliminar e o capítulo 1 de Bachelard e os trechos indicados de Canguilhem.",
("REFLECTION","Obstáculo e norma","- Confronte uma tese de Bachelard e uma de Canguilhem, com localizador; diga um ponto de contato, uma diferença e uma dúvida.\n- Identifique uma imagem intuitiva sua sobre um fenômeno e mostre por que ela pode atrapalhar.",["c09","c03"]),
[S("Um obstáculo epistemológico, em Bachelard, é:",["um entrave interior ao próprio ato de conhecer","a falta de instrumentos de medida","uma proibição política da pesquisa","um erro de cálculo isolado"],"Cap. 1.","c04","KNOWLEDGE"),
 S("Para Canguilhem, a saúde relaciona-se com:",["a capacidade de instituir novas normas diante de mudanças","a coincidência exata com a média da população","a ausência de qualquer variação","a quantidade de dados clínicos"],"Normatividade.","c04","INTERPRETATION"),
 V("Para Bachelard, o conhecimento científico prolonga sem ruptura a experiência primeira.",False,"Há ruptura.","c09","INTERPRETATION"),
 V("Canguilhem distingue a norma vital da simples média estatística.",True,"Tese central.","c04","ARGUMENTATION"),
 S("Ao comparar Bachelard e Kuhn, convém:",["notar afinidades sem presumir influência documentada","afirmar que são a mesma teoria","ignorar o contexto de cada um","tratar só das datas"],"Cautela comparativa.","c10","CRITICAL_ANALYSIS"),
 D("ARGUMENT_CONSTRUCTION","Saúde pode ser definida por uma média? Argumente a partir de Canguilhem.",["Distingue norma e média.","Usa um exemplo.","Objeção do estatístico.","Resposta."],"rub.argumento",["c09","c10"])],mins=(180,90))
module(3,"Paradigmas, programas e epistemologia histórica","Kuhn, Lakatos, Feyerabend, Bachelard e Canguilhem.",[u1,u2,u3])
