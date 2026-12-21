import common
common.LOTE="F07"
from common import *
SEP='Stanford Encyclopedia of Philosophy'
books=[]; refs=[]
def B(id,authors,titlePt,orig,lang,date,wt,src,trad,region,period=None,notes=None):
    b={"id":id,"authors":authors,"titlePt":titlePt,"titleOriginal":orig,"originalLanguage":lang,"originalDate":date,"workType":wt,"sourceType":src,"tradition":trad,"region":region}
    if period: b["period"]=period
    if notes: b["notes"]=notes
    books.append(b)
def R(id,book,loc,src,source):
    refs.append({"id":id,"bookId":book,"locator":loc,"sourceType":src,"verification":ver(source,id)})
P,S='PRIMARY','SECONDARY'
GR="Lógica grega clássica"
B("book.aristoteles.analiticos-anteriores",["Aristóteles"],"Analíticos anteriores","Analytika protera","grego antigo","séc. IV a.C.","TRATADO",P,GR,"EUR","Antiguidade",notes="Parte do conjunto de tratados lógicos que a tradição posterior chamou de Órganon.")
B("book.aristoteles.da-interpretacao",["Aristóteles"],"Da interpretação","Peri hermēneias","grego antigo","séc. IV a.C.","TRATADO",P,GR,"EUR","Antiguidade",notes="Parte do Órganon.")
B("book.aristoteles.refutacoes",["Aristóteles"],"Refutações sofísticas","Sophistikoi elenchoi","grego antigo","séc. IV a.C.","TRATADO",P,GR,"EUR","Antiguidade",notes="Parte do Órganon.")
B("book.carroll.tartaruga",["Lewis Carroll (Charles L. Dodgson)"],"O que a Tartaruga disse a Aquiles","What the Tortoise Said to Achilles","inglês","1895 (Mind)","ARTIGO",P,"Lógica britânica do século XIX","EUR","Século XIX")
B("book.frege.conceitografia",["Gottlob Frege"],"Conceitografia","Begriffsschrift, eine der arithmetischen nachgebildete Formelsprache des reinen Denkens","alemão","1879","OBRA",P,"Lógica moderna","EUR","Século XIX")
B("book.wittgenstein.tractatus",["Ludwig Wittgenstein"],"Tractatus logico-philosophicus","Logisch-philosophische Abhandlung","alemão","1921 (edição bilíngue alemão-inglês em 1922)","TRATADO",P,"Filosofia analítica","EUR","Século XX")
B("book.forallx.calgary",["P. D. Magnus","Tim Button","Aaron Thomas-Bolduc","Richard Zach"],"forall x: Calgary — uma introdução à lógica formal (tradução literal do título)","forall x: Calgary. An Introduction to Formal Logic","inglês","versão de Calgary, revista continuamente","MANUAL",S,"Manual de lógica formal (dedução natural no estilo de Fitch)","EUR","Século XXI",notes="Livro aberto, licença Creative Commons Attribution 4.0; remix de forall x (Magnus) e forall x: Cambridge (Button), com material de Cathal Woods, J. Robert Loftis e Robert Trueman. Sem tradução usual em português conhecida pelo autor do lote.")
B("book.ladd-franklin.algebra",["Christine Ladd-Franklin"],"Sobre a álgebra da lógica (tradução literal do título)","On the Algebra of Logic","inglês","1883","CAPITULO",P,"Lógica algébrica do século XIX","EUR","Século XIX",notes="Publicado como Christine Ladd em Studies in Logic, by Members of the Johns Hopkins University, organizado por C. S. Peirce (1883).")
B("book.hume.investigacao",["David Hume"],"Investigação sobre o entendimento humano","An Enquiry concerning Human Understanding","inglês","1748 (título definitivo a partir de 1758)","TRATADO",P,"Empirismo britânico","EUR","Modernidade")
B("book.mill.sistema",["John Stuart Mill"],"Sistema de lógica dedutiva e indutiva","A System of Logic, Ratiocinative and Inductive","inglês","1843","TRATADO",P,"Empirismo britânico","EUR","Século XIX")
B("book.peirce.ilustracoes",["Charles S. Peirce"],"Ilustrações da lógica da ciência (tradução literal do título)","Illustrations of the Logic of Science","inglês","1877–1878 (série de seis artigos na Popular Science Monthly)","ARTIGO",P,"Pragmatismo","EUR","Século XIX",notes="Reunidos depois em Chance, Love, and Logic (1923).")
B("book.locke.ensaio",["John Locke"],"Ensaio sobre o entendimento humano","An Essay concerning Human Understanding","inglês","1689 (datado de 1690)","TRATADO",P,"Empirismo britânico","EUR","Modernidade")
B("book.stebbing.pensar",["L. Susan Stebbing"],"Pensar com propósito (tradução literal do título)","Thinking to Some Purpose","inglês","1939","OBRA",P,"Filosofia analítica britânica","EUR","Século XX",notes="Harmondsworth, Penguin (série Pelican), 1939. Sem tradução usual em português conhecida pelo autor do lote.")
B("book.gangesa.joia",["Gaṅgeśa"],"Joia do pensamento sobre a realidade (tradução literal do título)","Tattvacintāmaṇi","sânscrito","séc. XIV (primeira metade; Mithilā)","TRATADO",P,"Navya-Nyāya","IND","Período clássico tardio indiano",notes="Quatro capítulos, um para cada meio de conhecimento: percepção, inferência, comparação e testemunho.")
B("book.mozi.canones",["Moístas tardios (anônimos)"],"Cânones moístas e textos dialéticos do Mozi","Mojing (Mozi, livros 40–45)","chinês clássico","fim do séc. IV a meados do séc. III a.C. (datação provável)","OBRA",P,"Moísmo tardio","CHN","Período clássico chinês",notes="Seis textos: dois Cânones, duas Explicações, a Seleção Maior (Daqu) e a Seleção Menor (Xiaoqu). O texto transmitido é muito corrompido, e as reconstruções divergem.")
B("book.leibniz.monadologia",["Gottfried Wilhelm Leibniz"],"Monadologia","Monadologie (título dado por editores posteriores)","francês","1714","TRATADO",P,"Racionalismo moderno","EUR","Modernidade")
B("book.barcan.modalidades",["Ruth Barcan Marcus"],"Modalidades e linguagens intensionais (tradução literal do título)","Modalities and Intensional Languages","inglês","1961 (Synthese)","ARTIGO",P,"Lógica modal do século XX","EUR","Século XX")
B("book.godel.completude",["Kurt Gödel"],"A completude dos axiomas do cálculo lógico funcional (tradução literal do título)","Die Vollständigkeit der Axiome des logischen Funktionenkalküls","alemão","1930 (Monatshefte für Mathematik und Physik)","ARTIGO",P,"Lógica matemática","EUR","Século XX",notes="Versão revista da tese de doutorado de 1929 (Universidade de Viena).")
B("book.sep.mohist-canons",["Chris Fraser"],"Cânones moístas (verbete)","Mohist Canons","inglês","século XXI (verbete revisto periodicamente)","ENCICLOPEDIA",S,"Historiografia da filosofia chinesa","EUR","Século XXI",notes=f"{SEP}.")
B("book.sep.gangesa",["Stephen Phillips"],"Gaṅgeśa (verbete)","Gaṅgeśa","inglês","século XXI (verbete revisto periodicamente)","ENCICLOPEDIA",S,"Historiografia da filosofia indiana","EUR","Século XXI",notes=f"{SEP}.")
ST_=f"Corpus aristotélico, paginação Bekker (edições usuais)"
R("ref.aristoteles.analiticos.a1-7","book.aristoteles.analiticos-anteriores","Livro I, caps. 1–7",P,ST_+"; definição de silogismo em 24b18–20")
R("ref.aristoteles.analiticos.a1","book.aristoteles.analiticos-anteriores","Livro I, cap. 1 (definição de silogismo em 24b18–20, paginação Bekker)",P,ST_+"; definição de silogismo em 24b18–20")
R("ref.aristoteles.interpretacao.7-9","book.aristoteles.da-interpretacao","caps. 7 e 9",P,ST_+"; batalha naval no cap. 9")
R("ref.aristoteles.refutacoes.4-5","book.aristoteles.refutacoes","caps. 4–5",P,ST_+"; falácias dependentes e independentes da linguagem")
R("ref.carroll.tartaruga.integral","book.carroll.tartaruga","artigo integral",P,"Mind, n.s., vol. 4, n. 14 (1895); verbete «What the Tortoise Said to Achilles» e cópias digitais do texto (fair-use.org, Mind 1895)")
R("ref.frege.conceitografia.prefacio","book.frege.conceitografia","Prefácio (Vorwort)",P,"Begriffsschrift (1879), prefácio; texto em domínio público")
R("ref.frege.conceitografia.generalidade","book.frege.conceitografia","Parte I, §§ 11–12 (a generalidade)",P,"Begriffsschrift (1879), §§ 11–12; texto em domínio público")
R("ref.wittgenstein.tractatus.4-31","book.wittgenstein.tractatus","proposições 4.31–4.442, 4.46–4.4661 e 5.101",P,"Numeração decimal do próprio autor (independente da edição); tabelas de verdade em 4.31 e 5.101")
R("ref.forallx.tfl","book.forallx.calgary","partes sobre a lógica verofuncional (TFL): conectivos, tabelas de verdade e dedução natural",S,"Página oficial do livro (forallx.openlogicproject.org): autores, licença CC BY 4.0 e temas")
R("ref.forallx.fol","book.forallx.calgary","partes sobre a lógica de primeira ordem (FOL): quantificadores, simbolização, interpretações e dedução natural",S,"Página oficial do livro (forallx.openlogicproject.org)")
R("ref.forallx.meta","book.forallx.calgary","partes avançadas: lógica modal, correção (soundness) e completude funcional",S,"Página oficial do livro (forallx.openlogicproject.org)")
R("ref.ladd-franklin.algebra.integral","book.ladd-franklin.algebra","capítulo integral (a «tríade inconsistente» ou antilogismo)",P,"Studies in Logic (1883), cópia digital no Internet Archive (studiesinlogic00peiruoft); artigo da MAA Convergence sobre o antilogismo de Ladd-Franklin")
R("ref.diogenes.vidas.7-79","book.diogenes.vidas","Livro VII, §§ 79–81 (os cinco indemonstráveis estoicos)",P,"Divisão em livros e parágrafos usual nas edições (independente da edição)")
R("ref.hume.investigacao.4-5","book.hume.investigacao","seções IV e V",P,"Divisão em seções do próprio autor (independente da edição)")
R("ref.mill.sistema.3-8","book.mill.sistema","Livro III, cap. VIII (os quatro métodos de investigação experimental)",P,"Divisão em livros e capítulos do próprio autor")
R("ref.peirce.ilustracoes.3-6","book.peirce.ilustracoes","artigos III («The Doctrine of Chances», 1878) e VI («Deduction, Induction, and Hypothesis», 1878)",P,"Popular Science Monthly: artigo III no vol. 12 (março de 1878) e artigo VI no vol. 13 (agosto de 1878), no Wikisource; Chance, Love, and Logic (Projeto Gutenberg)")
R("ref.locke.ensaio.4-17","book.locke.ensaio","Livro IV, cap. XVII, §§ 19–22",P,"Divisão em livros, capítulos e parágrafos do próprio autor")
R("ref.stebbing.pensar.integral","book.stebbing.pensar","obra integral (a atividade pede ao menos três capítulos, incluindo o primeiro)",P,f"{SEP}, verbete «Susan Stebbing» (dados de publicação: Penguin, 1939); página da reedição Routledge (2022)")
R("ref.nyaya.sutra.1-1-32","book.nyaya.sutra","1.1.32–1.1.39 (os cinco membros da inferência)",P,"Numeração tradicional dos sūtras (livro, parte, sūtra); Internet Encyclopedia of Philosophy, verbete «Nyāya»")
R("ref.nyaya.sutra.1-2","book.nyaya.sutra","1.2.1–1.2.9 (vāda, jalpa, vitaṇḍā e as pseudorrazões)",P,"Numeração tradicional dos sūtras; Internet Encyclopedia of Philosophy, verbete «Nyāya»")
R("ref.gangesa.joia.vyapti","book.gangesa.joia","capítulo da inferência (Anumāna-khaṇḍa), seções sobre a pervasão (vyāpti), entre elas as cinco definições rejeitadas (vyāptipañcaka) e a definição do autor (siddhānta-lakṣaṇa)",P,f"{SEP}, verbete «Gaṅgeśa» (Stephen Phillips); nomes das seções e tradução de referência a conferir em edição")
R("ref.mozi.canones.sel","book.mozi.canones","Cânones e Explicações (livros 40–43), passagens sobre disputa (bian) e tipo (lei); numeração canônica dos cânones (A. C. Graham) a conferir em edição",P,f"{SEP}, verbete «Mohist Canons» (Chris Fraser)")
R("ref.mozi.xiaoqu","book.mozi.canones","Seleção Menor (Xiaoqu, livro 45)",P,f"{SEP}, verbete «Mohist Canons» (Chris Fraser); tradução de referência a conferir em edição")
R("ref.leibniz.monadologia.31-53","book.leibniz.monadologia","§§ 31–36 e 53",P,"Numeração dos parágrafos (independente da edição)")
R("ref.barcan.modalidades.integral","book.barcan.modalidades","artigo integral",P,f"{SEP}, verbete «Ruth Barcan Marcus» (cita as pp. 304 e 319–320 do artigo de 1961)")
R("ref.godel.completude.integral","book.godel.completude","artigo integral",P,"Dados de publicação usuais (Monatshefte für Mathematik und Physik, 1930); conferência pendente")
R("ref.sep.mohist-canons","book.sep.mohist-canons","verbete integral",S,f"{SEP}, página do verbete")
R("ref.sep.gangesa","book.sep.gangesa","verbete integral",S,f"{SEP}, página do verbete")
dump('bibliography/f07.json',{"fileType":"bibliography","books":books,"editions":[],"references":refs})
