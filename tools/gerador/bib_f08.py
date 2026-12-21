import common
common.LOTE="F08"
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
WEB="Referência de obra conhecida; URL e conteúdo a conferir"
def W(key,author,pt,orig,lang,date,wt,trad,region,ref,loc,source=A,period="Século XX",notes=None):
    B("book."+key,author,pt,orig,lang,date,wt,P,trad,region,period,notes)
    R("ref."+key+"."+ref,"book."+key,loc,P,source)
def X(key,ref,loc,source=A): R(f"ref.{key}.{ref}",f"book.{key}",loc,P,source)
def SEC(key,author,pt,orig,date,pub,loc,wt="OBRA"):
    B("book."+key,[author],pt,orig,"inglês",date,wt,S,"Historiografia e epistemologia contemporânea","OUT","Século XXI",pub)
    R("ref."+key+".sel","book."+key,loc,S,WEB)
X("platao.menon","97-98","97a–98b (opinião verdadeira e ciência; o caminho para Larissa)","Paginação Stephanus")
X("kant.crp","introducao","Introdução (2ª edição), §§ I–II (B 1–6)","Paginação B; a conferir em edição")
W("clifford.ethics",["William K. Clifford"],"A ética da crença","The Ethics of Belief","inglês","1877","ARTIGO","Evidencialismo","EUR","1","primeira parte (o dever de investigar; o armador)",period="Século XIX")
W("james.will",["William James"],"A vontade de crer","The Will to Believe","inglês","1896","ENSAIO","Pragmatismo","EUR","integral","ensaio que dá título ao volume (opções vivas, forçadas e momentosas)",period="Século XIX")
W("moore.proof",["G. E. Moore"],"Prova de um mundo exterior","Proof of an External World","inglês","1939","ARTIGO","Analítica","EUR","final","parte final (a prova das duas mãos)")
W("wittgenstein.certeza",["Ludwig Wittgenstein"],"Da certeza","Über Gewissheit","alemão","1969 (póstuma)","OBRA","Analítica","EUR","dobradicas","§§ 94–99 e 341–343")
W("chisholm.theory",["Roderick M. Chisholm"],"Teoria do conhecimento","Theory of Knowledge","inglês","1966","OBRA","Analítica","EUR","fundamentos","capítulo sobre o que é diretamente evidente (numeração varia entre as edições)")
W("bonjour.structure",["Laurence BonJour"],"A estrutura do conhecimento empírico","The Structure of Empirical Knowledge","inglês","1985","OBRA","Analítica","EUR","regresso","capítulo 2 (o regresso e o fundacionismo) e capítulo 5 (coerência)")
W("goldman.justified",["Alvin I. Goldman"],"O que é a crença justificada?","What Is Justified Belief?","inglês","1979","ARTIGO","Analítica","EUR","integral","artigo inteiro")
W("goldman.causal",["Alvin I. Goldman"],"Uma teoria causal do conhecer","A Causal Theory of Knowing","inglês","1967","ARTIGO","Analítica","EUR","integral","artigo inteiro")
W("sosa.raft",["Ernest Sosa"],"A jangada e a pirâmide","The Raft and the Pyramid","inglês","1980","ARTIGO","Epistemologia das virtudes","EUR","integral","artigo inteiro")
W("gettier.jtb",["Edmund L. Gettier"],"É a crença verdadeira justificada conhecimento?","Is Justified True Belief Knowledge?","inglês","1963","ARTIGO","Analítica","EUR","integral","artigo inteiro (os dois casos)")
W("nozick.explanations",["Robert Nozick"],"Explicações filosóficas","Philosophical Explanations","inglês","1981","OBRA","Analítica","EUR","conhecimento","capítulo 3, parte sobre o conhecimento (condições de rastreamento e ceticismo)")
W("zagzebski.gettier",["Linda Zagzebski"],"A inescapabilidade dos problemas de Gettier","The Inescapability of Gettier Problems","inglês","1994","ARTIGO","Epistemologia das virtudes","EUR","integral","artigo inteiro")
W("merleau.fenomenologia",["Maurice Merleau-Ponty"],"Fenomenologia da percepção","Phénoménologie de la perception","francês","1945","OBRA","Fenomenologia","EUR","prefacio","prefácio (avant-propos)")
W("reid.inquiry",["Thomas Reid"],"Investigação sobre a mente humana segundo os princípios do senso comum","An Inquiry into the Human Mind on the Principles of Common Sense","inglês","1764","TRATADO","Escola escocesa do senso comum","EUR","6-24","capítulo 6, seção 24 (veracidade e credulidade)",period="Modernidade")
W("coady.testimony",["C. A. J. Coady"],"Testemunho: um estudo filosófico","Testimony: A Philosophical Study","inglês","1992","OBRA","Analítica","EUR","reducao","capítulo sobre a visão redutiva de Hume (numeração a conferir)")
W("fricker.injustice",["Miranda Fricker"],"Injustiça epistêmica: o poder e a ética do conhecer","Epistemic Injustice: Power and the Ethics of Knowing","inglês","2007","OBRA","Epistemologia social","EUR","testemunhal","introdução e capítulo 1 (injustiça testemunhal)",period="Século XXI")
W("kripke.naming",["Saul A. Kripke"],"O nomear e a necessidade","Naming and Necessity","inglês","1980 (conferências de 1970)","OBRA","Analítica","EUR","apriori","primeira conferência (a priori, necessidade e o metro padrão)")
W("kumarila.slokavarttika",["Kumārila Bhaṭṭa"],"Comentário em versos (Ślokavārttika)","Ślokavārttika","sânscrito","séc. VII (datação debatida)","COMENTARIO","Mīmāṃsā","IND","codana","seção sobre a injunção védica (codanā), versos sobre a validade intrínseca (a partir de c. v. 47)",period="Período clássico indiano")
W("dignaga.samuccaya",["Dignāga"],"Compêndio dos meios de conhecimento","Pramāṇasamuccaya","sânscrito","séc. V–VI (datação aproximada)","TRATADO","Budista (lógico-epistemológica)","IND","percepcao","capítulo 1 (percepção) e capítulo 2 (inferência); o original sânscrito sobrevive sobretudo em fragmentos e traduções tibetanas",period="Período clássico indiano")
W("dharmakirti.nyayabindu",["Dharmakīrti"],"A gota de lógica","Nyāyabindu","sânscrito","séc. VI–VII (datação debatida)","TRATADO","Budista (lógico-epistemológica)","IND","1-2","capítulos 1 (percepção) e 2 (inferência para si)",period="Período clássico indiano")
for k,n,slug in [("conhecimento","A análise do conhecimento","knowledge-analysis"),("ceticismo","Ceticismo","skepticism"),("testemunho","Problemas epistemológicos do testemunho","testimony-episprob"),("india","Epistemologia na filosofia indiana clássica","epistemology-india"),("confiabilismo","Epistemologia confiabilista","reliabilism"),("coerencia","Teorias coerentistas da justificação","justep-coherence"),("fundacionismo","Teorias fundacionistas da justificação","justep-foundational"),("etica-crenca","A ética da crença","ethics-belief")]:
    SEC("sep."+k,"Stanford Encyclopedia of Philosophy","Verbete "+n,"Stanford Encyclopedia of Philosophy: "+slug,"séc. XXI","https://plato.stanford.edu/entries/"+slug+"/","verbete inteiro","ENCICLOPEDIA")
dump('bibliography/f08.json',{"fileType":"bibliography","books":books,"editions":[],"references":refs})
