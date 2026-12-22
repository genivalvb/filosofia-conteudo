from f14_common import *
MOD="f14.m01"
u1=unit(MOD,1,"Reconstruir antes de criticar",2,
["Identificar tese, premissas e conclusão num texto corrido.","Distinguir premissas explícitas e implícitas.","Verificar se a reconstrução é fiel."],
r"""
### Três passos

Primeiro, **o que se quer sustentar** (a conclusão). Segundo, **o que se oferece em apoio** (premissas). Terceiro, **o que falta** para que o apoio chegue à conclusão (premissas implícitas).

### Fidelidade e força

Uma premissa acrescentada deve ser a mais plausível que o autor aceitaria e que baste para a ligação. Não se deve pôr na boca dele uma premissa menos plausível só para derrubá-lo.

### O esquema de Toulmin

Toulmin propõe olhar para **dados**, **conclusão**, **garantia** (o que autoriza passar de uns a outra), **apoio** da garantia, **qualificador** («provavelmente») e condições de **refutação**. O esquema é especialmente útil para argumentos que não são dedutivos.
""",
[("premissa-implicita","Premissa implícita","Suposição não dita, necessária à passagem para a conclusão."),
 ("garantia-toulmin","Garantia","Regra ou princípio que autoriza passar dos dados à conclusão.")],
"- «Ele é servidor, logo declarou seus bens»: a garantia implícita é «servidores declaram seus bens», e ela admite exceções.",
["Quando uma premissa acrescentada deixa de ser fiel?","Todo argumento cabe num esquema dedutivo?"],
["ref.toulmin.uses.3"],["ref.stebbing.pensar.integral"],"ref.sep.argumento.sel",
[("O que é a garantia em Toulmin?","O que autoriza passar dos dados à conclusão."),("Como escolher a premissa implícita?","A mais plausível que baste e que o autor aceitaria.")],
"Leia o capítulo 3 de Toulmin.",
("LOGIC_EXERCISE","Reconstruir um argumento público","- Escolha um parágrafo de opinião (sem atribuir a pessoas), reconstrua-o nos dois modos (premissas e conclusão; esquema de Toulmin) e compare.",["c05","c06"]),
[S("«A ponte deve ser fechada, porque há rachaduras.» A premissa implícita mais adequada é:",["pontes com rachaduras devem ser fechadas","toda ponte está fechada","rachaduras não existem","quem fecha pontes erra"],"Liga o dado à conclusão sem exagerar o que o falante precisa supor.","c05","ARGUMENTATION"),
 S("No esquema de Toulmin, «provavelmente» é:",["o qualificador","a garantia","o apoio","o dado"],"Ele indica a força com que a conclusão é afirmada.","c05","KNOWLEDGE"),
 V("Ao reconstruir, convém escolher a premissa implícita menos plausível, para facilitar a refutação.",False,"A premissa deve ser a mais plausível que o autor aceitaria.","c13"),
 S("Um argumento com conclusão provável e condições de exceção:",["pode ser bom sem ser dedutivamente válido","é sempre falacioso","não tem conclusão","só vale na matemática"],"Argumentos revisáveis têm força sem garantir a verdade.","c05","ARGUMENTATION")])
u2=unit(MOD,2,"O princípio de caridade",2,
["Explicar a caridade interpretativa.","Aplicá-la a um texto difícil.","Distinguir caridade de concordância."],
r"""
### Interpretar maximizando o sentido

Davidson argumenta que só se pode reconhecer um desacordo **contra um fundo de acordo**: se quase tudo o que o outro diz nos parece absurdo, o mais provável é que o estejamos traduzindo mal.

### Na prática

Davidson trata das condições para interpretar falantes. A regra a seguir é uma extensão didática dessa ideia à leitura de textos.

Entre leituras possíveis, prefira a que torna o texto mais coerente e mais plausível, **sem** ultrapassar o que ele diz. Depois critique essa versão.

### Limite

Caridade não é concordar nem corrigir o autor em silêncio; há textos incoerentes, e a leitura deve poder mostrá-lo.
""",
[("caridade-interpretativa","Caridade interpretativa","Preferir a leitura que dá ao texto mais coerência e plausibilidade, dentro do que ele diz."),
 ("desacordo-inteligivel","Desacordo inteligível","Só se discorda de quem se consegue entender, e isso supõe muito acordo.")],
"- «Nada muda» num texto que descreve mudanças: antes de acusar contradição, pergunte se «nada» se refere a um princípio subjacente.",
["Até onde a caridade pode ir?","Caridade com textos de outra cultura pode virar assimilação?"],
["ref.davidson.scheme.caridade"],["ref.zhuangzi.1-2"],"ref.sep.argumento.sel",
[("Por que o desacordo supõe acordo?","Sem base comum, não sabemos do que o outro fala."),("Caridade é concordar?","Não.")],
"Leia a parte final do artigo de Davidson.",
("CONCEPT_STUDY","Aplicar a caridade","- Proponha duas leituras de um trecho difícil e justifique a preferida.",["c03","c13"]),
[S("Para Davidson, se as frases de alguém nos parecem quase todas falsas, o mais razoável é:",["suspeitar da nossa interpretação","concluir que a pessoa não tem crenças","aceitar tudo sem exame","encerrar a conversa"],"A atribuição de erro maciço sugere má tradução.","c13","INTERPRETATION"),
 S("Ler com caridade um texto obscuro significa:",["preferir a leitura mais coerente que o texto suporta","substituir o que o autor disse pelo que achamos","concordar com a conclusão","ignorar passagens difíceis"],"A caridade tem como limite o que está escrito.","c03","INTERPRETATION"),
 V("Uma leitura caridosa pode terminar mostrando que o texto é incoerente.",True,"Caridade não impede a conclusão negativa quando as alternativas falham.","c13"),
 S("Um risco de caridade excessiva é:",["transformar o autor em porta-voz das nossas opiniões","entender demais o texto","ler o texto duas vezes","citar com localizador"],"O ganho de plausibilidade não pode apagar o que é estranho no texto.","c13","CRITICAL_ANALYSIS")])
u3=unit(MOD,3,"Refutações aparentes",2,
["Distinguir refutação de aparência de refutação.","Identificar ambiguidades.","Separar erro formal e erro de conteúdo."],
r"""
### Parecer refutar

Aristóteles abre as *Refutações sofísticas* distinguindo os raciocínios que são conclusivos dos que só **parecem**. Entre as fontes da aparência estão as ligadas à **linguagem** (ambiguidade) e as fora dela (como tratar o acidental como essencial).

### Diagnóstico

Diante de um argumento suspeito, pergunte: as palavras têm o mesmo sentido em todas as premissas? A forma autoriza a conclusão? As premissas são aceitáveis?

### Não basta o nome

Dar a uma falha um nome de falácia não substitui mostrar **onde** o passo falha (F07).
""",
[("refutacao-aparente","Refutação aparente","Argumento que parece contradizer o adversário sem fazê-lo."),
 ("equivoco","Equívoco","Uso de um termo em sentidos diferentes dentro do mesmo argumento.")],
"- «O fim de uma coisa é a sua perfeição; a morte é o fim da vida; logo a morte é a perfeição da vida»: «fim» muda de sentido.",
["Todo argumento ambíguo é mau?","Nomear a falácia ajuda ou atrapalha o debate?"],
["ref.aristoteles.refutacoes.4-5"],["ref.aristoteles.refutacoes.1-3","ref.sep.falacias.sel"],None,
[("O que é uma refutação aparente?","Parece refutar, mas não refuta."),("Qual o teste do equívoco?","Ver se o termo mantém o sentido.")],
"Leia os capítulos 4 e 5 das Refutações sofísticas.",
("LOGIC_EXERCISE","Diagnosticar três argumentos","- Para três argumentos (um ambíguo, um inválido e um com premissa duvidosa), diga onde está a falha.",["c06","c05"]),
[S("No exemplo do «fim» e da morte, o erro está em:",["usar «fim» como meta e como término","a conclusão ser desagradável","não haver premissas","falar de morte"],"O termo médio muda de sentido entre as premissas.","c06","ARGUMENTATION"),
 S("Para rejeitar um argumento válido é preciso:",["mostrar que uma premissa é falsa ou não aceitável","dizer que a conclusão é estranha, apenas","chamá-lo de sofisma","mudar de assunto"],"Sendo válido, a conclusão segue; resta discutir premissas.","c13","ARGUMENTATION"),
 V("Dar o nome de uma falácia a um argumento basta para refutá-lo.",False,"É preciso mostrar o passo que falha.","c06"),
 D("ARGUMENT_CONSTRUCTION","Reconstrua um argumento difícil encontrado num texto lido no curso, com premissas numeradas, premissas implícitas marcadas e um diagnóstico da sua força.",
   ["Conclusão identificada com exatidão.","Premissas numeradas e implícitas marcadas.","Leitura caridosa justificada.","Diagnóstico com razões."],"rub.argumento",["c05","c13"])])
module(1,"Reconstrução caridosa de argumentos","Premissas implícitas, caridade e refutações aparentes.",[u1,u2,u3])
