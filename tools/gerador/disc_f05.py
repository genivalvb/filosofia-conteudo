import helpers; helpers.LOTE_EM_REVISAO()
from helpers import *
from helpers import dump, ROOT
import lotdisc, json
K,I,A_,C,P="KNOWLEDGE","INTERPRETATION","ARGUMENTATION","CRITICAL_ANALYSIS","INTELLECTUAL_PRODUCTION"
meta={"id":"disc.f05","code":"F05","axisId":"axis.ii","title":"Filosofia Contemporânea",
 "syllabus":"Hegel e pós-hegelianos; Marx; Nietzsche; fenomenologia; filosofia analítica e virada linguística; Escola de Frankfurt; pós-estruturalismo; filosofias africana, latino-americana e da Escola de Kyoto.",
 "generalObjectives":["Compreender as principais correntes dos séculos XIX e XX.","Interpretar textos contemporâneos.","Comparar sistemas e tradições."],
 "specificObjectives":["Explicar o idealismo alemão e suas críticas.","Distinguir fenomenologia, hermenêutica e filosofia analítica.","Ler autores africanos, latino-americanos e japoneses em seus termos.","Avaliar a teoria crítica e o pós-estruturalismo."],
 "competencyIds":["comp.c01","comp.c02","comp.c03","comp.c04","comp.c07"],"levelRange":[2,3],"estimatedHours":150,
 "traditions":["Idealismo alemão","Filosofia da suspeita","Fenomenologia e hermenêutica","Analítica e pragmatismo","Africana","Latino-americana","Escola de Kyoto","Teoria crítica e pós-estruturalismo"],
 "approvalCriteria":"Domínio (MASTERED) de todas as unidades conforme ASSESSMENT_FRAMEWORK §6.2, aprovação nos ensaios (f05.m02.u04 e f05.m05.u06: nível mínimo 2 em cada critério e média mínima 2,5 na rubrica de ensaio, por autoavaliação, ADR-021) e na avaliação final: mínimo de 70% nas questões objetivas e, nas discursivas, nível mínimo 2 em cada critério e média mínima 2,5.",
 "sequence":5}
F=[("Para Fichte, idealismo e dogmatismo:",["divergem no princípio","concordam em tudo","são escolas da mesma época grega","dispensam argumentos"],"Daí não se refutarem.","c01",I),
("«O verdadeiro é o todo» é de:",["Hegel","Frege","Peirce","Hountondji"],"Do prefácio da Fenomenologia.","c02",K),
("Na dialética do senhor e do servo, o senhor:",["depende de um reconhecimento desigual","é plenamente livre","trabalha mais","não teme nada nunca"],"A dependência torna a posição instável.","c04",A_),
("Para Schopenhauer, o acesso à vontade passa:",["pelo corpo próprio","pela lógica","pela autoridade","pela história"],"O corpo é conhecido de dentro.","c04",A_),
("A alienação em Marx inclui o estranhamento:",["do produto e da atividade","da geometria","do calendário","da gramática"],"São duas das formas.","c04",K),
("Saber a origem de um valor, por si:",["não o refuta","sempre o refuta","sempre o prova","o torna eterno"],"Isso evita a falácia genética.","c07",C),
("A epoché de Husserl:",["suspende o juízo sobre a existência","nega o mundo","prova o mundo","conta sensações"],"Suspender não é negar.","c04",I),
("Gadamer sustenta que os juízos prévios:",["condicionam e podem ser revistos","são sempre erros","são irrelevantes","são leis físicas"],"Não há compreensão sem eles.","c03",I),
("Para Frege, sentidos diferentes e mesma referência explicam:",["identidades informativas","contradições","frases sem verbo","o valor moral"],"Modos distintos de apresentar um objeto.","c04",A_),
("Na análise de Russell, «o rei é careca» sem rei é:",["falsa","verdadeira","sem gramática","um imperativo"],"A existência afirmada falta.","c04",K),
("O argumento da linguagem privada visa mostrar:",["a necessidade de critérios de correção","que não há sensações","que toda palavra é nome","que a lógica é falsa"],"Sem critério, acertar e parecer acertar se confundem.","c04",A_),
("A máxima pragmática de Peirce trata do:",["esclarecimento de conceitos","valor das moedas","fim da história","princípio do dano"],"Sentido pelos efeitos concebíveis.","c04",K),
("Para Quine, a experiência confronta:",["o conjunto das crenças","cada frase isolada","só a lógica","nada"],"É o holismo.","c04",I),
("Hountondji critica na etnofilosofia a:",["presunção de unanimidade","existência da escrita","prática do debate","lógica"],"Uma visão única apaga divergências.","c07",C),
("Zea e Salazar divergem sobretudo sobre:",["o peso da dependência na autenticidade","a existência da América","o uso de palavras","a validade do silogismo"],"Um enfatiza a circunstância, o outro a dependência.","c07",C),
("Para Nishida, experiência pura é anterior a:",["a divisão sujeito-objeto","a história","qualquer país","o budismo"],"É o ponto de partida.","c04",I),
("A *Dialética do esclarecimento* alerta que a razão:",["pode virar instrumento de dominação","é sempre libertadora","não existe","é só retórica"],"A crítica é à redução instrumental.","c04",I),
("A razão comunicativa de Habermas visa:",["o entendimento","o lucro","a submissão","o rito"],"É a alternativa à razão instrumental.","c04",K),
("O panóptico opera porque o observado:",["não sabe se é visto","sabe que nunca é visto","é cego","escolhe ser visto"],"A incerteza leva a interiorizar a vigilância.","c04",A_),
("Numa comparação entre tradições, o primeiro passo é:",["fixar a pergunta comum e o critério","escolher a vencedora","usar uma só língua","contar autores"],"Sem pergunta comum, comparam-se coisas diferentes.","c07",C)]
DISC=[("ARGUMENT_CONSTRUCTION","Escolha um problema da filosofia contemporânea tratado na disciplina. Defenda uma tese, apresente a melhor objeção e responda.",["Problema definido.","Tese.","Argumento.","Objeção em termos justos.","Resposta."],"rub.argumento","Avalia-se o raciocínio, não a posição.",["c04","c07"],(P,)),
("AUTHOR_COMPARISON","Compare dois autores de tradições diferentes sobre razão, linguagem ou autenticidade, com critério e limites declarados.",["Pergunta comum.","Fidelidade a cada autor, com localizador.","Critério.","Limite da comparação."],"rub.comparacao","Avalia-se o raciocínio, não a posição.",["c07","c13"],(P,))]
lotdisc.run(helpers,"f05",6,meta,F,DISC)
p=ROOT+'/curation.json'; c=json.load(open(p))
c["femaleAuthoredBooks"]=sorted(set(c["femaleAuthoredBooks"]+["book.butler.trouble"]))
c["notes"]+=" Em F05, conta para D-8 Butler."
dump('curation.json',c)
