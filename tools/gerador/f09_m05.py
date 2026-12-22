from f09_common import *
MOD="f09.m05"
u1=unit(MOD,1,"O dilema do determinismo e o argumento da consequência",3,
["Definir determinismo.","Distinguir compatibilismo e incompatibilismo.","Reconstruir o argumento da consequência."],
r"""
### A tese

**Determinismo**: o passado e as leis da natureza fixam um único futuro possível.

### O dilema

Se o determinismo é verdadeiro, meus atos parecem fixados antes de eu nascer; se é falso, o que não está determinado parece acaso, e o acaso também não parece liberdade.

### Posições

**Compatibilismo**: a liberdade requerida para a responsabilidade pode existir mesmo que o determinismo seja verdadeiro. **Incompatibilismo**: não pode. O incompatibilismo não diz, por si, se o determinismo é verdadeiro. O **libertarismo** é incompatibilista e afirma que há liberdade (logo, nega o determinismo); o **determinismo duro** é incompatibilista, aceita o determinismo e nega a liberdade. Há ainda quem sustente que não teríamos essa liberdade nem com determinismo nem sem ele.

### Van Inwagen

No capítulo 3 de *Um ensaio sobre o livre-arbítrio*, o **argumento da consequência** diz: se o determinismo vale, nossos atos são consequência das leis e do passado remoto; não depende de nós o que aconteceu antes de nascermos, nem quais são as leis; logo, não depende de nós o que se segue deles, inclusive nossos atos presentes.

### Onde atacar

Os compatibilistas disputam a regra de transferência do «não depender de nós» ou o sentido de «poder agir de outro modo».
""",
[("determinismo","Determinismo","Passado e leis fixam um único futuro."),
 ("compatibilismo","Compatibilismo","Liberdade e determinismo podem coexistir.")],
"- Se tudo foi fixado no início do universo, o meu «escolhi» descreve um elo da cadeia.",
["Ser causado é o mesmo que ser forçado?","O acaso aumenta a liberdade?"],
["ref.vaninwagen.essay.3"],["ref.hume.investigacao.8"],"ref.sep.livrearbitrio.sel",
[("Que é o argumento da consequência?","Se passado e leis não dependem de nós, tampouco o que deles se segue."),("Compatibilismo?","Liberdade compatível com determinismo.")],
"Leia o capítulo 3 de An Essay on Free Will.",
("LOGIC_EXERCISE","Formalizar o argumento","- Numere as premissas e nomeie a regra de inferência usada.",["c05","c08"]),
[S("O determinismo afirma que:",["passado e leis fixam um único futuro","nada tem causa no mundo natural","toda escolha é feita ao acaso","só os humanos obedecem a leis"],"Dadas as condições, há um só resultado possível.","c04","KNOWLEDGE"),
 S("O incompatibilista sustenta que:",["determinismo exclui o livre-arbítrio","o determinismo é certamente verdadeiro","a liberdade dispensa qualquer razão","a responsabilidade nunca existiu"],"O termo diz respeito à compatibilidade, não à verdade do determinismo.","c04","KNOWLEDGE"),
 S("No argumento da consequência, a premissa sobre o passado diz que:",["não depende de nós o que houve antes de nascermos","o passado pode ser mudado por decisões","só o passado recente tem efeitos causais","as leis mudam a cada geração"],"Como leis e passado não dependem de nós, o que deles se segue tampouco.","c05","ARGUMENTATION"),
 V("A indeterminação, por si só, garante que o agente controla seus atos.",False,"Um evento casual também escapa ao controle do agente.","c13","CRITICAL_ANALYSIS"),
 S("Uma resposta compatibilista típica contesta:",["o sentido de «poder agir de outro modo»","a existência de qualquer evento passado","o uso de premissas em um argumento","a diferença entre um ato e um efeito"],"Muitos releem esse poder como capacidade condicional.","c13","CRITICAL_ANALYSIS"),
 D("ARGUMENT_CONSTRUCTION","Reconstrua o argumento da consequência e diga qual premissa você atacaria.",["Premissas.","Premissa atacada.","Razão."],"rub.argumento",["c05","c13"])])
u2=unit(MOD,2,"Frankfurt: responsabilidade e vontade",3,
["Explicar o caso contra o princípio das possibilidades alternativas.","Distinguir desejos de primeira e segunda ordem.","Avaliar o compatibilismo resultante."],
r"""
### O princípio

Segundo o **princípio das possibilidades alternativas**, alguém só é responsável se pudesse ter agido de outro modo.

### O contraexemplo

Frankfurt (1969) imagina Black, que quer que Jones faça certa coisa e interviria caso Jones decidisse diferente. Jones decide por conta própria, e Black não intervém. Jones parece responsável, embora não pudesse ter feito outra coisa.

### Ordens de desejo

Em 1971, Frankfurt chama de **pessoa** quem tem desejos sobre desejos e quer que algum deles seja o que move a ação (volições de segunda ordem). O viciado relutante age contra o desejo que endossa.

### Objeções

O caso supõe que Black possa prever a decisão, o que alguns contestam; e um desejo de segunda ordem pode ele próprio ser imposto.
""",
[("possibilidades-alternativas","Possibilidades alternativas","Exigência de poder ter agido de outro modo."),
 ("volicao-segunda-ordem","Volição de segunda ordem","Querer que um certo desejo seja o efetivo.")],
"- Alguém quer parar de fumar e, ainda assim, fuma: há conflito entre ordens de desejo.",
["O caso de Black prova o que promete?","Um desejo manipulado é seu?"],
["ref.frankfurt.alternate.integral","ref.frankfurt.will.integral"],["ref.vaninwagen.essay.3"],"ref.sep.compatibilismo.sel",
[("Que mostra o caso de Black?","Responsabilidade sem possibilidade de agir de outro modo."),("Volição de segunda ordem?","Querer que um desejo seja o que move.")],
"Leia os dois artigos de Frankfurt.",
("LOGIC_EXERCISE","Construir um caso","- Crie um caso como o de Black e diga o que ele mostra e o que não mostra.",["c05","c13"]),
[S("O caso de Black e Jones visa mostrar que:",["há responsabilidade sem alternativas","ninguém é responsável pelo que faz","toda decisão é prevista por outro","o determinismo é comprovadamente falso"],"Jones age por si, embora não pudesse fazer outra coisa.","c05","ARGUMENTATION"),
 S("Uma volição de segunda ordem é:",["querer que um desejo seja o que me move","querer duas coisas ao mesmo tempo","um desejo forte e repentino","a ordem de outra pessoa sobre mim"],"É uma atitude sobre os próprios desejos.","c04","KNOWLEDGE"),
 S("O viciado relutante de Frankfurt:",["age por um desejo que não endossa","não tem desejo algum de usar a droga","endossa plenamente o que faz","é forçado por outra pessoa a agir"],"Há conflito entre o desejo efetivo e a volição.","c03","INTERPRETATION"),
 V("O contraexemplo de Frankfurt depende de que Black, de fato, intervenha.",False,"O ponto é que ele não precisa intervir.","c04","ARGUMENTATION"),
 S("Uma objeção à teoria das ordens de desejo é:",["a volição de segunda ordem também pode ser imposta","ninguém tem desejos sobre desejos","o viciado não possui vontade nenhuma","toda volição é idêntica ao ato"],"Se a ordem superior pode ser manipulada, a teoria precisa de mais.","c13","CRITICAL_ANALYSIS"),
 D("ARGUMENT_CONSTRUCTION","O caso de Black refuta o princípio das possibilidades alternativas? Argumente.",["Princípio enunciado.","Análise do caso.","Objeção."],"rub.argumento",["c08","c13"])])
u3=unit(MOD,3,"Strawson: liberdade e ressentimento",3,
["Descrever as atitudes reativas.","Explicar quando as suspendemos.","Avaliar o argumento contra o ceticismo sobre responsabilidade."],
r"""
### Atitudes reativas

Strawson (1962) observa que ressentimento, gratidão e indignação são respostas à **boa ou má vontade** de outros para conosco. A responsabilidade está tecida nessas relações.

### Quando suspendemos

Suspendemos o ressentimento quando há desculpa (foi sem querer) ou quando tratamos alguém de modo **objetivo**, como paciente a ser cuidado, por exemplo diante de grave incapacidade.

### O argumento

Nenhuma tese geral sobre o determinismo, segundo Strawson, nos faria abandonar essas atitudes em todos os casos, porque isso seria abandonar as relações humanas comuns. Quanto a exigir uma justificação externa para o conjunto delas, ele sustenta que a pergunta está mal posta. Há quem responda que isso descreve o que fazemos e não mostra que **devemos** fazê-lo; se a resposta de Strawson basta é disputado.
""",
[("atitudes-reativas","Atitudes reativas","Sentimentos que respondem à vontade de outros."),
 ("atitude-objetiva","Atitude objetiva","Tratar alguém como objeto de cuidado ou manejo, não de ressentimento.")],
"- Pisaram no meu pé de propósito: ressinto-me; se foi um empurrão do ônibus, deixo de ressentir.",
["Descrever uma prática a justifica?","Poderíamos viver sem ressentimento?"],
["ref.strawson.freedom.integral"],["ref.frankfurt.alternate.integral"],"ref.sep.compatibilismo.sel",
[("Que são atitudes reativas?","Ressentimento, gratidão, indignação."),("Quando suspendemos?","Por desculpa ou atitude objetiva.")],
"Leia o ensaio Freedom and Resentment.",
("REFLECTION","Analisar um caso","- Descreva um caso de ressentimento suspenso e diga por que foi suspenso.",["c04","c08"]),
[S("As atitudes reativas respondem sobretudo:",["à boa ou má vontade dos outros","à previsão científica dos atos","à posição social de quem agiu","à antiguidade de uma norma"],"Importa a atitude que o ato manifesta para conosco.","c03","INTERPRETATION"),
 S("Adotamos a atitude objetiva quando:",["tratamos alguém como a ser cuidado ou manejado","condenamos com maior severidade","agradecemos um favor inesperado","provamos o determinismo"],"Ela suspende o ressentimento em certos casos.","c04","KNOWLEDGE"),
 S("Strawson argumenta que o determinismo geral:",["não nos faria abandonar essas atitudes","obriga a abandonar toda responsabilidade","prova que o ressentimento é impossível","torna a gratidão uma ilusão lógica"],"Isso exigiria renunciar a relações que não podemos deixar.","c05","ARGUMENTATION"),
 V("Para Strawson, uma desculpa pode suspender o ressentimento sem suspender as relações humanas.",True,"A desculpa mostra que não houve má vontade.","c04","KNOWLEDGE"),
 S("Uma objeção ao argumento é que ele:",["descreve a prática sem justificá-la","nega que existam sentimentos morais","exige abandonar toda ciência natural","supõe que só o ressentimento é real"],"Do que fazemos não se segue o que devemos fazer.","c13","CRITICAL_ANALYSIS"),
 D("ARGUMENT_CONSTRUCTION","A naturalidade das atitudes reativas responde ao cético? Argumente.",["Tese.","Argumento.","Objeção ser-dever."],"rub.argumento",["c08","c13"])])
u4=unit(MOD,4,"Sartre: liberdade como contraponto",3,
["Expor a tese de que a existência precede a essência.","Distinguir a liberdade sartriana do livre-arbítrio causal.","Escrever um ensaio comparativo."],
r"""
### A tese

Em *O existencialismo é um humanismo* (proferida em 1945, publicada em 1946), Sartre afirma que, no homem, **a existência precede a essência**: não há natureza dada que decida o que seremos. Somos **condenados a ser livres** e responsáveis pelo que fazemos de nós.

### O que muda

Na própria conferência, Sartre declara que não há determinismo: o homem é livre. Mas o centro da análise não é demonstrar uma falha na cadeia causal, e sim mostrar como o sujeito assume o que lhe é dado (corpo, época, situação) e responde por isso. Desculpar-se com paixões ou circunstâncias seria **má-fé**. Se essa descrição é compatível com um determinismo causal é matéria de interpretação.

### Limites

O texto é uma conferência de divulgação; o autor depois criticou formulações dela. A obra sistemática é *O ser e o nada*, fora desta leitura.
""",
[("existencia-precede","Existência precede a essência","Não há natureza humana que anteceda o que fazemos."),
 ("ma-fe","Má-fé","Fugir da liberdade atribuindo o ato a algo externo.")],
"- «Fiz porque sou assim»: para Sartre, isso é usar o «ser assim» como desculpa.",
["A liberdade sartriana é compatível com o determinismo?","Toda desculpa é má-fé?"],
["ref.sartre.humanism.integral"],["ref.strawson.freedom.integral","ref.vaninwagen.essay.3"],"ref.sep.livrearbitrio.sel",
[("Existência precede essência?","O homem existe e se define pelo que faz."),("Que é má-fé?","Fuga da própria liberdade.")],
"Leia a conferência de Sartre.",
("ESSAY","Ensaio sobre liberdade e determinação","- Escreva um ensaio de 700 a 1.000 palavras comparando Sartre com uma posição do módulo.\n- Defenda uma tese e responda a uma objeção.",["c14","c13"]),
[S("Dizer que a existência precede a essência significa que:",["não há natureza dada que decida o que somos","a matéria é mais antiga que as ideias","as leis físicas governam cada escolha","só se conhece o que já morreu"],"Primeiro existimos, depois nos definimos.","c03","INTERPRETATION"),
 S("Para Sartre, a má-fé consiste em:",["fugir da liberdade invocando algo externo","mentir a outra pessoa por dinheiro","duvidar da existência do mundo exterior","recusar qualquer religião"],"Quem se desculpa com «sou assim» esconde sua escolha.","c04","KNOWLEDGE"),
 S("Embora Sartre rejeite o determinismo, sua análise difere do debate causal porque:",["foca como assumimos o que nos é dado","nega que haja qualquer corpo","trata apenas de leis da física","ignora por completo a responsabilidade"],"É uma análise da situação e do sentido da escolha.","c07","INTERPRETATION"),
 V("A conferência de 1945, publicada em 1946, é o tratado sistemático de Sartre sobre ontologia.",False,"O tratado sistemático é O ser e o nada.","c02","KNOWLEDGE"),
 S("Uma objeção à tese da liberdade total é:",["condições sociais e corporais limitam as escolhas","não há nenhum ser humano que escolha algo","a palavra existência não tem sentido algum","o determinismo já foi provado pela história"],"A pergunta é se a situação não restringe a liberdade mais do que a tese admite.","c13","CRITICAL_ANALYSIS"),
 D("ESSAY","Ensaio: a liberdade sartriana responde ao argumento da consequência? Defenda uma tese e considere a melhor objeção.",["Tese.","Sartre reconstruído.","Argumento da consequência.","Objeção e resposta."],"rub.ensaio-geral",["c14","c13"])],mins=(120,150))
module(5,"Livre-arbítrio e determinismo","Liberdade, responsabilidade e determinação, com Sartre como contraponto.",[u1,u2,u3,u4])
