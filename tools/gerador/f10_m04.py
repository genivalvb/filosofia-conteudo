from f10_common import *
MOD="f10.m04"
u1=unit(MOD,1,"Scanlon: o que devemos uns aos outros",3,
["Enunciar a fórmula contratualista.","Explicar a rejeição razoável.","Contrastar com a soma utilitarista."],
r"""
### A fórmula

Um ato é errado se sua realização seria proibida por qualquer conjunto de princípios para a regulação geral da conduta que ninguém poderia **rejeitar razoavelmente** como base de acordo informado e não forçado.

### Razões individuais

As objeções a um princípio são as de **cada pessoa**: não se somam os pequenos incômodos de muitos contra o dano grave de um. Isso não torna o número sempre irrelevante: entre danos de gravidade comparável, Scanlon argumenta que se deve salvar o grupo maior.

### Questão

O que torna uma rejeição razoável sem pressupor já o que é certo? E os que não podem participar do acordo?
""",
[("rejeicao-razoavel","Rejeição razoável","Objeção fundada em razões que uma pessoa pode oferecer a outras."),
 ("contratualismo","Contratualismo moral","O errado é o que viola princípios justificáveis a cada um.")],
"- Interromper uma transmissão vista por milhões para socorrer um técnico preso e ferido: a soma do incômodo não vence o dano de um (caso do próprio autor).",
["A fórmula é circular?","Onde ficam animais e futuras gerações?"],
["ref.scanlon.owe.4-5"],["ref.mill.utilitarismo.2-4"],"ref.sep.contratualismo.sel",
[("Quando um ato é errado?","Quando proibido por princípios que ninguém poderia razoavelmente rejeitar."),("As queixas se somam?","Queixas menores não se somam contra uma grave; entre queixas comparáveis, o número pode desempatar.")],
"Leia os trechos indicados.",
("COMPARISON","Comparar Scanlon e o utilitarismo","- Aplique os dois ao caso da transmissão.",["c07","c08"]),
[S("Para Scanlon, o errado é o proibido por princípios que:",["ninguém poderia razoavelmente rejeitar","a maioria votou","maximizam o prazer","cada um prefere"],"Cap. 4.","c08"),
 S("No caso da transmissão, o contratualismo:",["compara a queixa do ferido com a de cada espectador, sem somá-las","soma os incômodos e mantém a transmissão","decide por sorteio","ignora o ferido"],"É a recusa da agregação.","c05","ARGUMENTATION"),
 V("A fórmula de Scanlon exige que o acordo tenha de fato ocorrido.",False,"Trata-se do que se poderia rejeitar, não de um contrato assinado.","c08","INTERPRETATION"),
 S("A acusação de circularidade diz que:",["julgar a rejeição razoável já pode supor juízos morais","a fórmula não tem palavras","todo princípio é rejeitado","não há razões"],"Dificuldade discutida.","c13","CRITICAL_ANALYSIS")],mins=(150,75))
u2=unit(MOD,2,"Metaética: Moore e Mackie",3,
["Explicar o argumento da questão aberta.","Expor a teoria do erro.","Distinguir metaética de ética normativa."],
r"""
### Outra pergunta

A **metaética** pergunta o que são os juízos morais: descrevem algo? Podem ser verdadeiros?

### Moore

«Bom» seria simples e indefinível. A quem o define como «prazeroso», pode-se perguntar com sentido: «isto é prazeroso, mas é bom?». Definir o bom por uma propriedade natural seria a **falácia naturalista**.

### Uma réplica

Pode-se responder que a questão aberta mostra, no máximo, que «bom» e «prazeroso» não são sinônimos. Como em identidades descobertas pela experiência (água e H₂O, exemplo ligado a Kripke), dois termos poderiam designar a mesma propriedade sem que isso fosse evidente a priori. Discute-se se a analogia vale para a ética.

### Mackie

Os juízos morais pretendem afirmar valores **objetivos**; não há tais valores; logo são todos falsos (**teoria do erro**). Apoia-se na **relatividade** dos costumes e na **estranheza** de propriedades que, por si, obrigariam.
""",
[("questao-aberta","Argumento da questão aberta","Contra definir o bom por outra propriedade."),
 ("teoria-erro","Teoria do erro","Os juízos morais visam uma objetividade que não existe.")],
"- «Isto produz prazer, mas é bom?» soa como pergunta real, não como «isto é prazeroso, mas é prazeroso?».",
["Uma identidade poderia ser descoberta e ainda parecer aberta?","O desacordo moral prova algo?"],
["ref.moore.principia.1","ref.mackie.ethics.1"],["ref.kripke.naming.termos-naturais"],"ref.sep.metaetica.sel",
[("O que conclui a questão aberta?","Que «bom» não é definível por outra propriedade."),("Quais argumentos de Mackie?","Relatividade e estranheza.")],
"Leia os parágrafos indicados de Moore e o capítulo 1 de Mackie.",
("LOGIC_EXERCISE","Reconstruir os argumentos","- Escreva os dois argumentos e uma resposta a cada.",["c05","c13"]),
[S("O argumento da questão aberta pretende mostrar que:",["«bom» não se define por uma propriedade como o prazer","nada é prazeroso","a ética é impossível","toda pergunta é vazia"],"Moore, cap. 1.","c08","INTERPRETATION"),
 S("A teoria do erro afirma que os juízos morais:",["pretendem objetividade e são todos falsos","são meras ordens sem pretensão alguma","são verdadeiros por convenção","são demonstráveis"],"Mackie, cap. 1.","c08"),
 V("O desacordo entre culturas, sozinho, demonstra logicamente que não há valores objetivos.",False,"Pode haver desacordo sobre fatos objetivos; o argumento é de melhor explicação.","c05","CRITICAL_ANALYSIS"),
 S("Uma resposta à questão aberta, inspirada em Kripke, é que:",["uma identidade verdadeira pode não ser evidente a priori","a pergunta nunca faz sentido","o prazer não existe","Moore não escreveu sobre o bom"],"Identidades a posteriori (F08).","c07","CRITICAL_ANALYSIS")],mins=(150,75))
u3=unit(MOD,3,"Levinas: o rosto e a responsabilidade",3,
["Situar a ética como relação com o outro.","Explicar a noção de rosto.","Avaliar o contraste com éticas de princípios."],
r"""
### Totalidade

Levinas critica um modo de pensar que reduz o outro ao que o mesmo já compreende: uma **totalidade**.

### O rosto

O **rosto** é a presença do outro que excede a ideia que faço dele e que interpela: nele, a resistência ética ao assassinato. A responsabilidade não nasce de um contrato e é **assimétrica**: não espera reciprocidade.

### Questões

Se há vários outros, é preciso comparar, e entra a justiça (o «terceiro»). A linguagem da obra é difícil, e as leituras divergem.
""",
[("rosto","Rosto","Presença do outro que excede toda representação e exige resposta."),
 ("assimetria","Assimetria","Responsabilidade que não depende de retorno.")],
"- Um pedido de ajuda olhado de frente obriga de um modo que uma estatística não obriga; o exemplo ilustra, não esgota.",
["Uma ética sem reciprocidade é exigente demais?","Como passar do outro a muitos outros?"],
["ref.levinas.totalidade.rosto"],["ref.kant.fundamentacao.2-humanidade"],"ref.sep.levinas.sel",
[("Que é o rosto?","O outro que excede minha ideia e interpela."),("Que é assimetria?","Responsabilidade sem exigir retorno.")],
"Leia a parte indicada da seção III.",
("CONCEPT_STUDY","Explicar o rosto","- Explique com um trecho citado por localizador e um exemplo próprio.",["c04","c08"]),
[S("O «rosto», em Levinas, designa:",["o outro como presença que excede o conceito e obriga","a fisionomia descrita pela anatomia","um contrato assinado","a soma dos interesses"],"Seção III.","c04","INTERPRETATION"),
 S("Dizer que a responsabilidade é assimétrica é dizer que:",["não depende de o outro retribuir","só obriga quem recebeu favor","vale apenas entre iguais","é proporcional ao benefício"],"Não é uma troca.","c08"),
 V("Levinas funda a obrigação ética num acordo mútuo de interesses.",False,"A relação precede o acordo.","c08","INTERPRETATION"),
 S("A figura do terceiro introduz o problema de:",["comparar e medir responsabilidades entre vários outros","provar a existência do mundo","definir o silogismo","calcular prazeres puros"],"Passagem à justiça.","c13","CRITICAL_ANALYSIS"),
 D("TEXT_INTERPRETATION","Interprete a noção de rosto e compare-a com a fórmula da humanidade de Kant, indicando uma diferença de fundamento.",
   ["Expõe o rosto com cautela.","Expõe a fórmula.","Indica diferença de fundamento.","Indica um limite da comparação."],"rub.interpretacao",["c07","c08"],("INTELLECTUAL_PRODUCTION","INTERPRETATION"))],mins=(150,75))

module(4,"Contratualismo, metaética e alteridade","Scanlon, Moore, Mackie e Levinas.",[u1,u2,u3])
