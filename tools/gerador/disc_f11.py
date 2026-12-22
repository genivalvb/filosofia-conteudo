import helpers; helpers.LOTE_EM_REVISAO()
from helpers import *
from helpers import dump, ROOT
import lotdisc, json
K,I,A_,C,P="KNOWLEDGE","INTERPRETATION","ARGUMENTATION","CRITICAL_ANALYSIS","INTELLECTUAL_PRODUCTION"
meta={"id":"disc.f11","code":"F11","axisId":"axis.iii","title":"Filosofia Política",
 "syllabus":"Justiça; poder e legitimidade; contrato social; liberalismo, conservadorismo, socialismo e republicanismo; democracia; direitos; pensamento político clássico não europeu; crítica colonial e decolonial.",
 "generalObjectives":["Analisar teorias da justiça e da legitimidade.","Defender e criticar posições políticas com argumentos.","Comparar tradições sem anacronismo."],
 "specificObjectives":["Reconstruir o contratualismo e suas críticas.","Distinguir concepções de liberdade.","Discutir democracia, direitos e distribuição.","Ler fontes políticas não europeias em seus termos.","Avaliar a crítica colonial e suas objeções."],
 "competencyIds":["comp.c08","comp.c12","comp.c07","comp.c13"],"levelRange":[2,3],"estimatedHours":130,
 "traditions":["Grega clássica","Patrística","Contratualismo","Liberalismo","Socialismo","Republicanismo","Arthaśāstra","Confucionismo","Islâmica","Anticolonial africana e latino-americana"],
 "approvalCriteria":"Domínio (MASTERED) de todas as unidades conforme ASSESSMENT_FRAMEWORK §6.2, aprovação nos ensaios (f11.m04.u04 e f11.m06.u03: nível mínimo 2 em cada critério e média mínima 2,5 na rubrica de ensaio, por autoavaliação, ADR-021) e na avaliação final: mínimo de 70% nas questões objetivas e, nas discursivas, nível mínimo 2 em cada critério e média mínima 2,5.",
 "sequence":11}
F=[("Em *República* IV, a justiça é:",["cada parte fazer o que lhe cabe","o interesse do mais forte","a igualdade de bens","a vontade da maioria"],"É a definição do livro IV.","c04",K),
("O critério aristotélico de regime correto é:",["visar o interesse comum","o número de governantes","a riqueza dos governantes","a antiguidade"],"O fim do governo decide.","c04",I),
("Em Agostinho, a paz é:",["a tranquilidade da ordem","o fim de toda lei","o domínio de um povo","o silêncio"],"É a fórmula do livro XIX.","c04",K),
("No Leviatã, a condição sem poder comum é:",["de guerra como disposição à luta","de paz natural","de democracia direta","de propriedade comum regulada"],"Sem poder comum não há segurança.","c04",I),
("A ressalva de Locke exige:",["deixar o suficiente e igualmente bom aos outros","pedir licença ao rei","não usar o trabalho","partilhar por igual"],"É o limite à apropriação.","c08",A_),
("A vontade geral difere da vontade de todos porque:",["visa o bem comum","é mais numerosa","é do governante","é sempre unânime"],"A soma de interesses não é o comum.","c08",A_),
("A crítica de Pateman mira:",["o silêncio do contrato sobre a subordinação das mulheres","a existência do Estado","a lógica do silogismo","a teoria do valor"],"Há um contrato sexual não narrado.","c13",C),
("O princípio do dano de Mill:",["só permite coerção para evitar dano a outros","permite coagir por costume","proíbe toda lei","protege só a maioria"],"O bem próprio não basta.","c04",K),
("Burke prefere reformar porque:",["instituições guardam saber acumulado","não há erros nelas","a razão é impossível","o passado é sagrado sempre"],"A prudência pesa a experiência.","c08",A_),
("Pettit entende liberdade como:",["não dominação","não interferência pura","participação obrigatória","posse de bens"],"A capacidade arbitrária é o critério.","c04",K),
("O princípio da diferença justifica desigualdades que:",["favorecem os menos favorecidos","somam mais utilidade","premiam a antiguidade","agradam à maioria"],"A referência são os piores situados.","c08",A_),
("O argumento do jogador famoso é de:",["Nozick","Rawls","Habermas","Arendt"],"Mostra que trocas livres rompem padrões.","c02",K),
("Para Habermas, a legitimidade depende de:",["discussão entre os afetados","força","herança","decisão de peritos"],"Razões públicas sustentam normas.","c04",I),
("O «direito a ter direitos» indica:",["pertencer a uma comunidade política","ter bens","ser eleito","viver sem leis"],"Sem comunidade, os direitos não têm garantidor.","c04",I),
("Em Mêncio, o mais precioso é:",["o povo","o soberano","o altar","o exército"],"A ordem de 7B.14.","c04",I),
("A *ʿasabiyya* designa:",["coesão de grupo","tributo","direito escrito","conselho de sábios"],"Sustenta a força política.","c04",K),
("Comparar Han Feizi e Hobbes pede cuidado porque:",["a autoridade em Han Feizi não nasce de pacto","Hobbes não trata de ordem","ambos escreveram na mesma língua","nenhum trata de leis"],"A justificação difere.","c07",C),
("Colonialidade, para Quijano, é:",["padrão que persiste após a independência","o nome de uma guerra","a lei colonial vigente","um acordo comercial"],"Ela dura além do domínio direto.","c04",K),
("Táíwò critica um uso de «descolonizar» que:",["apaga a agência africana","defende o colonialismo","nega a história","proíbe livros"],"A apropriação é agência.","c13",C),
("Em filosofia política, um ensaio é avaliado por:",["qualidade das razões","posição partidária","popularidade","extensão"],"A avaliação é do raciocínio, não da adesão.","c13",A_)]
DISC=[("ARGUMENT_CONSTRUCTION","Escolha um problema de legitimidade ou distribuição. Defenda uma tese, reconstrua a melhor objeção de uma posição oposta e responda.",["Tese.","Argumento.","Objeção apresentada com justiça.","Resposta."],"rub.argumento","Avalia-se o raciocínio, nunca a posição política.",["c08","c12"],(P,)),
("AUTHOR_COMPARISON","Compare um autor europeu e um não europeu sobre o fundamento do poder, com critério e limites declarados.",["Pergunta comum.","Fidelidade.","Critério.","Limite."],"rub.comparacao","Avalia-se o raciocínio, não a posição.",["c07","c13"],(P,))]
lotdisc.run(helpers,"f11",6,meta,F,DISC)
p=ROOT+'/curation.json'; c=json.load(open(p))
c["femaleAuthoredBooks"]=sorted(set(c["femaleAuthoredBooks"]+["book.pateman.contract","book.arendt.totalitarianism"]))
c["comparativeUnits"]=sorted(set(c["comparativeUnits"]+["unit.f11.m05.u04"]))
c["notes"]+=" Em F11, contam para D-8 Pateman e Arendt."
dump('curation.json',c)
