import helpers  # F09 aprovada pela banca (R1 e R2, 2026-12-22)
from helpers import *
from helpers import dump, ROOT
import lotdisc, json
K,I,A_,C,P="KNOWLEDGE","INTERPRETATION","ARGUMENTATION","CRITICAL_ANALYSIS","INTELLECTUAL_PRODUCTION"
meta={"id":"disc.f09","code":"F09","axisId":"axis.iii","title":"Metafísica",
 "syllabus":"Ser e substância; universais; causalidade; identidade e tempo; mente e corpo; livre-arbítrio; vacuidade (Madhyamaka) e metafísica daoísta.",
 "generalObjectives":["Analisar problemas metafísicos clássicos e contemporâneos.","Reconstruir e avaliar argumentos sobre o que há.","Comparar tradições com critério declarado."],
 "specificObjectives":["Distinguir substância, essência e existência.","Avaliar teorias dos universais.","Discutir causalidade, tempo e identidade.","Examinar o problema mente-corpo e o livre-arbítrio.","Ler Nāgārjuna, o Daodejing e Wang Bi em seus termos."],
 "competencyIds":["comp.c04","comp.c08","comp.c13","comp.c07"],"levelRange":[2,3],"estimatedHours":110,
 "traditions":["Aristotélica","Árabe (Avicena)","Analítica","Existencialismo","Budismo Madhyamaka","Daoísmo"],
 "approvalCriteria":"Domínio (MASTERED) de todas as unidades conforme ASSESSMENT_FRAMEWORK §6.2, aprovação nos ensaios (f09.m04.u04 e f09.m05.u04: nível mínimo 2 em cada critério e média mínima 2,5 na rubrica de ensaio, por autoavaliação, ADR-021) e na avaliação final: mínimo de 70% nas questões objetivas e, nas discursivas, nível mínimo 2 em cada critério e média mínima 2,5.",
 "sequence":9}
F=[("A substância primeira, nas *Categorias*, é:",["o indivíduo","a espécie","a qualidade","a matéria"],"Não é dita de um sujeito nem está em um.","c04",K),
("A distinção de Avicena separa:",["o que algo é de que algo é","matéria e forma","ato e potência","alma e corpo"],"É a distinção entre essência e existência.","c04",K),
("O critério de Quine trata do:",["compromisso ontológico de uma teoria","valor moral de uma ação","sentido das emoções","método de tradução radical"],"Refere-se aos valores das variáveis.","c04",I),
("O argumento da semelhança de Russell pretende mostrar:",["que evitar universais pode exigir um","que não há semelhanças no mundo","que só há nomes","que a ciência dispensa relações"],"A semelhança teria de ser um universal.","c08",A_),
("Para Ockham, o universal é:",["um sinal predicável de muitos","uma coisa separada","a matéria comum","um número"],"Só há singulares fora dos sinais.","c04",K),
("Anscombe sustenta que causar:",["não é o mesmo que determinar","é sempre seguir uma lei","é ilusão do hábito","exige vontade divina"],"Há causas reconhecidas sem garantia do efeito.","c08",A_),
("McTaggart conclui que o tempo é irreal porque:",["a série A, exigida pela mudança, seria contraditória","o passado não é lembrado","não existe a série B","o espaço é absoluto"],"A contradição está em atribuir as três propriedades.","c08",A_),
("A objeção de Reid ao critério da memória explora:",["a falta de transitividade","a falta de um corpo","a existência de almas","a força da imaginação"],"Identidade é transitiva; a lembrança direta não.","c13",C),
("No *De anima* II, a alma é:",["a forma de um corpo vivo","um ser separado preso ao corpo","o cérebro","uma ideia sem função"],"É a primeira atualidade do corpo com vida em potência.","c04",K),
("A objeção de Elisabeth é sobre:",["como o imaterial move o corpo","a existência de Deus","o tempo da criação","o valor da memória"],"Mover pediria contato ou extensão.","c08",I),
("A múltipla realização dificulta:",["identificar um estado mental com um único processo físico","explicar qualquer comportamento","usar psicologia","falar de dor"],"Várias estruturas podem exercer o mesmo papel.","c13",C),
("A réplica da habilidade ao caso de Mary diz que ela:",["ganha um saber-como","aprende um fato não físico","não aprende nada","esquece a ciência"],"Ela adquire capacidades, não fatos.","c13",C),
("O argumento da consequência conclui que, dado o determinismo,",["nossos atos não dependem de nós","não há passado","toda escolha é acaso","ninguém pensa"],"O passado e as leis não dependem de nós.","c08",A_),
("O caso de Black visa mostrar:",["responsabilidade sem alternativas","liberdade sem agente","ações sem causa","mente sem corpo"],"Jones age por si sem poder agir de outro modo.","c13",C),
("Para Strawson, as atitudes reativas respondem:",["à vontade dos outros para conosco","às leis da física","à tradição religiosa","à posição social"],"Importa a boa ou má vontade manifestada.","c04",I),
("A existência precede a essência significa que:",["não há natureza dada que decida o que somos","a matéria veio antes","só o presente existe","há essências eternas"],"Primeiro existimos, depois nos definimos.","c04",I),
("No Madhyamaka, ser vazio é:",["não ter essência própria","não existir de modo algum","ser uma substância","ser ilusão total"],"Vacuidade é dependência.","c04",I),
("O capítulo 40 do *Daodejing* afirma que o haver:",["nasce do não haver","é eterno","depende de um criador","é a única verdade"],"A sequência vai das coisas ao haver e ao não haver.","c04",I),
("Comparar tradições exige:",["pergunta comum e critério declarado","mesma língua","mesma época","um vencedor prévio"],"É o que torna a comparação contestável.","c07",A_),
("Para Parfit, no caso da fissão:",["a relação que importa pode existir sem identidade","uma das réplicas é idêntica ao original, e a outra não","as duas réplicas são uma única e mesma pessoa","nada do que importava na sobrevivência se conserva"],"Há continuidade e conexão psicológicas, embora não haja identidade um a um.","c13",A_)]
DISC=[("ARGUMENT_CONSTRUCTION","Escolha um problema da disciplina. Defenda uma tese, reconstrua a melhor objeção e responda a ela.",["Tese clara.","Argumento explícito.","Objeção forte.","Resposta."],"rub.argumento","Avalia-se o raciocínio, não a posição.",["c08","c13"],(P,)),
("AUTHOR_COMPARISON","Compare uma posição europeia e uma não europeia sobre dependência, causa ou ser, com critério e limites declarados.",["Pergunta comum.","Fidelidade às duas.","Critério.","Limite."],"rub.comparacao","Avalia-se o raciocínio, não a posição.",["c07","c13"],(P,))]
lotdisc.run(helpers,"f09",6,meta,F,DISC)
p=ROOT+'/curation.json'; c=json.load(open(p))
c["femaleAuthoredBooks"]+=["book.anscombe.causality","book.elisabeth.correspondencia","book.conway.principles"]
c["femaleAuthoredBooks"]=sorted(set(c["femaleAuthoredBooks"]))
c["comparativeUnits"]=sorted(set(c["comparativeUnits"]+["unit.f09.m06.u04"]))
c["notes"]+=" Em F09, contam para D-8 Anscombe, Elisabeth da Boêmia e Anne Conway."
dump('curation.json',c)
