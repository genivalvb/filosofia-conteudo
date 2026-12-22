from f05_common import *
MOD="f05.m02"
u1=unit(MOD,1,"Schopenhauer: mundo como representação e vontade",2,
["Explicar as duas faces do mundo.","Descrever a via do corpo.","Avaliar o pessimismo."],
r"""
### Representação

«O mundo é minha representação»: tudo o que se conhece existe para um sujeito.

### Vontade

Pelo próprio **corpo**, o sujeito se conhece não só de fora, mas como **vontade**. Schopenhauer estende essa noção ao mundo todo: a essência é um querer cego e sem fim.

### Consequência

Querer é carência; a satisfação é breve. A obra indica a arte e a compaixão como caminhos de alívio, desenvolvidos em livros que ficam fora desta leitura.

### Debate

A extensão da vontade a tudo por analogia é contestada.
""",
[("representacao","Representação","O que existe para um sujeito que conhece."),
 ("vontade-schop","Vontade","Querer cego tomado como essência do mundo.")],
"- A fome satisfeita volta: querer outra vez é a regra.",
["O corpo dá acesso à coisa em si?","Pessimismo é uma tese ou um humor?"],
["ref.schopenhauer.mundo.1-19"],["ref.kant.crp.estetica"],"ref.sep.c-schopenhauer.sel",
[("Frase de abertura?","O mundo é minha representação."),("Via para a vontade?","O corpo próprio.")],
"Leia os §§ 1–2, 17–19, 29, 38 e 56–58 do tomo I.",
("LOGIC_EXERCISE","Reconstruir a analogia","- Formule o argumento por analogia do corpo para o mundo e avalie-o.",["c05","c04"]),
[S("A primeira frase da obra afirma que o mundo é:",["minha representação","uma ilusão moral","um plano divino","um dado neutro"],"É o ponto de partida.","c04","KNOWLEDGE"),
 S("O acesso à vontade se dá:",["pelo corpo próprio","pela lógica formal","pela autoridade","pela estatística"],"O corpo é conhecido de dentro e de fora.","c05","ARGUMENTATION"),
 S("Querer, para Schopenhauer, implica:",["carência e satisfação passageira","felicidade estável","ausência de sofrimento","liberdade absoluta"],"Daí o tom pessimista.","c04","INTERPRETATION"),
 V("Para Schopenhauer, o próprio corpo é dado ao sujeito como representação e como vontade.",True,"O corpo é conhecido de fora e de dentro.","c04","INTERPRETATION"),
 S("Para Schopenhauer, a satisfação de um desejo:",["é breve e dá lugar a nova carência", "x1", "x2", "x3"],"A satisfação não encerra o querer.","c04","INTERPRETATION"),
 D("ARGUMENT_CONSTRUCTION","A analogia do corpo autoriza falar de uma vontade do mundo? Argumente.",["Analogia reconstruída.","Avaliação.","Objeção."],"rub.argumento",["c05","c13"])])
u2=unit(MOD,2,"Marx: o trabalho alienado",2,
["Descrever as formas de alienação.","Relacionar com a propriedade privada.","Avaliar a noção de essência humana."],
r"""
### O fenômeno

Nos *Manuscritos de 1844*, Marx descreve o trabalhador alienado: do **produto**, da própria **atividade**, do seu **ser genérico** e dos **outros homens**.

### A raiz

Nos Manuscritos, a propriedade privada aparece na análise como produto e consequência do trabalho alienado; depois a relação se torna recíproca, e cada um reforça o outro.

### Debate

Discute-se se o Marx maduro abandona a ideia de uma essência humana ou a reformula. Os manuscritos só foram publicados em 1932.
""",
[("alienacao","Alienação","Estranhamento do trabalhador de seu produto, atividade e dos outros."),
 ("ser-generico","Ser genérico","Capacidade humana de atividade livre e consciente.")],
"- Quem monta uma peça sem ver o objeto final e sem decidir o ritmo está estranho ao que faz.",
["Todo trabalho assalariado aliena?","Precisamos de uma essência humana para criticar?"],
["ref.marx.manuscritos.alienado"],["ref.hegel.fenomenologia.dominacao"],"ref.sep.c-marx.sel",
[("Quatro formas?","Do produto, da atividade, do ser genérico, dos outros."),("Publicação?","1932.")],
"Leia o primeiro manuscrito sobre o trabalho alienado.",
("REFLECTION","Aplicar o conceito","- Analise um trabalho com as quatro formas e diga o que não se aplica.",["c04","c08"]),
[S("Não é uma das formas de alienação citadas:",["em relação ao passado","em relação ao produto","em relação à atividade","em relação aos outros"],"São produto, atividade, ser genérico e outros homens.","c04","KNOWLEDGE"),
 S("Nos Manuscritos, qual é a relação entre trabalho alienado e propriedade privada?",["Os dois se condicionam mutuamente","não têm relação","são a mesma palavra","opõem-se sempre"],"A propriedade privada aparece como produto do trabalho alienado e depois se torna recíproca.","c05","ARGUMENTATION"),
 S("O ser genérico refere-se a:",["atividade livre e consciente","raça biológica","classe social","espécie animal qualquer"],"É o que o trabalho alienado perverte.","c04","INTERPRETATION"),
 V("Nos Manuscritos, o estranhamento atinge a própria atividade de produzir, e não só o produto.",True,"A alienação da atividade é uma das formas descritas.","c04","INTERPRETATION"),
 S("Um debate interpretativo é se:",["o Marx maduro abandona a essência humana","Marx escreveu sobre trabalho","há capitalismo","existe propriedade"],"Há leituras divergentes.","c13","CRITICAL_ANALYSIS"),
 D("ARGUMENT_CONSTRUCTION","A crítica da alienação precisa de uma natureza humana? Argumente.",["Conceito.","Tese.","Objeção."],"rub.argumento",["c08","c13"])])
u3=unit(MOD,3,"Nietzsche: genealogia da moral",2,
["Explicar o método genealógico.","Distinguir moral de senhores e de escravos.","Avaliar a falácia genética."],
r"""
### Genealogia

Em *Genealogia da moral* (1887), Nietzsche pergunta não apenas se os valores são verdadeiros, mas **de onde vieram** e **o que fazem**.

### Primeira dissertação

Contrapõe uma avaliação **nobre** (bom/ruim) a outra nascida do **ressentimento** (bom/mau), que inverte os valores.

### Cuidado

A terminologia histórica é especulativa, e o texto tem passagens com estereótipos hoje inaceitáveis, que pedem leitura crítica. Saber a origem de um valor não refuta por si o valor.
""",
[("genealogia","Genealogia","Investigação da origem e da função de valores."),
 ("ressentimento","Ressentimento","Reação impotente que inverte os valores do forte.")],
"- Chamar a fraqueza de virtude pode ser um modo de vingança: é a suspeita do texto.",
["A origem desacredita o valor?","Há virtude que não nasça de reação?"],
["ref.nietzsche.genealogia.1"],["ref.nietzsche.gaia.125-341"],"ref.sep.c-nietzsche.sel",
[("Que pergunta a genealogia?","Origem e função dos valores."),("O que inverte valores?","O ressentimento.")],
"Leia o prólogo e a primeira dissertação.",
("LOGIC_EXERCISE","Analisar a genealogia","- Formule o que o texto quer provar e o que a origem não prova.",["c05","c13"]),
[S("A genealogia pergunta sobretudo:",["de onde vêm os valores e o que fazem","como contar silogismos","que é o número","onde fica a mente"],"A origem e a função entram no exame.","c04","INTERPRETATION"),
 S("A avaliação nobre opõe:",["bom e ruim","bom e mau","verdadeiro e falso","justo e injusto"],"O par bom/mau é o do ressentimento.","c04","KNOWLEDGE"),
 S("Deduzir que um valor é falso só por sua origem é:",["cometer falácia genética","aplicar a genealogia","refutar o ressentimento","definir a virtude"],"Origem e validade são questões distintas.","c05","ARGUMENTATION"),
 V("A reconstrução histórica de Nietzsche é especulativa e exige leitura crítica.",True,"Não é história documentada.","c13","CRITICAL_ANALYSIS"),
 S("O ressentimento, no texto, é:",["reação que inverte valores","alegria do forte","virtude racional","lei natural"],"Os valores do outro são condenados.","c03","INTERPRETATION"),
 D("ARGUMENT_CONSTRUCTION","Conhecer a origem de um valor muda sua autoridade? Argumente.",["Falácia genética.","Tese.","Objeção."],"rub.argumento",["c08","c13"])])
u4=unit(MOD,4,"Nietzsche: a morte de Deus e o eterno retorno",3,
["Interpretar o anúncio do § 125.","Explicar o teste do § 341.","Escrever um ensaio."],
r"""
### O anúncio

No § 125 de *A gaia ciência*, um louco anuncia que Deus está morto e que «nós o matamos». O texto trata menos de provar a inexistência que da **crise** de fundamento dos valores.

### O peso maior

No § 341, um demônio propõe: e se tivesses de viver esta vida **outra vez**, infinitas vezes? A pergunta testa se se pode afirmar a própria vida.

### Debate

Discute-se se o eterno retorno é tese cosmológica, experimento ético ou ambos.
""",
[("morte-de-deus","Morte de Deus","Colapso da crença que fundava valores."),
 ("eterno-retorno","Eterno retorno","A pergunta pela repetição infinita da mesma vida.")],
"- Recusar a repetição de um dia pode mostrar o que se vive contra si.",
["Sem fundamento, o que sustenta valores?","O teste exige que o retorno seja real?"],
["ref.nietzsche.gaia.125-341","ref.kant.fundamentacao.2-universal","ref.nietzsche.genealogia.1"],[],"ref.sep.c-nietzsche.sel",
[("Que anuncia o § 125?","A morte de Deus."),("Que pergunta o § 341?","Se quererias viver tudo de novo.")],
"Leia os §§ 108, 125 e 341 de A gaia ciência, a segunda seção da Fundamentação (lei universal) e o prólogo e a primeira dissertação da Genealogia.",
("ESSAY","Ensaio: análise crítica Kant × Nietzsche","- Releia Fundamentação, segunda seção (lei universal), e a Genealogia, prólogo e primeira dissertação.\n- Escreva o ensaio de 1.000 a 1.500 palavras e registre no caderno.",["c14","c13"]),
[S("No § 125, quem anuncia a morte de Deus é:",["um louco","um sábio profeta","um professor","um monarca"],"A figura importa: o anúncio não é entendido.","c03","INTERPRETATION"),
 S("O sentido central do anúncio é a:",["crise do fundamento dos valores","demonstração lógica do ateísmo","descrição de um culto","história de uma guerra"],"Importam as consequências culturais.","c04","ARGUMENTATION"),
 S("O § 341 propõe:",["imaginar a mesma vida repetida sem fim","negar o passado","contar anos","refutar a ciência"],"É o peso maior.","c04","KNOWLEDGE"),
 V("O § 341 demonstra, como tese física, que a mesma vida se repetirá.",False,"O parágrafo apresenta uma hipótese posta a quem lê, não uma demonstração.","c13","CRITICAL_ANALYSIS"),
 S("Uma objeção ao teste é que:",["o sim à vida poderia ser dito por quem faz o mal","não há vida alguma","o tempo não existe nunca","nada pode ser repetido por palavras"],"Afirmar a vida não garante ética.","c13","CRITICAL_ANALYSIS"),
 D("ESSAY","Ensaio (1.000 a 1.500 palavras): a moral pode fundar-se na razão, como quer Kant, ou a genealogia de Nietzsche retira essa pretensão? Defenda uma tese, reconstrua os dois autores com localizador, apresente a melhor objeção e responda.",["Reconstrói a fórmula da lei universal com um exemplo e localizador."],"rub.ensaio-geral",["c14","c13"])],mins=(120,150))
module(2,"Marx, Schopenhauer e Nietzsche","Vontade, alienação, genealogia e a crise dos valores.",[u1,u2,u3,u4])
