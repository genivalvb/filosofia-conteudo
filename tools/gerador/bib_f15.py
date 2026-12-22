import common
common.LOTE="F15"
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
def W(key,author,pt,orig,lang,date,wt,trad,region,ref,loc,src=P,period="Século XX",notes=None):
    B("book."+key,author,pt,orig,lang,date,wt,src,trad,region,period,notes)
    R("ref."+key+"."+ref,"book."+key,loc,src,A)
W("platao.fedro",["Platão"],"Fedro","Phaidros","grego antigo","séc. IV a.C.","DIALOGO","Platonismo","EUR","264c","264b–266c (a organização do discurso como um ser vivo)",period="Antiguidade")
W("woolf.teto",["Virginia Woolf"],"Um teto todo seu","A Room of One's Own","inglês","1929","ENSAIO","Ensaio moderno","EUR","cap1","capítulo 1")
W("orwell.politics",["George Orwell"],"A política e a língua inglesa","Politics and the English Language","inglês","1946","ENSAIO","Ensaio moderno","EUR","integral","ensaio inteiro")
W("eco.tese",["Umberto Eco"],"Como se faz uma tese","Come si fa una tesi di laurea","italiano","1977","OBRA","Metodologia","EUR","fontes","capítulos III e IV (procura do material; plano de trabalho e fichamento), numeração a conferir em edição",src=S)
W("booth.craft",["Wayne C. Booth","Gregory G. Colomb","Joseph M. Williams"],"A arte da pesquisa","The Craft of Research","inglês","1995","OBRA","Metodologia","EUR","perguntas","partes II e III (perguntas e problemas; tese e argumento), numeração a conferir em edição",src=S)
W("weston.rulebook",["Anthony Weston"],"A construção do argumento","A Rulebook for Arguments","inglês","1986","OBRA","Argumentação","EUR","ensaio","capítulos sobre a redação do ensaio argumentativo (creio serem os capítulos VII a IX), a conferir em edição",src=S)
W("montaigne.ensaios",["Michel de Montaigne"],"Ensaios","Essais","francês","1580","ENSAIO","Humanismo","EUR","seletos","ensaios escolhidos, por exemplo III.2 (\"Do arrependimento\"), numeração a conferir em edição",period="Renascimento")
R("ref.eco.tese.citacao","book.eco.tese","capítulo sobre a redação: citações, paráfrase e plágio (creio ser o capítulo V; conferir em edição)",S,A)
for slug,k,t in (("plagiarism","plagio","Plagiarism"),):
    pass
dump('bibliography/f15.json',{"fileType":"bibliography","books":books,"editions":[],"references":refs})
