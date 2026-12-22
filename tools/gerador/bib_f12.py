import common
common.LOTE="F12"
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
def W(key,author,pt,orig,lang,date,wt,trad,region,ref,loc,source=A,period="Século XX",notes=None):
    B("book."+key,author,pt,orig,lang,date,wt,P,trad,region,period,notes)
    R("ref."+key+"."+ref,"book."+key,loc,P,source)
F="Filosofia da religião"
W("james.varieties",["William James"],"As variedades da experiência religiosa","The Varieties of Religious Experience","inglês","1902","PALESTRA","Pragmatismo","EUR","2","conferência II (circunscrição do tema)",notes="Autor estadunidense.")
R("ref.james.varieties.16","book.james.varieties","conferências XVI e XVII (misticismo)",P,A)
W("durkheim.formas",["Émile Durkheim"],"As formas elementares da vida religiosa","Les formes élémentaires de la vie religieuse","francês","1912","OBRA","Sociologia","EUR","1-1","introdução e livro I, capítulo 1 (definição do fenômeno religioso)")
W("hume.dialogos",["David Hume"],"Diálogos sobre a religião natural","Dialogues Concerning Natural Religion","inglês","1779","OBRA","Empirismo","EUR","2-5","partes II a V (o argumento do desígnio)",period="Século XVIII")
R("ref.hume.dialogos.9","book.hume.dialogos","parte IX (o argumento a priori)",P,A)
R("ref.hume.dialogos.10-11","book.hume.dialogos","partes X e XI (o mal)",P,A)
W("kant.ideal",["Immanuel Kant"],"Crítica da razão pura: o ideal da razão pura","Kritik der reinen Vernunft","alemão","1781; 2ª ed. 1787","TRATADO","Filosofia crítica","EUR","ontologico","Dialética, o ideal: impossibilidade da prova ontológica (B 620–630)","Paginação B; a conferir em edição",period="Século XVIII")
W("leibniz.teodiceia",["G. W. Leibniz"],"Ensaios de teodiceia","Essais de Théodicée","francês","1710","OBRA","Racionalismo","EUR","prefacio-1","prefácio e parte I, §§ 1–10 (Deus como razão primeira das coisas e a escolha do melhor dos mundos)",period="Século XVIII")
W("mackie.evil",["J. L. Mackie"],"Mal e onipotência","Evil and Omnipotence","inglês","1955","ARTIGO","Analítica","EUR","integral","artigo inteiro")
W("plantinga.evil",["Alvin Plantinga"],"Deus, a liberdade e o mal","God, Freedom, and Evil","inglês","1974","OBRA","Analítica","EUR","livre-arbitrio","parte I, seções sobre a defesa do livre-arbítrio",notes="Autor estadunidense.")
W("ricoeur.mal",["Paul Ricœur"],"O mal: um desafio à filosofia e à teologia","Le mal: un défi à la philosophie et à la théologie","francês","1986","ENSAIO","Hermenêutica","EUR","integral","texto inteiro")
W("weil.attente",["Simone Weil"],"Espera de Deus","Attente de Dieu","francês","1950 (póstumo)","ENSAIO","Filosofia religiosa","EUR","malheur","«O amor de Deus e a infelicidade» (L'amour de Dieu et le malheur)")
W("teresa.castelo",["Teresa de Ávila"],"Castelo interior (Moradas)","Castillo interior","espanhol","1577","OBRA","Mística cristã","EUR","moradas-5","quintas moradas, capítulos 1 e 2",period="Século XVI")
W("otto.sagrado",["Rudolf Otto"],"O sagrado","Das Heilige","alemão","1917","OBRA","Fenomenologia da religião","EUR","2-6","capítulos sobre o numinoso, o mysterium tremendum e o fascinans")
W("wittgenstein.crenca",["Ludwig Wittgenstein"],"Conferências sobre crença religiosa","Lectures on Religious Belief","inglês","c. 1938 (publ. 1966)","PALESTRA","Analítica","EUR","1","primeira conferência",notes="Anotações de alunos, publicadas postumamente.")
W("flew.theology",["Antony Flew","R. M. Hare","Basil Mitchell"],"Teologia e falseamento","Theology and Falsification","inglês","1950-1955","ARTIGO","Analítica","EUR","debate","o debate (parábola do jardineiro e respostas)")
W("hick.interpretation",["John Hick"],"Uma interpretação da religião","An Interpretation of Religion","inglês","1989","OBRA","Filosofia da religião","EUR","14","capítulo 14 (a hipótese pluralista) e capítulos sobre o critério soteriológico e ético (conferir numeração na edição)")
W("udayana.kusumanjali",["Udayana"],"Um punhado de flores da lógica","Nyāyakusumāñjali","sânscrito","c. séc. XI","TRATADO","Nyāya","IND","5","quinta seção, argumentos a favor de Īśvara; a localizar em edição",period="Idade Média")
W("dharmakirti.pramana",["Dharmakīrti"],"Comentário sobre os meios de conhecimento","Pramāṇavārttika","sânscrito","séc. VI–VII (datação debatida)","TRATADO","Budista (lógico-epistemológica)","IND","2","capítulo Pramāṇasiddhi, a crítica a um criador permanente; a localizar em edição",period="Antiguidade")
W("xunzi.tianlun",["Xunzi"],"Discurso sobre o Céu","Tian lun","chinês clássico","c. séc. III a.C.","CAPITULO","Confucionismo","CHN","17","capítulo 17 do livro Xunzi",period="Antiguidade")
W("mozi.tianzhi",["Mozi (escola moísta)"],"A vontade do Céu","Tian zhi","chinês clássico","c. séc. V–III a.C.","CAPITULO","Moísmo","CHN","26-28","capítulos 26 a 28",period="Antiguidade")
W("feuerbach.essence",["Ludwig Feuerbach"],"A essência do cristianismo","Das Wesen des Christentums","alemão","1841","OBRA","Pós-hegelianismo","EUR","intro","introdução, capítulos 1 e 2",period="Século XIX")
W("russell.christian",["Bertrand Russell"],"Por que não sou cristão","Why I Am Not a Christian","inglês","1927","PALESTRA","Analítica","EUR","integral","conferência inteira")
W("huxley.agnosticism",["Thomas H. Huxley"],"Agnosticismo","Agnosticism","inglês","1889","ENSAIO","Agnosticismo","EUR","integral","ensaio inteiro",period="Século XIX")
W("pascal.pensees",["Blaise Pascal"],"Pensamentos","Pensées","francês","1670 (póstumo)","OBRA","Apologética cristã","EUR","aposta","fragmento da aposta (Lafuma 418; Brunschvicg 233)",period="Século XVII")
for slug,k,t in (("faith","fe-razao","Faith"),("concept-religion","religiao","The Concept of Religion"),("ontological-arguments","ontologico","Ontological Arguments"),("cosmological-argument","cosmologico","Cosmological Argument"),("evil","mal","The Problem of Evil"),("religious-experience","experiencia","Religious Experience"),("religious-language","linguagem","Religious Language"),("religious-pluralism","pluralismo","Religious Diversity (Pluralism)"),("atheism-agnosticism","ateismo","Atheism and Agnosticism"),("pragmatic-belief-god","pragmatico","Pragmatic Arguments and Belief in God")):
    B("book.sep.r-"+k,["Stanford Encyclopedia of Philosophy"],"Verbete "+t,t,"inglês","séc. XXI","ENCICLOPEDIA",S,"Obra de referência","EUR","Século XXI")
    R("ref.sep.r-"+k+".sel","book.sep.r-"+k,"verbete inteiro",S,"URL https://plato.stanford.edu/entries/"+slug+"/ de memória; a conferir")
    refs[-1]["verification"]["status"]="UNVERIFIED"
R("ref.tomas.st.1-13-5","book.tomas.suma-teologica","I, q. 13, a. 5 (se o que se diz de Deus e das criaturas se diz univocamente)",P,A)
R("ref.ramanuja.sribhasya.1-1-1-avidya","book.ramanuja.sribhasya","comentário a 1.1.1, seleção: a crítica à doutrina da avidyā (conferir paginação)",P,A)
for key,title,url in (("dharmakirti","Verbete Dharmakīrti","https://plato.stanford.edu/entries/dharmakiirti/"),("mohism","Verbete Mohism","https://plato.stanford.edu/entries/mohism/"),("xunzi","Verbete Xunzi","https://plato.stanford.edu/entries/xunzi/")):
    B("book.sep.r-"+key,["Stanford Encyclopedia of Philosophy"],title,title[8:],"inglês","séc. XXI","ENCICLOPEDIA",S,"Obra de referência","EUR","Século XXI")
    R("ref.sep.r-"+key+".sel","book.sep.r-"+key,"verbete inteiro",S,"URL "+url+" de memória; a conferir")
    refs[-1]["verification"]["status"]="UNVERIFIED"
B("book.iep.advaita",["Internet Encyclopedia of Philosophy"],"Verbete Advaita Vedanta","Advaita Vedanta","inglês","séc. XXI","ENCICLOPEDIA",S,"Obra de referência","EUR","Século XXI")
R("ref.iep.advaita.sel","book.iep.advaita","verbete inteiro",S,"URL https://iep.utm.edu/advaita-vedanta/ de memória; a conferir")
refs[-1]["verification"]["status"]="UNVERIFIED"
dump('bibliography/f12.json',{"fileType":"bibliography","books":books,"editions":[],"references":refs})
