from f11_common import *
MOD="f11.m04"
u1=unit(MOD,1,"Rawls: justiça como equidade",3,
["Descrever a posição original.","Enunciar os princípios.","Avaliar o raciocínio sob o véu."],
r"""
### Posição original

Em *Uma teoria da justiça* (1971), Rawls propõe escolher princípios atrás de um **véu de ignorância**, sem saber a própria posição, talentos ou concepção de bem.

### Os princípios

Primeiro, iguais **liberdades básicas**. Segundo, desigualdades só se ligadas a posições abertas a todos em **igualdade equitativa de oportunidades** e se beneficiarem os menos favorecidos (**princípio da diferença**). O primeiro tem prioridade.

### Debate

Comunitaristas, libertários e feministas criticam a ideia de um sujeito sem vínculos e o alcance do princípio da diferença.
""",
[("veu-ignorancia","Véu de ignorância","Desconhecimento da própria posição ao escolher princípios."),
 ("principio-diferenca","Princípio da diferença","Desigualdades justificam-se se beneficiam os menos favorecidos.")],
"- Se não sei se serei empregador ou empregado, que regras de trabalho eu escolheria?",
["Escolher sem saber quem sou é escolher justamente?","A aversão ao risco está pressuposta?"],
["ref.rawls.justice.3-11-17"],["ref.locke.governo.2-9"],"ref.sep.justica.sel",
[("Que é o véu?","Não saber a própria posição ao escolher."),("Princípio da diferença?","Desigualdades só em benefício dos piores situados.")],
"Leia os §§ 3, 11 a 17, 24 e 26 de Uma teoria da justiça.",
("LOGIC_EXERCISE","Reconstruir a escolha","- Formule o argumento pelo princípio da diferença e sua premissa sobre risco.",["c05","c08"]),
[S("O véu de ignorância serve para:",["impedir que interesses próprios moldem os princípios","esconder a lei dos cidadãos","manter a tradição intacta","dispensar qualquer deliberação"],"Sem saber a posição, não se pode favorecer a si mesmo.","c05","ARGUMENTATION"),
 S("O primeiro princípio trata de:",["liberdades básicas iguais","igualdade total de renda","mérito como critério único","herança de propriedades"],"Ele tem prioridade sobre o segundo.","c04","KNOWLEDGE"),
 S("O princípio da diferença admite desigualdades que:",["beneficiem os menos favorecidos","premiem os mais antigos","aumentem a soma total apenas","agradem à maioria"],"A referência são os piores situados.","c04","INTERPRETATION"),
 V("No segundo princípio de Rawls, a abertura das posições exige mais que a ausência de barreiras legais.",True,"Exige igualdade equitativa de oportunidades.","c04","KNOWLEDGE"),
 S("Uma crítica comunitarista diz que o sujeito do véu:",["é abstraído de vínculos que o constituem","conhece demais sua posição","é incapaz de escolher","ignora toda lógica"],"Os fins são parte de quem escolhe.","c13","CRITICAL_ANALYSIS"),
 D("ARGUMENT_CONSTRUCTION","O véu de ignorância é um bom teste de justiça? Argumente.",["Descrição.","Tese.","Objeção."],"rub.argumento",["c08","c12"])])
u2=unit(MOD,2,"Nozick: titularidade e Estado mínimo",3,
["Expor os princípios de titularidade.","Reconstruir o argumento de Wilt Chamberlain.","Comparar com Rawls."],
r"""
### Titularidade

No capítulo 7 de *Anarquia, Estado e utopia*, a distribuição é justa se surge de **aquisição justa** e **transferência voluntária**, com correção de injustiças passadas. Não há padrão final a manter. Para Nozick, só se justifica um Estado limitado à proteção contra força, roubo e fraude e à garantia dos contratos.

### O exemplo

Muitos pagam, por vontade própria, a um jogador famoso um valor extra. Se a distribuição anterior era justa, a resultante também parece ser; preservar um padrão exigiria intervir continuamente nas trocas.

### Objeções

A teoria supõe uma justiça de aquisição difícil de estabelecer em histórias marcadas por violência; e a voluntariedade pode ser afetada pela necessidade.
""",
[("titularidade","Titularidade","Direito a bens obtidos por processos justos."),
 ("padronizada","Teoria padronizada","Distribuição que segue uma fórmula a preservar.")],
"- Um grupo doa a um artista; o artista fica rico sem que ninguém tenha sido coagido.",
["A justiça depende do processo ou do resultado?","Que corrigir de injustiças antigas?"],
["ref.nozick.anarchy.7"],["ref.rawls.justice.3-11-17","ref.nozick.anarchy.3"],"ref.sep.justica.sel",
[("Dois princípios?","Aquisição justa e transferência voluntária."),("O exemplo mostra o quê?","Padrões são rompidos por trocas livres.")],
"Leia a primeira seção do capítulo 7.",
("COMPARISON","Comparar Rawls e Nozick","- Aplique as duas teorias ao mesmo caso.",["c07","c13"]),
[S("Para Nozick, uma distribuição é justa se:",["resulta de aquisição e transferência justas","segue a maior igualdade possível","segue o mérito moral de cada um","atende à maioria dos votos"],"Importa a história, não um padrão final.","c04","KNOWLEDGE"),
 S("O exemplo do jogador pretende mostrar que:",["manter um padrão exige interferir nas trocas","todo esporte é injusto","ninguém deve pagar a outros","as trocas voluntárias são impossíveis"],"A liberdade perturba padrões.","c05","ARGUMENTATION"),
 S("Nozick é associado ao:",["Estado mínimo","Estado de bem-estar amplo","anarquismo sem lei","socialismo de planejamento"],"Ele defende funções limitadas de proteção.","c02","KNOWLEDGE"),
 V("Na teoria de Nozick, a retificação de injustiças passadas pode exigir transferências que os atuais detentores não fariam por vontade própria.",True,"A titularidade depende de uma história justa; o princípio de retificação corrige as violações.","c04","INTERPRETATION"),
 S("Uma objeção séria é que a necessidade pode:",["afetar a voluntariedade das trocas","tornar toda troca impossível","provar a igualdade total","eliminar a propriedade"],"Consentir sob pressão é questionável.","c13","CRITICAL_ANALYSIS"),
 D("AUTHOR_COMPARISON","Compare Rawls e Nozick sobre a redistribuição e diga qual premissa os separa.",["Posições.","Premissa.","Juízo."],"rub.comparacao",["c07","c08"])])
u3=unit(MOD,3,"Habermas: democracia deliberativa",3,
["Apresentar a deliberação como fonte de legitimidade.","Distinguir esfera pública e sistema político.","Avaliar críticas."],
r"""
### A tese

Em *Direito e democracia* (1992), Habermas liga a legitimidade das normas a procedimentos de **discussão** em que os afetados podem participar. Não basta a soma de preferências: as razões devem poder ser apresentadas e contestadas.

### Esfera pública

A opinião se forma em uma **esfera pública** informal que influencia os órgãos com poder de decidir.

### Críticas

Desigualdades de voz e conflitos profundos podem tornar o ideal distante; críticas agonísticas (como a de Chantal Mouffe) sustentam que o conflito não se dissolve em consenso.
""",
[("deliberacao","Deliberação","Troca de razões entre afetados."),
 ("esfera-publica","Esfera pública","Rede de comunicação onde se forma opinião.")],
"- Um orçamento participativo ouve propostas e razões antes de votar.",
["Consenso é meta realista?","Quem fica fora da conversa?"],
["ref.habermas.facticity.7"],["ref.rawls.justice.3-11-17"],"ref.sep.democracia.sel",
[("Onde vem a legitimidade?","De discussão entre afetados."),("Crítica agonística?","O conflito não se dissolve em consenso.")],
"Leia os capítulos 7 e 8 de Direito e democracia.",
("DEBATE","Simular uma deliberação","- Escreva as razões de três posições e diga o que a deliberação mudaria.",["c13","c12"]),
[S("A legitimidade, para Habermas, liga-se a:",["discussão entre afetados","herança dinástica","contagem de força militar","decisão de um especialista"],"Razões precisam poder ser apresentadas.","c04","INTERPRETATION"),
 S("A esfera pública é o lugar onde:",["a opinião se forma e influencia decisões","o governo decide em segredo","só o mercado funciona","não há comunicação"],"Ela é informal e pressiona o sistema político.","c04","KNOWLEDGE"),
 S("A crítica agonística sustenta que:",["o conflito não se dissolve em consenso","a discussão é sempre inútil","só há política sem desacordo","a razão não existe"],"O desacordo seria constitutivo.","c13","CRITICAL_ANALYSIS"),
 V("Para Habermas, basta somar preferências sem discuti-las para haver legitimidade.",False,"A troca de razões é central.","c05","ARGUMENTATION"),
 S("Uma dificuldade prática é:",["a desigualdade de voz entre participantes","a inexistência de eleições","a proibição de argumentar","o excesso de consenso garantido"],"O ideal supõe condições que raramente há.","c13","CRITICAL_ANALYSIS"),
 D("ARGUMENT_CONSTRUCTION","A deliberação melhora decisões? Argumente e considere a objeção agonística.",["Tese.","Argumento.","Objeção."],"rub.argumento",["c08","c12"])])
u4=unit(MOD,4,"Arendt: o direito a ter direitos",3,
["Explicar o problema dos apátridas.","Apresentar a crítica aos direitos humanos abstratos.","Escrever um ensaio."],
r"""
### O problema

No capítulo 9 da segunda parte de *Origens do totalitarismo* (1951), Arendt observa que os **apátridas**, sem comunidade política que os reconhecesse, descobriram que os direitos humanos «inalienáveis» ficavam sem quem os garantisse.

### A fórmula

O que lhes faltava primeiro era o **direito a ter direitos**: pertencer a uma comunidade organizada.

### Debate

Alguns leem a tese como defesa do Estado-nação; outros, como exigência de instituições para além dele.
""",
[("apatrida","Apátrida","Sem nacionalidade reconhecida."),
 ("direito-direitos","Direito a ter direitos","Pertencer a uma comunidade que reconheça direitos.")],
"- Um refugiado sem papéis pode ser protegido no discurso e excluído na prática.",
["Direitos sem instituições existem?","O que substituiria o Estado?"],
["ref.arendt.totalitarianism.9"],["ref.hobbes.leviathan.13-17"],"ref.sep.direitos.sel",
[("O que falta ao apátrida?","O direito a ter direitos."),("Crítica de Arendt?","Direitos abstratos sem garantidor.")],
"Leia o capítulo 9 da parte II.",
("ESSAY","Ensaio sobre direitos e pertença","- Escreva um ensaio de 700 a 1.000 palavras sobre o que garante um direito.\n- Inclua uma objeção forte.",["c14","c12"]),
[S("Arendt chama atenção para:",["os apátridas sem quem garantisse seus direitos","a ausência de qualquer lei no mundo","a perfeição dos direitos universais","o fim das nações por decreto"],"Sem comunidade, a proclamação não bastava.","c04","INTERPRETATION"),
 S("O «direito a ter direitos» é:",["pertencer a uma comunidade política","ter muito dinheiro","votar em qualquer país","não obedecer a leis"],"É condição dos demais direitos.","c04","KNOWLEDGE"),
 S("Um debate sobre a tese é se ela:",["defende o Estado-nação ou pede algo além dele","trata de matemática","nega a existência de pessoas","dispensa instituições"],"Há leituras divergentes.","c13","CRITICAL_ANALYSIS"),
 V("Para Arendt, proclamar direitos universais basta para protegê-los.",False,"Faltava quem os garantisse.","c05","ARGUMENTATION"),
 S("A situação dos apátridas revela, para Arendt, que:",["os direitos ditos inalienáveis dependiam de pertencer a um corpo político","os direitos naturais bastam quando há declaração solene","a perda da nacionalidade atinge bens, mas não a proteção legal","só quem comete crimes fica sem proteção de direitos"],"Sem comunidade política, os direitos ficavam sem garantidor.","c04","INTERPRETATION"),
 D("ESSAY","Ensaio: o que torna um direito efetivo? Defenda uma tese, considere a melhor objeção e responda.",["Tese.","Arendt fiel.","Objeção.","Resposta."],"rub.ensaio-geral",["c14","c12"])],mins=(120,150))
module(4,"Democracia, direitos e justiça distributiva","Rawls, Nozick, Habermas e Arendt.",[u1,u2,u3,u4])
