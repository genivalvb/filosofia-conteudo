import common
common.LOTE="F14"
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
def X(key,ref,loc,source=A): R(f"ref.{key}.{ref}",f"book.{key}",loc,P,source)
W("toulmin.uses",["Stephen Toulmin"],"Os usos do argumento","The Uses of Argument","inglês","1958","OBRA","Teoria da argumentação","EUR","3","capítulo 3 (o esquema de dados, garantia, apoio, qualificador, refutação e conclusão)")
W("davidson.scheme",["Donald Davidson"],"Sobre a própria ideia de um esquema conceitual","On the Very Idea of a Conceptual Scheme","inglês","1974","ARTIGO","Analítica","EUR","caridade","parte final (a interpretação caridosa e o acordo)")
X("aristoteles.refutacoes","1-3","caps. 1–3 (o que é uma refutação aparente)")
W("tversky.judgment",["Amos Tversky","Daniel Kahneman"],"Julgamento sob incerteza: heurísticas e vieses","Judgment under Uncertainty: Heuristics and Biases","inglês","1974","ARTIGO","Psicologia cognitiva do juízo","EUR","integral","artigo inteiro (Science 185)")
W("popper.conjectures",["Karl Popper"],"Conjecturas e refutações","Conjectures and Refutations","inglês","1963","OBRA","Racionalismo crítico","EUR","1","capítulo 1 (ciência: conjecturas e refutações; o critério de demarcação)")
W("mill.liberty",["John Stuart Mill"],"Sobre a liberdade","On Liberty","inglês","1859","ENSAIO","Liberalismo","EUR","2","capítulo 2 (liberdade de pensamento e discussão)",period="Século XIX")
W("arendt.truth",["Hannah Arendt"],"Verdade e política","Truth and Politics","inglês","1967","ENSAIO","Fenomenologia política","EUR","integral","ensaio inteiro")
W("aristoteles.topicos",["Aristóteles"],"Tópicos","Topika","grego antigo","séc. IV a.C.","TRATADO","Filosofia grega clássica","EUR","1-1","livro I, caps. 1–2 e 11 (argumento dialético e usos)",period="Antiguidade")
X("aristoteles.topicos","8-5","livro VIII, caps. 5 e 14 (regras da discussão e o exercício dos dois lados)")
TIT={"argument":("argumento","Argument and Argumentation"),"bounded-rationality":("vieses","Bounded Rationality"),"pseudo-science":("pseudociencia","Science and Pseudo-Science"),"bayes-theorem":("bayes","Bayes' Theorem"),"fallacies":("falacias","Fallacies"),"comparphil-chiwes":("comparada","Comparative Philosophy: Chinese and Western")}
for slug,(k,t) in TIT.items():
    B("book.sep."+k,["Stanford Encyclopedia of Philosophy"],"Verbete "+t,t,"inglês","séc. XXI","ENCICLOPEDIA",S,"Obra de referência","EUR","Século XXI")
    R("ref.sep."+k+".sel","book.sep."+k,"verbete inteiro",S,"URL https://plato.stanford.edu/entries/"+slug+"/ de memória; a conferir")
dump('bibliography/f14.json',{"fileType":"bibliography","books":books,"editions":[],"references":refs})
