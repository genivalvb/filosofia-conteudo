from common import *
dump('manifest.json',{
 "fileType":"manifest","schemaVersion":1,"packageId":"br.jornada.filosofia.curriculo",
 "packageVersion":"0.7.0-f10","curriculumVersion":"0.1","previousCurriculumVersion":None,"previousPackageVersion":None,
 "releaseChannel":"preview","title":"Filosofia — Jornada do Pensamento: lotes 1 a 7 (F01, F07, F02, F03, F04, F08 e F10 aprovadas pela banca)",
 "language":"pt-BR","createdAt":"2026-12-21T12:00:00Z","minAppVersionCode":1,
 "maintainer":"WBS 5 — repositório de conteúdo","releaseNotes":"WBS 5: F01 (lote 1) e F07 Lógica e Argumentação (lote 2) aprovadas pela banca e, parcialmente, pelo responsável; F02 Filosofia Antiga (lote 3) aprovada pela banca e, parcialmente, pelo responsável; F03 Filosofia Medieval (lote 4) aprovada pela banca (pareceres R1, R2 e conferência), aguardando o responsável. F04 Filosofia Moderna (lote 5) aprovada pela banca e, parcialmente, pelo responsável. F08 Epistemologia (lote 6) aprovada pela banca e, parcialmente, pelo responsável. F10 Ética (lote 7) aprovada pela banca, aguardando aprovação parcial do responsável. Não é o currículo 1.0.",
 "contentLicense":"Texto didático original do projeto; obras citadas pertencem aos seus titulares","retiredIds":[],"files":[],"signature":None})
comps=[
("c01","Compreender a história da Filosofia","Situar autores, obras e problemas no seu contexto histórico e reconhecer continuidades e rupturas entre períodos.","KNOWLEDGE"),
("c02","Identificar períodos e escolas filosóficas","Reconhecer períodos, escolas e tradições, inclusive fora da Europa, e o que as caracteriza.","KNOWLEDGE"),
("c03","Interpretar obras fundamentais","Ler textos filosóficos primários e reconstruir seu sentido, sua estrutura e seus argumentos com fidelidade.","INTERPRETATION"),
("c04","Compreender conceitos filosóficos complexos","Definir, distinguir e aplicar conceitos centrais das diferentes áreas da filosofia.","KNOWLEDGE"),
("c05","Construir argumentos logicamente consistentes","Formular argumentos com premissas explícitas, conclusão clara e ligação lógica entre elas.","ARGUMENTATION"),
("c06","Identificar falácias e contradições","Reconhecer erros de raciocínio, ambiguidades e incoerências em argumentos próprios e alheios.","CRITICAL_ANALYSIS"),
("c07","Comparar sistemas filosóficos","Comparar posições, autores e tradições sobre um mesmo problema, apontando semelhanças e diferenças relevantes.","CRITICAL_ANALYSIS"),
("c08","Analisar problemas éticos, políticos e metafísicos","Examinar problemas centrais dessas áreas e as principais respostas oferecidas a eles.","CRITICAL_ANALYSIS"),
("c09","Examinar concepções de conhecimento","Analisar teorias sobre o que é conhecer, justificar e duvidar.","INTERPRETATION"),
("c10","Compreender perspectivas sobre religião e ciência","Compreender, sem pressupor resposta correta, as principais posições filosóficas sobre religião e sobre ciência.","INTERPRETATION"),
("c11","Formular hipóteses e teses","Delimitar um problema e enunciar uma tese própria, com escopo definido.","INTELLECTUAL_PRODUCTION"),
("c12","Defender posições racionalmente","Sustentar uma posição com razões, sem recorrer a autoridade ou retórica no lugar de argumento.","ARGUMENTATION"),
("c13","Considerar objeções","Formular a objeção mais forte à própria posição e responder a ela.","CRITICAL_ANALYSIS"),
("c14","Produzir ensaios filosóficos","Escrever ensaios com problema, tese, argumentação, objeções e referências.","INTELLECTUAL_PRODUCTION"),
("c15","Desenvolver pensamento independente e fundamentado","Pensar por conta própria a partir das fontes, com rigor e honestidade intelectual.","INTELLECTUAL_PRODUCTION")]
dump('curriculum.json',{
 "fileType":"curriculum","curriculumVersion":"0.1",
 "course":{"id":"course.jornada","title":"Filosofia — Jornada do Pensamento",
  "description":"Formação filosófica independente, com profundidade comparável à graduação, organizada em eixos, disciplinas, módulos, unidades e atividades. Este pacote contém só os primeiros lotes (F01, F07, F02, F03, F04, F08 e F10).",
  "disclaimer":"Formação independente. Não concede diploma, título nem equivalência formal a curso reconhecido pelo MEC."},
 "axes":[{"id":"axis.i","code":"I","title":"Fundamentos históricos","description":"A história da filosofia como história de problemas, autores e tradições, das origens à modernidade.","sequence":1,"disciplineIds":["disc.f01","disc.f02","disc.f03","disc.f04"],"reviewStatus":"APPROVED"},
  {"id":"axis.iii","code":"III","title":"Fundamentos teóricos","description":"As grandes áreas da filosofia estudadas por problemas: lógica, conhecimento, ser, ação e vida política.","sequence":3,"disciplineIds":["disc.f07","disc.f08","disc.f10"],"reviewStatus":"APPROVED"}],
 "competencies":[{"id":"comp."+c,"code":c.upper(),"title":t,"description":d,"primaryDimension":dim} for c,t,d,dim in comps],
 "levels":[{"level":1,"title":"Compreensão","description":"Conhecer períodos, autores, conceitos e obras."},
           {"level":2,"title":"Análise","description":"Comparar posições, reconstruir e criticar argumentos."},
           {"level":3,"title":"Produção intelectual","description":"Formular e defender teses próprias, enfrentando objeções."}],
 "recommendedSequence":["disc.f01","disc.f07","disc.f02","disc.f03","disc.f04","disc.f08","disc.f10"],"prerequisites":[{"id":"prq.f10.from-f02","subjectId":"disc.f10","requiresId":"disc.f02","strength":"STRONG","rationale":"A ética das virtudes supõe a filosofia antiga (CURRICULUM §4)."},{"id":"prq.f10.from-f07","subjectId":"disc.f10","requiresId":"disc.f07","strength":"RECOMMENDED","rationale":"A argumentação ética supõe a lógica (CURRICULUM §4)."},{"id":"prq.f08.from-f07","subjectId":"disc.f08","requiresId":"disc.f07","strength":"STRONG","rationale":"A análise de argumentos epistemológicos supõe a lógica (CURRICULUM §4)."},{"id":"prq.f08.from-f04","subjectId":"disc.f08","requiresId":"disc.f04","strength":"RECOMMENDED","rationale":"Ceticismo, racionalismo e empirismo modernos (CURRICULUM §4)."},{"id":"prq.f04.from-f02","subjectId":"disc.f04","requiresId":"disc.f02","strength":"STRONG","rationale":"Rupturas modernas pressupõem a tradição antiga (CURRICULUM §4)."},{"id":"prq.f04.from-f03","subjectId":"disc.f04","requiresId":"disc.f03","strength":"RECOMMENDED","rationale":"Rupturas modernas pressupõem a escolástica e os debates medievais (CURRICULUM §4)."},{"id":"prq.f07.from-f01","subjectId":"disc.f07","requiresId":"disc.f01","strength":"RECOMMENDED","rationale":"Leitura de textos e noção de argumento vistas em F01; F07 pode ser cursada muito cedo (CURRICULUM §4)."},{"id":"prq.f02.from-f01","subjectId":"disc.f02","requiresId":"disc.f01","strength":"STRONG","rationale":"F01 apresenta a leitura de textos filosóficos e o primeiro contato com Platão, Confúcio, as Upaniṣads e a Nyāya, retomados em F02 (CURRICULUM §4)."},{"id":"prq.f03.from-f02","subjectId":"disc.f03","requiresId":"disc.f02","strength":"STRONG","rationale":"A filosofia medieval retoma e transforma Platão, Aristóteles, o estoicismo e o neoplatonismo (CURRICULUM §4)."}]})
