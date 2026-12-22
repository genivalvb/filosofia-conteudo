from f06_common import *
MOD="f06.m01"
u1=unit(MOD,1,"Kierkegaard: os estádios e a escolha",2,
["Distinguir a vida estética e a vida ética.","Explicar o que significa escolher a si mesmo.","Avaliar o papel da pseudonímia na leitura."],
r"""### O problema

Como se torna alguém um si-mesmo, e não apenas um espectador das próprias possibilidades? *Ou-Ou* põe lado a lado dois modos de existir. O primeiro volume reúne papéis de um esteta anônimo; o segundo traz cartas do assessor Wilhelm, que defende a vida ética.

### O estético

Viver esteticamente, no sentido da obra, é orientar-se pelo interessante, pelo imediato ou pela reflexão que joga com as possibilidades sem se comprometer. Seu risco é o tédio e, no limite, o desespero: a sucessão de momentos não compõe uma vida.

### A escolha

Para Wilhelm, a decisão decisiva não é entre este ou aquele bem, mas a de **querer escolher**, isto é, de submeter a própria vida à distinção entre bem e mal. Escolher a si mesmo é assumir a própria história, com o que nela não foi escolhido, como tarefa.

### Os pseudônimos

Kierkegaard publicou o livro sob nomes fictícios. Não se deve atribuir a ele sem mais as teses do assessor, nem as do esteta. A obra não dá um veredito final; convoca o leitor a decidir. Uma leitura influente vê três estádios (estético, ético, religioso); outros sustentam que o esquema, tirado de várias obras, simplifica a relação entre elas.""",
[("estetico","Estádio estético","Modo de vida regido pelo imediato e pelo interessante, sem compromisso."),
 ("escolha","Escolha de si","Assumir a própria vida sob a distinção entre bem e mal.")],
"Um estudante adia toda decisão para conservar possibilidades e descobre que adiar também é uma forma de viver.",
["É possível não escolher?","Quem fala num texto pseudônimo?"],
["ref.kierkegaard.ou-ou.equilibrio"],[],"ref.sep.e-kierkegaard.sel",
[("Estético?","Imediato, interessante, sem compromisso."),("Escolha de si?","Assumir a vida sob bem e mal.")],
"Leia o texto do assessor Wilhelm indicado.",
("REFLECTION","Duas vidas em confronto","- Descreva uma situação em que o adiar de uma decisão já seja um modo de viver.\n- Responda como o assessor e como o esteta responderiam.",["c03","c12"]),
[S("Segundo o assessor Wilhelm, a escolha decisiva é:",["a de querer escolher sob a distinção entre bem e mal","a do bem que dá mais prazer no presente","a de manter abertas todas as possibilidades","a de seguir o costume sem examiná-lo"],"A escolha funda o ético.","c04","KNOWLEDGE"),
 S("A vida estética, na obra, corre o risco de:",["desesperar-se por não compor uma unidade","tornar-se rígida por excesso de regras","perder o gosto por excesso de fé","dissolver-se na vida política"],"A sucessão de instantes não faz uma vida.","c04","INTERPRETATION"),
 V("Para Wilhelm, escolher a si mesmo inclui assumir o que na própria história não foi escolhido.",True,"A tarefa é apropriar-se da vida concreta.","c04","INTERPRETATION"),
 V("O fato de o livro ser pseudônimo autoriza atribuir a Kierkegaard todas as teses de Wilhelm.",False,"A pseudonímia pede cautela na atribuição.","c13","CRITICAL_ANALYSIS"),
 S("O estatuto dos «três estádios» é:",["uma leitura influente, discutida pelos intérpretes","uma divisão explícita e completa em Ou-Ou","uma tese do assessor contra a religião","uma tipologia biológica dos temperamentos"],"A sistematização é interpretativa.","c13","CRITICAL_ANALYSIS"),
 D("ARGUMENT_CONSTRUCTION","É possível viver sem escolher? Defenda uma tese, use o texto e responda à melhor objeção.",["Distingue não escolher um bem de não querer escolher.","Usa uma passagem da leitura.","Formula a objeção do esteta em termos justos.","Responde e marca o limite."],"rub.argumento",["c08","c12"])],mins=(240,90))
u2=unit(MOD,2,"Kierkegaard: fé e suspensão do ético",2,
["Reconstruir o problema de Abraão em Temor e tremor.","Explicar a suspensão teleológica do ético.","Avaliar riscos e respostas a essa noção."],
r"""### O caso

*Temor e tremor*, assinado por Johannes de Silentio, medita sobre a narrativa em que Deus pede a Abraão o sacrifício de Isaac (Gênesis 22). O pseudônimo declara não compreender Abraão; admira-o e se assusta com ele.

### O ético como o universal

Na linguagem do texto, o ético é o **universal**: o que vale para todos e pode ser dito a todos. O herói trágico, como Agamêmnon ao sacrificar a filha, renuncia a um dever em nome de um dever mais alto do mesmo universal, e pode justificar-se perante os outros.

### A suspensão teleológica

Abraão não pode justificar-se assim. Se seu ato é fé e não assassinato, há uma **suspensão teleológica do ético**: o indivíduo, como indivíduo, está numa relação com o absoluto que está acima do universal. O texto chama isso de paradoxo, que não se deixa mediar. No Problema III, o pseudônimo acrescenta que Abraão não pode falar: falar seria traduzir-se no universal, e sua relação com o absoluto não se deixa traduzir.

### A dificuldade

A noção é perturbadora, porque parece abrir caminho a quem alegue uma ordem divina para qualquer ato. Leitores respondem de modos diferentes: uns insistem em que o texto descreve a fé sem autorizar ninguém; outros veem nele um desafio real à ética universalista, como a de Kant; outros ainda leem a obra como crítica da religião domesticada de seu tempo.""",
[("universal","O universal","O ético como norma válida e comunicável a todos."),
 ("suspensao","Suspensão teleológica do ético","Subordinação do ético a um fim superior, na relação singular com o absoluto.")],
"Um promotor julgaria Abraão pelo que se pode dizer a todos; é isso que o pseudônimo recusa ser suficiente.",
["Fé e justificação pública são compatíveis?","Como distinguir fé de fanatismo?"],
["ref.kierkegaard.temor.problema1"],[],"ref.sep.e-existencialismo.sel",
[("Universal?","Norma comunicável a todos."),("Abraão × Agamêmnon?","Só o segundo se justifica pelo universal.")],
"Leia a «Atmosfera» (ou «Prelúdio»), o Problema I e, no Problema III, as passagens sobre o silêncio de Abraão.",
("DEBATE","Fé e dever universal","- Exponha a melhor defesa e a melhor objeção à suspensão do ético.\n- Diga o que o texto permite e o que não permite concluir.",["c08","c13"]),
[S("No texto, o que distingue Abraão do herói trágico é que:",["não pode justificar seu ato por um dever universal","não sofre com o que se dispõe a fazer","age para salvar sua cidade de um perigo","age por cálculo das consequências futuras"],"O herói trágico pode ser compreendido pelos outros.","c04","KNOWLEDGE"),
 S("O «universal», na obra, designa:",["o ético, válido e comunicável a todos","a natureza física e suas leis","a soma das opiniões de uma época","o sistema lógico de categorias"],"É o sentido do termo no Problema I.","c04","KNOWLEDGE"),
 V("Johannes de Silentio declara admirar Abraão, mas não conseguir compreendê-lo.",True,"O pseudônimo declara admiração e incompreensão.","c04","INTERPRETATION"),
 V("A suspensão teleológica subordina o ético a um fim superior, sem torná-lo inexistente.",True,"O ético é suspenso, não abolido.","c04","ARGUMENTATION"),
 S("Uma objeção séria à noção é que:",["pode parecer servir a quem alega ordem divina para o mal","nega que Isaac tenha sido personagem da narrativa","reduz a fé a uma teoria científica","identifica o ético com o gosto individual"],"É o problema do critério.","c13","CRITICAL_ANALYSIS"),
 D("TEXT_INTERPRETATION","Explique, com o texto, por que o pseudônimo diz que Abraão não pode falar. Avalie o que isso implica para a justificação moral.",["Explica a relação entre linguagem e universal.","Cita ou localiza uma passagem.","Distingue incomunicável de irracional.","Avalia a consequência para a justificação."],"rub.interpretacao",["c04","c08"])],mins=(150,90))
u3=unit(MOD,3,"Angústia e verdade subjetiva",3,
["Distinguir angústia e medo.","Explicar a tese de que a subjetividade é a verdade.","Avaliar a acusação de relativismo."],
r"""### A angústia

*O conceito de angústia* (Vigilius Haufniensis) distingue a angústia do medo. O medo tem objeto determinado; a angústia se volta para a **possibilidade** como tal. O texto a descreve como uma «vertigem da liberdade»: ambígua, atrai e repele. Não é um defeito a curar, mas um sinal de que o ser humano é um espírito que pode tornar-se isto ou aquilo.

### A verdade subjetiva

No *Pós-escrito*, Johannes Climacus separa duas perguntas. A objetiva pergunta se o que se diz é verdadeiro; a subjetiva pergunta como o indivíduo se relaciona com o que afirma. Em matéria ética e religiosa, sustenta ele, o **como** é decisivo: a verdade é a apropriação apaixonada de uma incerteza objetiva. Daí o exemplo de quem reza com fervor a um ídolo e de quem reza sem fervor ao deus verdadeiro.

### O alcance

A tese não diz que qualquer crença se torne verdadeira por ser intensa. Refere-se ao modo de existir a verdade em questões que envolvem a vida, não à matemática ou à história empírica. A crítica de relativismo é discutida: alguns a consideram justificada pela força do exemplo do ídolo; outros argumentam que o texto pressupõe o objeto e critica apenas a adesão indiferente.

### Tensão

Ser um indivíduo, aqui, é não poder delegar a ninguém, nem ao sistema, a relação com o que se crê.""",
[("angustia","Angústia","Afeto diante da possibilidade aberta pela liberdade, sem objeto determinado."),
 ("subjetividade","Verdade subjetiva","Apropriação apaixonada, pelo existente, de algo objetivamente incerto.")],
"Alguém à beira de um penhasco teme cair, mas também se angustia por poder saltar.",
["Que diferença faz o «como» se crê?","A intensidade pode substituir a verdade?"],
["ref.kierkegaard.angustia.cap1","ref.kierkegaard.posescrito.verdade"],[],"ref.sep.e-kierkegaard.sel",
[("Angústia × medo?","Possibilidade × objeto."),("Subjetividade é verdade?","O modo de apropriação em questões de existência.")],
"Leia o capítulo I e o § 2 do capítulo II de O conceito de angústia e o trecho do Pós-escrito sobre a verdade.",
("CONCEPT_STUDY","Angústia e medo","- Construa um quadro em texto corrido distinguindo angústia e medo.\n- Dê um exemplo próprio de cada.",["c03","c12"]),
[S("O que distingue a angústia do medo, segundo a obra?",["seu vínculo com a possibilidade, sem objeto determinado","sua intensidade sempre maior","sua origem exclusivamente fisiológica","sua presença apenas diante da morte"],"A angústia volta-se para o possível.","c04","KNOWLEDGE"),
 S("No Pós-escrito, a ênfase no «como» refere-se:",["ao modo de o indivíduo relacionar-se com o que afirma","ao estilo literário de quem escreve","à ordem das premissas num silogismo","à técnica de verificação empírica"],"É a distinção entre perguntar o quê e o como.","c04","INTERPRETATION"),
 V("Para Climacus, a verdade subjetiva substitui a investigação objetiva também na matemática.",False,"A tese se restringe a questões de existência.","c13","CRITICAL_ANALYSIS"),
 V("A angústia, para Haufniensis, é ambígua: atrai e repele.",True,"É a descrição da vertigem da liberdade.","c04","KNOWLEDGE"),
 S("A acusação de relativismo apoia-se sobretudo:",["na força dada à paixão no exemplo de quem reza ao ídolo","na negação de que exista qualquer religião","na defesa de um consenso social sobre a fé","na identificação da verdade com a utilidade"],"O exemplo é o ponto controverso.","c13","CRITICAL_ANALYSIS"),
 D("ARGUMENT_CONSTRUCTION","«A subjetividade é a verdade» conduz ao relativismo? Argumente.",["Delimita o âmbito da tese.","Usa o exemplo do ídolo.","Formula a melhor objeção ou defesa.","Conclui com critério."],"rub.argumento",["c08","c13"])],mins=(150,90))
module(1,"Kierkegaard: fé, angústia e escolha","Estádios, fé, angústia e verdade subjetiva.",[u1,u2,u3])
