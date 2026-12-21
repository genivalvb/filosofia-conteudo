import helpers; helpers.LOTE_EM_REVISAO()
from helpers import *
import json, hashlib
def shuffle(q):
    if q["type"] not in ("SINGLE_CHOICE","MULTIPLE_CHOICE","FALLACY_IDENTIFICATION"): return q
    order=sorted(q["options"],key=lambda o:hashlib.sha256((q["id"]+o["id"]).encode()).hexdigest())
    new={o["id"]:"abcde"[i] for i,o in enumerate(order)}
    q["options"]=[{"id":new[o["id"]],"text":o["text"]} for o in order]
    q["answerKey"]=sorted(new[k] for k in q["answerKey"])
    return q
dump('disciplines/F08/discipline.json',{"fileType":"discipline","discipline":{
 "id":"disc.f08","code":"F08","axisId":"axis.iii","title":"Epistemologia",
 "syllabus":"Conhecimento, crença e verdade; ceticismo antigo e moderno; justificação (fundacionismo, coerentismo, confiabilismo, virtudes); o problema de Gettier e respostas; percepção, testemunho e razão; epistemologias indiana e budista.",
 "generalObjectives":["Conhecer os problemas centrais da teoria do conhecimento a partir de textos primários.","Reconstruir e avaliar argumentos céticos, análises do conhecimento e teorias da justificação.","Comparar tradições europeias e indianas sobre os meios de conhecimento."],
 "specificObjectives":["Distinguir opinião verdadeira, justificação e conhecimento.","Reconstruir o argumento cético e o da indução.","Comparar fundacionismo, coerentismo e confiabilismo.","Construir e analisar casos de Gettier.","Avaliar posições sobre o testemunho.","Explicar os meios de conhecimento no Nyāya, na Mīmāṃsā, em Dignāga e em Dharmakīrti.","Escrever um ensaio sobre o ceticismo e a possibilidade do conhecimento."],
 "competencyIds":["comp.c04","comp.c09","comp.c13"],
 "levelRange":[2,3],"estimatedHours":120,
 "traditions":["Filosofia grega","Pirronismo","Analítica","Fenomenologia","Nyāya","Mīmāṃsā","Budista (lógico-epistemológica)"],
 "approvalCriteria":"Domínio (MASTERED) de todas as unidades conforme ASSESSMENT_FRAMEWORK §6.2, aprovação no ensaio (f08.m04.u04: nível mínimo 2 em cada critério e média mínima 2,5 na rubrica de ensaio, por autoavaliação, ADR-021) e aprovação na avaliação final: mínimo de 70% nas questões objetivas e, na questão discursiva, nível mínimo 2 em cada critério e média mínima 2,5.",
 "sequence":8,"reviewStatus":ST,"modules":[]}})
for i in range(1,7):
    m=json.load(open(f'/home/user/gen/asm_f08_m{i:02d}.json'))
    for a in m: a["questions"]=[shuffle(q) for q in a["questions"]]
    dump(f'assessments/F08/m{i:02d}.json',{"fileType":"assessments","disciplineId":"disc.f08","assessments":m})
uid="f08.final"
K,I,A_,C="KNOWLEDGE","INTERPRETATION","ARGUMENTATION","CRITICAL_ANALYSIS"
F=[("No Mênon, o que converte opinião verdadeira em ciência é:",["o raciocínio sobre a causa","a repetição","o número de adeptos","a utilidade"],"98a.","c09",K),
("A concepção de verdade como correspondência afirma que:",["é verdadeiro dizer as coisas como são","é verdadeiro o que é coerente","é verdadeiro o que agrada","não há falsidade"],"Met. Γ 7.","c04",K),
("«Creio porque quero, e a evidência mostra o contrário.» James:",["não autoriza isso, pois a tese vale onde a evidência não decide","autoriza, pois a vontade vence sempre","não trata de crença","concorda com Clifford em tudo"],"Restrições.","c13",C),
("O regresso, a hipótese e o círculo compõem um argumento contra:",["a possibilidade de uma justificação completa","a existência de argumentos","a percepção apenas","a gramática"],"Agripa.","c09",A_),
("«Se sei que há um livro aqui, e sei que isso implica que há um objeto material, posso saber que há um objeto material.» Isso aplica:",["o fechamento","a indução","a credulidade","a validade intrínseca"],"Princípio.","c05",A_),
("Contra a justificação da indução pela experiência passada, objeta-se que:",["ela supõe o que quer provar","a experiência não existe","toda indução é demonstrativa","o passado é desconhecido em princípio"],"Circularidade.","c05",A_),
("As certezas-dobradiça de Wittgenstein são:",["aquilo sobre o que giram as dúvidas e verificações","hipóteses a demonstrar primeiro","sensações privadas","teoremas"],"§§ 341–343.","c04",I),
("Para o coerentista, o principal desafio é:",["ligar o sistema coerente ao mundo","explicar o apoio mútuo entre crenças","evitar toda contradição","definir a palavra «crença»"],"Isolamento.","c13",C),
("Um termostato que funciona bem é analogia favorável ao:",["externalismo","internalismo","ceticismo pirrônico","evidencialismo estrito"],"Confiabilidade sem acesso.","c09",I),
("Um agente lê num jornal sério uma notícia que, por erro tipográfico somado a outro acaso, sai verdadeira. O caso é do tipo:",["Gettier","fechamento","paradoxo do mentiroso","injustiça testemunhal"],"Sorte.","c05",A_),
("A sensibilidade de Nozick pergunta:",["o que o sujeito creria se p fosse falsa","quantos concordam","se p é demonstrável","se a crença é útil"],"Contrafactual.","c04",I),
("Zagzebski conclui que o problema persiste quando:",["a justificação não garante a verdade","não há sorte","a crença é necessária","o sujeito é perito"],"Tese.","c09",I),
("Reid chama de credulidade:",["a disposição a confiar no que nos dizem","um vício a eliminar","a crença em milagres apenas","a memória"],"6, 24.","c04",K),
("«Não dei crédito ao relato por causa do sotaque de quem falava.» Isso descreve, para Fricker:",["um caso candidato a injustiça testemunhal","um derrotador legítimo","um caso de Gettier","uma inferência dedutiva"],"Preconceito.","c13",C),
("Uma verdade contingente a priori, segundo Kripke, envolve:",["fixar a referência de um termo por um objeto","uma identidade entre nomes descoberta por telescópio","um teorema aritmético","um testemunho"],"Metro padrão.","c04",I),
("Contam como meios de conhecimento para Dignāga:",["percepção e inferência","percepção, inferência, comparação e palavra","só a palavra","só a inferência"],"Dois pramāṇa.","c09",K),
("A validade intrínseca de Kumārila se assemelha a:",["um direito inicial de aceitar, sujeito a derrota","uma exigência de prova antes de aceitar","a suspensão pirrônica","a definição de verdade como utilidade"],"Comparação.","c07",C),
("«Há fogo, pois há fumaça; onde há fumaça há fogo, como na cozinha; nunca fumaça no lago.» A menção ao lago atende:",["à ausência da razão nos casos dessemelhantes","à presença no caso em exame","à palavra confiável","à percepção sem conceitos"],"Terceira marca.","c05",A_),
("Aproximar Dharmakīrti e Goldman exige:",["apontar o papel da causa em ambos e a diferença de contexto e de problema","tratar um como fonte do outro","ignorar os textos","supor que um refuta o outro"],"Método.","c13",C),
("Uma vantagem de separar definição e critério de verdade é:",["poder usar a coerência como teste sem dizer que a verdade é coerência","eliminar a falsidade","dispensar evidências","provar o ceticismo"],"Distinção.","c13",C)]
qs=[SC(uid,i,p,o,"a",e,[c],(d,)) for i,(p,o,e,c,d) in enumerate(F,1)]
qs.append(DQ(uid,len(qs)+1,"TEXT_INTERPRETATION","Um cético diz: «Você não pode excluir que está sonhando; logo não sabe nada sobre o que o cerca.» Reconstrua o argumento, escolha uma resposta estudada na disciplina e avalie o seu custo.",
 ["Reconstrói premissas e conclusão.","Apresenta uma resposta com fidelidade.","Diz o que a resposta recusa ou revisa.","Avalia o custo."],"rub.interpretacao","Avalia-se o raciocínio, não a posição sobre o ceticismo.",["c09","c05"],("ARGUMENTATION","CRITICAL_ANALYSIS")))
qs=[shuffle(q) for q in qs]
dump('assessments/F08/final.json',{"fileType":"assessments","disciplineId":"disc.f08","assessments":[A(uid,"Avaliação final — Epistemologia",qs,kind="MIXED",rubric="rub.interpretacao",instr="Avaliação final da disciplina. Responda primeiro às questões objetivas (mínimo de 70%). Depois escreva a resposta discursiva; os pontos esperados e a rubrica aparecem depois do envio, para a sua autoavaliação.",scope=("DISCIPLINE","disc.f08"))]})
p=ROOT+'/curation.json'; c=json.load(open(p))
c["femaleAuthoredBooks"]+=["book.fricker.injustice","book.zagzebski.gettier"]
c["notes"]+=" Em F08, contam para D-8 Fricker e Zagzebski."
dump('curation.json',c)
