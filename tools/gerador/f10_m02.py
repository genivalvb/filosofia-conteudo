from f10_common import *
MOD="f10.m02"
u1=unit(MOD,1,"A boa vontade e o dever",2,
["Explicar por que só a boa vontade é boa sem restrição.","Distinguir agir por dever de agir conforme o dever.","Examinar o papel das inclinações."],
r"""
### Boa sem restrição

Na primeira seção da *Fundamentação*, Kant afirma que talentos e bens podem servir ao mal; só a **boa vontade** é boa sem limitação, e não pelo que realiza.

### Por dever

Um comerciante que não engana o cliente inexperiente por interesse age **conforme** o dever. Tem valor moral a ação feita **por dever**, por respeito à lei.

### Inclinações

Kant não diz que quem gosta de ajudar age mal; diz que o valor **moral** se vê no motivo do dever. A leitura contrária é um mal-entendido comum e discutido.
""",
[("boa-vontade","Boa vontade","Vontade boa em si, não pelos resultados."),
 ("por-dever","Agir por dever","Ter o dever como motivo, e não apenas conformar-se a ele.")],
"- Devolver uma carteira por medo de ser visto é conforme o dever, não por dever.",
["Alguém que ajuda com alegria perde valor moral?","Resultados não contam em nada?"],
["ref.kant.fundamentacao.1"],["ref.kant.esclarecimento.integral"],"ref.sep.deontologia.sel",
[("O que é bom sem restrição?","A boa vontade."),("Que diferença há entre conforme e por dever?","O motivo.")],
"Leia a primeira seção.",
("CONCEPT_STUDY","Distinguir os três casos","- Dê um exemplo próprio de ação contrária, conforme e por dever.",["c08","c04"]),
[S("Para Kant, a boa vontade é boa:",["em si mesma, e não pelo que realiza","porque produz felicidade","quando a maioria a aprova","só se for bem-sucedida"],"Ak. IV 394: brilharia como joia mesmo sem êxito.","c08"),
 S("O comerciante que é honesto apenas para não perder fregueses age:",["conforme o dever, mas não por dever","contra o dever","por dever","sem vontade"],"Ak. IV 397: o motivo é o interesse.","c08","INTERPRETATION"),
 V("Kant sustenta que sentir prazer em ajudar torna a ação imoral.",False,"O ponto é onde se mostra o valor moral, não a condenação da inclinação.","c13","INTERPRETATION"),
 S("Se o valor moral dependesse do resultado, a consequência que Kant quer evitar é:",["que o acaso decidisse o valor da vontade","que não houvesse deveres a cumprir","que a razão fosse prática","que todos agissem igual"],"Resultados dependem de circunstâncias que a vontade não controla.","c05","ARGUMENTATION")])
u2=unit(MOD,2,"A lei universal",2,
["Enunciar o imperativo categórico.","Aplicar o teste às máximas.","Distinguir contradição na concepção e na vontade."],
r"""
### Imperativos

Um imperativo **hipotético** ordena um meio para um fim que se queira; o **categórico** ordena sem condição. Sua primeira fórmula: age apenas segundo a máxima pela qual possas ao mesmo tempo querer que se torne lei universal.

### Os exemplos

Na falsa promessa, a máxima universalizada destruiria a própria prática de prometer: **contradição na concepção**. No caso de não cultivar talentos ou não ajudar, pode-se conceber o mundo, mas não **querê-lo**.

### Problemas

O resultado depende de como se formula a máxima; máximas muito específicas podem escapar ao teste.
""",
[("imperativo-categorico","Imperativo categórico","Mandamento incondicional da razão prática."),
 ("universalizacao","Teste de universalização","Verificar se a máxima pode valer como lei para todos.")],
"- «Prometo sem intenção de cumprir quando me convier»: se todos fizessem isso, ninguém acreditaria em promessas.",
["Como descrever corretamente uma máxima?","O teste proíbe apenas o que é autocontraditório?"],
["ref.kant.fundamentacao.2-universal"],["ref.kant.fundamentacao.1"],"ref.sep.deontologia.sel",
[("Que distingue imperativo hipotético e categórico?","O primeiro é condicional, o segundo não."),("Que dois tipos de contradição há?","Na concepção e na vontade.")],
"Leia o trecho indicado da segunda seção.",
("LOGIC_EXERCISE","Aplicar o teste","- Formule uma máxima, universalize-a e diga se há contradição e de que tipo.",["c05","c08"]),
[S("«Se queres passar, estuda» é um imperativo:",["hipotético","categórico","descritivo","indiferente"],"Vale sob a condição de um fim querido.","c04"),
 S("No exemplo da falsa promessa, o problema é que a máxima universalizada:",["destrói a prática que ela mesma usa","torna as pessoas infelizes por acaso","é desagradável ao agente","não pode ser formulada"],"Ak. IV 422: ninguém acreditaria em promessas.","c05","ARGUMENTATION"),
 S("No caso de quem não quer ajudar ninguém, Kant diz que:",["um mundo assim pode ser pensado, mas não se pode querê-lo","um mundo assim é logicamente impossível","não há dever algum","só importa a utilidade"],"Ak. IV 423: contradição na vontade.","c08","INTERPRETATION"),
 V("A escolha da descrição da máxima pode mudar o resultado do teste.",True,"É uma dificuldade conhecida da fórmula.","c13","CRITICAL_ANALYSIS")])
u3=unit(MOD,3,"Humanidade, autonomia e o direito de mentir",2,
["Enunciar a fórmula da humanidade.","Explicar a autonomia.","Avaliar o caso da mentira ao assassino."],
r"""
### Fim e meio

Age de modo a usar a humanidade, em tua pessoa e na de outros, sempre ao mesmo tempo como **fim** e nunca apenas como meio. Usar alguém como meio não é proibido; usá-lo **apenas** como meio é.

### Autonomia

A vontade é **autônoma** quando se dá a lei que segue; a dignidade, ao contrário do preço, não admite equivalente.

### A mentira

Num ensaio de 1797, Kant sustenta que não é lícito mentir nem ao assassino que procura um amigo. Korsgaard argumenta que a fórmula da lei universal permite mentir a quem já age de má-fé, ao passo que a fórmula da humanidade o proíbe. Propõe tratar esta como ideal e admitir que, diante do mal, se desça até o limite fixado pela primeira.
""",
[("fim-em-si","Fim em si","O que não pode ser tratado apenas como instrumento."),
 ("autonomia","Autonomia","Vontade que é legisladora da lei a que se submete.")],
"- Pagar um motorista o usa como meio, mas respeita seu consentimento; enganá-lo para que trabalhe de graça não.",
["O que conta como tratar apenas como meio?","É aceitável que uma boa teoria moral proíba essa mentira?"],
["ref.kant.fundamentacao.2-humanidade","ref.kant.mentir.integral","ref.korsgaard.lying.integral"],["ref.kant.fundamentacao.2-universal"],"ref.sep.deontologia.sel",
[("O que proíbe a fórmula da humanidade?","Usar alguém apenas como meio."),("Que distingue dignidade e preço?","A dignidade não tem equivalente.")],
"Leia o trecho sobre humanidade e autonomia, o ensaio de Kant de 1797 e o artigo de Korsgaard.",
("DEBATE","Debater a mentira ao assassino","- Apresente a posição de Kant, a de Korsgaard e a sua avaliação.",["c12","c13"]),
[S("A fórmula da humanidade proíbe:",["tratar pessoas apenas como meios","tratar pessoas em algum sentido como meios","qualquer troca de serviços","buscar a própria felicidade"],"A palavra «apenas» é decisiva (Ak. IV 429).","c08","INTERPRETATION"),
 S("Ter dignidade, para Kant, é:",["não admitir equivalente nem troca","ter um preço muito alto","ser admirado por muitos","ser útil a todos"],"Ak. IV 434.","c04"),
 S("A tese de Korsgaard sobre a mentira ao assassino é que:",["a fórmula da lei universal a permite, e a teoria precisa tratar situações não ideais","Kant estava certo em todos os pontos","mentir é sempre um dever","o imperativo categórico não existe"],"Artigo de 1986.","c13","INTERPRETATION"),
 V("Para Kant, a autonomia consiste em fazer o que se deseja no momento.",False,"Consiste em dar-se a lei da razão.","c08")],mins=(210,75))
u4=unit(MOD,4,"Deveres em conflito: Ross",2,
["Apresentar os deveres prima facie.","Distinguir dever prima facie de dever efetivo.","Comparar com Kant."],
r"""
### Vários deveres

Ross recusa que um só princípio dê conta do que é correto. Há deveres **prima facie**: fidelidade, reparação, gratidão, justiça, beneficência, aperfeiçoamento e não maleficência.

### Pesar

Cada um conta, mas o **dever efetivo** num caso depende de qual pesa mais ali. Não há regra de ordenação completa: é preciso juízo.

### Conhecimento

Ross sustenta que os deveres prima facie são evidentes a uma mente madura; o que devemos fazer no caso é opinião mais ou menos provável.
""",
[("prima-facie","Dever prima facie","Consideração que obriga, salvo se superada por outra mais forte."),
 ("dever-efetivo","Dever efetivo","O que se deve fazer, pesadas todas as considerações.")],
"- Prometi almoçar com alguém e encontro um ferido na rua: a promessa conta, mas é superada.",
["Sem ordem entre os deveres, há teoria?","A promessa superada deixa algum resto?"],
["ref.ross.right.2"],["ref.kant.fundamentacao.2-universal"],"ref.sep.deontologia.sel",
[("O que é um dever prima facie?","Um que obriga salvo superação."),("Há ordem fixa entre eles?","Não; pesa-se no caso.")],
"Leia o capítulo 2.",
("COMPARISON","Comparar Ross e Kant","- Compare os dois quanto ao número de princípios e ao tratamento de conflitos.",["c07","c08"]),
[S("Um dever prima facie é:",["uma razão que obriga, salvo se outra pesar mais","um dever apenas aparente e sem peso","um dever absoluto sem exceção","um desejo"],"Cap. 2: o termo não indica ilusão.","c04","INTERPRETATION"),
 S("No caso da promessa e do ferido, para Ross a promessa:",["continua sendo uma consideração real, superada ali","nunca teve peso","vence sempre","é idêntica à utilidade"],"A consideração superada não desaparece.","c05","ARGUMENTATION"),
 V("Ross oferece um algoritmo que ordena todos os deveres para qualquer caso.",False,"O juízo no caso é necessário.","c08"),
 D("ARGUMENT_CONSTRUCTION","Construa um argumento a favor ou contra o pluralismo de deveres de Ross, com um caso, uma objeção forte e resposta.",
   ["Tese clara.","Premissas identificáveis.","Objeção forte.","Resposta sem caricatura."],"rub.argumento",["c12","c08"],("INTELLECTUAL_PRODUCTION","ARGUMENTATION"))])
module(2,"Deontologia","Boa vontade, lei universal, humanidade e deveres em conflito.",[u1,u2,u3,u4])
