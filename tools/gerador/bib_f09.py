import common
common.LOTE="F09"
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
W("quine.what",["W. V. O. Quine"],"Sobre o que há","On What There Is","inglês","1948","ARTIGO","Analítica","EUR","integral","artigo inteiro")
X("russell.problemas","cap9","capítulo 9 (o mundo dos universais)")
W("armstrong.universals",["D. M. Armstrong"],"Universais: uma introdução opinativa","Universals: An Opinionated Introduction","inglês","1989","OBRA","Metafísica analítica","EUR","sel","capítulos iniciais (o problema e os nominalismos) e o capítulo sobre o realismo imanente, a localizar em edição")
W("anscombe.causality",["G. E. M. Anscombe"],"Causalidade e determinação","Causality and Determination","inglês","1971","PALESTRA","Analítica","EUR","integral","conferência inteira (Cambridge)")
W("mctaggart.unreality",["J. M. E. McTaggart"],"A irrealidade do tempo","The Unreality of Time","inglês","1908","ARTIGO","Idealismo britânico","EUR","integral","artigo inteiro (Mind 17)")
X("locke.ensaio","2-27","livro II, cap. 27 (identidade e diversidade)")
W("parfit.reasons",["Derek Parfit"],"Razões e pessoas","Reasons and Persons","inglês","1984","OBRA","Analítica","EUR","3-12","parte III, caps. 10 a 12 (o que acreditamos ser; como não somos o que acreditamos)")
W("conway.principles",["Anne Conway"],"Os princípios da mais antiga e moderna filosofia","The Principles of the Most Ancient and Modern Philosophy","inglês (original perdido); 1ª publicação em latim","1690","TRATADO","Filosofia moderna inicial","EUR","6-9","capítulos 6 a 9 (corpo e espírito como de uma mesma substância)",period="Século XVII")
W("ryle.concept",["Gilbert Ryle"],"O conceito de mente","The Concept of Mind","inglês","1949","OBRA","Filosofia da linguagem ordinária","EUR","1","capítulo 1 (o mito de Descartes)")
W("putnam.predicates",["Hilary Putnam"],"Predicados psicológicos","Psychological Predicates","inglês","1967","CAPITULO","Funcionalismo","EUR","integral","texto inteiro (depois republicado como The Nature of Mental States)")
W("nagel.bat",["Thomas Nagel"],"Como é ser um morcego?","What Is It Like to Be a Bat?","inglês","1974","ARTIGO","Analítica","EUR","integral","artigo inteiro (Philosophical Review 83)")
W("jackson.qualia",["Frank Jackson"],"Qualia epifenomenais","Epiphenomenal Qualia","inglês","1982","ARTIGO","Analítica","EUR","integral","artigo inteiro (Philosophical Quarterly 32)")
W("vaninwagen.essay",["Peter van Inwagen"],"Um ensaio sobre o livre-arbítrio","An Essay on Free Will","inglês","1983","OBRA","Analítica","EUR","3","capítulo 3 (os argumentos para o incompatibilismo)")
W("frankfurt.alternate",["Harry Frankfurt"],"Possibilidades alternativas e responsabilidade moral","Alternate Possibilities and Moral Responsibility","inglês","1969","ARTIGO","Analítica","EUR","integral","artigo inteiro (Journal of Philosophy 66)")
W("frankfurt.will",["Harry Frankfurt"],"A liberdade da vontade e o conceito de pessoa","Freedom of the Will and the Concept of a Person","inglês","1971","ARTIGO","Analítica","EUR","integral","artigo inteiro (Journal of Philosophy 68)")
W("strawson.freedom",["P. F. Strawson"],"Liberdade e ressentimento","Freedom and Resentment","inglês","1962","ARTIGO","Analítica","EUR","integral","ensaio inteiro")
W("sartre.humanism",["Jean-Paul Sartre"],"O existencialismo é um humanismo","L'existentialisme est un humanisme","francês","1946","PALESTRA","Existencialismo","EUR","integral","conferência inteira")
W("nagarjuna.mmk",["Nāgārjuna"],"Versos fundamentais do caminho do meio","Mūlamadhyamakakārikā","sânscrito","c. séc. II","TRATADO","Budismo Madhyamaka","IND","1","capítulo 1 (exame das condições)",period="Antiguidade")
X("nagarjuna.mmk","15","capítulo 15 (exame da essência própria)")
X("nagarjuna.mmk","24","capítulo 24 (exame das quatro nobres verdades; originação dependente e vacuidade)")
W("wangbi.laozi",["Wang Bi"],"Comentário ao Laozi","Laozi zhu","chinês clássico","séc. III","TRATADO","Xuanxue (estudo do mistério)","CHN","1-40","comentário aos capítulos 1 e 40 (ser e não-ser)",period="Antiguidade")
X("daodejing","1-11-40","caps. 1, 11 e 40")
X("aristoteles.metafisica","7-1-3","livro VII (Z), caps. 1–3 (o que é substância; sujeito, matéria e forma)")
X("aristoteles.fisica","4-10-14","livro IV, caps. 10–14 (o tempo)")
X("hume.investigacao","8","seção VIII (da liberdade e da necessidade)")
X("aristoteles.de-anima","2-1-4","livro II, caps. 1–4")
for slug,k,t in (("ibn-sina-metaphysics","avicena-metafisica","Ibn Sina's Metaphysics"),("ontological-commitment","compromisso","Ontological Commitment"),("functionalism","funcionalismo","Functionalism")):
    B("book.sep."+k,["Stanford Encyclopedia of Philosophy"],"Verbete "+t,t,"inglês","séc. XXI","ENCICLOPEDIA",S,"Obra de referência","OUT","Século XXI")
    R("ref.sep."+k+".sel","book.sep."+k,"verbete inteiro",S,"URL https://plato.stanford.edu/entries/"+slug+"/ de memória; a conferir")
    refs[-1]["verification"]["status"]="UNVERIFIED"
TIT={"categories":("categorias","Categories"),"properties":("universais","Properties"),"causation-metaphysics":("causalidade","The Metaphysics of Causation"),"time":("tempo","Time"),"identity-personal":("identidade","Personal Identity"),"dualism":("dualismo","Dualism"),"consciousness":("consciencia","Consciousness"),"freewill":("livrearbitrio","Free Will"),"compatibilism":("compatibilismo","Compatibilism"),"nagarjuna":("nagarjuna","Nāgārjuna"),"daoism":("daoismo","Daoism")}
for slug,(k,t) in TIT.items():
    B("book.sep."+k,["Stanford Encyclopedia of Philosophy"],"Verbete "+t,t,"inglês","séc. XXI","ENCICLOPEDIA",S,"Obra de referência","OUT","Século XXI")
    R("ref.sep."+k+".sel","book.sep."+k,"verbete inteiro",S,"URL https://plato.stanford.edu/entries/"+slug+"/ de memória; a conferir")
dump('bibliography/f09.json',{"fileType":"bibliography","books":books,"editions":[],"references":refs})
