import helpers  # F15 aprovada pela banca (R1 e R2, 2026-12-22)
from helpers import *
from helpers import dump, ROOT
import lotdisc, json
K,I,A_,C,P="KNOWLEDGE","INTERPRETATION","ARGUMENTATION","CRITICAL_ANALYSIS","INTELLECTUAL_PRODUCTION"
meta={"id":"disc.f15","code":"F15","axisId":"axis.v","title":"Produção Filosófica",
 "syllabus":"Problema, tese e estrutura do ensaio; pesquisa bibliográfica; citação e honestidade intelectual; revisão de texto; ensaio final de síntese com revisões.",
 "generalObjectives":["Produzir um ensaio filosófico fundamentado.","Pesquisar e citar com honestidade.","Revisar o próprio texto e responder a objeções."],
 "specificObjectives":["Formular problema e tese.","Usar fontes primárias e secundárias.","Estruturar o ensaio e tratar objeções.","Registrar ao menos três revisões do ensaio final."],
 "competencyIds":["comp.c05","comp.c11","comp.c12","comp.c13","comp.c14","comp.c15"],"levelRange":[3,3],"estimatedHours":180,
 "traditions":["Ensaio e metodologia filosófica","Escolástica","Nyāya","Ciência árabe-islâmica"],
 "approvalCriteria":"Domínio (MASTERED) de todas as unidades conforme ASSESSMENT_FRAMEWORK §6.2; ensaio final de síntese (f15.m05.u02) com ao menos três revisões registradas, nível mínimo 2 em cada critério e média mínima 2,5 na rubrica de ensaio (autoavaliação; avaliador externo recomendado, não obrigatório); e avaliação final com mínimo de 70% nas questões objetivas e, nas discursivas, nível mínimo 2 em cada critério e média mínima 2,5.",
 "sequence":15}
F=[("Qual destes é um problema filosófico, e não só um tema?",["Uma ação determinada por causas pode ser livre?","A liberdade na história do pensamento","Liberdade, moral e sociedade em geral","Grandes autores que escreveram sobre liberdade"],"Pergunta com respostas opostas.","c11",A_),
("Uma boa tese é a que:",["afirma e nega algo que se pode discutir","ninguém contesta de modo algum","apenas anuncia o assunto","repete a opinião da maioria"],"Discutível.","c11",A_),
("No artigo de Tomás, as objeções aparecem:",["antes da resposta, apresentando a disputa","só depois da conclusão final","em nenhuma parte do texto","somente nas notas do editor"],"Estrutura.","c13",I),
("A paráfrase de um autor:",["precisa de referência mesmo sem aspas","dispensa referência quando as palavras são todas suas","só precisa de referência se mantiver a ordem das frases","só precisa de referência quando o autor ainda está vivo"],"Honestidade.","c13",C),
("Uma fonte que só se conhece por um comentador deve ser:",["indicada como citada indiretamente","apresentada como lida por inteiro","omitida do texto e da lista","completada com páginas prováveis"],"Honestidade.","c13",C),
("A melhor objeção é aquela que:",["o opositor reconheceria como sua","se vence com uma só frase","atribui ao adversário um erro óbvio","ignora as premissas da tese"],"Critério.","c13",C),
("Restringir a tese diante de uma objeção:",["pode ser uma resposta legítima","é sempre derrota","equivale a abandonar a tese inteira","não muda o que se afirma"],"Resposta.","c12",A_),
("O esboço reverso serve para:",["ver o plano que o texto de fato tem","aumentar o número de citações","corrigir a ortografia","escolher o título"],"Revisão.","c14",I),
("Clareza, segundo a unidade, é:",["não esconder o que se afirma","simplificar o problema até não haver disputa","usar palavras raras","evitar exemplos"],"Definição da unidade, a partir de Orwell.","c14",I),
("A autoavaliação por rubrica fica mais confiável quando:",["cita trechos do texto como evidência","se baseia na impressão geral","ignora os níveis descritos","é feita antes de escrever"],"Evidência.","c15",K),
("No ensaio final, o avaliador externo é:",["recomendado, mas não obrigatório","obrigatório para concluir","dispensado por proibição","um substituto da autoavaliação do estudante"],"É recomendado pelo curso, mas não é condição para concluir.","c14",K),
("O ensaio final exige ao menos:",["três revisões registradas","uma correção ortográfica","um leitor que concorde","dez fontes secundárias"],"Requisito.","c14",K),
("Um aluno diz que mudou só a tipografia e o título em três versões. O correto é que:",["isso não conta como revisão do argumento","são três revisões completas","a disciplina não pede revisão","a última versão é sempre a melhor"],"Revisão é do argumento.","c15",C),
("A conclusão de um bom ensaio:",["diz o que se ganhou e o que fica em aberto","introduz um argumento novo e decisivo","resume cada parte na ordem em que apareceu","abre um problema novo, sem retomar a tese"],"Estrutura.","c14",I),
("Diante de uma referência que não consegue confirmar, o ensaio deve:",["marcá-la como não verificada ou retirá-la","mantê-la e completar de memória o que falta","citar como se conferida","citá-la pela fonte secundária como se a tivesse lido"],"Integridade.","c13",C),
("Os cinco membros do Nyāya incluem:",["tese, razão, exemplo, aplicação e conclusão","título, resumo, corpo, notas e índice","problema, dado, teste, lei e teoria","autor, obra, ano, página e tradutor"],"Argumento.","c05",K),
("Que função cumpre um conectivo como «portanto»?",["ele marca uma relação real de consequência","ele só enfeita o texto","ele indica citação","ele substitui premissas"],"Argumento.","c05",A_),
("O prefácio de Ibn al-Haytham inspira, por extensão, a revisão porque pede ao investigador:",["suspeitar também de si ao criticar","confiar sempre nos antigos","adiar o juízo sem examinar os textos","publicar a primeira versão"],"Autocrítica ao examinar; a aplicação à revisão é extensão do curso.","c15",I)]
DISC=[("ARGUMENT_CONSTRUCTION","Reconstrua o argumento central de seu ensaio final e responda à objeção mais forte que você encontrou.",["Premissas e conclusão.","Objeção forte.","Resposta ou restrição.","Limite."],"rub.argumento","Avalia-se o raciocínio, não a posição.",["c05","c12"],("ARGUMENTATION","INTELLECTUAL_PRODUCTION")),
("SHORT_ANSWER","Que mudança de argumento, feita durante as revisões, mais alterou o ensaio? Explique.",["Identifica a versão.","Descreve a mudança.","Explica a razão.","Avalia o efeito."],"rub.producao-curta","Avalia-se o raciocínio, não a posição.",["c15","c13"],(P,))]
lotdisc.run(helpers,"f15",5,meta,F,DISC)
# Equilíbrio do gabarito da avaliação final (banca R1-10): posição da correta fixada por item.
fp=ROOT+'/assessments/F15/final.json'; fj=json.load(open(fp))
alvo=iter("cadbbdacdbcaadcbdacb")
for a in fj["assessments"]:
    for q in a["questions"]:
        if q["type"]!="SINGLE_CHOICE": continue
        k=next(alvo); opts={o["id"]:o["text"] for o in q["options"]}; cur=q["answerKey"][0]
        opts[cur],opts[k]=opts[k],opts[cur]
        q["options"]=[{"id":i,"text":opts[i]} for i in sorted(opts)]; q["answerKey"]=[k]
dump('assessments/F15/final.json',fj)
mp=ROOT+'/assessments/F15/m02.json'; mj=json.load(open(mp))
alvo=iter("bda")
for q in mj["assessments"][0]["questions"]:
    if q["type"]!="SINGLE_CHOICE": continue
    k=next(alvo); opts={o["id"]:o["text"] for o in q["options"]}; cur=q["answerKey"][0]
    opts[cur],opts[k]=opts[k],opts[cur]
    q["options"]=[{"id":i,"text":opts[i]} for i in sorted(opts)]; q["answerKey"]=[k]
dump('assessments/F15/m02.json',mj)
# Conferência da banca: questões objetivas de lembrança contam como KNOWLEDGE.
LEMBRANCA={"q.f15."+x for x in ("m01.u01.002","m01.u02.001","m02.u01.002","m02.u01.003","m03.u01.002","m04.u01.001","m04.u01.002","m04.u02.002","m05.u01.002","m05.u02.002","final.002","m01.u02.002","m03.u02.002","m03.u02.003","final.007","final.017")}
import glob, os
for fp in sorted(glob.glob(ROOT+'/assessments/F15/*.json')):
    fj=json.load(open(fp))
    for a in fj["assessments"]:
        for q in a["questions"]:
            if q["id"] in LEMBRANCA: q["dimensions"]=["KNOWLEDGE"]
    dump(os.path.relpath(fp,ROOT),fj)
p=ROOT+'/curation.json'; c=json.load(open(p))
c["femaleAuthoredBooks"]=sorted(set(c["femaleAuthoredBooks"]+["book.woolf.teto"]))
c["notes"]+=" Em F15, conta para D-8 Woolf."
dump('curation.json',c)
