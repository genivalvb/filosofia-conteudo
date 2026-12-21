import helpers  # F03 aprovada pela banca (R1, R2 e conferência, 2026-12-21)
from helpers import *
import json, hashlib
def shuffle(q):
    """Permuta as alternativas de forma determinística (pelo id), para o gabarito não se concentrar numa letra."""
    if q["type"] not in ("SINGLE_CHOICE","MULTIPLE_CHOICE","FALLACY_IDENTIFICATION"): return q
    order=sorted(q["options"],key=lambda o:hashlib.sha256((q["id"]+o["id"]).encode()).hexdigest())
    new={o["id"]:"abcde"[i] for i,o in enumerate(order)}
    q["options"]=[{"id":new[o["id"]],"text":o["text"]} for o in order]
    q["answerKey"]=sorted(new[k] for k in q["answerKey"])
    return q
dump('disciplines/F03/discipline.json',{"fileType":"discipline","discipline":{
 "id":"disc.f03","code":"F03","axisId":"axis.i","title":"Filosofia Medieval",
 "syllabus":"Patrística, Agostinho e Boécio. Filosofia no mundo islâmico: falsafa e kalām, al-Fārābī, o debate de Bagdá sobre lógica e gramática, Ibn Sīnā, al-Ghazālī, Ibn Rushd e Suhrawardī. Filosofia judaica: Saadia Gaon e Maimônides. Escolástica latina: Anselmo e Gaunilo, Heloísa e Abelardo, Hildegarda de Bingen, Tomás de Aquino, Duns Escoto, Ockham e a lógica da suposição e das consequências. Vedānta (Śaṅkara e Rāmānuja) e neoconfucionismo Song (li, qi, investigação das coisas e Zhang Zai). Problemas transversais: universais, fé e razão, e Christine de Pizan.",
 "generalObjectives":["Conhecer os problemas, autores e tradições filosóficas do período a partir das fontes primárias, sem reduzi-lo à filosofia latina.","Interpretar com fidelidade textos de gêneros diversos (tratado, questão disputada, diálogo, carta, visão, comentário).","Comparar posições entre tradições sobre problemas comuns, indicando o que se sabe e o que se discute sobre transmissão e influência."],
 "specificObjectives":["Reconstruir argumentos de Agostinho, Boécio, Ibn Sīnā, al-Ghazālī, Ibn Rushd, Maimônides, Anselmo e Tomás.","Explicar o debate sobre lógica e linguagem em Bagdá e a teoria escolástica da suposição e das consequências.","Comparar Śaṅkara e Rāmānuja e explicar li, qi e a investigação das coisas.","Discutir os universais e a relação entre razão e revelação com tese própria.","Escrever um ensaio de 1.000 a 1.500 palavras com tese, fontes e resposta a objeções."],
 "competencyIds":["comp.c01","comp.c02","comp.c03","comp.c04","comp.c07","comp.c10"],
 "levelRange":[1,2],"estimatedHours":120,
 "traditions":["Patrística latina","Islâmica (falsafa, kalām, iluminacionismo)","Judaica","Escolástica latina","Indiana (Vedānta)","Chinesa (neoconfucionismo)","Humanismo tardo-medieval"],
 "approvalCriteria":"Domínio (MASTERED) de todas as unidades conforme ASSESSMENT_FRAMEWORK §6.2, aprovação no ensaio (f03.m06.u02: nível mínimo 2 em cada critério e média mínima 2,5 na rubrica de ensaio, por autoavaliação, ADR-021) e aprovação na avaliação final: mínimo de 70% nas questões objetivas e, na questão de interpretação, nível mínimo 2 em cada critério e média mínima 2,5.",
 "sequence":3,"reviewStatus":ST,"modules":[]}})
for i in range(1,7):
    m=json.load(open(f'/home/user/gen/asm_f03_m{i:02d}.json'))
    for a in m: a["questions"]=[shuffle(q) for q in a["questions"]]
    dump(f'assessments/F03/m{i:02d}.json',{"fileType":"assessments","disciplineId":"disc.f03","assessments":m})
uid="f03.final"
def S(n,p,o,k,e,c,d=("KNOWLEDGE",)): return SC(uid,n,p,o,k,e,c,d)
qs=[
 S(1,"Em *Confissões* VII, o mal é explicado como:",["Uma substância contrária a Deus","Privação do bem","Ilusão dos sentidos","Obra dos astros"],"b","Caps. 12–16.",["c04"]),
 S(2,"Em *Confissões* XI, a medida do tempo é ligada:",["Ao movimento do sol apenas","A uma distensão da alma: memória, atenção e expectativa","À vontade dos anjos","À linguagem"],"b","Caps. 20–28.",["c03"],("INTERPRETATION",)),
 S(3,"Para Boécio, a eternidade é:",["Um tempo sem começo nem fim","A posse inteira, simultânea e perfeita de uma vida sem fim","O instante presente dos humanos","A memória de Deus"],"b","*Consolação* V, prosa 6.",["c04"]),
 S(4,"No debate de Bagdá, al-Sīrāfī sustenta que a lógica de Aristóteles:",["É uma balança universal","É, no fundo, uma gramática do grego","Foi revelada","Não tem premissas"],"b","Relato de al-Tawḥīdī.",["c03","c05"],("ARGUMENTATION",)),
 S(5,"O homem suspenso de Ibn Sīnā pretende mostrar que alguém sem nenhuma sensação:",["Não saberia nada","Afirmaria a própria existência sem afirmar a do corpo","Afirmaria a existência do mundo","Deixaria de existir"],"b","*Sobre a alma* I.1.",["c05","c03"],("ARGUMENTATION",)),
 S(6,"Na décima sétima questão, al-Ghazālī sustenta que a ligação entre fogo e algodão queimado:",["É necessária por si","Não é necessária: a observação mostra concomitância, não causalidade necessária","É impossível","É conhecida por definição"],"b","*Incoerência*, q. 17.",["c05"],("ARGUMENTATION",)),
 S(7,"Ibn Rushd, no *Discurso decisivo*, sustenta que a verdade:",["É dupla","Não contradiz a verdade","Só vem dos sentidos","Não pode ser ensinada"],"b","Acordo entre demonstração e lei.",["c03","c10"]),
 S(8,"Para Maimônides, a descrição mais adequada da essência divina procede:",["Por atributos afirmativos essenciais","Por negações","Por definição de gênero e diferença","Por imagens corporais"],"b","*Guia* I.58–60.",["c04","c10"]),
 S(9,"A objeção de Gaunilo à prova de Anselmo usa:",["Uma ilha mais excelente que todas","O algodão e o fogo","O navio desconhecido","Um homem no ar"],"a","*Pro insipiente* § 6.",["c05"],("ARGUMENTATION",)),
 S(10,"Para Abelardo, o pecado está:",["No dano causado","No consentimento","Na inclinação","No costume"],"b","*Conhece-te a ti mesmo*, I.",["c03"]),
 S(11,"A primeira via de Tomás parte:",["Da definição de Deus","Do movimento","Da revelação","Da consciência moral"],"b","Suma I, q. 2, a. 3.",["c03"]),
 S(12,"Em «homem é uma espécie», segundo Ockham, o termo «homem» tem suposição:",["Pessoal","Simples","Material","Imprópria"],"b","*Suma de lógica* I.64.",["c05"]),
 S(13,"Para Śaṅkara, a ignorância se manifesta sobretudo como:",["Superposição do não si sobre o si e inversamente","Falta de cumprimento dos ritos","Excesso de inferência","Esquecimento de vidas passadas"],"a","Introdução do *Brahmasūtrabhāṣya*.",["c03"]),
 S(14,"Rāmānuja sustenta que o mundo e as almas:",["São ilusão","São reais e qualificam Brahman","Precedem Brahman","São um só agregado"],"b","Viśiṣṭādvaita.",["c07"]),
 S(15,"No vocabulário neoconfuciano, o padrão que faz cada coisa ser o que é chama-se:",["Qi","Li","Ren","Wu wei"],"b","Par li–qi.",["c04","c02"]),
 S(16,"Qual agrupamento está correto?",["al-Fārābī e Saadia: escolástica latina","Ibn Sīnā e Ibn Rushd: falsafa; Anselmo e Tomás: escolástica latina","Śaṅkara: neoconfucionismo","Zhu Xi: Vedānta"],"b","Tradições do módulo.",["c02","c01"]),
 S(17,"Sobre o começo temporal do mundo, Maimônides e Tomás convergem em que:",["A razão o demonstra","A razão não o demonstra de modo decisivo","A questão é sem sentido","O mundo é eterno"],"b","*Guia* II e Suma I, q. 46.",["c07","c10"],("CRITICAL_ANALYSIS",)),
 S(18,"Christine de Pizan responde à difamação das mulheres sobretudo:",["Recusando todo argumento","Examinando a autoridade, apresentando exemplos e distinguindo natureza e instrução","Apelando só à fé","Silenciando"],"b","*Cidade das damas*, I.",["c05","c03"],("ARGUMENTATION",)),
 S(19,"A noção de ente unívoco é defendida por:",["Duns Escoto","Gaunilo","Suhrawardī","Heloísa"],"a","*Ordinatio* I, d. 3.",["c04"]),
 S(20,"Um critério prudente para afirmar influência de um autor sobre outro é:",["Bastar a semelhança das teses","Haver evidência de acesso ao texto, citação ou transmissão","Serem da mesma religião","Terem vivido em séculos diferentes"],"b","Comparar não é o mesmo que demonstrar dependência.",["c07","c01"],("CRITICAL_ANALYSIS",)),
 S(22,"Entre as fontes do conhecimento de Saadia está:",["A tradição confiável","O sonho","A opinião da maioria","A astrologia"],"a","Tratado introdutório.",["c02"]),
 S(23,"Suhrawardī descreve o conhecimento que temos de nós mesmos como:",["Obtido por definição","Presença do si a si mesmo, sem representação intermediária","Inferido das ações","Recebido por testemunho"],"b","Conhecimento por presença.",["c09"]),
 S(24,"Heloísa, na carta 2, sustenta que a culpa se mede:",["Pelo dano resultante","Pela disposição de quem age","Pela lei civil","Pela opinião pública"],"b","Carta 2.",["c03"],("INTERPRETATION",)),
 DQ(uid,21,"TEXT_INTERPRETATION","Escolha uma passagem e interprete-a: reconstrua o que o texto afirma, situe-o na obra e indique uma leitura debatida, marcando o que é interpretação sua.\n\n- (a) *Confissões* XI, caps. 14–20 (o que é o tempo).\n- (b) Ibn Sīnā, *Sobre a alma* I.1 (o homem suspenso).\n- (c) Suma I-II, q. 94, a. 2 (o primeiro preceito).\n- (d) Śaṅkara, introdução (a superposição).\n- (e) Maimônides, *Guia* I.58–60 (conhecer por negações).\n- (f) Zhang Zai, *Inscrição do Ocidente* (o parentesco entre os seres).",
  ["Reconstrói com fidelidade o que a passagem afirma.","Situa a passagem no argumento da obra.","Apresenta uma leitura debatida sem tratá-la como consenso.","Usa localizadores e distingue texto de interpretação."],
  "rub.interpretacao","Qualquer leitura fundamentada pode obter o nível máximo; não se avalia adesão a doutrinas.",["c03","c04"],("INTERPRETATION","CRITICAL_ANALYSIS"))]
qs.sort(key=lambda q:(q["type"]=="TEXT_INTERPRETATION",q["sequence"]))
for i,q in enumerate(qs,1): q["sequence"]=i
fin=A(uid,"Avaliação final — Filosofia Medieval",[shuffle(q) for q in qs],kind="MIXED",rubric="rub.interpretacao",instr="Avaliação final da disciplina, cobrindo os seis módulos. Responda primeiro às questões objetivas (mínimo de 70%). Depois escreva a interpretação de texto; os pontos esperados e a rubrica aparecem depois do envio, para a sua autoavaliação.",scope=("DISCIPLINE","disc.f03"))
dump('assessments/F03/final.json',{"fileType":"assessments","disciplineId":"disc.f03","assessments":[fin]})
p=ROOT+'/curation.json'; c=json.load(open(p))
c["femaleAuthoredBooks"]+=["book.heloisa.cartas","book.hildegarda.scivias","book.pizan.cidade"]
c["notes"]=c["notes"].replace("Lotes F01, F07 e F02.","Lotes F01, F07, F02 e F03.")+" Em F03, Heloísa (autoria da correspondência debatida), Hildegarda e Christine de Pizan contam para D-8."
dump('curation.json',c)
# ---------- estudo aprofundado: acrescentado a cada unidade antes da avaliação (carga horária, CURRICULUM §5)
SEC={"ref.adamson.islamico.integral","ref.marenbon.medieval.integral","ref.chan.reflections.intro","ref.graham.two.li","ref.deutsch.advaita.integral","ref.lipner.face.integral","ref.newman.sister.intro","ref.browngrant.defence.cidade"}
for i in range(1,7):
    rel=f'disciplines/F03/modules/m{i:02d}.json'; m=json.load(open(ROOT+'/'+rel))
    for u in m["module"]["units"]:
        uid=u["id"][len("unit."):]; tasks=u["tasks"]
        prim=[l["referenceId"] for l in u["referenceLinks"] if l["role"]=="REQUIRED"]
        sec=[l["referenceId"] for l in u["referenceLinks"] if l["referenceId"] in SEC]
        read=next((t["id"] for t in tasks if t["type"]=="READING"),None)
        dep=[{"id":read,"strength":"RECOMMENDED","rationale":"Pressupõe a primeira leitura."}] if read else []
        extra=[T(uid,len(tasks)+1,"INTERPRETATION","Reler um trecho e fazer a ficha analítica","Releitura atenta de um trecho curto da fonte.","Interpretar com fidelidade, separando o texto do comentário.",
          "- Escolha um trecho de até uma página da leitura obrigatória.\n- Parafraseie-o passo a passo, identifique a tese, as razões e os termos cuja tradução pesa no sentido.\n- Termine com uma pergunta que o trecho deixa aberta.\n- Registre no caderno como nota.",45,prim,"Ficha registrada com localizador.","Leitura analítica de um trecho.",["c03","c04"],RS("NOTE"),dep)]
        if sec and not any(t["type"]=="RESEARCH" for t in tasks):
            extra.append(T(uid,len(tasks)+2,"RESEARCH","Confrontar sua leitura com um estudo","Leitura de fonte secundária sobre o tema da unidade.","Usar a literatura secundária sem substituir a fonte.",
              "- Localize, na fonte secundária indicada, o trecho sobre o autor ou o problema da unidade.\n- Registre um ponto em que ela confirma, um em que ela altera a sua leitura e um que você contestaria, com a página ou o capítulo que você de fato consultou.\n- Registre no caderno como nota.",45,sec[:1],"Confronto registrado.","Uso crítico de fonte secundária.",["c01","c02"],RS("NOTE"),dep))
        last=tasks[-1]
        u["tasks"]=tasks[:-1]+extra+[last]
        for n,t in enumerate(u["tasks"],1): t["sequence"]=n
        u["estimatedMinutes"]=sum(t["estimatedMinutes"] for t in u["tasks"])
    dump(rel,m)
