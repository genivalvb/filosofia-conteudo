from f11_common import *
MOD="f11.m02"
u1=unit(MOD,1,"Hobbes: estado de natureza e soberania",2,
["Reconstruir o argumento do capítulo 13.","Explicar a geração do Estado.","Avaliar uma objeção."],
r"""
### Condição natural

No *Leviatã*, Hobbes supõe homens aproximadamente iguais em capacidade, com desejos e escassez e sem poder comum. A consequência é uma condição de **guerra** (disposição à luta, não combate incessante), na qual não há indústria nem justiça.

### O pacto

Para sair dela, os homens autorizam um **soberano** a agir em nome de todos. A obediência cessa se o soberano não protege, e ninguém é obrigado a não resistir a quem ameaça sua vida.

### Objeção

Trocar o risco do vizinho por um poder absoluto parece trocar um mal por outro.
""",
[("estado-natureza","Estado de natureza","Condição sem poder comum, hipótese de raciocínio."),
 ("soberano","Soberano","Autorizado a agir em nome dos pactuantes.")],
"- Sem polícia e sem tribunais, quem tranca a porta mostra que teme o vizinho.",
["O estado de natureza precisa ter existido?","O soberano pode ser injusto para com os súditos?"],
["ref.hobbes.leviathan.13-17"],["ref.locke.governo.2-9"],"ref.sep.contrato.sel",
[("Por que há guerra?","Igualdade, competição e desconfiança sem poder comum."),("Quando cessa a obrigação?","Quando o soberano deixa de proteger.")],
"Leia os capítulos 13 a 18 e o capítulo 21 do Leviatã.",
("LOGIC_EXERCISE","Reconstruir o argumento","- Numere premissas e conclusão do capítulo 13.",["c05","c08"]),
[S("No capítulo 13, a condição de guerra é:",["disposição conhecida para a luta sem segurança","combate armado sem nenhuma interrupção","conflito apenas entre nações vizinhas","punição imposta por um deus aos homens"],"Como o mau tempo, é uma tendência, não um só temporal.","c04","INTERPRETATION"),
 S("O pacto institui:",["um soberano autorizado a agir por todos","uma democracia direta obrigatória","a abolição de toda propriedade","um conselho sem poder coercitivo"],"A autorização torna os atos do soberano atos dos súditos.","c04","KNOWLEDGE"),
 S("Ninguém é obrigado a não resistir:",["a quem ameaça sua própria vida","a qualquer imposto cobrado","a leis de que discorde","a opiniões contrárias"],"A autopreservação limita o que se pode transferir.","c04","ARGUMENTATION"),
 V("O argumento de Hobbes exige que o estado de natureza tenha sido um período histórico datado.",False,"Funciona como hipótese sobre a falta de poder comum.","c05","ARGUMENTATION"),
 S("A objeção do mal trocado sustenta que:",["o soberano absoluto pode ser pior que a insegurança","a guerra natural é sempre agradável","não existe nenhum contrato em absoluto","a razão não aconselha paz alguma"],"O remédio pode ser mais perigoso que a doença.","c13","CRITICAL_ANALYSIS"),
 D("ARGUMENT_CONSTRUCTION","O argumento pela soberania é válido? Indique a premissa mais disputável.",["Reconstrução.","Premissa.","Razão."],"rub.argumento",["c05","c13"])])
u2=unit(MOD,2,"Locke: propriedade, consentimento e resistência",2,
["Explicar o fim do governo.","Discutir o consentimento tácito.","Avaliar o direito de resistência."],
r"""
### Fim do governo

No *Segundo tratado*, há direitos antes do Estado (vida, liberdade, bens). O governo existe para **preservar** a propriedade em sentido amplo, e nasce do consentimento.

### Propriedade

No capítulo 5, o trabalho misturado ao que é comum dá título, com limites: não desperdiçar e deixar o suficiente e de igual qualidade aos outros.

### Dissolução

No capítulo 19, quando o governo atenta contra o fim para o qual foi criado, o povo retoma o poder.

### Debate

A relação de Locke com o colonialismo e a escravidão é objeto de estudos críticos.
""",
[("consentimento","Consentimento","Base do poder legítimo, expresso ou tácito."),
 ("resistencia","Resistência","Direito do povo diante de governo que trai seu fim.")],
"- Quem usa uma estrada do país consente tacitamente? Locke diz que sim, num sentido limitado.",
["Consentimento tácito é consentimento?","Que conta como trair o fim do governo?"],
["ref.locke.governo.2-5","ref.locke.governo.2-8","ref.locke.governo.2-9","ref.locke.governo.2-19"],["ref.hobbes.leviathan.13-17"],"ref.sep.contrato.sel",
[("Para que existe o governo?","Para preservar a propriedade (vida, liberdade, bens)."),("Dois limites da apropriação?","Não desperdiçar; deixar o suficiente aos outros.")],
"Leia os capítulos 5, 8 (§§ 95–99 e 116–122), 9 e 19 do Segundo tratado.",
("DEBATE","Debater o consentimento","- Defenda e critique a ideia de consentimento tácito.",["c13","c12"]),
[S("O fim do governo, para Locke, é:",["preservar vida, liberdade e bens","aumentar o poder do monarca","impor uma religião única","distribuir terras por igual"],"A propriedade em sentido amplo inclui essas três.","c04","KNOWLEDGE"),
 S("Um limite à apropriação é:",["deixar o suficiente e de igual qualidade","pedir autorização a cada pessoa","entregar tudo ao soberano","produzir somente para troca"],"É a chamada ressalva lockiana.","c04","ARGUMENTATION"),
 S("No capítulo 19, o povo pode resistir quando:",["o governo atenta contra o fim que o justifica","um imposto é impopular","o rei troca de ministros","há divergência de opinião"],"O poder volta a quem o confiou.","c04","INTERPRETATION"),
 V("A relação de Locke com o colonialismo é tema de crítica acadêmica.",True,"Há estudos que examinam esses vínculos.","c02","KNOWLEDGE"),
 S("Uma dificuldade do consentimento tácito é:",["quase todo residente «consentiria» sem escolher","ninguém pode usar estradas públicas","só o rei pode consentir","o consentimento expresso é impossível"],"A noção se expande até esvaziar a escolha.","c13","CRITICAL_ANALYSIS"),
 D("ARGUMENT_CONSTRUCTION","Há limites para o direito de resistência? Argumente a partir de Locke.",["Locke reconstruído.","Limite.","Objeção."],"rub.argumento",["c08","c13"])])
u3=unit(MOD,3,"Rousseau: a vontade geral",2,
["Explicar a vontade geral.","Distinguir vontade geral e de todos.","Avaliar o risco de coerção."],
r"""
### O problema

Como associar-se sem deixar de ser livre? No *Contrato social*, a resposta é cada um alienar-se à comunidade inteira, que se torna o **soberano**.

### Vontade geral

A **vontade geral** visa o bem comum; a vontade de todos é a soma de interesses particulares. Quem recusa obedecer à vontade geral «será forçado a ser livre».

### Debate

Há quem veja nisso a base da autonomia política e há quem veja risco de tirania da maioria ou de quem diz falar por ela.
""",
[("vontade-geral","Vontade geral","A que visa o bem comum."),
 ("vontade-de-todos","Vontade de todos","Soma de vontades particulares.")],
"- Uma assembleia que vota um benefício só para os presentes exprime interesses, não o comum.",
["Quem interpreta a vontade geral?","Obedecer à lei que ajudei a fazer é ser livre?"],
["ref.rousseau.contrato.1-2"],["ref.hobbes.leviathan.13-17"],"ref.sep.contrato.sel",
[("Que é vontade geral?","A que visa o bem comum."),("Frase polêmica?","Será forçado a ser livre.")],
"Leia os livros I e II do Contrato social.",
("REFLECTION","Analisar um caso","- Aplique a distinção entre vontade geral e de todos a uma decisão coletiva fictícia.",["c08","c13"]),
[S("A vontade geral:",["visa o bem comum","é a soma dos interesses privados","é o querer do governante","é a opinião de um partido"],"Distingue-se da vontade de todos.","c04","KNOWLEDGE"),
 S("A alienação total no contrato se faz:",["à comunidade inteira","a um monarca hereditário","a um conselho de sábios","a uma nação vizinha"],"Por ser igual para todos, ninguém fica sujeito a outro.","c04","INTERPRETATION"),
 S("«Forçado a ser livre» é controverso porque:",["pode justificar coerção em nome da liberdade","contradiz a existência de leis","nega toda forma de soberania","proíbe qualquer assembleia"],"Quem define a liberdade verdadeira pode impô-la.","c13","CRITICAL_ANALYSIS"),
 V("Para Rousseau, a soma das vontades particulares é sempre igual à vontade geral.",False,"A vontade de todos pode divergir do bem comum.","c04","ARGUMENTATION"),
 S("A resposta favorável diz que obedecer à lei:",["é seguir uma regra que o cidadão dá a si mesmo","é abrir mão de toda vontade própria","dispensa participar das decisões","depende só da força do Estado"],"É a ideia de autonomia política.","c05","ARGUMENTATION"),
 D("ARGUMENT_CONSTRUCTION","Defenda ou rejeite a ideia de vontade geral, respondendo à objeção da tirania.",["Conceito.","Tese.","Resposta à objeção."],"rub.argumento",["c08","c12"])])
u4=unit(MOD,4,"Pateman: o contrato sexual",3,
["Apresentar a crítica ao contratualismo.","Explicar a distinção entre contrato social e sexual.","Avaliar o alcance da crítica."],
r"""
### A tese

Em *O contrato sexual*, Carole Pateman argumenta que as histórias do contrato social contam a origem da liberdade civil dos homens e **silenciam** a outra dimensão do pacto original, o contrato sexual, que estabelece a subordinação das mulheres.

### O ponto

O contrato não é o oposto da dominação: pode ser o meio pelo qual ela se institui, como em certas formas do casamento.

### Resposta

Contratualistas contemporâneos argumentam que o procedimento pode ser corrigido com igualdade de posição; quem segue a crítica de Pateman responde que a própria figura do indivíduo contratante já é marcada.
""",
[("contrato-sexual","Contrato sexual","Pacto que funda o direito dos homens sobre as mulheres."),
 ("dominacao","Dominação","Sujeição à vontade de outro.")],
"- Um contrato de trabalho «livre» assinado sob extrema necessidade ainda é livre?",
["O contrato pode produzir subordinação?","A figura do indivíduo é neutra?"],
["ref.pateman.contract.1"],["ref.rousseau.contrato.1-2","ref.hobbes.leviathan.13-17","ref.locke.governo.2-9"],"ref.sep.contrato.sel",
[("Tese central?","O contrato social silencia a subordinação das mulheres."),("Contrato e dominação?","O contrato pode instituir a dominação.")],
"Leia o capítulo 1 de O contrato sexual.",
("COMPARISON","Comparar crítica e teoria","- Compare a figura do contratante em Hobbes ou Locke com a crítica de Pateman.",["c07","c13"]),
[S("Pateman argumenta que o contrato social:",["silencia a subordinação das mulheres","foi assinado em uma data conhecida","garante igualdade sem exceção","é idêntico em todos os autores"],"O que se conta deixa algo de fora.","c04","INTERPRETATION"),
 S("Para Pateman, o contrato:",["pode ser meio de instituir dominação","é sempre o oposto de dominação","só existe em relações comerciais","não tem efeitos sociais"],"Consentir formalmente não exclui sujeição.","c05","ARGUMENTATION"),
 S("Uma resposta contratualista possível é:",["corrigir o procedimento com igualdade de posição","abandonar toda ideia de justiça","negar que existam mulheres cidadãs","trocar o contrato por herança"],"Tenta-se reformar a teoria por dentro.","c13","CRITICAL_ANALYSIS"),
 V("Pateman propõe apenas mais contratos, sem revisar a figura do indivíduo contratante.",False,"Ela questiona a própria figura.","c04","KNOWLEDGE"),
 S("A relação entre contrato social e contrato sexual em Pateman indica que:",["a liberdade civil narrada supõe um direito dos homens sobre as mulheres","o segundo é posterior e corrige as falhas do primeiro","o primeiro trata do Estado e o segundo apenas do comércio","o primeiro é uma ficção e o segundo, um documento histórico"],"O contrato sexual é a dimensão silenciada do pacto.","c04","INTERPRETATION"),
 D("ARGUMENT_CONSTRUCTION","A crítica de Pateman atinge o contratualismo como um todo? Argumente.",["Crítica fiel.","Alcance.","Objeção."],"rub.argumento",["c08","c13"])])
module(2,"Soberania e contrato social","Hobbes, Locke, Rousseau e a crítica de Pateman.",[u1,u2,u3,u4])
