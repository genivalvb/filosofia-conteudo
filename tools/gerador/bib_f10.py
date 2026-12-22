import common
common.LOTE="F10"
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
# virtudes
X("aristoteles.etica-nicomaco","2-virtude","Livro II, caps. 1, 4–6 (hábito, escolha e meio-termo)")
X("aristoteles.etica-nicomaco","6-phronesis","Livro VI, caps. 5, 7–8 e 12–13 (sabedoria prática)")
X("aristoteles.etica-nicomaco","8-amizade","Livro VIII, caps. 1–4 (amizade)")
W("anscombe.modern",["G. E. M. Anscombe"],"A filosofia moral moderna","Modern Moral Philosophy","inglês","1958","ARTIGO","Analítica","EUR","integral","artigo inteiro")
W("hursthouse.virtue",["Rosalind Hursthouse"],"Sobre a ética das virtudes","On Virtue Ethics","inglês","1999","OBRA","Ética das virtudes","EUR","1-3","introdução e capítulos 1 a 3 (ação correta, dilemas)")
# deontologia
W("kant.fundamentacao",["Immanuel Kant"],"Fundamentação da metafísica dos costumes","Grundlegung zur Metaphysik der Sitten","alemão","1785","TRATADO","Filosofia crítica","EUR","1","primeira seção (Ak. IV 393–405)",period="Modernidade")
X("kant.fundamentacao","2-universal","segunda seção, a fórmula da lei universal e os quatro exemplos (Ak. IV 412–424)")
X("kant.fundamentacao","2-humanidade","segunda seção, a fórmula da humanidade e a autonomia (Ak. IV 427–440)")
W("ross.right",["W. D. Ross"],"O justo e o bom","The Right and the Good","inglês","1930","OBRA","Intuicionismo","EUR","2","capítulo 2 (o que torna atos corretos; deveres prima facie)")
W("korsgaard.lying",["Christine M. Korsgaard"],"O direito de mentir: Kant e o trato com o mal","The Right to Lie: Kant on Dealing with Evil","inglês","1986","ARTIGO","Kantiana","EUR","integral","artigo inteiro (Philosophy and Public Affairs)")
# consequencialismo
W("bentham.principles",["Jeremy Bentham"],"Uma introdução aos princípios da moral e da legislação","An Introduction to the Principles of Morals and Legislation","inglês","1789","OBRA","Utilitarismo","EUR","1-4","capítulos 1 e 4",period="Modernidade")
W("mill.utilitarismo",["John Stuart Mill"],"Utilitarismo","Utilitarianism","inglês","1861","OBRA","Utilitarismo","EUR","2-4","capítulos 2 e 4",period="Século XIX")
X("mill.utilitarismo","5","capítulo 5 (justiça e utilidade)")
W("williams.critique",["Bernard Williams"],"Uma crítica do utilitarismo","A Critique of Utilitarianism","inglês","1973","CAPITULO","Analítica","EUR","integridade","§§ 3 e 5 (casos de George e Jim; integridade; numeração a conferir) (em Utilitarianism: For and Against)")
# teoria
W("scanlon.owe",["T. M. Scanlon"],"O que devemos uns aos outros","What We Owe to Each Other","inglês","1998","OBRA","Contratualismo","EUR","4-5","capítulo 4, § 1, e capítulo 5, §§ 1 e 9 (numeração a conferir)")
W("moore.principia",["G. E. Moore"],"Princípios éticos","Principia Ethica","inglês","1903","OBRA","Analítica","EUR","1","capítulo 1, §§ 5–14 (a indefinibilidade do bom e a falácia naturalista)")
W("mackie.ethics",["J. L. Mackie"],"Ética: inventando o certo e o errado","Ethics: Inventing Right and Wrong","inglês","1977","OBRA","Analítica","EUR","1","capítulo 1 (o argumento da relatividade e o da estranheza)")
W("levinas.totalidade",["Emmanuel Levinas"],"Totalidade e infinito","Totalité et infini","francês","1961","OBRA","Fenomenologia","EUR","rosto","Seção III (O rosto e a exterioridade), parte B (O rosto e a ética)")
# tradições
X("confucio.analectos","ren-li","passagens sobre ren e li: 3.3; 4.15; 6.30; 12.1–3; 15.24","Numeração usual por livro e capítulo; pode variar entre traduções")
W("santideva.bodhi",["Śāntideva"],"A entrada na conduta do bodisatva","Bodhicaryāvatāra","sânscrito","séc. VIII","POEMA","Budista (Madhyamaka)","IND","8","capítulo 8, versos sobre a igualdade e a troca de si e do outro (c. 89–140)",period="Período clássico indiano")
W("ramose.ubuntu",["Mogobe B. Ramose"],"Filosofia africana por meio do ubuntu","African Philosophy through Ubuntu","inglês","1999","OBRA","Filosofia africana (ubuntu)","AFR","ubuntu","capítulo 3 (a filosofia do ubuntu); numeração e título a conferir no sumário")
W("metz.toward",["Thaddeus Metz"],"Rumo a uma teoria moral africana","Toward an African Moral Theory","inglês","2007","ARTIGO","Filosofia africana (ubuntu)","AFR","integral","artigo inteiro (Journal of Political Philosophy)",period="Século XXI")
W("gyekye.tradition",["Kwame Gyekye"],"Tradição e modernidade: reflexões filosóficas sobre a experiência africana","Tradition and Modernity: Philosophical Reflections on the African Experience","inglês","1997","OBRA","Filosofia africana (Akan)","AFR","comunidade","capítulo sobre pessoa e comunidade (o comunitarismo moderado)")
# aplicada
W("singer.famine",["Peter Singer"],"Fome, riqueza e moralidade","Famine, Affluence, and Morality","inglês","1972","ARTIGO","Analítica","EUR","integral","artigo inteiro (Philosophy and Public Affairs)")
W("thomson.abortion",["Judith Jarvis Thomson"],"Uma defesa do aborto","A Defense of Abortion","inglês","1971","ARTIGO","Analítica","EUR","integral","artigo inteiro (Philosophy and Public Affairs)")
W("jonas.responsabilidade",["Hans Jonas"],"O princípio responsabilidade","Das Prinzip Verantwortung","alemão","1979","OBRA","Fenomenologia e filosofia da técnica","EUR","1-2","capítulos 1 e 2 (a natureza alterada do agir humano, o novo imperativo e a heurística do mau prognóstico)")
W("gilligan.voice",["Carol Gilligan"],"Uma voz diferente","In a Different Voice","inglês","1982","OBRA","Ética do cuidado","EUR","1-2","introdução e capítulos 1 e 2")
W("kant.mentir",["Immanuel Kant"],"Sobre um suposto direito de mentir por amor à humanidade","Über ein vermeintes Recht aus Menschenliebe zu lügen","alemão","1797","ENSAIO","Filosofia crítica","EUR","integral","ensaio inteiro (Ak. VIII 423–430)",period="Modernidade")
W("marquis.abortion",["Don Marquis"],"Por que o aborto é imoral","Why Abortion Is Immoral","inglês","1989","ARTIGO","Analítica","EUR","integral","artigo inteiro (Journal of Philosophy 86, n. 4, p. 183–202)")
W("sutta.an6-63",["Cânone páli (discurso atribuído ao Buda)"],"Discurso penetrante (Nibbedhika Sutta)","Nibbedhika Sutta","páli","transmissão oral; fixação escrita posterior","SUTRA","Budista (Theravāda)","IND","cetana","AN 6.63, passagem sobre a intenção como kamma",period="Antiguidade")
X("kripke.naming","termos-naturais","conferência III (identidades teóricas, como água e H₂O)")
TIT={"levinas":("levinas","Emmanuel Levinas"),"ethics-virtue":("virtudes","Virtue Ethics"),"ethics-deontological":("deontologia","Deontological Ethics"),"consequentialism":("consequencialismo","Consequentialism"),"contractualism":("contratualismo","Contractualism"),"metaethics":("metaetica","Metaethics"),"african-ethics":("africana","African Ethics"),"ethics-chinese":("chinesa","Chinese Ethics"),"ethics-indian-buddhism":("budista","Ethics in Indian and Tibetan Buddhism"),"feminism-ethics":("cuidado","Feminist Ethics")}
for slug,(k,t) in TIT.items():
    B("book.sep."+k,["Stanford Encyclopedia of Philosophy"],"Verbete "+t,t,"inglês","séc. XXI","ENCICLOPEDIA",S,"Obra de referência","EUR","Século XXI")
    R("ref.sep."+k+".sel","book.sep."+k,"verbete inteiro",S,"URL https://plato.stanford.edu/entries/"+slug+"/ de memória; a conferir")
dump('bibliography/f10.json',{"fileType":"bibliography","books":books,"editions":[],"references":refs})
