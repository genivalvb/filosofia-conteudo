from f05_common import *
MOD="f05.m06"
u1=unit(MOD,1,"Horkheimer e Adorno: esclarecimento e indústria cultural",3,
["Expor a tese da dialética do esclarecimento.","Explicar a indústria cultural.","Avaliar a crítica."],
r"""
### A tese

Em *Dialética do esclarecimento*, o **esclarecimento**, que quis libertar os homens do medo, pode converter-se em novo mito e em **dominação** quando a razão se reduz a instrumento.

### Indústria cultural

A cultura produzida em série padroniza e promete prazer sem exigir pensamento.

### Debate

Críticos dizem que o diagnóstico é totalizante e subestima a recepção ativa do público.
""",
[("esclarecimento","Esclarecimento","Projeto de libertação pela razão."),
 ("industria-cultural","Indústria cultural","Produção de cultura padronizada como mercadoria.")],
"- Uma canção feita para soar familiar em dez segundos dispensa atenção.",
["A razão instrumental é a única razão?","O público é passivo?"],
["ref.horkheimer.dialetica.cultural"],["ref.kant.esclarecimento.integral"],"ref.sep.c-critica.sel",
[("Tese central?","O esclarecimento pode tornar-se mito e dominação."),("Indústria cultural?","Cultura em série.")],
"Leia os capítulos indicados.",
("REFLECTION","Testar o diagnóstico","- Aplique a tese a um produto cultural atual e diga o que falta para sustentá-la.",["c08","c13"]),
[S("Para os autores, o esclarecimento pode:",["converter-se em dominação","eliminar todo conflito","acabar com a razão","garantir a liberdade"],"A razão instrumental domina.","c04","INTERPRETATION"),
 S("A indústria cultural se caracteriza por:",["padronização e mercadoria","liberdade artística plena","ausência de público","culto aos clássicos"],"Produz em série.","c04","KNOWLEDGE"),
 S("Uma crítica é que a tese:",["subestima a recepção ativa","ignora a economia","nega a cultura","é só matemática"],"O público pode reinterpretar.","c13","CRITICAL_ANALYSIS"),
 V("Os autores propõem abandonar toda razão.",False,"Criticam sua redução a instrumento.","c05","ARGUMENTATION"),
 S("Na indústria cultural, o prazer oferecido:",["dispensa o pensamento próprio", "x1", "x2", "x3"],"O produto é feito para não exigir esforço.","c04","INTERPRETATION"),
 D("ARGUMENT_CONSTRUCTION","A crítica à indústria cultural é elitista? Argumente.",["Tese do texto.","Posição.","Objeção."],"rub.argumento",["c08","c13"])],mins=(180,75))
u2=unit(MOD,2,"Habermas: modernidade inacabada",3,
["Expor a defesa do projeto moderno.","Relacionar com a razão comunicativa.","Comparar com Adorno."],
r"""
### A tese

Na conferência de 1980, Habermas sustenta que a **modernidade** é um projeto ainda **inacabado**: não se deve abandoná-la, mas desenvolver as potencialidades da razão que ficaram comprimidas.

### Comunicação

Habermas propõe reaproximar as esferas especializadas (ciência, moral, arte) da prática comunicativa cotidiana. A noção de **razão comunicativa**, voltada ao entendimento, é desenvolvida de modo sistemático na *Teoria do agir comunicativo* (1981), que não integra esta leitura.

### Debate

Na própria conferência, Habermas critica autores franceses que aproxima de um antimodernismo. Seus interlocutores questionam essa classificação e perguntam se o ideal de consenso não exclui diferenças.
""",
[("modernidade","Modernidade como projeto","Ideal de autonomia e razão ainda por cumprir."),
 ("razao-comunicativa","Razão comunicativa","Razão voltada ao entendimento mútuo.")],
"- Discutir uma regra pedindo razões é exercer comunicação e não só cálculo.",
["O consenso é meta adequada?","A modernidade deve ser corrigida ou abandonada?"],
["ref.habermas.moderno.integral"],["ref.horkheimer.dialetica.cultural"],"ref.sep.c-critica.sel",
[("Tese de 1980?","A modernidade é projeto inacabado."),("Razão comunicativa?","Voltada ao entendimento.")],
"Leia a conferência.",
("COMPARISON","Comparar Habermas e Adorno","- Compare as duas avaliações da razão.",["c07","c08"]),
[S("Para Habermas, a modernidade é:",["um projeto inacabado","um erro a abandonar","um mito antigo","uma moda estética"],"Deve ser desenvolvida.","c04","KNOWLEDGE"),
 S("A razão comunicativa se volta ao:",["entendimento mútuo","domínio da natureza","cálculo de lucro","silêncio"],"Contrasta com a instrumental.","c04","INTERPRETATION"),
 S("Uma objeção pós-estruturalista é que:",["o consenso pode excluir diferenças","não há razão","a comunicação é impossível sempre","a modernidade não existiu"],"Pede atenção ao que fica fora.","c13","CRITICAL_ANALYSIS"),
 V("Habermas e a primeira Teoria Crítica avaliam a razão de modo idêntico.",False,"Habermas amplia o conceito de razão.","c07","ARGUMENTATION"),
 S("Para Habermas, um caminho para os impasses da modernidade é:",["reaproximar as esferas especializadas da prática cotidiana", "x1", "x2", "x3"],"É a proposta da conferência.","c04","INTERPRETATION"),
 D("AUTHOR_COMPARISON","Compare Habermas e Horkheimer e Adorno sobre a razão.",["Posições.","Critério.","Juízo."],"rub.comparacao",["c07","c13"])])
u3=unit(MOD,3,"Foucault: disciplina e panoptismo",3,
["Descrever o panóptico.","Explicar a ideia de poder disciplinar.","Avaliar o alcance."],
r"""
### O modelo

Em *Vigiar e punir* (1975), Foucault toma o **panóptico** de Bentham como figura: um dispositivo em que o observado não sabe se é visto e por isso **interioriza** a vigilância.

### Poder

O poder disciplinar produz condutas, saberes e indivíduos; não só proíbe.

### Debate

Críticos perguntam onde fica a resistência e com que critério se julga um poder.
""",
[("panoptismo","Panoptismo","Vigilância que se internaliza por ser possível a qualquer momento."),
 ("poder-disciplinar","Poder disciplinar","Poder que treina e produz condutas.")],
"- Uma câmera que pode estar desligada ainda assim muda o comportamento.",
["Todo poder é produtivo?","O que seria resistir?"],
["ref.foucault.vigiar.panoptismo"],[],"ref.sep.c-foucault.sel",
[("Panóptico?","Modelo de vigilância sem saber se se é visto."),("Poder disciplinar?","Produz condutas.")],
"Leia o capítulo sobre o panoptismo.",
("REFLECTION","Aplicar o modelo","- Descreva um dispositivo atual e o que o modelo explica e o que não.",["c08","c13"]),
[S("No panóptico, o efeito depende de o observado:",["não saber se está sendo visto","ser visto sempre e saber","ignorar o observador para sempre","não ter corpo"],"A incerteza leva a interiorizar.","c05","ARGUMENTATION"),
 S("O poder disciplinar, para Foucault:",["também produz condutas","só proíbe","não existe","age apenas por violência física"],"É produtivo.","c04","INTERPRETATION"),
 S("O modelo arquitetônico é de:",["Bentham","Hegel","Kant","Mill"],"Foucault o usa como figura.","c02","KNOWLEDGE"),
 V("Para Foucault, o esquema panóptico pode operar em instituições diversas, como escolas, oficinas e hospitais.",True,"O dispositivo é generalizável.","c04","INTERPRETATION"),
 S("Para Foucault, poder e saber:",["implicam-se mutuamente", "x1", "x2", "x3"],"O poder produz saberes e apoia-se neles.","c04","INTERPRETATION"),
 D("ARGUMENT_CONSTRUCTION","O panoptismo descreve o presente? Argumente e considere uma diferença.",["Conceito.","Aplicação.","Limite."],"rub.argumento",["c08","c13"])])
u4=unit(MOD,4,"Butler: gênero e performatividade",3,
["Expor a crítica ao sujeito pré-dado.","Explicar a performatividade.","Avaliar respostas."],
r"""
### A tese

Em *Problemas de gênero* (1990), Butler questiona que haja um sujeito de gênero anterior às práticas. O gênero seria **performativo**: constituído por atos repetidos segundo normas.

### Cuidado

Performativo não significa teatro escolhido à vontade: as normas constrangem.

### Debate

A tese é discutida por feministas e por outros, por exemplo quanto ao lugar do corpo.
""",
[("performatividade","Performatividade","Constituição por repetição de atos sob normas."),
 ("norma","Norma","Padrão que regula e torna inteligível uma conduta.")],
"- Um gesto repetido muitas vezes passa a parecer natural.",
["Se as normas constituem o sujeito, como mudá-las?","Que papel tem o corpo?"],
["ref.butler.trouble.1"],["ref.foucault.vigiar.panoptismo"],"ref.sep.c-genero.sel",
[("Performatividade?","Atos repetidos sob normas."),("Não é?","Escolha teatral livre.")],
"Leia o capítulo 1.",
("DEBATE","Debater a tese","- Exponha a tese e uma objeção sobre o corpo, com justiça.",["c13","c12"]),
[S("Para Butler, o gênero é:",["constituído por atos repetidos sob normas","uma essência anterior a tudo","uma escolha livre diária","um dado da lógica"],"Não há sujeito prévio às práticas.","c04","INTERPRETATION"),
 S("Performatividade não significa:",["teatro escolhido à vontade","repetição de atos","normas que constrangem","constituição do sujeito"],"Há limites.","c05","ARGUMENTATION"),
 S("Uma objeção frequente diz respeito a:",["o lugar do corpo","a teoria dos números","o contrato comercial","o silogismo"],"Pergunta-se o que o corpo determina.","c13","CRITICAL_ANALYSIS"),
 V("Para Butler, há um sujeito de gênero formado antes das práticas, que depois as escolhe.",False,"A tese é que o sujeito se constitui nas práticas reguladas por normas.","c04","ARGUMENTATION"),
 S("Em Butler, a distinção entre sexo natural e gênero cultural é:",["posta em questão, pois o próprio sexo é apreendido por normas", "x1", "x2", "x3"],"O capítulo 1 questiona a distinção.","c04","INTERPRETATION"),
 D("ARGUMENT_CONSTRUCTION","A noção de performatividade explica a mudança social? Argumente.",["Conceito.","Tese.","Objeção."],"rub.argumento",["c08","c13"])])
module(6,"Teoria crítica e pós-estruturalismo","Horkheimer e Adorno, Habermas, Foucault e Butler.",[u1,u2,u3,u4])
