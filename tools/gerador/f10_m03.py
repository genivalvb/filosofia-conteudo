from f10_common import *
MOD="f10.m03"
u1=unit(MOD,1,"Bentham: o princípio da utilidade",2,
["Enunciar o princípio da utilidade.","Descrever as dimensões do cálculo.","Examinar uma objeção."],
r"""
### Dois senhores

Bentham abre afirmando que a natureza pôs a humanidade sob o governo de **dor** e **prazer**. O **princípio da utilidade** aprova ou desaprova ações conforme tendam a aumentar ou diminuir a felicidade das partes interessadas.

### Medir

Intensidade, duração, certeza, proximidade, fecundidade, pureza e **extensão** (quantos são afetados) orientam a avaliação.

### Problema

Somar prazeres de pessoas diferentes pode justificar o sacrifício de poucos por muitos? O que se compara, e como?
""",
[("utilidade","Princípio da utilidade","Avaliar pela tendência a aumentar ou diminuir a felicidade."),
 ("calculo-felicifico","Dimensões do prazer","Critérios para estimar o valor de prazeres e dores.")],
"- Construir uma praça ou um estacionamento: perguntar quantos ganham, quanto, por quanto tempo e com que certeza.",
["Prazeres de pessoas diferentes são comparáveis?","O número de afetados decide sozinho?"],
["ref.bentham.principles.1-4"],[],"ref.sep.consequencialismo.sel",
[("Que diz o princípio da utilidade?","Aprovar o que tende a aumentar a felicidade."),("O que é a extensão?","O número de afetados.")],
"Leia os capítulos 1 e 4.",
("LOGIC_EXERCISE","Aplicar as dimensões","- Aplique as sete dimensões a uma decisão e diga o que ficou sem medida.",["c08","c05"]),
[S("Para Bentham, a ação é avaliada por sua tendência a:",["aumentar ou diminuir a felicidade dos afetados","seguir a tradição","expressar boa vontade","ser universalizável"],"Cap. 1.","c08"),
 S("A «extensão» de um prazer refere-se a:",["quantas pessoas são por ele afetadas","quanto tempo dura","quão intenso é","quão provável é"],"Cap. 4.","c04"),
 V("O princípio de Bentham considera apenas o prazer de quem age.",False,"Considera todas as partes interessadas.","c08","INTERPRETATION"),
 S("Uma objeção à soma agregada é que ela:",["pode aprovar grande perda para um se o ganho somado dos outros for maior","ignora o número de pessoas","proíbe qualquer sacrifício","só se aplica a quem promete"],"Problema da distribuição.","c13","CRITICAL_ANALYSIS")],mins=(60,75))
u2=unit(MOD,2,"Mill: qualidade, prova e justiça",2,
["Explicar a distinção de qualidade entre prazeres.","Reconstruir o argumento do cap. 4.","Relacionar justiça e utilidade."],
r"""
### Qualidade

Mill sustenta que prazeres diferem em **qualidade**; quem conhece ambos prefere o superior: «é melhor ser um ser humano insatisfeito do que um porco satisfeito».

### A «prova»

A única evidência de que algo é desejável é que as pessoas o desejam; a felicidade de cada um é um bem para ele, logo a felicidade geral é um bem para o agregado. Os críticos discutem a passagem de «desejado» a «desejável» e de cada um a todos.

### Justiça

No cap. 5, o sentimento de justiça se liga a **direitos**, cuja proteção é de utilidade especialmente grande.
""",
[("prazeres-superiores","Prazeres superiores","Prazeres preferidos por quem conhece ambos."),
 ("prova-mill","Argumento do desejável","Passagem do que se deseja ao que é bom.")],
"- Quem lê poesia e também joga com prazer, e prefere não abrir mão da primeira: esse é o juiz que Mill invoca.",
["Qualidade sem quantidade ainda é hedonismo?","A prova comete uma falácia?"],
["ref.mill.utilitarismo.2-4","ref.mill.utilitarismo.5"],["ref.bentham.principles.1-4"],"ref.sep.consequencialismo.sel",
[("Quem julga a qualidade dos prazeres?","Quem conhece ambos."),("Que liga justiça à utilidade?","A proteção de direitos.")],
"Leia os capítulos 2, 4 e 5.",
("LOGIC_EXERCISE","Reconstruir a prova","- Escreva o argumento do cap. 4 em premissas e aponte o passo contestado.",["c05","c13"]),
[S("Mill distingue prazeres superiores pela preferência:",["de quem tem experiência dos dois","da maioria, informada ou não","de quem legisla","do mais intenso"],"Cap. 2.","c08","INTERPRETATION"),
 S("A objeção clássica à passagem de «desejado» a «desejável» é que:",["ser desejado não mostra que algo mereça ser desejado","nada é desejado","desejável significa impossível","a frase é uma tautologia"],"Discussão do cap. 4.","c05","ARGUMENTATION"),
 V("Para Mill, a justiça não tem relação com a utilidade.",False,"O cap. 5 a explica por direitos de grande utilidade.","c08"),
 S("De «a felicidade de cada um é um bem para ele» não se segue sem premissa extra que:",["cada um deva buscar a felicidade de todos","cada um deseje algo","a felicidade exista","haja mais de uma pessoa"],"Passagem do bem próprio ao bem geral.","c13","CRITICAL_ANALYSIS")],mins=(180,75))
u3=unit(MOD,3,"Integridade: a crítica de Williams",2,
["Reconstruir os casos de George e Jim.","Explicar a objeção da integridade.","Responder em nome do consequencialista."],
r"""
### Dois casos

**George**, químico desempregado, recebe oferta num laboratório de armas químicas; se recusar, outro aceitará e trabalhará com mais zelo. **Jim** pode matar um prisioneiro para que os demais dezenove sejam poupados; se recusar, todos morrem.

### A objeção

Williams não diz simplesmente que Jim não deve atirar. Diz que o utilitarismo trata os **projetos e convicções** do agente como mais uma satisfação na soma e a responsabilidade negativa (pelo que se deixa de impedir) como igual à direta, atacando a **integridade**.

### Respostas

O consequencialista pode responder que o valor da integridade entra no cálculo, ou que preferir as próprias mãos limpas é egoísmo.
""",
[("integridade","Integridade","Relação do agente com os projetos e convicções que orientam a sua vida."),
 ("responsabilidade-negativa","Responsabilidade negativa","Responder pelo que se permite acontecer, além do que se faz.")],
"- Recusar um emprego por convicção sabendo que outro o aceitará: o caso pergunta o que essa recusa vale.",
["Permitir é o mesmo que fazer?","Mãos limpas são um valor moral?"],
["ref.williams.critique.integridade"],["ref.mill.utilitarismo.2-4"],"ref.sep.consequencialismo.sel",
[("Que alvo tem a objeção de Williams?","A integridade do agente."),("O que é responsabilidade negativa?","Pelo que se deixa de impedir.")],
"Leia as seções indicadas.",
("DEBATE","Debater o caso de Jim","- Apresente a resposta utilitarista, a objeção e a sua posição.",["c12","c08"]),
[S("Segundo Williams, o utilitarismo ameaça a integridade porque:",["trata os compromissos do agente como mais um item na soma","proíbe todo cálculo","exige agir sempre por dever","só considera o agente"],"A crítica é sobre a relação do agente com seus projetos.","c08","INTERPRETATION"),
 V("Williams conclui que é evidente que Jim nunca deve atirar.",False,"Ele até admite que talvez deva, mas nega que a resposta seja óbvia pelo cálculo.","c13","INTERPRETATION"),
 S("A responsabilidade negativa implica que:",["deixar de impedir um mal pode contar como fazê-lo, do ponto de vista do resultado","só atos positivos importam","ninguém responde por consequências","promessas são absolutas"],"É o passo que o caso de Jim explora.","c04"),
 D("TEXT_INTERPRETATION","Reconstrua a objeção da integridade, a melhor resposta consequencialista e avalie qual tem mais peso no caso de George.",
   ["Expõe o caso com exatidão.","Expõe a objeção sem reduzi-la a um veredito.","Dá resposta consequencialista forte.","Avalia com razões."],"rub.interpretacao",["c13","c12"],("INTELLECTUAL_PRODUCTION","CRITICAL_ANALYSIS"))])
module(3,"Consequencialismo","Bentham, Mill e a crítica da integridade.",[u1,u2,u3])
