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
dump('disciplines/F10/discipline.json',{"fileType":"discipline","discipline":{
 "id":"disc.f10","code":"F10","axisId":"axis.iii","title":"Ética",
 "syllabus":"Ética das virtudes e do cuidado; deontologia; consequencialismo; contratualismo, metaética e alteridade; éticas confuciana, budista e ubuntu; ética aplicada.",
 "generalObjectives":["Conhecer as principais teorias éticas a partir de textos primários.","Aplicá-las a casos, reconhecendo limites.","Defender posições com razões e responder a objeções."],
 "specificObjectives":["Reconstruir argumentos de Aristóteles, Kant, Mill, Williams e Scanlon.","Explicar a questão aberta de Moore e a teoria do erro de Mackie.","Comparar éticas europeias, chinesa, budista e africanas.","Avaliar argumentos de ética aplicada sem confundir argumento e conclusão.","Escrever um ensaio sobre ética e sociedade contemporânea."],
 "competencyIds":["comp.c08","comp.c12","comp.c13"],
 "levelRange":[2,3],"estimatedHours":130,
 "traditions":["Ética das virtudes","Ética do cuidado","Kantiana","Utilitarismo","Contratualismo","Fenomenologia","Confucionismo","Budismo","Ubuntu e filosofia africana"],
 "approvalCriteria":"Domínio (MASTERED) de todas as unidades conforme ASSESSMENT_FRAMEWORK §6.2, aprovação no ensaio (f10.m06.u04: nível mínimo 2 em cada critério e média mínima 2,5 na rubrica de ensaio, por autoavaliação, ADR-021) e aprovação na avaliação final: mínimo de 70% nas questões objetivas e, na questão discursiva, nível mínimo 2 em cada critério e média mínima 2,5.",
 "sequence":10,"reviewStatus":ST,"modules":[]}})
for i in range(1,7):
    m=json.load(open(f'/home/user/gen/asm_f10_m{i:02d}.json'))
    for a in m: a["questions"]=[shuffle(q) for q in a["questions"]]
    dump(f'assessments/F10/m{i:02d}.json',{"fileType":"assessments","disciplineId":"disc.f10","assessments":m})
uid="f10.final"
K,I,A_,C="KNOWLEDGE","INTERPRETATION","ARGUMENTATION","CRITICAL_ANALYSIS"
F=[("A virtude moral, para Aristóteles, adquire-se:",["pelo hábito de agir","por nascimento","por demonstração","por decreto"],"Livro II: tornamo-nos justos praticando a justiça.","c08",K),
("O meio-termo aristotélico é:",["o adequado às circunstâncias, fixado pela razão prática","a média numérica","a indiferença","a opinião comum"],"Livro II, 6.","c08",I),
("Agir por dever, para Kant, é:",["ter o dever como motivo","obter o resultado exigido","seguir o costume","agir sem nenhuma inclinação presente"],"Primeira seção: o que conta é o motivo.","c08",I),
("«Vou mentir sempre que me for útil» falha no teste da lei universal porque:",["universalizada, desfaz a confiança de que a mentira depende","pode causar prejuízo ao agente","é impopular","não é uma frase"],"Contradição na concepção.","c12",A_),
("Ross distingue dever prima facie de:",["dever efetivo no caso","dever divino","dever jurídico","prazer"],"Pesagem das considerações.","c08",K),
("A soma utilitarista é contestada por permitir:",["sacrificar um por um ganho agregado maior","ignorar quantos são afetados","proibir toda ação","dispensar consequências"],"Problema da agregação.","c13",C),
("Mill apela, para julgar a qualidade dos prazeres, a:",["quem conhece ambos","quem os vende","a maioria qualquer","o legislador"],"Capítulo 2.","c08",K),
("A crítica de Williams visa:",["a integridade do agente","a gramática de «bom»","o hábito","a validade lógica"],"Projetos e convicções na soma.","c13",I),
("Na fórmula de Scanlon, as objeções a um princípio:",["são as de cada indivíduo, sem soma","são somadas em um total","não importam","são do Estado"],"Recusa da agregação.","c08",A_),
("Perguntar «é prazeroso, mas é bom?» com sentido sustenta, para Moore, que:",["«bom» não é definido por «prazeroso»","prazer é sempre mau","nada é bom","a pergunta é ilógica"],"Questão aberta.","c08",A_),
("«Os juízos morais pretendem objetividade, mas não há valores objetivos.» Trata-se de:",["teoria do erro","ética das virtudes","contratualismo","ubuntu"],"Mackie.","c08",K),
("O rosto, em Levinas, obriga:",["sem depender de reciprocidade","conforme o contrato","pela soma dos prazeres","apenas entre pares"],"Assimetria.","c08",I),
("Nos *Analectos*, a máxima de 15.24 é:",["não impor a outros o que não se deseja para si","maximizar a felicidade","obedecer sem exame","agir por interesse"],"Reciprocidade.","c08",K),
("A divergência entre Mêncio e Xunzi recai sobre:",["o ponto de partida do cultivo moral","a necessidade de cultivo","a existência dos ritos","a data de Confúcio"],"Brotos e artifício.","c13",C),
("O argumento de Śāntideva nega que:",["ser «meu» baste para que um sofrimento conte mais","o sofrimento exista","haja outros","a compaixão seja possível"],"Igualdade de si e do outro.","c12",A_),
("Ubuntu e comunitarismo moderado concordam que:",["a pessoa se forma em relações com outros","o indivíduo não tem valor","direitos são sempre nulos","a ética é privada"],"Constituição relacional.","c08",I),
("Se alguém aceita as premissas de Singer e rejeita a conclusão, deve:",["mostrar que o argumento é inválido ou rever uma premissa","apenas dizer que é incômodo","mudar de assunto","nada: conclusões são livres"],"Exigência de coerência.","c12",C),
("Thomson usa o violinista para testar:",["a inferência do direito à vida à proibição","a definição de música","a lei universal","a teoria do erro"],"Concessão argumentativa.","c12",A_),
("Jonas propõe uma ética sensível a:",["efeitos remotos e irreversíveis","somente atos entre vizinhos","prazeres imediatos","ritos antigos"],"Princípio responsabilidade.","c08",K),
("Um bom comparativo entre teorias de tradições diferentes:",["explicita o critério e reconhece o que não se traduz","declara uma superior de saída","ignora os textos","conta apenas semelhanças"],"Método.","c13",C)]
qs=[SC(uid,i,p,o,"a",e,[c],(d,)) for i,(p,o,e,c,d) in enumerate(F,1)]
qs.append(DQ(uid,len(qs)+1,"ARGUMENT_CONSTRUCTION","Escolha um caso e analise-o por duas teorias da disciplina. Diga onde divergem, qual razão lhe parece mais forte e que objeção ela enfrenta.",
 ["Descreve o caso sem viesar.","Aplica duas teorias com fidelidade.","Argumenta por uma avaliação.","Enfrenta uma objeção."],"rub.argumento","Avalia-se o raciocínio, não a posição.",["c12","c08"],("ARGUMENTATION","INTELLECTUAL_PRODUCTION")))
qs=[shuffle(q) for q in qs]
dump('assessments/F10/final.json',{"fileType":"assessments","disciplineId":"disc.f10","assessments":[A(uid,"Avaliação final — Ética",qs,kind="MIXED",rubric="rub.argumento",instr="Avaliação final da disciplina. Responda primeiro às questões objetivas (mínimo de 70%). Depois escreva a resposta discursiva; os pontos esperados e a rubrica aparecem depois do envio, para a sua autoavaliação.",scope=("DISCIPLINE","disc.f10"))]})
p=ROOT+'/curation.json'; c=json.load(open(p))
c["femaleAuthoredBooks"]+=["book.anscombe.modern","book.hursthouse.virtue","book.gilligan.voice","book.korsgaard.lying","book.thomson.abortion"]
c["notes"]+=" Em F10, contam para D-8 Anscombe, Hursthouse, Gilligan, Korsgaard e Thomson."
dump('curation.json',c)
