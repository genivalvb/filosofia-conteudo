import common
common.LOTE="F04"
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
D="Divisão própria da obra, independente da edição"
A="A conferir em edição"
WEB="Existência conferida em catálogos e páginas de editora pela web (2026-12-21); trecho específico não conferido"
def W(key,author,pt,orig,lang,date,wt,trad,region,ref,loc,source=D,period="Modernidade",notes=None):
    B("book."+key,author,pt,orig,lang,date,wt,P,trad,region,period,notes)
    R("ref."+key+"."+ref,"book."+key,loc,P,source)
def X(key,ref,loc,source=D): R(f"ref.{key}.{ref}",f"book.{key}",loc,P,source)
# m01
W("bacon.novum",["Francis Bacon"],"Novum Organum","Novum Organum","latim","1620","AFORISMOS","Moderna","EUR","1-38","Livro I, aforismos 1–3, 38–68, 95 e 105; Livro II, aforismos 10–20")
W("galileu.ensaiador",["Galileu Galilei"],"O ensaiador","Il Saggiatore","italiano","1623","TRATADO","Filosofia natural moderna","EUR","6-48","§ 6 (o livro da natureza escrito em linguagem matemática) e § 48 (qualidades sensíveis); numeração usual dos parágrafos",A)
W("cavendish.observations",["Margaret Cavendish"],"Observações sobre a filosofia experimental","Observations upon Experimental Philosophy","inglês","1666","TRATADO","Filosofia natural moderna","EUR","sel","seções iniciais sobre os limites da observação com o microscópio e sobre a matéria que percebe (numeração a conferir em edição)",A)
W("lascasas.relacao",["Bartolomé de las Casas"],"Brevíssima relação da destruição das Índias","Brevísima relación de la destrucción de las Indias","espanhol","1552","OBRA","Escolástica ibérica; controvérsia das Índias","EUR","prologo","argumento, prólogo, introdução e capítulo sobre a ilha Espanhola",A)
W("lascasas.disputa",["Bartolomé de las Casas","Domingo de Soto","Juan Ginés de Sepúlveda"],"Aqui se contém uma disputa ou controvérsia","Aquí se contiene una disputa o controversia","espanhol","1552 (Sevilha)","OBRA","Controvérsia das Índias","EUR","replicas","sumário de Soto, objeções de Sepúlveda e réplicas de Las Casas (edição a conferir)",A)
W("sepulveda.democrates",["Juan Ginés de Sepúlveda"],"Democrates segundo (das justas causas da guerra contra os índios)","Democrates alter","latim","c. 1544–1545 (data a verificar)","DIALOGO","Humanismo aristotélico","EUR","causas","exposição das causas alegadas de guerra justa (paginação a conferir em edição)",A,notes="Título e datação variam entre edições.")
# m02
X("descartes.meditacoes","m3","Meditação Terceira (AT VII 34–52)","Paginação Adam–Tannery; a conferir em edição")
X("descartes.meditacoes","m6","Meditação Sexta (AT VII 71–90)","Paginação Adam–Tannery; a conferir em edição")
W("descartes.discurso",["René Descartes"],"Discurso do método","Discours de la méthode","francês","1637","OBRA","Racionalismo","EUR","2","Segunda parte (os quatro preceitos do método)")
W("elisabeth.correspondencia",["Elisabeth da Boêmia","René Descartes"],"Correspondência entre Elisabeth da Boêmia e Descartes","Correspondance","francês","1643–1649","CARTA","Racionalismo","EUR","1643","cartas de maio e junho de 1643 (como a alma move o corpo); AT III, a conferir em edição",A)
W("spinoza.etica",["Baruch Spinoza"],"Ética","Ethica ordine geometrico demonstrata","latim","1677 (póstuma)","TRATADO","Racionalismo","EUR","1","Parte I, definições, axiomas, proposições 1–15 e apêndice")
X("spinoza.etica","3-5","Parte III, prefácio, definições 1–3, proposições 1, 3 e 6–11; prefácio da Parte IV; Parte V, proposições 1–6 e 36–42")
X("descartes.meditacoes","objecoes","Quartas objeções (Arnauld, AT VII 214) e resposta (AT VII 245–246)","Paginação Adam–Tannery; a conferir em edição")
X("leibniz.monadologia","1-30","§§ 1–30, 49–52 e 78–81")
X("leibniz.monadologia","31-90","§§ 31–60 (os dois princípios, a razão suficiente, Deus) e §§ 85–90")
# m03
X_done=None
B("book.locke.ensaio2",["John Locke"],"Ensaio sobre o entendimento humano (livros I e II)","An Essay Concerning Human Understanding","inglês","1689 (datado de 1690)","TRATADO",P,"Empirismo","EUR","Modernidade") if False else None
X("locke.ensaio","2-1","Livro I, caps. 2–3 (contra os princípios inatos); Livro II, cap. 1 (as ideias e sua origem) e cap. 8 (qualidades primárias e secundárias)")
W("locke.governo",["John Locke"],"Segundo tratado sobre o governo","Two Treatises of Government (Second Treatise)","inglês","1689 (datado de 1690)","TRATADO","Contratualismo","EUR","2-9","caps. 2, 5 e 9; §§ 149 e 221–222 (caps. 13 e 19, resistência)")
W("astell.proposal",["Mary Astell"],"Uma proposta séria às senhoras","A Serious Proposal to the Ladies","inglês","1694 (parte I); 1697 (parte II)","OBRA","Moderna","EUR","1","Parte I; Parte II, cap. 3 (regras do pensar), complementar")
W("berkeley.principios",["George Berkeley"],"Tratado sobre os princípios do conhecimento humano","A Treatise Concerning the Principles of Human Knowledge","inglês","1710","TRATADO","Empirismo","EUR","1-33","Parte I, §§ 1–33 (esse est percipi)")
X("hume.investigacao","2-3","seções II e III (origem e associação das ideias)")
X("hume.investigacao","7","seção VII (a ideia de conexão necessária)")
W("hume.tratado",["David Hume"],"Tratado da natureza humana","A Treatise of Human Nature","inglês","1739–1740","TRATADO","Empirismo","EUR","1-4-6","Livro I, parte 4, seção 6; apêndice (identidade pessoal); Livro III, parte 1, seção 1")
# m04
W("chatelet.institutions",["Émilie du Châtelet"],"Instituições de física","Institutions de physique","francês","1740","TRATADO","Iluminismo","EUR","pref-4","prefácio, cap. 1 (princípios) e cap. 4 (hipóteses)",A)
W("rousseau.desigualdade",["Jean-Jacques Rousseau"],"Discurso sobre a origem e os fundamentos da desigualdade entre os homens","Discours sur l’origine et les fondements de l’inégalité parmi les hommes","francês","1755","DISCURSO","Iluminismo","EUR","1-2","prefácio, exórdio, primeira e segunda partes e nota sobre amor de si e amor-próprio (XV em muitas edições)")
W("rousseau.contrato",["Jean-Jacques Rousseau"],"Do contrato social","Du contrat social","francês","1762","TRATADO","Iluminismo","EUR","1-2","Livro I, caps. 1–8; Livro II, caps. 1–4; Livro III, cap. 15")
W("wollstonecraft.vindication",["Mary Wollstonecraft"],"Reivindicação dos direitos da mulher","A Vindication of the Rights of Woman","inglês","1792","TRATADO","Iluminismo","EUR","intro-2","introdução, caps. 1–2 e cap. 5, seção 1")
# m05
W("wang.chuanxilu",["Wang Yangming"],"Instruções para a vida prática (registro de conversas)","Chuanxi lu","chinês clássico","séc. XVI","COLETANEA","Chinesa (neoconfucionismo)","CHN","1","Parte I (conversas sobre a unidade de conhecer e agir); numeração das seções a conferir em edição",A,"Dinastia Ming")
X("wang.chuanxilu","liangzhi","passagens sobre o conhecimento inato (liangzhi), especialmente a Parte III; numeração a conferir em edição",A)
W("mulla.asfar",["Mullā Ṣadrā"],"A sabedoria transcendente nas quatro viagens do intelecto","al-Ḥikma al-mutaʿāliya fī l-asfār al-ʿaqliyya al-arbaʿa","árabe","séc. XVII","TRATADO","Islâmica (escola de Isfahan)","IJB","existencia","primeira viagem, seções sobre a primazia e a gradação da existência (localizador a conferir em edição)",A,"Período safávida","O rótulo «escola de Isfahan» é historiográfico e moderno.")
W("yacob.hatata",["Zera Yacob (autoria debatida)"],"Hatata (investigação)","Ḥatäta Zär’a Yaʿəqob","ge’ez","séc. XVII (datação e autoria debatidas)","TRATADO","Etíope","AFR","1","capítulos sobre a razão diante das religiões reveladas e sobre a lei da criação (numeração a conferir em edição)",A,"Século XVII","A autoria é disputada: parte dos estudiosos a atribui a Giusto d’Urbino, missionário do século XIX.")
W("wang.daxuewen",["Wang Yangming"],"Questões sobre o Grande Aprendizado","Daxue wen","chinês clássico","c. 1527","OBRA","Chinesa (neoconfucionismo)","CHN","um-corpo","primeira pergunta e resposta",A,"Dinastia Ming")
W("mulla.trono",["Mullā Ṣadrā"],"A sabedoria do trono","al-Ḥikma al-ʿarshiyya","árabe","séc. XVII","TRATADO","Islâmica (escola de Isfahan)","IJB","alma","partes sobre a alma e o retorno (divisões a conferir em edição)",A,period="Período safávida")
W("walda.hatata",["Walda Heywat (autoria debatida)"],"Hatata de Walda Heywat","Ḥatäta Wäldä Ḥəywät","ge’ez","séc. XVII ou posterior (datação e autoria debatidas)","TRATADO","Etíope","AFR","etica","capítulos sobre trabalho, convivência e educação (numeração a conferir em edição)",A,"Século XVII","A disputa de autoria da Hatata de Zera Yacob alcança também este texto.")
W("sorjuana.sueno",["Sor Juana Inés de la Cruz"],"Primeiro sonho","Primero sueño","espanhol","1692","OBRA","Nova Espanha","LAT","integral","poema inteiro",A,"Século XVII")
W("mulla.mashair",["Mullā Ṣadrā"],"Livro das penetrações metafísicas","Kitāb al-mashāʿir","árabe","séc. XVII","TRATADO","Islâmica (escola de Isfahan)","IJB","existencia","capítulos iniciais sobre a realidade da existência (numeração a conferir)","Existência da edição bilíngue (trad. S. H. Nasr, ed. I. Kalin, Brigham Young University Press) conferida em catálogos pela web (2026-12-21); capítulos a conferir",period="Período safávida")
# m06
W("kant.crp",["Immanuel Kant"],"Crítica da razão pura","Kritik der reinen Vernunft","alemão","1781; 2ª ed. 1787","TRATADO","Filosofia crítica","EUR","prefacio-b","Prefácio à segunda edição (B VII–XLIV)")
X("kant.crp","estetica","Introdução e Estética transcendental (B 1–73)","Paginação A/B, independente da edição")
X("kant.crp","analogia","Analítica: segunda analogia (A 189–211 / B 232–256)","Paginação A/B, independente da edição")
X("kant.crp","antinomias","Dialética: primeira a terceira antinomias (B 454–479), explicação da solução (B 525–535) e solução da terceira (B 560–586)","Paginação A/B, independente da edição")
W("kant.prolegomenos",["Immanuel Kant"],"Prolegômenos a toda metafísica futura","Prolegomena zu einer jeden künftigen Metaphysik","alemão","1783","TRATADO","Filosofia crítica","EUR","prefacio","Prefácio (o «sono dogmático») e §§ 1–5")
# secundárias
def SEC(key,author,pt,orig,date,pub,loc,wt="OBRA"):
    B("book."+key,[author],pt,orig,"inglês",date,wt,S,"Historiografia da filosofia moderna","OUT","Século XXI",pub)
    R("ref."+key+".sel","book."+key,loc,S,WEB)
X("avicena.nafs","5-6","V.6 (o intelecto e a recusa da união do que intelige com o inteligido; a conferir em edição)","Localização de memória; a conferir em edição")
SEC("shapiro.correspondence","Lisa Shapiro (org. e trad.)","A correspondência entre Elisabeth da Boêmia e Descartes (título traduzido literalmente)","The Correspondence between Princess Elisabeth of Bohemia and René Descartes","2007","University of Chicago Press, 2007.","introdução")
SEC("broad.women","Jacqueline Broad","Mulheres filósofas do século XVII (título traduzido literalmente)","Women Philosophers of the Seventeenth Century","2002","Cambridge University Press, 2002.","capítulos sobre Elisabeth, Cavendish e Astell")
SEC("cantor.yacob","Lea Cantor e outros (orgs.)","Em busca de Zera Yacob (título traduzido literalmente)","In Search of Zär’a Yaʿəqob","2024","De Gruyter; disponível em acesso aberto (OAPEN). Organização e ano a conferir na folha de rosto.","introdução")
SEC("sep.mulla","Stanford Encyclopedia of Philosophy","Verbete Mullā Ṣadrā","Mulla Sadra","séc. XXI","https://plato.stanford.edu/entries/mulla-sadra/","verbete inteiro","ENCICLOPEDIA")
SEC("sep.wang","Stanford Encyclopedia of Philosophy","Verbete Wang Yangming","Wang Yangming","séc. XXI","https://plato.stanford.edu/entries/wang-yangming/","verbete inteiro","ENCICLOPEDIA")
SEC("morris.throne","James Winston Morris","A sabedoria do trono: introdução à filosofia de Mulla Sadra (título traduzido literalmente)","The Wisdom of the Throne: An Introduction to the Philosophy of Mulla Sadra","1981","Princeton University Press; dados conferidos em catálogo de biblioteca pela web (2026-12-21)","introdução")
for _b in books:
    if _b["id"]=="book.morris.throne": _b["period"]="Século XX"; _b["notes"]="Contém tradução da al-Ḥikma al-ʿarshiyya, com introdução de estudo."
dump('bibliography/f04.json',{"fileType":"bibliography","books":books,"editions":[],"references":refs})
print(len(books),len(refs))
