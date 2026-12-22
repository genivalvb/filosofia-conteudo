import common
common.LOTE="F13"
from common import *
books=[]; refs=[]
def B(id,authors,titlePt,orig,lang,date,wt,src,trad,region,period=None,notes=None):
    b={"id":id,"authors":authors,"titlePt":titlePt,"titleOriginal":orig,"originalLanguage":lang,"originalDate":date,"workType":wt,"sourceType":src,"tradition":trad,"region":region}
    if period: b["period"]=period
    if notes: b["notes"]=notes
    books.append(b)
def R(id,book,loc,src,source):
    refs.append({"id":id,"bookId":book,"locator":loc,"sourceType":src,"verification":ver(source,id)})
P,S='PRIMARY','SECONDARY'
A="Localizador de memória; a conferir em edição"
def W(key,author,pt,orig,lang,date,wt,trad,region,ref,loc,source=A,period="Século XX",notes=None,src=P):
    B("book."+key,author,pt,orig,lang,date,wt,src,trad,region,period,notes)
    R("ref."+key+"."+ref,"book."+key,loc,src,source)
F="Filosofia da ciência"
W("strawson.logical-theory",["P. F. Strawson"],"Introdução à teoria lógica","Introduction to Logical Theory","inglês","1952","OBRA","Analítica","EUR","cap9","capítulo 9, parte II (a «justificação» da indução)")
W("reichenbach.experience",["Hans Reichenbach"],"Experiência e previsão","Experience and Prediction","inglês","1938","OBRA",F,"EUR","inducao","capítulo 5, seções sobre a justificação pragmática da indução")
W("popper.logic",["Karl Popper"],"A lógica da pesquisa científica","Logik der Forschung","alemão","1934","OBRA","Racionalismo crítico","EUR","1-4","capítulos 1 (problemas fundamentais) e 4 (falseabilidade)")
W("carnap.testability",["Rudolf Carnap"],"Testabilidade e significado","Testability and Meaning","inglês","1936-1937","ARTIGO","Empirismo lógico","EUR","intro","introdução e primeira parte")
W("kuhn.structure",["Thomas S. Kuhn"],"A estrutura das revoluções científicas","The Structure of Scientific Revolutions","inglês","1962","OBRA",F,"EUR","normal","capítulos 2 a 4 (ciência normal) e 6 a 8 (anomalia e crise)",notes="Autor estadunidense.")
R("ref.kuhn.structure.debate","book.kuhn.structure","capítulos 12 (resolução das revoluções) e 13 (progresso) e posfácio de 1969",P,A)
R("ref.kuhn.structure.revolucao","book.kuhn.structure","capítulos 9 e 10 (revoluções e mudança de visão de mundo)",P,A)
W("lakatos.research",["Imre Lakatos"],"Falseamento e a metodologia dos programas de pesquisa científica","Falsification and the Methodology of Scientific Research Programmes","inglês","1970","CAPITULO",F,"EUR","sel","seções sobre núcleo duro, cinturão protetor e programas progressivos ou degenerativos")
W("feyerabend.method",["Paul Feyerabend"],"Contra o método","Against Method","inglês","1975","OBRA",F,"EUR","intro","introdução, capítulos iniciais sobre «tudo vale» e um dos capítulos sobre Galileu")
W("bachelard.formation",["Gaston Bachelard"],"A formação do espírito científico","La formation de l'esprit scientifique","francês","1938","OBRA","Epistemologia histórica francesa","EUR","cap1","discurso preliminar e capítulo 1 (o obstáculo epistemológico)")
W("canguilhem.normal",["Georges Canguilhem"],"O normal e o patológico","Le normal et le pathologique","francês","1943","OBRA","Epistemologia histórica francesa","EUR","sel","ensaio de 1943, introdução e segunda parte (em especial norma e média)",notes="Tese de 1943: Essai sur quelques problèmes concernant le normal et le pathologique; ampliada em 1966 com o título atual.")
W("hempel.explanation",["Carl G. Hempel","Paul Oppenheim"],"Estudos sobre a lógica da explicação","Studies in the Logic of Explanation","inglês","1948","ARTIGO","Empirismo lógico","EUR","1-4","seções 1 a 4 (o modelo de explicação)")
W("goodman.fact",["Nelson Goodman"],"Fato, ficção e previsão","Fact, Fiction, and Forecast","inglês","1955","OBRA","Analítica","EUR","3","capítulos 3 (o novo enigma da indução) e 4 (projeção e entrincheiramento)",notes="Autor estadunidense.")
W("woodward.making",["James Woodward"],"Fazendo as coisas acontecerem","Making Things Happen","inglês","2003","OBRA",F,"EUR","cap2","capítulos 2 e 3 (manipulação, intervenção e não redução)",period="Século XXI")
W("putnam.mathematics",["Hilary Putnam"],"Matemática, matéria e método","Mathematics, Matter and Method","inglês","1975","OBRA","Analítica","EUR","cap4","capítulo 4 («What is mathematical truth?»), trecho do argumento do milagre")
W("vanfraassen.image",["Bas C. van Fraassen"],"A imagem científica","The Scientific Image","inglês","1980","OBRA",F,"EUR","cap2","capítulo 2 (argumentos sobre realismo e empirismo construtivo)")
W("laudan.confutation",["Larry Laudan"],"Uma refutação do realismo convergente","A Confutation of Convergent Realism","inglês","1981","ARTIGO",F,"EUR","integral","artigo inteiro")
W("hacking.representing",["Ian Hacking"],"Representar e intervir","Representing and Intervening","inglês","1983","OBRA",F,"EUR","exp","parte B (Intervir), sobretudo o capítulo 16 (experimentação e realismo científico)")
W("longino.social",["Helen E. Longino"],"Ciência como conhecimento social","Science as Social Knowledge","inglês","1990","OBRA",F,"EUR","cap4","capítulos 1 (valores constitutivos e contextuais), 3 (evidência e pressupostos) e 4 (valores e objetividade)")
W("haytham.doubts",["Ibn al-Haytham"],"Dúvidas sobre Ptolomeu","al-Shukuk ʿala Batlamyus","árabe","c. 1025-1028","TRATADO","Ciência árabe-islâmica","IJB","prefacio","prefácio (o buscador da verdade e a crítica das autoridades)",period="Idade Média")
W("haytham.optics",["Ibn al-Haytham"],"Livro de óptica","Kitab al-Manazir","árabe","c. 1011-1021","TRATADO","Ciência árabe-islâmica","IJB","1-prefacio","livro I, prefácio (sobre o método de investigação)",period="Idade Média",notes="Há tradução inglesa de A. I. Sabra.")
W("needham.titration",["Joseph Needham"],"A grande titulação","The Grand Titration","inglês","1969","OBRA","História da ciência","EUR","sel","ensaios sobre a ciência na China e a pergunta sobre a revolução científica; a localizar em edição",src=S)
W("kuhn.tension",["Thomas S. Kuhn"],"A tensão essencial","The Essential Tension","inglês","1977","OBRA",F,"EUR","objetividade","ensaio «Objetividade, juízo de valor e escolha de teoria»")
refs[-1]["verification"]["status"]="UNVERIFIED"
for slug,k,t in (("induction-problem","inducao","The Problem of Induction"),("popper","popper","Karl Popper"),("thomas-kuhn","kuhn","Thomas Kuhn"),("scientific-explanation","explicacao","Scientific Explanation"),("scientific-realism","realismo","Scientific Realism"),("scientific-knowledge-social","social","The Social Dimensions of Scientific Knowledge"),("lakatos","lakatos","Imre Lakatos"),("feyerabend","feyerabend","Paul Feyerabend")):
    B("book.sep.d-"+k,["Stanford Encyclopedia of Philosophy"],"Verbete "+t,t,"inglês","séc. XXI","ENCICLOPEDIA",S,"Obra de referência","EUR","Século XXI")
    R("ref.sep.d-"+k+".sel","book.sep.d-"+k,"verbete inteiro",S,"URL https://plato.stanford.edu/entries/"+slug+"/ de memória; a conferir")
    refs[-1]["verification"]["status"]="UNVERIFIED"
dump('bibliography/f13.json',{"fileType":"bibliography","books":books,"editions":[],"references":refs})
