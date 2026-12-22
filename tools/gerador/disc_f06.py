import helpers  # F06 aprovada pela banca (R1 e R2, 2026-12-22)
from helpers import *
from helpers import dump, ROOT
import lotdisc, json
K,I,A_,C,P="KNOWLEDGE","INTERPRETATION","ARGUMENTATION","CRITICAL_ANALYSIS","INTELLECTUAL_PRODUCTION"
meta={"id":"disc.f06","code":"F06","axisId":"axis.ii","title":"Existencialismo",
 "syllabus":"Kierkegaard; Heidegger; Sartre; Beauvoir; Camus; Fanon; Nishitani: existência, liberdade, angústia, absurdo e sentido.",
 "generalObjectives":["Compreender os problemas da filosofia da existência.","Interpretar textos sobre liberdade e sentido.","Avaliar posições com argumentos."],
 "specificObjectives":["Explicar angústia, escolha e fé em Kierkegaard.","Analisar o ser-no-mundo e o ser-para-a-morte.","Distinguir má-fé, situação e opressão.","Comparar respostas ao absurdo e à perda de sentido."],
 "competencyIds":["comp.c03","comp.c04","comp.c07","comp.c08","comp.c12"],"levelRange":[2,3],"estimatedHours":90,
 "traditions":["Existencialismo","Fenomenologia","Filosofia do absurdo","Pensamento anticolonial","Escola de Kyoto"],
 "approvalCriteria":"Domínio (MASTERED) de todas as unidades conforme ASSESSMENT_FRAMEWORK §6.2, aprovação nos ensaios (f06.m04.u02 e f06.m05.u03: nível mínimo 2 em cada critério e média mínima 2,5 na rubrica de ensaio, por autoavaliação, ADR-021) e na avaliação final: mínimo de 70% nas questões objetivas e, nas discursivas, nível mínimo 2 em cada critério e média mínima 2,5.",
 "sequence":6}
F=[("Um leitor conclui que Wilhelm é o porta-voz direto de Kierkegaard. O principal motivo de cautela é:",["a obra é pseudônima e não dá veredito final","o livro foi escrito por outro autor","o assessor defende o estético","o texto não fala de ética"],"A pseudonímia é parte do método.","c13",C),
("Em Temor e tremor, o que torna Abraão diferente do herói trágico?",["Não pode justificar-se por um dever universal","Ele não ama o filho","Ele age em favor da cidade","Ele calcula as consequências"],"Ver o Problema I.","c04",I),
("Segundo o Pós-escrito, em questões de existência importa sobretudo:",["como o indivíduo se relaciona com o que afirma","quantas pessoas concordam","a demonstração geométrica","a utilidade da crença"],"É a verdade subjetiva.","c04",I),
("Um utensílio que falha revela, na analítica de Heidegger:",["a rede de remissões antes despercebida","a irrealidade do mundo","a superioridade da contemplação pura","a inutilidade da técnica"],"A falha torna visível o mundo.","c04",I),
("O impessoal é:",["um modo cotidiano de existir sem resposta própria","um partido político","uma classe social","um método científico"],"É o impessoal: o que «se» faz.","c04",I),
("Antecipar a morte, em Ser e tempo, é:",["viver à luz da própria possibilidade de morrer","desejar o fim","esperar passivamente","fugir do assunto"],"Não é espera nem busca.","c04",I),
("«A existência precede a essência» significa que:",["o homem se define pelo que faz","a matéria precede o espírito","tudo tem fim natural","a alma preexiste"],"Conferência de 1945, publicada em 1946.","c04",I),
("A má-fé é paradoxal porque:",["o enganador e o enganado são a mesma consciência","ninguém pode mentir","só ocorre em sonhos","depende de um censor externo"],"Capítulo sobre a má-fé.","c04",I),
("A liberdade em Beauvoir difere de uma visão puramente individual porque:",["exige a liberdade dos outros e considera a situação","ignora a opressão","é igual em toda condição","é um dado biológico"],"Ambiguidade e situação.","c07",C),
("O absurdo, em Camus, é:",["a relação entre o anseio de clareza e o mundo silencioso","uma propriedade do mundo sozinho","uma emoção passageira","uma falácia"],"Relação, não termo isolado.","c04",I),
("A revolta, em O homem revoltado, traz consigo:",["um limite que impede justificar tudo","a permissão de qualquer meio","o fim de toda solidariedade","a recusa de qualquer valor"],"A medida.","c04",A_),
("Em Pele negra, máscaras brancas, o olhar do outro:",["impõe um esquema racial à experiência do corpo","apenas descreve fatos neutros","não afeta a percepção","substitui a linguagem"],"Capítulo 5.","c04",I),
("Para avaliar com rigor o argumento do capítulo 1 de Os condenados da terra, convém distinguir:",["descrever, explicar e justificar","lógica, retórica e gramática","estética, ética e física","matéria e forma"],"Regra de leitura.","c08",A_),
("Nishitani distingue os campos da consciência, da niilidade e:",["da vacuidade","da técnica","da história natural","da lógica"],"Três campos.","c04",K),
("Comparar Kierkegaard e Camus é útil para ver:",["na leitura de Camus, saídas opostas para a falta de garantia: salto ou revolta lúcida","que ambos negam a angústia","que ambos são materialistas","que nenhum trata de sentido"],"Camus discute o salto.","c07",C),
("A análise de Heidegger sobre o ser-no-mundo questiona:",["o ponto de partida de um sujeito isolado diante de um mundo","que o mundo exista","que haja utensílios","que alguém compreenda algo"],"Contra o modelo cartesiano.","c07",A_),
("O dilema do jovem, em Sartre, mostra que:",["a escolha não é resolvida por regra geral","a mãe tem sempre prioridade","o dever cívico vence sempre","o conselheiro decide"],"Responsabilidade.","c04",A_),
("Na angústia, segundo Kierkegaard e Heidegger, o que está em jogo é:",["a possibilidade, não um objeto determinado","um perigo físico definido","um erro de cálculo","uma doença hereditária"],"Contraste com o medo.","c07",I),
("Um interlocutor diz que toda violência revolucionária é justa porque combate a opressão. Uma leitura atenta dos textos estudados responderia que:",["é preciso argumentar sobre meios, limites e fins, não apenas invocar o fim","não há o que discutir","toda violência é sempre justa","a opressão nunca existiu"],"Fanon, Camus e Arendt permitem o debate.","c08",C),
("A niilidade em Nishitani é:",["um momento a atravessar, não o ponto final","o estado definitivo da razão","uma tese sobre física","um erro de tradução"],"Radicalização.","c04",A_)]
DISC=[("ARGUMENT_CONSTRUCTION","Escolha um problema da filosofia da existência. Defenda uma tese, apresente a melhor objeção e responda, usando ao menos dois autores.",["Problema definido.","Tese.","Argumento com dois autores.","Objeção em termos justos.","Resposta."],"rub.argumento","Avalia-se o raciocínio, não a posição.",["c04","c08"],(P,)),
("AUTHOR_COMPARISON","Compare dois autores de tradições diferentes sobre liberdade ou sentido, com critério e limites declarados.",["Pergunta comum.","Fidelidade a cada autor, com localizador.","Critério.","Limite da comparação."],"rub.comparacao","Avalia-se o raciocínio, não a posição.",["c07","c12"],(P,))]
lotdisc.run(helpers,"f06",5,meta,F,DISC)
p=ROOT+'/curation.json'; c=json.load(open(p))
c["femaleAuthoredBooks"]=sorted(set(c["femaleAuthoredBooks"]+["book.beauvoir.ambiguidade","book.beauvoir.segundo-sexo"]))
c["notes"]+=" Em F06, contam para D-8 as duas obras de Beauvoir."
dump('curation.json',c)
