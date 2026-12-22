import helpers  # F12 aprovada pela banca (R1 e R2, 2026-12-22)
from helpers import *
from helpers import dump, ROOT
import lotdisc, json
K,I,A_,C,P="KNOWLEDGE","INTERPRETATION","ARGUMENTATION","CRITICAL_ANALYSIS","INTELLECTUAL_PRODUCTION"
meta={"id":"disc.f12","code":"F12","axisId":"axis.iv","title":"Filosofia da Religião",
 "syllabus":"Fé e razão; argumentos sobre a existência de Deus e críticas; o mal; experiência, linguagem e pluralismo; tradições abraâmicas (judaica, cristã e islâmica), indianas e chinesas; ateísmo, agnosticismo e fideísmo, sem pressupor resposta correta.",
 "generalObjectives":["Compreender os problemas clássicos da filosofia da religião.","Interpretar fontes de tradições diversas.","Avaliar argumentos sem pressupor uma resposta correta."],
 "specificObjectives":["Explicar relações entre fé e razão.","Examinar argumentos sobre Deus e o problema do mal.","Analisar experiência, linguagem e diversidade religiosa.","Comparar argumentos de tradições abraâmicas, indianas e chinesas."],
 "competencyIds":["comp.c08","comp.c10","comp.c13","comp.c14"],"levelRange":[2,3],"estimatedHours":110,
 "traditions":["Filosofia judaica","Escolástica cristã","Filosofia islâmica","Nyāya","Budismo","Vedānta","Confucionismo e moísmo","Crítica moderna da religião"],
 "approvalCriteria":"Domínio (MASTERED) de todas as unidades conforme ASSESSMENT_FRAMEWORK §6.2, aprovação no ensaio (f12.m06.u03: nível mínimo 2 em cada critério e média mínima 2,5 na rubrica de ensaio, por autoavaliação, ADR-021) e na avaliação final: mínimo de 70% nas questões objetivas e, nas discursivas, nível mínimo 2 em cada critério e média mínima 2,5.",
 "sequence":12}
F=[("Averróis sustenta que a filosofia é, para quem tem capacidade:",["obrigatória pela própria lei religiosa","proibida pela lei religiosa","indiferente para a lei religiosa","reservada a quem não crê"],"Fasl.","c10",I),
("Para Durkheim, o que caracteriza a religião é:",["o sagrado e a comunidade que ele une","um deus criador pessoal","a experiência solitária","a prova racional do divino"],"1912.","c10",K),
("A crítica de Kant ao argumento ontológico se apoia em que:",["existir não é predicado real","a ilha perfeita não existe","o mundo teve um começo","toda causa tem um efeito"],"B 620–630.","c08",A_),
("O argumento cosmológico do kalām parte de que:",["o que começa a existir tem causa","o perfeito deve existir","a ordem prova um artífice","a consciência é inefável"],"Forma temporal.","c08",K),
("Filão objeta ao argumento do desígnio que a analogia:",["não entrega um autor único e perfeito","prova demais que Deus é bom","é uma dedução válida","dispensa qualquer ordem"],"Diálogos.","c13",C),
("A defesa do livre-arbítrio responde sobretudo:",["ao problema lógico do mal","ao problema da indução","ao argumento do desígnio","à aposta de Pascal"],"Plantinga.","c13",A_),
("Ricœur sugere que ao mal se deve responder também com:",["ação e trabalho do sentimento","uma demonstração geométrica","o silêncio sobre o sofrimento","o abandono da pergunta moral"],"1986.","c10",I),
("Uma das marcas do misticismo para James é:",["a passividade","a previsibilidade","o cálculo voluntário","a duração indefinida"],"Conf. XVI.","c10",K),
("A predicação analógica evita tanto:",["a univocidade quanto a pura equivocidade","a fé quanto a razão","o mal quanto o bem","o conhecimento quanto a experiência"],"ST I, q. 13.","c10",K),
("Flew pergunta ao crente:",["o que contaria contra a afirmação","quantos anos tem o mundo","qual é o nome do jardineiro","se os jardins florescem"],"Falseamento.","c13",C),
("Um ponto discutível da hipótese pluralista de Hick é que:",["reinterpreta tradições de modo que fiéis podem rejeitar","nega qualquer diversidade religiosa","recusa todo critério ético","afirma que só o cristianismo salva"],"Objeções.","c13",C),
("A inferência do Nyāya vai de um efeito a:",["um agente inteligente","um deus em sentido nenhum","uma vacuidade universal","uma regra de etiqueta"],"Udayana.","c08",I),
("Śaṅkara chama de adhyāsa:",["a superposição de propriedades","a devoção pessoal","a criação do mundo","a revelação de um profeta"],"Introdução.","c10",K),
("Para Xunzi, as desgraças dependem em larga medida:",["da conduta humana","da vontade mutável do Céu","de sacrifícios corretos","do acaso sem explicação"],"Cap. 17.","c10",I),
("Feuerbach explica os atributos divinos como:",["projeção da essência humana","demonstração da razão pura","relato de fatos observados","regra gramatical"],"Introdução.","c10",I),
("Contra o «crer só com evidência», James sustenta que:",["certas escolhas não decididas pela evidência podem ser legítimas","toda escolha é arbitrária","não há evidência sobre coisa alguma","a ciência resolve a questão religiosa"],"Vontade de crer.","c13",A_),
("A aposta de Pascal é melhor descrita como:",["um argumento prático sob incerteza","uma prova a priori","uma descrição mística","uma crítica ao teísmo"],"Fragmento.","c08",A_),
("Um interlocutor conclui: «se a origem da crença é psicológica, ela é falsa». A melhor resposta é:",["explicar a origem não demonstra a falsidade","toda explicação psicológica é falsa","crenças não têm origem","a lógica não trata de crenças"],"Falácia genética.","c13",C),
("Para comparar tradições sobre o último fundamento, é preciso:",["declarar o critério e respeitar os conceitos próprios","supor que todas dizem o mesmo","usar só o vocabulário de uma delas","escolher a mais antiga como padrão"],"Método.","c14",A_),
("No ensaio de síntese, a conclusão teísta ou ateia:",["não é premiada em si; importam as razões","vale mais quando é teísta","vale mais quando é ateia","é sempre proibida"],"Neutralidade.","c14",K)]
DISC=[("ARGUMENT_CONSTRUCTION","Escolha um problema da filosofia da religião. Defenda uma tese, apresente a melhor objeção e responda, usando ao menos dois autores de tradições diferentes.",["Problema definido.","Tese.","Argumento com dois autores.","Objeção em termos justos.","Resposta."],"rub.argumento","Avalia-se o raciocínio, não a posição religiosa.",["c08","c13"],(P,)),
("AUTHOR_COMPARISON","Compare uma tradição abraâmica e uma indiana ou chinesa sobre o fundamento último ou o sofrimento, com critério e limites declarados.",["Pergunta comum.","Fidelidade a cada lado, com localizador.","Critério.","Limite da comparação."],"rub.comparacao","Avalia-se o raciocínio, não a posição religiosa.",["c10","c14"],(P,))]
lotdisc.run(helpers,"f12",6,meta,F,DISC)
p=ROOT+'/curation.json'; c=json.load(open(p))
c["femaleAuthoredBooks"]=sorted(set(c["femaleAuthoredBooks"]+["book.weil.attente","book.teresa.castelo"]))
c["notes"]+=" Em F12, contam para D-8 as obras de Weil e Teresa de Ávila."
dump('curation.json',c)
