from helpers import *
import json
dump('disciplines/F01/discipline.json',{"fileType":"discipline","discipline":{
 "id":"disc.f01","code":"F01","axisId":"axis.i","title":"Introdução à Filosofia",
 "syllabus":"O que é filosofia: a palavra, o espanto e a aporia; Sócrates e a vida examinada; o debate sobre o valor da filosofia e sobre quem pode filosofar. Áreas, problemas e métodos da filosofia, sem hierarquia entre os métodos; pensar por si mesmo diante da ciência, da religião e das autoridades. Como ler, reconstruir com caridade, resumir e anotar um texto filosófico; localizadores canônicos e honestidade intelectual. Filosofia em diferentes culturas: o debate antigo e moderno sobre as origens e os critérios de filosofia, com leituras primárias da China clássica, da Índia e do debate africano do século XX.",
 "generalObjectives":["Compreender o que caracteriza a pergunta e a atitude filosóficas e por que seu valor é discutido.","Adquirir as ferramentas básicas de leitura, reconstrução de argumentos e registro usadas em todo o curso.","Reconhecer que a filosofia se fez em várias tradições e que o próprio conceito de filosofia é objeto de debate."],
 "specificObjectives":["Distinguir perguntas conceituais de perguntas empíricas e de autoridade.","Reconstruir em premissas e conclusão argumentos de textos clássicos curtos (Apologia, Eutífron, Primeira Meditação).","Usar corretamente localizadores canônicos (Stephanus, Bekker, AT, Akademie, livro e capítulo).","Separar citação, paráfrase e comentário nas anotações.","Comparar formulações de tradições diferentes sem tomar uma como medida da outra."],
 "competencyIds":["comp.c01","comp.c02","comp.c03","comp.c04","comp.c05","comp.c14"],
 "levelRange":[1,1],"estimatedHours":60,
 "traditions":["Grega clássica e helenística","Moderna europeia","Chinesa clássica (confucionismo, daoísmo)","Indiana (Upaniṣads, Nyāya)","Africana contemporânea","Novo-hispana (América Latina, séc. XVII)"],
 "approvalCriteria":"Domínio (MASTERED) de todas as unidades conforme ASSESSMENT_FRAMEWORK §6.2 e aprovação na avaliação final da disciplina (objetiva, mínimo de 70%). Ensaio não é exigido em F01 (CURRICULUM §5); as questões discursivas curtas das unidades, corrigidas por rubrica na autoavaliação, integram as avaliações das unidades e, portanto, o domínio.",
 "sequence":1,"reviewStatus":ST,"modules":[]}})
mods=[json.load(open(f'/home/user/gen/asm_m0{i}.json')) for i in (1,2,3,4)]
for i,m in enumerate(mods,1):
    dump(f'assessments/F01/m{i:02d}.json',{"fileType":"assessments","disciplineId":"disc.f01","assessments":m})
uid="f01.final"
fin=A(uid,"Avaliação final — Introdução à Filosofia",[
 SC(uid,1,"Em que texto Sócrates afirma que a vida sem exame não é digna de ser vivida?",["*Eutífron*","*Apologia de Sócrates*","*Teeteto*","*Metafísica*"],"b","*Apologia* 38a.",["c01"]),
 SC(uid,2,"Qual destas perguntas é conceitual?",["Quantos habitantes tem o Brasil?","O que é uma pessoa?","Qual é a capital da Índia?","Quanto custa um livro?"],"b","Pergunta pelo sentido de um conceito e pelos critérios para aplicá-lo.",["c04"]),
 SC(uid,3,"O dilema de Eutífron pergunta se:",["Os deuses existem","O piedoso é amado pelos deuses porque é piedoso, ou é piedoso porque é amado","Sócrates é culpado","A filosofia nasceu na Grécia"],"b","*Eutífron* 10a.",["c03"]),
 SC(uid,4,"Na *Primeira Meditação*, o gênio maligno é:",["Uma crença de Descartes","Uma hipótese para testar o que resiste à dúvida","Um personagem de Platão","Uma divindade grega"],"b","É um experimento mental a serviço da dúvida metódica.",["c03"],("INTERPRETATION",)),
 SC(uid,5,"Para Kant, esclarecimento é:",["A obediência às autoridades","A saída da menoridade da qual o próprio sujeito é culpado","O estudo das ciências naturais","A rejeição da religião"],"b","Definição do início do texto de 1784.",["c01","c03"]),
 SC(uid,6,"Qual autora comparou a filosofia ao encanamento de uma casa?",["Sor Juana Inés de la Cruz","Mary Midgley","Simone de Beauvoir","Hannah Arendt"],"b","Mary Midgley, «Philosophical Plumbing» (1992).",["c01"]),
 SC(uid,7,"Na *Resposta* (1691), Sor Juana Inés de la Cruz defende principalmente:",["O fim dos estudos para as mulheres","O direito das mulheres ao estudo e ao exercício do entendimento","A superioridade da ciência sobre a poesia","A vida monástica sem estudos"],"b","É o eixo da carta.",["c01"]),
 SC(uid,8,"«*Metafísica* 982b12» é uma referência pela paginação de:",["Stephanus","Bekker","Adam e Tannery","Akademie-Ausgabe"],"b","Aristóteles é citado pela paginação de Bekker.",["c03"]),
 SC(uid,9,"No fichamento, a opinião de quem anota deve aparecer:",["Misturada à paráfrase","Marcada como comentário, separada de citação e paráfrase","Entre aspas","Omitida"],"b","Separar as três partes evita plágio involuntário.",["c03"]),
 SC(uid,10,"Qual argumento Diógenes Laércio usa para sustentar a origem grega da filosofia?",["Os gregos escreveram mais livros","O próprio nome «filosofia» recusaria tradução","Os bárbaros não tinham sábios","Pitágoras era egípcio"],"b","Prólogo, §§ 3–4.",["c01","c02"]),
 SC(uid,11,"Em *Analectos* 2.17, saber é:",["Decorar os clássicos","Tomar o que se sabe como sabido e o que não se sabe como não sabido","Obedecer aos ritos","Vencer debates"],"b","Resposta de Confúcio a Zilu.",["c02","c03"]),
 SC(uid,12,"No diálogo do *Zhuangzi* sobre os peixes, quem objeta «você não é peixe; como sabe que os peixes estão alegres?»",["Confúcio","Huizi","Mêncio","Laozi"],"b","Huizi (Hui Shi), amigo de Zhuangzi.",["c02"]),
 MC(uid,13,"Quais são *pramāṇa* no *Nyāya-sūtra*? (marque todas as corretas)",["Percepção","Comparação (analogia)","Testemunho","Intuição mística"],["a","b","c"],"Percepção, inferência, comparação e testemunho.",["c02","c09"]),
 SC(uid,14,"A fórmula *tat tvam asi* aparece em:",["*Nyāya-sūtra* 1.1.3","*Chāndogya Upaniṣad*, Livro 6","*Analectos* 15.24","*Zhuangzi*, cap. 17"],"b","É o refrão do diálogo entre Uddālaka e Śvetaketu.",["c02"]),
 SC(uid,15,"Hountondji critica a etnofilosofia principalmente porque:",["Ela é escrita em francês","Trata a filosofia como visão de mundo coletiva e implícita, misturando antropologia e filosofia","Ela rejeita a tradição","Ela se baseia em entrevistas com sábios"],"b","Para Hountondji, filosofia é discurso explícito de autores que discutem entre si; filosofia africana é o conjunto de textos escritos por africanos e descritos como filosóficos pelos próprios autores. Entrevistas com sábios são o método de Oruka, não da etnofilosofia.",["c02","c03"]),
 SC(uid,16,"O sábio filósofo, na distinção de Odera Oruka, é aquele que:",["Transmite a sabedoria aceita","Examina criticamente as crenças aceitas e as julga pela razão","Tem diploma universitário","Escreve tratados"],"b","O sábio popular transmite; o sábio filósofo examina.",["c02","c04"]),
 TF(uid,17,"Segundo Russell, quando um campo de perguntas passa a admitir respostas seguras, ele tende a se separar da filosofia e virar ciência.",True,"Cap. XV de *Os problemas da filosofia*.",["c03"]),
 TF(uid,18,"O princípio de caridade manda atribuir ao autor a melhor tese possível, mesmo que o texto não a permita.",False,"A caridade escolhe a leitura mais forte entre as que o texto permite.",["c03","c05"])],
 kind="OBJECTIVE",instr="Avaliação final da disciplina, só com questões objetivas, cobrindo os quatro módulos. Mínimo de 70% para aprovação; tentativas ilimitadas.",scope=("DISCIPLINE","disc.f01"))
dump('assessments/F01/final.json',{"fileType":"assessments","disciplineId":"disc.f01","assessments":[fin]})
dump('curation.json',{"fileType":"curation","comparativeUnits":[],"femaleAuthoredBooks":["book.midgley.encanamento","book.sorjuana.resposta"],
 "notes":"Lote F01. Nenhuma unidade de F01 é marcada comparativa (D-4 só se aplica a F07–F13)."})
