import helpers  # F04 aprovada pela banca (R1, R2 e conferência, 2026-12-21)
from helpers import *
import json, hashlib
def shuffle(q):
    if q["type"] not in ("SINGLE_CHOICE","MULTIPLE_CHOICE","FALLACY_IDENTIFICATION"): return q
    order=sorted(q["options"],key=lambda o:hashlib.sha256((q["id"]+o["id"]).encode()).hexdigest())
    new={o["id"]:"abcde"[i] for i,o in enumerate(order)}
    q["options"]=[{"id":new[o["id"]],"text":o["text"]} for o in order]
    q["answerKey"]=sorted(new[k] for k in q["answerKey"])
    return q
dump('disciplines/F04/discipline.json',{"fileType":"discipline","discipline":{
 "id":"disc.f04","code":"F04","axisId":"axis.i","title":"Filosofia Moderna",
 "syllabus":"Método e revolução científica (Bacon, Galileu, Cavendish); a controvérsia de Valladolid; racionalismo (Descartes, Elisabeth da Boêmia, Spinoza, Leibniz); empirismo (Locke, Astell, Berkeley, Hume); Iluminismo e seus críticos (Du Châtelet, Rousseau, Wollstonecraft); pensamento moderno fora da Europa (Wang Yangming, Mullā Ṣadrā, Zera Yacob, Sor Juana); Kant e a filosofia crítica.",
 "generalObjectives":["Conhecer os problemas, autores e correntes da filosofia moderna a partir das fontes primárias.","Interpretar e reconstruir argumentos de textos modernos, inclusive correspondências, diálogos e tratados.","Comparar posições dentro e fora da Europa, indicando os limites da periodização «moderna»."],
 "specificObjectives":["Reconstruir argumentos de Descartes, Spinoza, Leibniz, Locke, Berkeley, Hume e Kant.","Expor o problema da interação levantado por Elisabeth.","Comparar as respostas de Hume e de Kant sobre a causalidade.","Avaliar os argumentos da controvérsia de Valladolid.","Discutir as posições de Cavendish, Astell, Du Châtelet, Wollstonecraft e Sor Juana sobre saber e educação.","Explicar Wang Yangming e Mullā Ṣadrā e examinar o caso de Zera Yacob.","Escrever um ensaio de 1.000 a 1.500 palavras com tese própria e resposta a objeções."],
 "competencyIds":["comp.c01","comp.c02","comp.c03","comp.c04","comp.c07","comp.c09"],
 "levelRange":[1,2],"estimatedHours":150,
 "traditions":["Renascimento e revolução científica","Racionalismo","Empirismo","Iluminismo","Chinesa (neoconfucionismo Ming)","Islâmica (Irã safávida)","Etíope","Novo-hispânica","Filosofia crítica"],
 "approvalCriteria":"Domínio (MASTERED) de todas as unidades conforme ASSESSMENT_FRAMEWORK §6.2, aprovação no ensaio (f04.m04.u04: nível mínimo 2 em cada critério e média mínima 2,5 na rubrica de ensaio, por autoavaliação, ADR-021) e aprovação na avaliação final: mínimo de 70% nas questões objetivas e, na questão de interpretação, nível mínimo 2 em cada critério e média mínima 2,5.",
 "sequence":4,"reviewStatus":ST,"modules":[]}})
for i in range(1,7):
    m=json.load(open(f'/home/user/gen/asm_f04_m{i:02d}.json'))
    for a in m: a["questions"]=[shuffle(q) for q in a["questions"]]
    dump(f'assessments/F04/m{i:02d}.json',{"fileType":"assessments","disciplineId":"disc.f04","assessments":m})
uid="f04.final"
F=[("Para Bacon, os ídolos do teatro são:",["sistemas filosóficos recebidos","ilusões dos sentidos individuais","enganos das palavras","tendências da espécie"],"I, 44.","c02"),
("Galileu sustenta que o livro do universo está escrito:",["em linguagem matemática","em grego","nos textos de Aristóteles","em símbolos místicos"],"§ 6.","c03"),
("Cavendish defende que a matéria:",["se move por si","é puramente passiva","não existe","é só extensão"],"Observations.","c04"),
("Na controvérsia de Valladolid, Las Casas sustentou que:",["a fé se propõe por persuasão","a guerra é o meio de evangelizar","os índios não têm governo","a servidão natural os atinge"],"1550–1551.","c08"),
("O cogito estabelece que:",["existo como coisa que pensa enquanto penso","os corpos existem","Deus não engana","os sentidos são seguros"],"Meditação II.","c09"),
("A objeção de Elisabeth a Descartes diz respeito:",["à interação entre alma imaterial e corpo","à existência do mundo externo","à teoria das cores","à substância única"],"1643.","c03"),
("Para Spinoza, há:",["uma só substância","duas substâncias criadas","infinitas substâncias sem janelas","nenhuma substância"],"Ética I, 14.","c04"),
("A harmonia preestabelecida serve a Leibniz para:",["explicar o acordo sem causalidade entre substâncias","provar o materialismo","negar Deus","fundar a indução"],"Monadologia.","c04"),
("Para Locke, as ideias vêm:",["da experiência: sensação e reflexão","de princípios inatos","só da razão pura","da autoridade"],"II, 1.","c09"),
("Astell atribui a inferioridade intelectual imputada às mulheres principalmente:",["à educação","à natureza da alma","à lei divina","ao clima"],"Proposta.","c03"),
("Berkeley nega:",["a substância material não percebida","os espíritos","as ideias dos sentidos","a existência de Deus"],"Princípios.","c04"),
("A origem da ideia de conexão necessária, para Hume, está:",["no hábito e no sentimento da mente","na percepção de um poder","numa demonstração","na definição"],"Seção VII.","c09"),
("A passagem do «é» ao «deve» é levantada por:",["Hume","Spinoza","Wang Yangming","Du Châtelet"],"Tratado III.1.1.","c05"),
("Du Châtelet defende que as hipóteses:",["são necessárias e se testam pela observação","são sempre ilegítimas","dispensam a experiência","são dogmas"],"Instituições, cap. 4.","c09"),
("A vontade geral, para Rousseau, visa:",["o bem comum","o interesse do mais forte","a soma dos apetites","a glória do príncipe"],"Contrato II, 3.","c08"),
("Wollstonecraft sustenta que a virtude:",["tem um só padrão, fundado na razão","difere por sexo","dispensa instrução","é só obediência"],"Caps. 1–2.","c12"),
("Para Wang Yangming, conhecer genuinamente:",["já inclui agir","precede e dispensa agir","exige só leitura","é impossível"],"Chuanxi lu.","c03"),
("A primazia da existência é tese de:",["Mullā Ṣadrā","Suhrawardī","Berkeley","Locke"],"*Kitāb al-mashāʿir*, capítulos iniciais; ver também *Asfār*.","c04"),
("A autoria da Hatata é:",["debatida","consensualmente etíope","consensualmente de d'Urbino","atribuída hoje, sem disputa, a um escriba do século XIX"],"Historiografia.","c01"),
("Sor Juana argumenta que o estudo profano:",["prepara a teologia","deve ser proibido","só cabe aos homens","é irrelevante"],"Resposta.","c05"),
("Para Kant, espaço e tempo são:",["formas da intuição sensível","coisas em si","conceitos empíricos","substâncias"],"Estética.","c04"),
("Segundo a segunda analogia, o princípio causal vale para:",["os objetos da experiência possível","as coisas em si","apenas a ordem arbitrária das percepções","os atos livres considerados como númenos"],"B 232–256.","c05"),
("Nas antinomias dinâmicas, tese e antítese:",["podem ser ambas verdadeiras em sentidos diferentes","são sempre falsas","são idênticas","são empiricamente testáveis"],"Solução.","c06")]
ARG={
 5:("«Posso duvidar de que tenho um corpo, mas não posso duvidar de que penso enquanto duvido.» O que esse raciocínio, sozinho, autoriza concluir?",["Que existo enquanto penso, sem decidir ainda o que sou quanto ao corpo","Que o corpo não existe","Que os sentidos nunca enganam","Que Deus não pode enganar"],"Alcance do cogito (Med. II).","c05"),
 6:("«Todo movimento requer impulso; o impulso requer contato e extensão; a alma não é extensa.» A conclusão que pressiona Descartes é:",["A alma, assim concebida, não poderia mover o corpo","O corpo não é extenso","A alma é um corpo sutil, como Descartes afirma","Não há movimento voluntário nem involuntário"],"Argumento de Elisabeth, 1643.","c05"),
 9:("Um empirista diz: «Se houvesse princípios inatos, todos os reconheceriam; crianças não os reconhecem. Logo, não há princípios inatos.» A forma do argumento é:",["Negar o consequente (modus tollens)","Afirmar o consequente","Analogia","Indução por enumeração"],"Livro I do Ensaio.","c05"),
 12:("«Sempre que a primeira bola tocou a segunda, esta se moveu.» Para Hume, pode-se concluir disso, por demonstração, que da próxima vez ela tem de se mover?",["Não: que ela não se mova é concebível sem contradição","Sim, desde que os casos observados sejam muito numerosos","Sim, porque vemos na primeira bola o poder de mover a segunda","Não, porque nunca se observou a segunda bola mover-se"],"Seções IV e VII.","c05"),
 14:("Uma hipótese prevê um fenômeno que a observação desmente. Para Du Châtelet, deve-se:",["abandoná-la ou corrigi-la","mantê-la, pois explica outros casos, sem exame","rejeitar toda hipótese daí em diante","preferir a autoridade de quem a propôs"],"Cap. 4.","c09"),
 23:("No rio, vejo o barco primeiro acima e depois abaixo, e não posso inverter a ordem. Kant usa o caso para sustentar que:",["a ordem objetiva supõe uma regra que determina a sucessão","toda ordem de percepções é arbitrária","a causalidade é hábito adquirido ao ver barcos","conhecemos o rio como coisa em si"],"B 232–238.","c05"),
}
qs=[]
for i,(p,o,e,c) in enumerate(F,1):
    if i in ARG:
        p,o,e,c=ARG[i]; qs.append(SC(uid,i,p,o,"a",e,[c],("ARGUMENTATION",)))
    else: qs.append(SC(uid,i,p,o,"a",e,[c],("INTERPRETATION" if i in (2,4,7,13,17,20) else "KNOWLEDGE",)))
n=len(qs)+1
qs.append(DQ(uid,n,"TEXT_INTERPRETATION","Escolha uma passagem e interprete-a: reconstrua o que o texto afirma, situe-o na obra e indique uma leitura debatida, marcando o que é interpretação sua.\n\n- (a) *Meditações* II (o eu pensante).\n- (b) *Ética* I, apêndice (causas finais).\n- (c) *Investigação* VII (conexão necessária).\n- (d) *Discurso sobre a desigualdade*, início da parte II.\n- (e) *Chuanxi lu*, sobre conhecer e agir.\n- (f) *Crítica da razão pura*, prefácio B (a analogia com Copérnico).",
  ["Reconstrói com fidelidade.","Situa na obra.","Apresenta uma leitura debatida sem tratá-la como consenso.","Usa localizadores e distingue texto de interpretação."],
  "rub.interpretacao","Qualquer leitura fundamentada pode obter o nível máximo.",["c03","c04"],("INTERPRETATION","CRITICAL_ANALYSIS")))
fin=A(uid,"Avaliação final — Filosofia Moderna",[shuffle(q) for q in qs],kind="MIXED",rubric="rub.interpretacao",instr="Avaliação final da disciplina, cobrindo os seis módulos. Responda primeiro às questões objetivas (mínimo de 70%). Depois escreva a interpretação de texto; os pontos esperados e a rubrica aparecem depois do envio, para a sua autoavaliação.",scope=("DISCIPLINE","disc.f04"))
dump('assessments/F04/final.json',{"fileType":"assessments","disciplineId":"disc.f04","assessments":[fin]})
p=ROOT+'/curation.json'; c=json.load(open(p))
c["femaleAuthoredBooks"]+=["book.cavendish.observations","book.elisabeth.correspondencia","book.astell.proposal","book.chatelet.institutions","book.wollstonecraft.vindication"]
c["notes"]+=" Em F04, contam para D-8 Cavendish, Elisabeth (correspondência, coautoria com Descartes), Astell, Du Châtelet, Wollstonecraft e Sor Juana."
dump('curation.json',c)
