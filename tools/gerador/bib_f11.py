import common
common.LOTE="F11"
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
X("aristoteles.politica","3","livro III, caps. 1–9 (cidadania, regimes e justiça)")
X("platao.republica","2-4","livro II, 368c–369b; livro IV, 427d–445e")
X("aristoteles.politica","1-caps","livro I, caps. 2–7 e 12–13")
X("locke.governo","2-8","Segundo tratado, cap. 8, §§ 95–99 e 116–122")
X("fanon.damnes","5","capítulo 5 (guerra colonial e transtornos mentais)")
W("wollstonecraft.rights-of-men",["Mary Wollstonecraft"],"Uma vindicação dos direitos dos homens","A Vindication of the Rights of Men","inglês","1790","OBRA","Iluminismo britânico","EUR","sel","trechos sobre herança e direitos; a localizar em edição",period="Século XVIII")
W("arendt.violence",["Hannah Arendt"],"Sobre a violência","On Violence","inglês","1970","ENSAIO","Fenomenologia política","EUR","sel","trechos sobre justificação e legitimidade; a localizar em edição")
W("nozick.anarchy3",["Robert Nozick"],"Anarquia, Estado e utopia (parte I)","Anarchy, State, and Utopia","inglês","1974","OBRA","Libertarismo","EUR","3","parte I, cap. 3 (o Estado mínimo)")
B("book.olivelle.kautilya",["Patrick Olivelle"],"Rei, governo e lei na Índia antiga","King, Governance, and Law in Ancient India: Kauṭilya's Arthaśāstra","inglês","2013","OBRA",S,"Estudo acadêmico","OUT","Século XXI")
R("ref.olivelle.kautilya.intro","book.olivelle.kautilya","introdução",S,"Dados de memória; a conferir")
refs[-1]["verification"]["status"]="UNVERIFIED"
B("book.sep.conservadorismo",["Stanford Encyclopedia of Philosophy"],"Verbete Conservatism","Conservatism","inglês","séc. XXI","ENCICLOPEDIA",S,"Obra de referência","OUT","Século XXI")
R("ref.sep.conservadorismo.sel","book.sep.conservadorismo","verbete inteiro",S,"URL https://plato.stanford.edu/entries/conservatism/ de memória; a conferir")
refs[-1]["verification"]["status"]="UNVERIFIED"
W("agostinho.cidade",["Agostinho de Hipona"],"A cidade de Deus","De civitate Dei","latim","413–426","TRATADO","Patrística","EUR","19","livro XIV, cap. 28; livro XIX, caps. 13, 17, 21 e 24",period="Antiguidade tardia")
W("hobbes.leviathan",["Thomas Hobbes"],"Leviatã","Leviathan","inglês","1651","TRATADO","Filosofia política moderna","EUR","13-17","parte I, cap. 13 a parte II, cap. 18; e cap. 21 (condição natural; a geração do Estado; a liberdade dos súditos)",period="Século XVII")
X("locke.governo","2-5","Segundo tratado, cap. 5 (da propriedade)")
X("locke.governo","2-19","Segundo tratado, cap. 19 (da dissolução do governo)")
W("pateman.contract",["Carole Pateman"],"O contrato sexual","The Sexual Contract","inglês","1988","OBRA","Teoria política feminista","EUR","1","capítulo 1 (contrato e subordinação)")
W("berlin.concepts",["Isaiah Berlin"],"Dois conceitos de liberdade","Two Concepts of Liberty","inglês","1958","PALESTRA","Liberalismo","EUR","integral","conferência inteira")
X("mill.liberty","1","capítulo 1 (introdução; o princípio do dano)")
W("burke.reflections",["Edmund Burke"],"Reflexões sobre a Revolução em França","Reflections on the Revolution in France","inglês","1790","OBRA","Conservadorismo","EUR","sel","passagens sobre a herança dos direitos (entailed inheritance), os «direitos reais dos homens», o preconceito e a sociedade como contrato entre gerações",period="Século XVIII")
W("marx.manifesto",["Karl Marx","Friedrich Engels"],"Manifesto do Partido Comunista","Manifest der Kommunistischen Partei","alemão","1848","OBRA","Socialismo","EUR","1-2","seções I e II",period="Século XIX")
W("marx.gotha",["Karl Marx"],"Crítica do programa de Gotha","Kritik des Gothaer Programms","alemão","1875 (publ. 1891)","OBRA","Socialismo","EUR","1","parte I (distribuição; «a cada um segundo suas necessidades»)",period="Século XIX")
W("pettit.republicanism",["Philip Pettit"],"Republicanismo","Republicanism: A Theory of Freedom and Government","inglês","1997","OBRA","Neorrepublicanismo","EUR","1-2","capítulos 1 e 2 (liberdade como não dominação)")
W("rawls.justice",["John Rawls"],"Uma teoria da justiça","A Theory of Justice","inglês","1971","OBRA","Liberalismo igualitário","EUR","3-11-17","§§ 3, 11–17, 24 e 26 (posição original, véu de ignorância e princípios)")
W("nozick.anarchy",["Robert Nozick"],"Anarquia, Estado e utopia","Anarchy, State, and Utopia","inglês","1974","OBRA","Libertarismo","EUR","7","capítulo 7, primeira seção (teoria da titularidade)")
W("habermas.facticity",["Jürgen Habermas"],"Direito e democracia","Faktizität und Geltung","alemão","1992","OBRA","Teoria crítica","EUR","7","capítulos 7 e 8 (política deliberativa; sociedade civil e esfera pública)")
W("arendt.totalitarianism",["Hannah Arendt"],"Origens do totalitarismo","The Origins of Totalitarianism","inglês","1951","OBRA","Fenomenologia política","EUR","9","parte II, capítulo 9 (o declínio do Estado-nação e o fim dos direitos do homem)")
W("kautilya.arthasastra",["Kauṭilya (atribuído)"],"Arthaśāstra","Arthaśāstra","sânscrito","data debatida (entre c. séc. IV a.C. e os primeiros séculos d.C.)","TRATADO","Arthaśāstra","IND","1","livro I, inclusive 1.19 (formação do rei, ministros, espiões e a felicidade dos súditos)",period="Antiguidade",notes="Autoria e datação debatidas.")
X("mengzi","1b8-7b14","1B.8, 5A.5 e 7B.14 (o tirano deposto; o Céu e o povo; o povo como o mais precioso)")
W("khaldun.muqaddima",["Ibn Khaldūn"],"Prolegômenos (Muqaddima)","al-Muqaddima","árabe","1377","TRATADO","Filosofia da história islâmica","IJB","2","introdução e preliminares do livro I (crítica dos relatos); capítulos 2 e 3 (solidariedade de grupo e dinastia), a localizar em edição",period="Século XIV")
W("fanon.damnes",["Frantz Fanon"],"Os condenados da terra","Les damnés de la terre","francês","1961","OBRA","Pensamento anticolonial","AFR","1","capítulo 1 (sobre a violência)")
W("quijano.coloniality",["Aníbal Quijano"],"Colonialidade do poder, eurocentrismo e América Latina","Colonialidad del poder, eurocentrismo y América Latina","espanhol","2000","CAPITULO","Giro decolonial","LAT","integral","texto inteiro")
W("taiwo.decolonisation",["Olúfẹ́mi Táíwò"],"Contra a descolonização: levando a sério a agência africana","Against Decolonisation: Taking African Agency Seriously","inglês","2022","OBRA","Filosofia africana","AFR","intro","introdução e capítulo 1",period="Século XXI")
for slug,k,t in (("justice","justica","Justice"),("contractarianism","contrato","Contractarianism"),("liberalism","liberalismo","Liberalism"),("republicanism","republicanismo","Republicanism"),("socialism","socialismo","Socialism"),("democracy","democracia","Democracy"),("rights-human","direitos","Human Rights"),("colonialism","colonialismo","Colonialism"),("chinese-social-political","chinesa-politica","Chinese Social and Political Philosophy"),("ibn-khaldun","khaldun","Ibn Khaldun")):
    B("book.sep."+k,["Stanford Encyclopedia of Philosophy"],"Verbete "+t,t,"inglês","séc. XXI","ENCICLOPEDIA",S,"Obra de referência","OUT","Século XXI")
    R("ref.sep."+k+".sel","book.sep."+k,"verbete inteiro",S,"URL https://plato.stanford.edu/entries/"+slug+"/ de memória; a conferir")
    refs[-1]["verification"]["status"]="UNVERIFIED"
dump('bibliography/f11.json',{"fileType":"bibliography","books":books,"editions":[],"references":refs})
