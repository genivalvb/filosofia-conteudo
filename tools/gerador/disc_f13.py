import helpers  # F13 aprovada pela banca (R1 e R2, 2026-12-22)
from helpers import *
from helpers import dump, ROOT
import lotdisc, json
K,I,A_,C,P="KNOWLEDGE","INTERPRETATION","ARGUMENTATION","CRITICAL_ANALYSIS","INTELLECTUAL_PRODUCTION"
meta={"id":"disc.f13","code":"F13","axisId":"axis.iv","title":"Filosofia da Ciência",
 "syllabus":"Indução; demarcação; paradigmas e programas de pesquisa; epistemologia histórica; explicação, leis e causalidade; realismo; valores e ciência; método fora da Europa.",
 "generalObjectives":["Compreender os problemas centrais da filosofia da ciência.","Interpretar textos sobre método, explicação e realismo.","Avaliar argumentos sobre a confiabilidade da ciência."],
 "specificObjectives":["Formular o problema da indução e suas respostas.","Comparar falseabilidade, paradigmas e programas de pesquisa.","Analisar explicação, leis e causa.","Discutir realismo, valores e tradições científicas."],
 "competencyIds":["comp.c03","comp.c04","comp.c09","comp.c10"],"levelRange":[2,3],"estimatedHours":110,
 "traditions":["Empirismo","Racionalismo crítico","Epistemologia histórica francesa","Analítica","Ciência árabe-islâmica"],
 "approvalCriteria":"Domínio (MASTERED) de todas as unidades conforme ASSESSMENT_FRAMEWORK §6.2, aprovação nos ensaios (f13.m05.u02 e f13.m06.u03: nível mínimo 2 em cada critério e média mínima 2,5 na rubrica de ensaio, por autoavaliação, ADR-021) e na avaliação final: mínimo de 70% nas questões objetivas e, nas discursivas, nível mínimo 2 em cada critério e média mínima 2,5.",
 "sequence":13}
F=[("O dilema de Hume sobre a indução conclui que o raciocínio provável:",["pressupõe a regularidade que deveria justificar","é demonstrativo para qualquer fato","dispensa toda experiência","só vale em matemática"],"Circularidade.","c09",A_),
("Reichenbach defende a indução dizendo que:",["se algum método encontra a frequência limite, ela também encontra","a natureza é certamente uniforme","ela é uma verdade lógica","ela não precisa de razão alguma"],"Aposta condicional.","c09",A_),
("Uma teoria passou por vários testes que poderiam tê-la contrariado. Para Popper, o que se pode dizer dela é que:",["sobreviveu até agora a testes severos, sem ficar provada","foi provada verdadeira pelos testes","não pode mais ser contrariada","é útil, mas certamente falsa"],"Corroborar não é provar.","c04",K),
("Uma lei sobre todos os metais foi apoiada por muitas amostras, sem que se possa examiná-las todas. Na proposta de Carnap, o que as observações lhe dão é:",["confirmação em graus, sem verificação conclusiva","demonstração lógica de que ela é verdadeira","nenhum apoio enquanto houver casos não vistos","a autoridade de quem fez as medições"],"1936–1937.","c04",K),
("Em Kuhn, a ciência normal:",["trabalha dentro de um paradigma partilhado","busca refutar o paradigma a cada passo","não tem problemas definidos","é anterior a qualquer teoria"],"Resolução de enigmas.","c04",K),
("Um programa de pesquisa degenerativo é o que:",["apenas acomoda resultados já conhecidos","prevê fatos novos confirmados","não tem núcleo duro","abandona qualquer hipótese"],"Lakatos.","c04",I),
("O obstáculo epistemológico, em Bachelard:",["é interno ao ato de conhecer","é a falta de verbas","é um erro de impressão","é externo à mente"],"Imagem e experiência primeira.","c04",I),
("O modelo de Hempel e Oppenheim explica um fato:",["deduzindo-o de leis e condições","contando uma história","consultando a opinião","medindo correlações apenas"],"DN.","c04",K),
("O predicado «verdul» mostra que:",["a forma lógica das hipóteses não basta para decidir qual delas a evidência confirma","nenhuma cor observada corresponde a uma propriedade real das coisas","a indução se reduz, no fim das contas, a uma forma de dedução válida","a passagem do tempo torna falsa toda generalização já confirmada"],"Goodman.","c10",C),
("A abordagem intervencionista separa causa de correlação porque:",["pergunta o que mudaria sob uma intervenção adequada","conta apenas a ordem temporal","rejeita experimentos","usa só a lógica"],"Woodward.","c04",A_),
("A adequação empírica, em van Fraassen, é:",["verdade quanto ao observável","verdade sobre tudo","mera utilidade social","certeza matemática"],"Empirismo construtivo.","c04",K),
("A indução pessimista de Laudan usa a história para:",["contestar a passagem do êxito à verdade","provar o realismo","negar que houve teorias bem-sucedidas","defender a lógica indutiva"],"1981.","c10",C),
("Para Hacking, há razão para crer em entidades quando:",["as manipulamos para produzir efeitos","são postuladas por teorias elegantes","alguém as nomeia","nunca são testadas"],"Realismo experimental.","c04",I),
("Para Longino, a objetividade depende de:",["crítica pública na comunidade","isolamento do pesquisador","ausência de pressupostos","voto da maioria"],"Cap. 4.","c04",I),
("Ibn al-Haytham recomenda que o investigador:",["critique os antigos e a si mesmo","siga a autoridade sem exame","abandone a observação","evite escrever"],"Dúvidas sobre Ptolomeu.","c04",I),
("Um bom exame da pergunta de Needham começa por:",["identificar o pressuposto de um percurso único","aceitar sem discussão que a China falhou","ignorar toda história","rejeitar o uso de fontes"],"Enquadramento.","c10",C),
("Um astrônomo observa uma órbita diferente da prevista e suspeita do telescópio antes de abandonar a teoria. Isso ilustra que uma observação contrária:",["atinge um conjunto de hipóteses, incluindo os instrumentos","refuta sempre uma frase isolada","é impossível quando há instrumentos","prova a teoria que previu a órbita"],"Holismo do teste.","c10",C),
("Comparando Popper e Kuhn, uma anomalia:",["pode refutar no primeiro, se for um efeito reprodutível, e no segundo é normalmente tratada como enigma ou adiada","é irrelevante para a avaliação das teorias nos dois autores, que só olham êxitos","é sempre ignorada em Popper e decisiva de imediato no quadro descrito por Kuhn","não chega a existir em Kuhn, pois o paradigma antecipa todos os resultados"],"Para Popper, um enunciado isolado não basta; para Kuhn, uma anomalia só leva à crise em certas condições.","c09",C),
("Um aluno afirma: «sem certeza, a ciência não merece confiança». A melhor resposta é que:",["razoabilidade pode vir de testes e crítica, sem certeza","a certeza é obtida por indução","toda crença vale o mesmo","só a autoridade dá confiança"],"Falibilismo.","c09",A_),
("Distinguir valores constitutivos e contextuais serve para:",["examinar como valores afetam a pesquisa","eliminar todo valor","substituir experimentos","reduzir ciência a moral"],"Longino.","c10",C)]
DISC=[("ARGUMENT_CONSTRUCTION","Escolha um problema da filosofia da ciência. Defenda uma tese, apresente a melhor objeção e responda, usando ao menos dois autores.",["Problema definido.","Tese.","Argumento com dois autores.","Objeção em termos justos.","Resposta."],"rub.argumento","Avalia-se o raciocínio, não a posição.",["c09","c10"],(P,)),
("AUTHOR_COMPARISON","Compare dois autores sobre o que torna uma crença científica confiável, com critério e limites declarados.",["Pergunta comum.","Fidelidade a cada autor, com localizador.","Critério.","Limite da comparação."],"rub.comparacao","Avalia-se o raciocínio, não a posição.",["c09","c10"],(P,))]
lotdisc.run(helpers,"f13",6,meta,F,DISC)
p=ROOT+'/curation.json'; c=json.load(open(p))
c["femaleAuthoredBooks"]=sorted(set(c["femaleAuthoredBooks"]+["book.longino.social"]))
c["notes"]+=" Em F13, conta para D-8 a obra de Longino."
dump('curation.json',c)
