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
F=[("Um leitor diz que bastaria um bom argumento para converter o dogmático ao idealismo. Para Fichte, o que impede isso é que os dois sistemas:",["divergem no princípio", "um deles é internamente contraditório", "dizem o mesmo com outro vocabulário", "nenhum parte de um princípio"],"Daí não se refutarem.","c01","INTERPRETATION"),
("Para Merleau-Ponty, a ciência:",["é expressão segunda do mundo vivido", "funda a percepção", "dispensa o corpo", "substitui a descrição"],"Ela se apoia no mundo já percebido.","c03","INTERPRETATION"),
("Na seção sobre dominação e servidão, o que torna precário o êxito do senhor é que ele:",["depende de um reconhecimento desigual", "perde a posse dos objetos", "o servo é fisicamente mais forte", "ele próprio passa a trabalhar a coisa"],"A dependência torna a posição instável.","c04","ARGUMENTATION"),
("Schopenhauer sustenta que o sujeito não está só diante de representações. O acesso ao que excede a representação passa:",["pelo corpo próprio", "pela percepção de objetos externos", "pelo princípio de razão", "pela inferência causal"],"O corpo é conhecido de dentro.","c04","ARGUMENTATION"),
("A alienação em Marx inclui o estranhamento:",["do produto e da atividade", "da geometria", "do calendário", "da gramática"],"São duas das formas.","c04","KNOWLEDGE"),
("Saber a origem de um valor, por si:",["não o refuta", "sempre o refuta", "sempre o prova", "o torna eterno"],"Isso evita a falácia genética.","c07","CRITICAL_ANALYSIS"),
("Ao descrever a percepção de uma mesa sem decidir se ela existe, um fenomenólogo pratica a epoché, que:",["suspende o juízo sobre a existência", "duvidar até provar o mundo", "reduzir a consciência a processos cerebrais", "negar a existência do mundo"],"Suspender não é negar.","c04","INTERPRETATION"),
("Uma leitora nota que só entende uma carta antiga porque já espera certas coisas dela. Gadamer diria que esses juízos prévios:",["condicionam e podem ser revistos", "devem ser suspensos antes de ler", "só afetam o leitor sem formação", "fixam o sentido e não mudam"],"Não há compreensão sem eles.","c03","INTERPRETATION"),
("«A estrela da manhã é a estrela da tarde» informa algo, ao contrário de «a estrela da manhã é a estrela da manhã». Para Frege, isso se explica por termos que:",["identidades informativas", "diferem em referência e coincidem em sentido", "são sinônimos", "designam os próprios sinais"],"Modos distintos de apresentar um objeto.","c04","ARGUMENTATION"),
("Alguém afirma hoje que o atual rei da França é sábio. Pela análise de Russell, a frase é:",["falsa", "sem valor de verdade", "verdadeira por vacuidade", "sem sentido"],"A existência afirmada falta.","c04","KNOWLEDGE"),
("Suponha um signo que só eu pudesse aplicar, sem critério algum de correção. O argumento das *Investigações* conclui que:",["a necessidade de critérios de correção", "ninguém poderia sentir dor", "os outros saberiam melhor que eu", "as palavras perderiam o som"],"Sem critério, acertar e parecer acertar se confundem.","c04","ARGUMENTATION"),
("A descolonização conceitual, em Wiredu, pede:",["reexaminar conceitos herdados à luz de línguas africanas", "abandonar a lógica", "restaurar crenças sem exame", "recusar traduções"],"É um exame crítico, não uma recusa.","c07","CRITICAL_ANALYSIS"),
("Um resultado de laboratório contraria uma previsão. Segundo o holismo de Quine, o que a experiência põe à prova é:",["o conjunto das crenças", "cada enunciado isolado", "só os enunciados de observação", "só as leis lógicas"],"É o holismo.","c04","INTERPRETATION"),
("Um pesquisador atribui a um povo uma filosofia unânime a partir de seus provérbios. Hountondji objetaria sobretudo a:",["presunção de unanimidade", "o uso de línguas africanas", "a formação universitária", "o diálogo com a Europa"],"Uma visão única apaga divergências.","c07","CRITICAL_ANALYSIS"),
("Zea e Salazar Bondy discordam ao explicar a autenticidade. O ponto de maior atrito é:",["o peso da dependência na autenticidade", "negar a história da região", "rejeitar o universal", "recusar influências europeias"],"Um enfatiza a circunstância, o outro a dependência.","c07","CRITICAL_ANALYSIS"),
("Antes de dizer «eu ouço o sino», há o som ouvido sem separação. Nishida chama isso de experiência pura, anterior a:",["a divisão sujeito-objeto", "o juízo mais abstrato", "uma sensação atômica passiva", "um dado já interpretado pela teoria"],"É o ponto de partida.","c04","INTERPRETATION"),
("A *Dialética do esclarecimento* sustenta que o projeto de libertar pelo saber pode:",["pode virar instrumento de dominação", "encerrar definitivamente o mito", "identificar-se com a tradição", "garantir por si a emancipação"],"A crítica é à redução instrumental.","c04","INTERPRETATION"),
("Para Butler, o gênero:",["constitui-se em atos repetidos sob normas", "decorre diretamente do sexo", "é escolhido livremente", "é uma essência interior"],"É a ideia de performatividade.","c04","INTERPRETATION"),
("O panóptico opera porque o observado:",["não sabe se é visto", "sabe que nunca é visto", "é cego", "escolhe ser visto"],"A incerteza leva a interiorizar a vigilância.","c04","ARGUMENTATION"),
("Na metanoética, a razão levada ao limite:",["reconhece sua insuficiência e é retomada com apoio num poder que não é o seu", "basta a si mesma", "cala-se em definitivo", "demonstra logicamente o outro-poder"],"A crise da razão abre a conversão.","c07","ARGUMENTATION")]
DISC=[("ARGUMENT_CONSTRUCTION","Escolha um problema da filosofia contemporânea tratado na disciplina. Defenda uma tese, apresente a melhor objeção e responda.",["Problema definido.","Tese.","Argumento.","Objeção em termos justos.","Resposta."],"rub.argumento","Avalia-se o raciocínio, não a posição.",["c04","c07"],(P,)),
("AUTHOR_COMPARISON","Compare dois autores de tradições diferentes sobre razão, linguagem ou autenticidade, com critério e limites declarados.",["Pergunta comum.","Fidelidade a cada autor, com localizador.","Critério.","Limite da comparação."],"rub.comparacao","Avalia-se o raciocínio, não a posição.",["c07","c13"],(P,))]
lotdisc.run(helpers,"f05",6,meta,F,DISC)
p=ROOT+'/curation.json'; c=json.load(open(p))
c["femaleAuthoredBooks"]=sorted(set(c["femaleAuthoredBooks"]+["book.butler.trouble"]))
c["notes"]+=" Em F05, conta para D-8 Butler."
dump('curation.json',c)
