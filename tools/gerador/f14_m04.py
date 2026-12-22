from f14_common import *
MOD="f14.m04"
u1=unit(MOD,1,"Regras de uma boa disputa",3,
["Distinguir disputa que busca a verdade da que busca vencer.","Expor regras de discussão.","Aplicar num debate escrito."],
r"""
### Três tipos

A tradição do Nyāya distingue a discussão que busca a verdade (**vāda**), a que busca vencer defendendo uma tese (**jalpa**) e a que apenas ataca sem defender nada (**vitaṇḍā**).

### Aristóteles

Nos *Tópicos*, a dialética argumenta a partir de opiniões aceitas; serve ao exercício, à conversa e ao exame filosófico.

### Regras mínimas (formulação didática contemporânea, não extraída do Nyāya nem dos *Tópicos*)

Dizer a tese; aceitar o ônus da prova do que se afirma; responder ao que foi dito; poder conceder.
""",
[("vada-jalpa-vitanda","Vāda, jalpa e vitaṇḍā","Discussão pela verdade, para vencer e de mero ataque."),
 ("onus-da-prova","Ônus da prova","Obrigação de dar razões por quem afirma.")],
"- Quem só aponta defeitos sem nunca dizer o que defende pratica algo próximo da vitaṇḍā.",
["Uma disputa para vencer pode ensinar algo?","Quem tem o ônus da prova quando ambos afirmam?"],
["ref.nyaya.sutra.1-2","ref.aristoteles.topicos.1-1"],["ref.aristoteles.topicos.8-5"],None,
[("Quais os três tipos?","Vāda, jalpa, vitaṇḍā."),("Quem tem o ônus?","Quem afirma.")],
"Leia os sūtras indicados e os capítulos do livro I dos Tópicos.",
("COMPARISON","Comparar duas teorias da disputa","- Compare finalidades e regras no Nyāya e nos Tópicos, dizendo o limite da comparação.",["c07","c02"]),
[S("Na distinção do Nyāya, a discussão sem tese própria, só de ataque, é:",["vitaṇḍā","vāda","jalpa","pramāṇa"],"Ataca sem defender posição.","c06","KNOWLEDGE"),
 S("Para os *Tópicos*, o raciocínio dialético parte de:",["opiniões aceitas","axiomas demonstrados","sensações privadas","ordens"],"É o que o distingue da demonstração.","c03","INTERPRETATION"),
 V("Numa discussão que busca a verdade, conceder um ponto é sinal de fracasso.",False,"Poder conceder é parte da busca.","c13"),
 S("Quando alguém diz «prove que não é assim» sem ter dado razão alguma para afirmar, comete o erro de:",["inverter o ônus da prova","equívoco de termos","ignorar a taxa de base","falsa analogia"],"Quem afirma é que deve razões.","c06","ARGUMENTATION")])
u2=unit(MOD,2,"Defender e atacar a própria posição",3,
["Formular a melhor objeção à própria tese.","Revisar a tese à luz dela.","Registrar o que mudou."],
r"""
### Exercício

Escolha uma tese em que acredite com alguma firmeza. Escreva a melhor defesa; depois, como se fosse o melhor adversário, a melhor objeção; por fim, decida: manter, restringir ou abandonar.

### Por que

Mill diz que quem conhece só o seu lado conhece pouco dele. Aristóteles recomenda exercitar os dois lados de uma questão.

### Honestidade

Uma objeção fabricada para cair facilmente não testa nada.
""",
[("advogado-do-adversario","Defesa do adversário","Argumentar o lado contrário na sua forma mais forte."),
 ("revisao-de-tese","Revisão de tese","Manter, restringir ou abandonar à luz de razões.")],
"- «Toda mentira é errada» pode virar «mentir para obter vantagem é errado» depois da objeção do caso-limite.",
["O que faria você mudar de ideia?","Restringir uma tese é perder?"],
["ref.mill.liberty.2","ref.aristoteles.topicos.8-5"],["ref.clifford.ethics.1"],None,
[("Quais os três desfechos?","Manter, restringir, abandonar."),("Que objeção não serve?","A feita para cair.")],
"Releia o trecho de Mill sobre conhecer o lado contrário e os capítulos do livro VIII.",
("DEBATE","Debate em duas vozes","- Escreva defesa, objeção e decisão, em três blocos.",["c13","c15"]),
[S("Uma boa objeção à própria tese é a que:",["um adversário informado reconheceria como sua","se refuta sozinha","ataca a pessoa","repete a tese"],"Só a versão forte testa a tese.","c13"),
 S("Restringir uma tese após uma objeção é:",["um resultado legítimo da discussão","uma derrota sem valor","uma falácia","proibido"],"A tese fica mais defensável.","c15"),
 V("Escrever o lado contrário obriga a abandonar a própria posição.",False,"Pode-se mantê-la com razões melhores.","c15"),
 D("ARGUMENT_CONSTRUCTION","Apresente tese, melhor defesa, melhor objeção e decisão (manter, restringir ou abandonar), justificando.",
   ["Tese precisa.","Defesa com premissas claras.","Objeção forte.","Decisão justificada."],"rub.argumento",["c11","c13","c15"])])
u3=unit(MOD,3,"Formular teses e hipóteses",3,
["Distinguir tema, pergunta e tese.","Formular teses examináveis.","Antecipar o que as refutaria."],
r"""
### Do tema à tese

**Tema**: «liberdade». **Pergunta**: «a responsabilidade exige poder agir de outro modo?». **Tese**: uma resposta afirmável e contestável.

### Examinável

Uma tese diz algo que poderia ser negado com razões. Palavras como «tudo», «sempre», «importante» pedem atenção.

### Hipótese

Uma hipótese de trabalho diz o que se espera encontrar e o que a faria abandonar.
""",
[("tese","Tese","Resposta afirmável e contestável a uma pergunta."),
 ("hipotese-de-trabalho","Hipótese de trabalho","Resposta provisória com condições de abandono.")],
"- «A tecnologia é complexa» (tema disfarçado) contra «decisões automáticas sem explicação não devem negar um direito».",
["Sua tese poderia ser falsa?","Uma pergunta mal feita tem tese boa?"],
["ref.popper.conjectures.1"],["ref.aristoteles.topicos.1-1"],None,
[("Que diferencia tese de tema?","A tese pode ser negada com razões."),("Que é hipótese de trabalho?","Provisória, com condições de abandono.")],
"Releia o trecho de Popper sobre conjecturas.",
("SUMMARY","Afinar três teses","- Transforme três temas em perguntas e teses, indicando o que as refutaria.",["c11","c15"]),
[S("Qual é uma tese examinável?",["A promessa feita sob ameaça não obriga","A ética","Sobre promessas","Promessas são um assunto interessante"],"Pode ser negada com razões.","c11"),
 S("Uma hipótese de trabalho deve indicar:",["o que levaria a abandoná-la","apenas o título","a nota esperada","nada além do tema"],"Sem isso não há teste.","c11"),
 V("Quanto mais uma tese proíbe, mais há o que examinar nela.",True,"Ela se expõe a mais possíveis contraexemplos.","c11"),
 S("«Tudo é relativo» como tese enfrenta:",["a pergunta se a própria afirmação é relativa","nenhuma objeção possível","falta de palavras","o problema da taxa de base"],"A autoaplicação é um teste clássico.","c06","ARGUMENTATION")])
module(4,"Sala de debates","Regras de disputa, defesa e ataque da própria posição e formulação de teses.",[u1,u2,u3])
