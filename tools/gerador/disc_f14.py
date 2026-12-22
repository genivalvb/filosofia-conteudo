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
dump('disciplines/F14/discipline.json',{"fileType":"discipline","discipline":{
 "id":"disc.f14","code":"F14","axisId":"axis.v","title":"Pensamento Crítico",
 "syllabus":"Reconstrução caridosa de argumentos; evidência, vieses e incerteza; análise crítica de textos; debate estruturado; comparação entre tradições sobre um mesmo problema.",
 "generalObjectives":["Reconstruir e avaliar argumentos de textos filosóficos e públicos.","Julgar evidências e reconhecer limites do próprio julgamento.","Defender, atacar e revisar posições próprias."],
 "specificObjectives":["Explicitar premissas implícitas.","Aplicar a caridade interpretativa.","Usar taxas de base ao avaliar evidência.","Distinguir fato e opinião.","Comparar tradições com critério e limites declarados.","Escrever um ensaio de análise e um comparativo."],
 "competencyIds":["comp.c03","comp.c05","comp.c06","comp.c07","comp.c11","comp.c13","comp.c15"],
 "levelRange":[2,3],"estimatedHours":90,
 "traditions":["Teoria da argumentação","Analítica","Grega clássica","Nyāya","Budista","Confucionismo","Liberalismo","Fenomenologia política"],
 "approvalCriteria":"Domínio (MASTERED) de todas as unidades conforme ASSESSMENT_FRAMEWORK §6.2, aprovação no ensaio comparativo (f14.m05.u04: nível mínimo 2 em cada critério e média mínima 2,5 na rubrica de ensaio, por autoavaliação, ADR-021) e aprovação na avaliação final: mínimo de 70% nas questões objetivas e, na questão discursiva, nível mínimo 2 em cada critério e média mínima 2,5.",
 "sequence":14,"reviewStatus":ST,"modules":[]}})
for i in range(1,6):
    m=json.load(open(f'/home/user/gen/asm_f14_m{i:02d}.json'))
    for a in m: a["questions"]=[shuffle(q) for q in a["questions"]]
    dump(f'assessments/F14/m{i:02d}.json',{"fileType":"assessments","disciplineId":"disc.f14","assessments":m})
uid="f14.final"
K,I,A_,C="KNOWLEDGE","INTERPRETATION","ARGUMENTATION","CRITICAL_ANALYSIS"
F=[("«Choveu, logo o jogo foi adiado.» A premissa implícita é:",["quando chove, o jogo é adiado","todo jogo é adiado","nunca chove em jogos","o jogo causou a chuva"],"Liga o dado à conclusão sem afirmar mais que o necessário.","c05",A_),
("No esquema de Toulmin, a garantia:",["autoriza passar dos dados à conclusão","é o dado observado","é o grau de confiança","é a exceção"],"Os dados sozinhos não dizem por que apoiam a conclusão.","c05",K),
("A caridade interpretativa recomenda:",["a leitura mais coerente que o texto suporta","a leitura mais fácil de refutar","concordar com o autor","ignorar contradições"],"A crítica deve atingir a melhor versão.","c13",I),
("Um argumento válido com conclusão que rejeitamos obriga a:",["rever alguma premissa ou aceitar a conclusão","declará-lo inválido","encerrar o assunto","trocar os termos"],"A validade transmite a verdade das premissas.","c05",A_),
("Doença rara, teste com alguns falsos positivos: um positivo isolado:",["pode deixar a doença ainda improvável","torna a doença certa","não tem valor nenhum","equivale à taxa de base"],"Os falsos positivos podem superar os verdadeiros.","c06",A_),
("Superestimar um risco por causa de relatos vívidos é efeito da:",["disponibilidade","ancoragem","caridade","dedução"],"A facilidade de lembrar substitui a frequência.","c06",K),
("Uma teoria compatível com qualquer resultado:",["não se expõe a teste","é a mais comprovada","é demonstrativa","é necessariamente falsa"],"Nada proíbe, então nada pode contradizê-la.","c13",C),
("Os três casos de Mill no cap. 2 servem para:",["defender a discussão mesmo de opiniões tidas por falsas","proibir opiniões erradas","provar a infalibilidade do Estado","negar que haja verdade"],"Em cada caso há algo a ganhar com o confronto.","c03",I),
("Para Arendt, apagar registros ameaça sobretudo:",["a verdade factual","a verdade matemática","a lógica","o silogismo"],"Fatos dependem de testemunho e registro.","c03",I),
("A vitaṇḍā se caracteriza por:",["atacar sem defender tese própria","buscar a verdade em cooperação","defender uma tese para vencer","demonstrar axiomas"],"É a terceira forma de disputa.","c06",K),
("Quem deve razões numa disputa é, antes de tudo:",["quem afirma","quem pergunta","quem ouve","ninguém"],"É a regra do ônus da prova.","c13",C),
("Diante de boa objeção, restringir a tese é:",["revisão racional","derrota sem valor","falácia","mudança de assunto"],"A tese restrita pode sobreviver à objeção.","c15",C),
("Uma tese examinável é aquela que:",["pode ser negada com razões","só repete o tema","não afirma nada","é verdadeira por definição"],"Sem possibilidade de negação não há exame.","c11",K),
("Comparar por problema exige:",["pergunta comum e critério declarado","mesma língua","mesma época","um vencedor prévio"],"É o que torna a comparação contestável.","c07",A_),
("Hume compara a mente a:",["um feixe de percepções","uma substância simples observada","um carro puxado","um rito"],"Não encontra um eu além das percepções.","c03",K),
("O exemplo do carro no *Milindapañha* mostra que o nome:",["não designa uma peça única entre as partes","designa a roda","é sem sentido","designa uma alma eterna"],"O nome convencional reúne partes sem ser uma delas.","c03",I),
("Uma semelhança entre argumentos de duas tradições:",["não prova, sozinha, influência histórica","prova contato","prova identidade de doutrina","é irrelevante"],"Influência pede evidência histórica.","c13",C),
("«Prove que estou errado», dito sem razão a favor, é:",["inversão do ônus","refutação válida","dedução","caridade"],"A afirmação continua sem apoio.","c06",C),
("Ao analisar um texto, a objeção mais forte costuma:",["partir de compromissos do próprio autor","ignorar o texto","atacar a biografia","repetir o resumo"],"O autor não pode descartá-la sem rever algo seu.","c13",C),
("Numa questão controversa, a avaliação do ensaio recai sobre:",["a qualidade das razões","a posição adotada","o número de adjetivos","a popularidade"],"Neutralidade: avaliam-se raciocínios.","c15",A_)]
qs=[SC(uid,i,p,o,"a",e,[c],(d,)) for i,(p,o,e,c,d) in enumerate(F,1)]
qs.append(DQ(uid,len(qs)+1,"ARGUMENT_CONSTRUCTION","Receba de você mesmo um argumento sobre um tema público, sem identificar pessoas: reconstrua-o, avalie a evidência, proponha a melhor objeção e diga com que confiança sustentaria a conclusão.",
 ["Reconstrução com premissas implícitas.","Avaliação da evidência.","Objeção forte.","Grau de confiança justificado."],"rub.argumento","Avalia-se o raciocínio, não a posição.",["c05","c13","c15"],("INTELLECTUAL_PRODUCTION","CRITICAL_ANALYSIS")))
qs=[shuffle(q) for q in qs]
dump('assessments/F14/final.json',{"fileType":"assessments","disciplineId":"disc.f14","assessments":[A(uid,"Avaliação final — Pensamento Crítico",qs,kind="MIXED",rubric="rub.argumento",instr="Avaliação final da disciplina. Responda primeiro às questões objetivas (mínimo de 70%). Depois escreva a resposta discursiva; os pontos esperados e a rubrica aparecem depois do envio, para a sua autoavaliação.",scope=("DISCIPLINE","disc.f14"))]})
p=ROOT+'/curation.json'; c=json.load(open(p))
c["femaleAuthoredBooks"]+=["book.arendt.truth"]
c["notes"]+=" Em F14, conta para D-8 Arendt."
dump('curation.json',c)
