from f10_common import *
MOD="f10.m06"
u1=unit(MOD,1,"Fome e obrigação: Singer",3,
["Reconstruir o argumento.","Examinar a premissa de prevenção.","Avaliar a objeção da exigência excessiva."],
r"""
### O argumento

(1) Sofrimento e morte por falta de comida, abrigo e cuidados são maus. (2) Se podemos impedir algo mau sem sacrificar nada de importância moral comparável, devemos fazê-lo. (3) Podemos impedir parte desse mal sem sacrificar nada de importância moral comparável. Logo, devemos impedi-lo, o que exige ajudar muito mais do que costumamos.

### O lago

Quem vê uma criança se afogando num lago raso deve entrar, mesmo sujando a roupa. A **distância** e o número de outros que poderiam ajudar não mudam, para Singer, o dever.

### Objeção

Levado a sério, o princípio exige quase tudo. Há quem rejeite a premissa e quem aceite a exigência.
""",
[("principio-prevencao","Princípio de prevenção","Impedir o mal quando o custo não é comparável."),
 ("exigencia-excessiva","Exigência excessiva","Objeção de que a teoria pede sacrifícios demais.")],
"- Doar a quantia de um lazer supérfluo para tratar uma doença grave em outro país.",
["A distância é moralmente irrelevante?","Há deveres especiais com os próximos?"],
["ref.singer.famine.integral"],["ref.mill.utilitarismo.2-4","ref.mozi.14-16"],"ref.sep.consequencialismo.sel",
[("Qual o princípio de prevenção?","Impedir o mal sem sacrifício comparável."),("O que o caso do lago mostra?","Que o dever não depende de ser cômodo.")],
"Leia o artigo.",
("LOGIC_EXERCISE","Avaliar o argumento","- Verifique a validade e discuta a premissa 2 em versão forte e fraca.",["c05","c12"]),
[S("A premissa decisiva de Singer é que:",["devemos impedir o mal se o custo não for moralmente comparável","só devemos ajudar quem está perto","ajudar é sempre facultativo","o mal não pode ser impedido"],"Formulação central.","c05","ARGUMENTATION"),
 S("A existência de outros que poderiam ajudar e não ajudam, para Singer:",["não diminui o meu dever","o elimina","o transfere ao governo apenas","o torna ilegítimo"],"Artigo.","c08","INTERPRETATION"),
 V("A objeção da exigência excessiva prova que o argumento é inválido.",False,"Ela atinge a plausibilidade de uma premissa, não a validade.","c05","CRITICAL_ANALYSIS"),
 S("Quem defende deveres especiais com os próximos precisa:",["explicar por que a proximidade pesa sem tornar os distantes irrelevantes","negar que os distantes sofrem","aceitar a soma sem limites","abandonar a ética"],"Ônus do argumento.","c12","CRITICAL_ANALYSIS")])
u2=unit(MOD,2,"Um caso disputado: Thomson sobre o aborto",3,
["Reconstruir o argumento do violinista.","Identificar o que ele concede e o que contesta.","Avaliar sem confundir conclusão e argumento."],
r"""
### Estratégia

Thomson **concede**, para argumentar, que o feto é uma pessoa, e pergunta se daí segue que o aborto é sempre errado.

### O violinista

Alguém é sequestrado e acorda ligado a um violinista doente que só viverá se ficar conectado por nove meses. Há direito à vida; há dever de ceder o corpo? Para ela, o direito à vida **não** inclui o direito de usar o que é de outro.

### Uma posição contrária

Don Marquis (1989) argumenta, sem partir do conceito de pessoa, que matar é errado sobretudo por privar a vítima de um **futuro de valor**, e que isso vale para a maioria dos fetos. Críticos discutem a premissa; discute-se também se o argumento responde à questão, posta por Thomson, do uso do corpo de outrem.

### Limites

O caso se ajusta melhor à concepção não consentida; a autora admite que nem todo aborto seria permissível. O tema é controverso; aqui se avaliam **argumentos**, sem exigir adesão a nenhuma posição.
""",
[("direito-vida","Direito à vida","O que ele garante, e o que não garante, é o ponto em disputa."),
 ("concessao-argumentativa","Concessão argumentativa","Aceitar uma premissa do adversário para testar a inferência.")],
"- Aceitar provisoriamente «o outro tem razão neste ponto» para ver se a conclusão dele realmente segue.",
["A analogia vale fora do caso não consentido?","Matar e deixar de sustentar são o mesmo?"],
["ref.thomson.abortion.integral","ref.marquis.abortion.integral"],["ref.ross.right.2"],None,
[("O que Thomson concede?","Que o feto é pessoa, para argumentar."),("O que contesta?","Que o direito à vida baste para proibir.")],
"Leia os artigos de Thomson e de Marquis.",
("LOGIC_EXERCISE","Avaliar a analogia","- Liste semelhanças e diferenças relevantes entre o caso do violinista e os casos que se pretende iluminar.",["c05","c12"]),
[S("Thomson começa concedendo que:",["o feto é uma pessoa","o aborto é sempre permitido","não há direito à vida","o violinista não é pessoa"],"Para testar a inferência.","c08","INTERPRETATION"),
 S("O caso do violinista pretende mostrar que o direito à vida:",["não inclui, por si, o direito de usar o corpo de outrem","não existe","só vale para músicos","depende de talento"],"Argumento central.","c05","ARGUMENTATION"),
 V("A autora sustenta que todo aborto, em qualquer circunstância, é permissível.",False,"Ela admite casos em que não seria.","c13","INTERPRETATION"),
 S("Criticar a analogia corretamente é:",["apontar uma diferença relevante entre os casos e mostrar por que muda a conclusão","dizer que o caso é imaginário, e basta","rejeitar a conclusão sem exame","atacar a autora"],"Avaliação de argumento por analogia.","c12","CRITICAL_ANALYSIS")],mins=(150,75))
u3=unit(MOD,3,"Responsabilidade pelo futuro: Jonas",3,
["Explicar a mudança no alcance do agir.","Enunciar o novo imperativo.","Comparar com éticas do presente."],
r"""
### Um agir novo

Jonas argumenta que a técnica moderna dá às ações um alcance no tempo e no espaço que as éticas tradicionais, voltadas ao próximo e ao presente, não previram. A natureza passa a ser objeto de responsabilidade.

### O imperativo

Age de modo que os efeitos de tua ação sejam compatíveis com a permanência de uma vida autenticamente humana sobre a Terra.

### Prudência

Diante de riscos irreversíveis, recomenda dar **primazia ao mau prognóstico**. Discute-se quanto isso paralisa.
""",
[("imperativo-responsabilidade","Imperativo da responsabilidade","Preservar as condições de uma vida humana futura."),
 ("primazia-mau-prognostico","Primazia do mau prognóstico","Em riscos irreversíveis, pesar mais o cenário ruim.")],
"- Liberar uma tecnologia cujo dano só aparece em décadas: quem responde a quem ainda não nasceu?",
["Que deveres há com quem não existe?","A precaução impede agir?"],
["ref.jonas.responsabilidade.1-2"],["ref.kant.fundamentacao.2-universal"],None,
[("Por que uma ética nova?","O alcance da técnica."),("O que o imperativo protege?","A permanência da vida humana.")],
"Leia os capítulos indicados.",
("COMPARISON","Comparar os imperativos","- Compare o imperativo de Jonas com a lei universal de Kant.",["c07","c08"]),
[S("Para Jonas, as éticas tradicionais são insuficientes porque:",["não previram ações de alcance distante e irreversível","negavam qualquer dever","eram todas utilitaristas","não tratavam do próximo"],"Caps. 1–2.","c08","INTERPRETATION"),
 S("A primazia do mau prognóstico aplica-se sobretudo a:",["riscos graves e irreversíveis","qualquer escolha trivial","questões já resolvidas","problemas de lógica"],"Regra de prudência.","c04"),
 V("O imperativo de Jonas diz respeito só aos contemporâneos.",False,"Visa a permanência futura.","c08"),
 S("Uma objeção à primazia do mau prognóstico é que:",["sem limites, ela pode vetar quase toda inovação","é indiferente ao futuro","recusa a prudência","só vale para o passado"],"Problema da paralisia.","c13","CRITICAL_ANALYSIS")],mins=(180,75))
u4=unit(MOD,4,"Ensaio: ética e sociedade contemporânea",3,
["Formular uma tese sobre um problema atual.","Usar ao menos duas teorias com fidelidade.","Responder a uma objeção forte."],
r"""
### O ensaio

Escolha um problema de ética da sociedade contemporânea (por exemplo, pobreza, ambiente, tecnologia, cuidado de dependentes). Escreva de 1.000 a 1.500 palavras.

### Requisitos

Tese própria; descrição justa do problema; ao menos duas teorias estudadas; uma objeção forte e resposta. **Qualquer posição** é aceita: avaliam-se razões.

### Revisão

Antes de entregar, confira se cada premissa está à vista e se o adversário reconheceria sua posição no que você escreveu.
""",
[("etica-aplicada","Ética aplicada","Uso de teorias e argumentos em problemas práticos."),
 ("caridade","Princípio de caridade","Reconstruir a posição contrária na sua forma mais forte.")],
"- Tese fraca: «a tecnologia é complicada». Tese examinável: «quem lança um sistema deve responder por danos previsíveis, mesmo sem intenção».",
["A sua tese sobrevive à melhor objeção?","Que fato empírico mudaria sua conclusão?"],
["ref.singer.famine.integral","ref.jonas.responsabilidade.1-2"],["ref.thomson.abortion.integral","ref.marquis.abortion.integral","ref.ramose.ubuntu.ubuntu"],None,
[("O que é o princípio de caridade?","Reconstruir o adversário na melhor forma."),("O que se avalia no ensaio?","Razões, não a posição.")],
"Releia as fontes pertinentes ao seu problema.",
("ESSAY","Ensaio: ética e sociedade contemporânea","- Escreva o ensaio de 1.000 a 1.500 palavras com tese, duas teorias, objeção e resposta.",["c12","c08","c13"]),
[S("No ensaio, a posição escolhida é avaliada:",["pela qualidade das razões","pela concordância com o corretor","pela popularidade","pelo tamanho"],"Regra de neutralidade.","c12"),
 S("Aplicar o princípio de caridade é:",["reconstruir a objeção na forma mais forte","aceitar toda objeção","omitir a objeção","ridicularizar o adversário"],"Método.","c13","CRITICAL_ANALYSIS"),
 V("Uma tese examinável deve permitir que se indiquem razões contra ela.",True,"Do contrário não há debate.","c12","ARGUMENTATION"),
 D("ESSAY","Ética e sociedade contemporânea: envie, revisado, o ensaio redigido na atividade (1.000 a 1.500 palavras); não se trata de um segundo texto.",
   ["Tese clara.","Duas teorias usadas com fidelidade.","Objeção forte respondida.","Argumentação organizada."],"rub.ensaio-geral",["c12","c08","c13"],("INTELLECTUAL_PRODUCTION",))],mins=(150,240))
module(6,"Ética aplicada e ensaio","Fome, aborto, futuro e o ensaio.",[u1,u2,u3,u4])
