from f04_common import *
MOD="f04.m04"
u1=unit(MOD,1,"Du Châtelet: hipóteses e razão suficiente",2,
["Situar Émilie du Châtelet e as *Instituições de física*.","Explicar o uso de hipóteses na investigação.","Relacionar razão suficiente e física."],
r"""
### A autora

**Émilie du Châtelet** (1706–1749), matemática e filósofa natural francesa, publicou em 1740 as *Instituições de física* e traduziu os *Principia* de Newton para o francês.

### Método

Contra quem rejeitava toda hipótese, sustenta que hipóteses são necessárias para descobrir causas, desde que se possam confrontar com as observações e sejam abandonadas quando contrariadas. Combina elementos de Leibniz (razão suficiente) com a física newtoniana.

### Leitura

Por muito tempo foi lembrada por sua relação com Voltaire; a pesquisa recente a lê como autora por direito próprio.
""",
[("hipotese","Hipótese","Suposição que explica fenômenos e pode ser confirmada ou rejeitada pela observação."),
 ("razao-suficiente-fisica","Razão suficiente na física","Exigência de que os efeitos naturais tenham causa inteligível.")],
"- Supor uma causa, deduzir uma consequência, procurar um caso que a desminta: o ciclo que ela descreve.",
["Uma hipótese que nunca pode ser desmentida serve à ciência?","A metafísica pode guiar a física?"],
["ref.chatelet.institutions.pref-4"],["ref.leibniz.monadologia.31-90"],"ref.broad.women.sel" if False else None,
[("Que obra Du Châtelet publicou em 1740?","Instituições de física."),("Quando se deve abandonar uma hipótese?","Quando é contrariada pela observação.")],
"Leia o prefácio, o capítulo 1 (os princípios do conhecimento) e o capítulo 4 (hipóteses) das Instituições.",
("CONCEPT_STUDY","Formular e testar uma hipótese","- Formule uma hipótese sobre um fato cotidiano e diga o que a desmentiria.",["c04","c11"]),
[S("Para Du Châtelet, as hipóteses:",["são úteis à descoberta e devem ser confrontadas com observações","devem ser banidas da física","valem sem exame","são artigos de fé"],"Cap. 4.","c09"),
 S("Seu trabalho combina:",["razão suficiente leibniziana e física newtoniana","vórtices cartesianos e recusa de toda metafísica","empirismo de Locke e recusa de hipóteses","ocasionalismo e física aristotélica"],"Instituições.","c02","KNOWLEDGE"),
 V("Du Châtelet traduziu os Principia de Newton para o francês.",True,"Tradução publicada postumamente.","c01"),
 S("Ler Du Châtelet só como companheira de Voltaire:",["apaga a sua produção própria","é o consenso atual","é exigido pelas fontes","explica sua física"],"Crítica historiográfica.","c13","CRITICAL_ANALYSIS")])
u2=unit(MOD,2,"Rousseau: a origem da desigualdade",2,
["Distinguir desigualdade natural e moral.","Explicar o papel da hipótese do estado de natureza.","Avaliar a crítica ao progresso."],
r"""
### A questão

O *Discurso sobre a desigualdade* (1755) responde a uma pergunta da Academia de Dijon. **Jean-Jacques Rousseau** (1712–1778) distingue a desigualdade **natural** (idade, saúde, força) da **moral ou política**, estabelecida por convenção.

### Estado de natureza

É um raciocínio hipotético, não uma história documentada. O ser humano natural tem **amor de si** e **piedade**; é perfectível. Com a vida em sociedade, o **amor-próprio** compara e rivaliza.

### Propriedade

A segunda parte começa com o primeiro que cercou um terreno, disse «isto é meu» e achou gente bastante simples para acreditar: fundador da sociedade civil. A crítica não é um programa de retorno à floresta.
""",
[("amor-de-si","Amor de si e amor-próprio","Cuidado natural consigo, e desejo de se comparar e ser preferido."),
 ("perfectibilidade","Perfectibilidade","Capacidade de desenvolver faculdades, para o bem e para o mal."),
 ("desigualdade-moral","Desigualdade moral","A estabelecida por convenção, distinta da natural.")],
"- Ser mais alto é desigualdade natural; ter mais direito de voto seria moral.",
["Uma hipótese sobre a origem pode criticar o presente?","O que Rousseau tira de Locke e o que recusa?"],
["ref.rousseau.desigualdade.1-2"],["ref.locke.governo.2-9"],None,
[("Quais são as duas desigualdades?","Natural e moral ou política."),("O que distingue amor de si de amor-próprio?","O segundo é comparativo.")],
"Leia o prefácio, o exórdio, as duas partes e a nota sobre amor de si e amor-próprio (nota XV em muitas edições).",
("COMPARISON","Comparar Locke e Rousseau","- Compare o estado de natureza e a propriedade nos dois.",["c07","c08"]),
[S("Para Rousseau, o estado de natureza é:",["um raciocínio hipotético para julgar o presente","um registro histórico comprovado","o paraíso a restaurar pela força","uma lei civil"],"Prefácio e exórdio.","c03"),
 S("O sentimento que modera o amor de si na condição natural é:",["a piedade","a inveja","o amor-próprio","a cobiça"],"Parte I.","c04","KNOWLEDGE"),
 V("A desigualdade de força física é, para Rousseau, desigualdade moral.",False,"É natural.","c04"),
 S("A cena do cercamento ilustra:",["a instituição da propriedade como fundação da sociedade civil","a criação do mundo","a origem da linguagem","o direito divino dos reis"],"Parte II.","c03")],mins=(200,75))
u3=unit(MOD,3,"Rousseau: a vontade geral",2,
["Explicar o problema do contrato social.","Distinguir vontade geral e vontade de todos.","Discutir a tensão entre liberdade e obediência."],
r"""
### O problema

Como encontrar uma forma de associação que defenda cada um com a força comum e na qual cada um, unindo-se a todos, obedeça apenas a si mesmo e permaneça tão livre quanto antes (I, 6)?

### Vontade geral

A resposta é a alienação de cada um à comunidade sob a direção da **vontade geral**, que visa o bem comum e não se confunde com a **vontade de todos**, soma de interesses particulares (II, 3). A soberania é do povo, inalienável e indivisível (II, 1–2), e não se representa (III, 15).

### A frase difícil

Quem recusar obedecer à vontade geral será constrangido por todo o corpo: será **forçado a ser livre** (I, 7). Uns leem aí o germe do autoritarismo; outros, a tese de que a lei protege cada um contra a dependência pessoal.
""",
[("vontade-geral","Vontade geral","A que visa o bem comum do corpo político."),
 ("soberania-popular","Soberania popular","Poder legislativo do povo, inalienável e indivisível.")],
"- Uma assembleia em que cada grupo vota só no próprio benefício expressa a vontade de todos, não a geral.",
["Como saber qual é a vontade geral?","Pode-se ser forçado a ser livre?"],
["ref.rousseau.contrato.1-2"],["ref.rousseau.desigualdade.1-2"],None,
[("Que distingue vontade geral e de todos?","A primeira visa o bem comum; a segunda soma interesses."),("Onde está a soberania?","No povo.")],
"Leia o livro I, capítulos 1 a 8, o livro II, capítulos 1 a 4, e o livro III, capítulo 15.",
("DEBATE","Debater «forçado a ser livre»","- Defenda as duas leituras e escolha.",["c13","c08"]),
[S("A vontade geral difere da vontade de todos porque:",["visa o bem comum e não a soma de interesses privados","é a opinião da maioria em qualquer assunto","pertence ao rei","é a vontade de um partido"],"II, 3.","c04"),
 S("Para Rousseau, a soberania:",["é inalienável e indivisível","pode ser vendida a um príncipe","pertence aos juízes","se divide em três pessoas"],"II, 1–2.","c08","KNOWLEDGE"),
 V("Para Rousseau, a soberania não pode ser representada.",True,"Contrato III, 15.","c08"),
 S("O problema do contrato, em I, 6, é associar-se:",["sem passar a obedecer a outra pessoa","sem nenhuma lei","abrindo mão da liberdade em troca de riqueza","apenas por parentesco"],"I, 6.","c03"),
 D("ARGUMENT_CONSTRUCTION","Reconstrua o argumento pelo qual quem obedece à vontade geral é «forçado a ser livre», apresente a objeção mais forte e conclua.",["Explicita premissas e conclusão.","Distingue vontade geral de vontade de todos.","Formula uma objeção.","Conclui com razões."],"rub.argumento",["c05","c13"],("ARGUMENTATION","CRITICAL_ANALYSIS"))])
u4=unit(MOD,4,"Wollstonecraft: razão, virtude e educação (ensaio)",2,
["Reconstruir o argumento de Wollstonecraft por uma mesma virtude.","Examinar sua resposta a Rousseau.","Escrever um ensaio com tese própria sobre o Iluminismo."],
r"""
### A obra

**Mary Wollstonecraft** (1759–1797) publicou em 1792 a *Vindication of the Rights of Woman*.

### O argumento

Se a razão é o que distingue o ser humano e a virtude depende da razão, então não há virtude própria de mulheres separada da dos homens; uma educação que as prepara só para agradar impede a virtude. A independência e a instrução são condições de deveres bem cumpridos.

### Contra Rousseau

Critica o *Emílio*, que educaria Sofia para agradar o homem. Critica também costumes e hierarquias herdadas.

### Ambivalências

Dirige-se sobretudo às mulheres das classes médias e fala a linguagem moral e religiosa de sua época; ler com atenção a isso evita tanto a canonização quanto o anacronismo.

### O ensaio

Ao final do módulo, o ensaio pergunta se o ideal de razão universal do século XVIII se cumpre ou se contradiz.
""",
[("virtude-unica","Mesma virtude","Tese de que a virtude tem um só padrão para homens e mulheres."),
 ("educacao-agradar","Educação para agradar","Formação que Wollstonecraft julga incompatível com a razão.")],
"- Se honestidade exige julgar por si, quem só aprendeu a agradar não pode ser plenamente honesto: o tipo de passo que ela dá.",
["A razão universal inclui quem na prática se exclui?","Um argumento pode ser universal e situado?"],
["ref.wollstonecraft.vindication.intro-2"],["ref.astell.proposal.1","ref.kant.esclarecimento.integral"],None,
[("O que Wollstonecraft sustenta sobre a virtude?","Há um só padrão, fundado na razão."),("Qual autor ela critica sobre a educação de Sofia?","Rousseau.")],
"Leia a introdução e os capítulos 1 e 2; como complemento, a primeira seção do capítulo 5.",
("ESSAY","Planejar o ensaio sobre o Iluminismo","- Escreva a tese, o plano, os trechos que usará e a objeção principal.",["c14","c11"]),
[S("Para Wollstonecraft, a virtude das mulheres:",["é a mesma que a dos homens, pois ambas dependem da razão","é apenas agradar","não depende de razão","é inferior por natureza"],"Caps. 1–2.","c03"),
 S("Sua crítica a Rousseau concentra-se:",["na educação proposta para Sofia no Emílio","na tese de que a soberania é indivisível","na origem da propriedade no segundo Discurso","na crítica às artes e ciências"],"Cap. 2 e outros.","c07","KNOWLEDGE"),
 D("ESSAY","Ensaio (1.000 a 1.500 palavras): o ideal iluminista de uma razão comum a todos cumpre-se ou contradiz-se? Use ao menos dois autores do módulo, defenda uma tese própria e responda à objeção mais forte.",
   ["Formula o problema.","Usa dois autores com fidelidade e localizadores.","Defende uma tese com argumentos.","Responde a uma objeção."],"rub.ensaio-geral",["c14","c07"],("INTELLECTUAL_PRODUCTION","INTERPRETATION","ARGUMENTATION"))],mins=(150,120))
module(4,"Iluminismo e seus críticos","Du Châtelet, Rousseau e Wollstonecraft, com ensaio.",[u1,u2,u3,u4])
