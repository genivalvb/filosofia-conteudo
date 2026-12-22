import common
common.LOTE="F06"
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
K="Existencialismo"; SK=["Søren Kierkegaard"]
W("kierkegaard.ou-ou",SK,"Ou isto ou aquilo (Ou-Ou)","Enten–Eller","dinamarquês","1843","OBRA",K,"EUR","equilibrio","parte II, «O equilíbrio entre o estético e o ético na formação da personalidade»",period="Século XIX",notes="Publicada sob o pseudônimo Victor Eremita como editor; a parte II é atribuída ao assessor Wilhelm.")
W("kierkegaard.temor",SK,"Temor e tremor","Frygt og Bæven","dinamarquês","1843","OBRA",K,"EUR","problema1","«Atmosfera» (ou «Prelúdio», conforme a tradução), Problema I e Problema III (o silêncio de Abraão)",period="Século XIX",notes="Pseudônimo Johannes de Silentio.")
W("kierkegaard.angustia",SK,"O conceito de angústia","Begrebet Angest","dinamarquês","1844","OBRA",K,"EUR","cap1","capítulo I, em especial § 5, e capítulo II, § 2",period="Século XIX",notes="Pseudônimo Vigilius Haufniensis.")
W("kierkegaard.posescrito",SK,"Pós-escrito conclusivo não científico","Afsluttende uvidenskabelig Efterskrift","dinamarquês","1846","OBRA",K,"EUR","verdade","parte II, seção sobre a verdade subjetiva («a subjetividade é a verdade»)",period="Século XIX",notes="Pseudônimo Johannes Climacus.")
H=["Martin Heidegger"]
W("heidegger.ser-tempo",H,"Ser e tempo","Sein und Zeit","alemão","1927","OBRA","Fenomenologia","EUR","12-18","§§ 12–18 (ser-no-mundo, utensílio e mundanidade)")
X("heidegger.ser-tempo","27-41","§ 27 (o impessoal) e §§ 39–41 (angústia e cuidado)")
X("heidegger.ser-tempo","46-60","§§ 50–53 (ser-para-a-morte), §§ 54–60 (consciência e decisão) e § 62 (decisão antecipadora)")
W("sartre.ser-nada",["Jean-Paul Sartre"],"O ser e o nada","L'être et le néant","francês","1943","OBRA",K,"EUR","ma-fe","primeira parte, capítulo 2 (a má-fé)")
W("beauvoir.ambiguidade",["Simone de Beauvoir"],"Por uma moral da ambiguidade","Pour une morale de l'ambiguïté","francês","1947","OBRA",K,"EUR","1-2","partes I e II e, na parte III, a seção sobre liberdade e libertação (a conferir em edição)")
W("beauvoir.segundo-sexo",["Simone de Beauvoir"],"O segundo sexo","Le deuxième sexe","francês","1949","OBRA",K,"EUR","introducao","introdução do volume I e abertura do capítulo 1 (Infância) do volume II")
W("camus.sisifo",["Albert Camus"],"O mito de Sísifo","Le mythe de Sisyphe","francês","1942","ENSAIO","Filosofia do absurdo","EUR","sel","«Um raciocínio absurdo» e o capítulo final, «O mito de Sísifo»")
W("camus.revoltado",["Albert Camus"],"O homem revoltado","L'homme révolté","francês","1951","ENSAIO","Filosofia do absurdo","EUR","intro","introdução, parte I e parte V («O pensamento do meio-dia»)")
W("fanon.peau",["Frantz Fanon"],"Pele negra, máscaras brancas","Peau noire, masques blancs","francês","1952","OBRA","Pensamento anticolonial","LAT","intro-5","introdução e capítulo 5 (a experiência vivida do negro)",notes="Fanon nasceu na Martinica.")
W("nishitani.religiao",["Keiji Nishitani"],"O que é a religião? (A religião e o nada)","Shūkyō to wa nanika","japonês","1961","OBRA","Escola de Kyoto","JPN","1","capítulo 1 (o que é a religião?)",notes="Tradução inglesa: Religion and Nothingness (1982).")
X("nishitani.religiao","3","capítulo 3 (niilidade e śūnyatā)")
for slug,k,t in (("kierkegaard","kierkegaard","Søren Kierkegaard"),("heidegger","heidegger","Martin Heidegger"),("sartre","sartre","Jean-Paul Sartre"),("beauvoir","beauvoir","Simone de Beauvoir"),("camus","camus","Albert Camus"),("frantz-fanon","fanon","Frantz Fanon"),("existentialism","existencialismo","Existentialism")):
    B("book.sep.e-"+k,["Stanford Encyclopedia of Philosophy"],"Verbete "+t,t,"inglês","séc. XXI","ENCICLOPEDIA",S,"Obra de referência","OUT","Século XXI")
    R("ref.sep.e-"+k+".sel","book.sep.e-"+k,"verbete inteiro",S,"URL https://plato.stanford.edu/entries/"+slug+"/ de memória; a conferir")
    refs[-1]["verification"]["status"]="UNVERIFIED"
dump('bibliography/f06.json',{"fileType":"bibliography","books":books,"editions":[],"references":refs})
