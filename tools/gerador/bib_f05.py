import common
common.LOTE="F05"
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
I="Idealismo alemão"
W("fichte.introducao",["Johann Gottlieb Fichte"],"Primeira introdução à Doutrina da ciência","Erste Einleitung in die Wissenschaftslehre","alemão","1797","ENSAIO",I,"EUR","1-6","seções 1 a 6 (idealismo e dogmatismo)",period="Século XVIII")
W("hegel.fenomenologia",["G. W. F. Hegel"],"Fenomenologia do espírito","Phänomenologie des Geistes","alemão","1807","OBRA",I,"EUR","prefacio","prefácio (o verdadeiro é o todo; a substância como sujeito)",period="Século XIX")
X("hegel.fenomenologia","dominacao","seção sobre autoconsciência: dominação e servidão (§§ 178–196 na numeração usual)")
W("hegel.direito",["G. W. F. Hegel"],"Princípios da filosofia do direito","Grundlinien der Philosophie des Rechts","alemão","1820","OBRA",I,"EUR","142-157","§§ 142–157, 182–187 e 257–261 (eticidade, sociedade civil e Estado)",period="Século XIX")
W("schopenhauer.mundo",["Arthur Schopenhauer"],"O mundo como vontade e representação","Die Welt als Wille und Vorstellung","alemão","1818/1819","OBRA","Pós-kantismo","EUR","1-19","tomo I, §§ 1–2, 17–19, 29, 38 e 56–58",period="Século XIX")
W("marx.manuscritos",["Karl Marx"],"Manuscritos econômico-filosóficos de 1844","Ökonomisch-philosophische Manuskripte aus dem Jahre 1844","alemão","1844 (publ. 1932)","OBRA","Materialismo histórico","EUR","alienado","primeiro manuscrito, sobre o trabalho alienado",period="Século XIX")
W("nietzsche.genealogia",["Friedrich Nietzsche"],"Genealogia da moral","Zur Genealogie der Moral","alemão","1887","OBRA","Filosofia da suspeita","EUR","1","prólogo e primeira dissertação",period="Século XIX")
W("nietzsche.gaia",["Friedrich Nietzsche"],"A gaia ciência","Die fröhliche Wissenschaft","alemão","1882","OBRA","Filosofia da suspeita","EUR","125-341","§§ 108, 125 e 341",period="Século XIX")
W("husserl.meditacoes",["Edmund Husserl"],"Meditações cartesianas","Cartesianische Meditationen","alemão","1931 (ed. francesa)","OBRA","Fenomenologia","EUR","1-2","primeira e segunda meditações")
X("merleau.fenomenologia","prefacio-f05","prefácio (o que é a fenomenologia)")
W("gadamer.verdade",["Hans-Georg Gadamer"],"Verdade e método","Wahrheit und Methode","alemão","1960","OBRA","Hermenêutica","EUR","preconceitos","segunda parte, seções sobre o preconceito, a história efeitual e a fusão de horizontes")
W("frege.sinn",["Gottlob Frege"],"Sobre o sentido e a referência","Über Sinn und Bedeutung","alemão","1892","ARTIGO","Analítica","EUR","integral","artigo inteiro",period="Século XIX")
W("russell.denoting",["Bertrand Russell"],"Sobre a denotação","On Denoting","inglês","1905","ARTIGO","Analítica","EUR","integral","artigo inteiro (Mind 14)")
W("wittgenstein.investigacoes",["Ludwig Wittgenstein"],"Investigações filosóficas","Philosophische Untersuchungen","alemão","1953","OBRA","Analítica","EUR","1-43","§§ 1–43 (jogos de linguagem e significado como uso)")
X("wittgenstein.investigacoes","243-275","§§ 243–275 (a linguagem privada)")
X("wittgenstein.tractatus","2-4","proposições 2.1–2.225 e 4.01–4.06 (teoria figurativa)")
W("peirce.clear",["Charles S. Peirce"],"Como tornar claras as nossas ideias","How to Make Our Ideas Clear","inglês","1878","ARTIGO","Pragmatismo","EUR","integral","artigo inteiro",period="Século XIX")
W("dewey.democracy",["John Dewey"],"Democracia e educação","Democracy and Education","inglês","1916","OBRA","Pragmatismo","EUR","7","capítulo 7 (a concepção democrática na educação)")
W("quine.dogmas",["W. V. O. Quine"],"Dois dogmas do empirismo","Two Dogmas of Empiricism","inglês","1951","ARTIGO","Analítica","EUR","integral","artigo inteiro (Philosophical Review 60)")
W("wiredu.universals",["Kwasi Wiredu"],"Universais culturais e particulares: uma perspectiva africana","Cultural Universals and Particulars: An African Perspective","inglês","1996","OBRA","Filosofia africana","AFR","1-3","capítulos sobre universais e comunicação, sobre descolonização conceitual e com exemplos em akan; a conferir no sumário da edição")
W("salazar.existe",["Augusto Salazar Bondy"],"Existe uma filosofia da nossa América?","¿Existe una filosofía de nuestra América?","espanhol","1968","OBRA","Filosofia latino-americana","LAT","integral","livro inteiro (partes sobre autenticidade e dependência)")
W("zea.sinmas",["Leopoldo Zea"],"A filosofia americana como filosofia sem mais","La filosofía americana como filosofía sin más","espanhol","1969","OBRA","Filosofia latino-americana","LAT","integral","livro inteiro (partes sobre a autenticidade)")
W("nishida.bem",["Kitarō Nishida"],"Uma investigação sobre o bem","Zen no kenkyū","japonês","1911","OBRA","Escola de Kyoto","JPN","1","parte I (experiência pura)")
W("tanabe.metanoetica",["Hajime Tanabe"],"A filosofia como metanoética","Zangedō to shite no tetsugaku","japonês","1946","OBRA","Escola de Kyoto","JPN","intro","prefácio e capítulo 1 (metanoética como crítica da razão)")
W("horkheimer.dialetica",["Max Horkheimer","Theodor W. Adorno"],"Dialética do esclarecimento","Dialektik der Aufklärung","alemão","1944 (ed. 1947)","OBRA","Teoria crítica","EUR","cultural","capítulos sobre o conceito de esclarecimento e a indústria cultural")
W("habermas.moderno",["Jürgen Habermas"],"Modernidade: um projeto inacabado","Die Moderne – ein unvollendetes Projekt","alemão","1980","PALESTRA","Teoria crítica","EUR","integral","conferência inteira")
W("foucault.vigiar",["Michel Foucault"],"Vigiar e punir","Surveiller et punir","francês","1975","OBRA","Pós-estruturalismo","EUR","panoptismo","parte III, capítulo sobre o panoptismo")
W("butler.trouble",["Judith Butler"],"Problemas de gênero","Gender Trouble","inglês","1990","OBRA","Pós-estruturalismo","EUR","1","capítulo 1 (sujeitos de sexo, gênero e desejo)")
for slug,k,t in (("johann-fichte","fichte","Johann Gottlieb Fichte"),("hegel","hegel","Georg Wilhelm Friedrich Hegel"),("schopenhauer","schopenhauer","Arthur Schopenhauer"),("marx","marx","Karl Marx"),("nietzsche","nietzsche","Friedrich Nietzsche"),("husserl","husserl","Edmund Husserl"),("hermeneutics","hermeneutica","Hermeneutics"),("frege","frege","Gottlob Frege"),("descriptions","descricoes","Descriptions"),("wittgenstein","wittgenstein","Ludwig Wittgenstein"),("pragmatism","pragmatismo","Pragmatism"),("analytic-synthetic","analitico","The Analytic/Synthetic Distinction"),("africana","africana","Africana Philosophy"),("latin-american-philosophy","latino","Latin American Philosophy"),("kyoto-school","kyoto","The Kyoto School"),("critical-theory","critica","Critical Theory"),("foucault","foucault","Michel Foucault"),("feminism-gender","genero","Feminist Perspectives on Sex and Gender")):
    B("book.sep.c-"+k,["Stanford Encyclopedia of Philosophy"],"Verbete "+t,t,"inglês","séc. XXI","ENCICLOPEDIA",S,"Obra de referência","OUT","Século XXI")
    R("ref.sep.c-"+k+".sel","book.sep.c-"+k,"verbete inteiro",S,"URL https://plato.stanford.edu/entries/"+slug+"/ de memória; a conferir")
    refs[-1]["verification"]["status"]="UNVERIFIED"
dump('bibliography/f05.json',{"fileType":"bibliography","books":books,"editions":[],"references":refs})
