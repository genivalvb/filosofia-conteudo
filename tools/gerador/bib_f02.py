import common
common.LOTE="F02"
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
DK="numeração de Diels–Kranz (capítulo do autor, A = testemunhos, B = fragmentos), independente da edição"
ST="paginação Stephanus, independente da edição"
BK="divisão em livros e capítulos usada em todas as edições"
# ---- pré-socráticos e sofistas
B("book.dk.vorsokratiker",["Hermann Diels (org.)","Walther Kranz (org., edições posteriores)"],"Os fragmentos dos pré-socráticos","Die Fragmente der Vorsokratiker","alemão e grego antigo (fragmentos em grego)","1903 (1ª ed.)","COLETANEA",P,"Grega arcaica e clássica (coletânea de fragmentos e testemunhos)","EUR","Antiguidade",notes="Coletânea de referência; a numeração DK é usada em todas as traduções. Os fragmentos são fontes primárias; os testemunhos (A) são relatos de autores posteriores.")
R("ref.dk.milesios","book.dk.vorsokratiker","DK 11 (Tales), 12 (Anaximandro, fragmento B1) e 13 (Anaxímenes)",P,"Numeração DK; "+DK)
R("ref.dk.xenofanes-heraclito","book.dk.vorsokratiker","DK 21 B11, B15, B16, B23–B26 (Xenófanes) e DK 22 B1, B12, B30, B50, B53, B91 (Heráclito)",P,"Numeração DK; "+DK)
R("ref.dk.parmenides-zenao","book.dk.vorsokratiker","DK 28 B2, B3, B6, B7, B8 (Parmênides) e DK 29 A25–A28 (testemunhos sobre os paradoxos do movimento, sobretudo de Aristóteles, *Física* VI.9, 239b–240a)",P,"Numeração DK; "+DK)
R("ref.dk.pluralistas","book.dk.vorsokratiker","DK 31 B17 (Empédocles), DK 59 B12 (Anaxágoras), DK 67 (Leucipo, testemunhos) e DK 68 B9 e B125 (Demócrito)",P,"Numeração DK; "+DK)
R("ref.dk.sofistas","book.dk.vorsokratiker","DK 80 B1 e B4 (Protágoras) e DK 82 B11, Elogio de Helena (Górgias)",P,"Numeração DK; "+DK)
B("book.krs.presocraticos",["G. S. Kirk","J. E. Raven","Malcolm Schofield"],"Os filósofos pré-socráticos","The Presocratic Philosophers","inglês","1957 (Kirk e Raven); 2ª ed. com Schofield, 1983","OBRA",S,"Historiografia da filosofia antiga","EUR","Século XX",notes="Estudo de referência com os textos e comentário. Há tradução portuguesa; dados de edição não conferidos pelo autor do lote.")
R("ref.krs.presocraticos","book.krs.presocraticos","capítulos sobre os autores estudados em cada unidade",S,"Dados de autoria e datas das duas edições (Cambridge University Press); conferência em catálogo pendente")
R("ref.aristoteles.metafisica.a3","book.aristoteles.metafisica","Livro I (A), cap. 3 (as causas segundo os primeiros filósofos; Tales)",P,"Paginação de Bekker e divisão em livros e capítulos, independentes da edição")
# ---- Platão
for k,t,g in [("menon","Mênon","Menōn"),("fedon","Fédon","Phaidōn"),("banquete","Banquete","Symposion"),("republica","República","Politeia"),("laques","Laques","Lachēs")]:
    B("book.platao."+k,["Platão"],t,g,"grego antigo","séc. IV a.C.","DIALOGO",P,"Grega clássica (Platão)","EUR","Antiguidade",notes="Citado pela paginação Stephanus.")
R("ref.platao.laques.190-199","book.platao.laques","190e–199e (o que é a coragem)",P,"Corpus platônico, "+ST)
R("ref.platao.menon.70-86","book.platao.menon","70a–86c (pergunta pela virtude, paradoxo de Mênon e cena do escravo)",P,"Corpus platônico, "+ST)
R("ref.platao.fedon.72-84","book.platao.fedon","72e–84b (argumentos da reminiscência e da afinidade)",P,"Corpus platônico, "+ST)
R("ref.platao.fedon.96-99","book.platao.fedon","96a–99d (a decepção de Sócrates com Anaxágoras e a «segunda navegação»)",P,"Corpus platônico, "+ST)
R("ref.platao.banquete.201-212","book.platao.banquete","201d–212c (discurso de Diotima)",P,"Corpus platônico, "+ST)
R("ref.platao.republica.1","book.platao.republica","Livro I, 336b–354c (Trasímaco)",P,"Corpus platônico, "+ST)
R("ref.platao.republica.4","book.platao.republica","Livro IV, 434d–441c (justiça na cidade e na alma; partes da alma)",P,"Corpus platônico, "+ST)
R("ref.platao.republica.6-7","book.platao.republica","Livros VI–VII, 506d–518b (Sol, Linha dividida e Caverna)",P,"Corpus platônico, "+ST)
R("ref.platao.teeteto.151-152","book.platao.teeteto","151d–152c (conhecimento como percepção e o homem-medida)",P,"Corpus platônico, "+ST)
R("ref.platao.fedon.85-88","book.platao.fedon","85e–88b (objeções de Símias e de Cebes)",P,"Corpus platônico, "+ST)
R("ref.platao.republica.4-441-444","book.platao.republica","Livro IV, 441d–444a (a justiça na alma)",P,"Corpus platônico, "+ST)
R("ref.platao.republica.7-518-521","book.platao.republica","Livro VII, 518b–521b (educação como conversão; o retorno dos filósofos)",P,"Corpus platônico, "+ST)
R("ref.platao.teeteto.148-151","book.platao.teeteto","148e–151d (Sócrates parteiro)",P,"Corpus platônico, "+ST)
R("ref.platao.teeteto.201-210","book.platao.teeteto","201c–210b (crença verdadeira com explicação)",P,"Corpus platônico, "+ST)
# ---- Aristóteles
for k,t,g,wt in [("categorias","Categorias","Katēgoriai","TRATADO"),("fisica","Física","Physikē akroasis","TRATADO"),("de-anima","Sobre a alma","Peri psychēs","TRATADO"),("etica-nicomaco","Ética a Nicômaco","Ēthika Nikomacheia","TRATADO"),("politica","Política","Politika","TRATADO")]:
    B("book.aristoteles."+k,["Aristóteles"],t,g,"grego antigo","séc. IV a.C.",wt,P,"Grega clássica (Aristóteles)","EUR","Antiguidade",notes="Citado pela paginação de Bekker e pela divisão em livros e capítulos.")
R("ref.aristoteles.categorias.5","book.aristoteles.categorias","cap. 5 (substância primeira e segunda)",P,"Divisão em capítulos, "+BK)
R("ref.aristoteles.fisica.2","book.aristoteles.fisica","Livro II, caps. 1–3 (natureza e as quatro causas)",P,BK)
R("ref.aristoteles.metafisica.4-12","book.aristoteles.metafisica","Livro IV (Γ), caps. 3–4 (princípio de não contradição) e Livro XII (Λ), caps. 6–9 (motor imóvel)",P,BK)
R("ref.aristoteles.de-anima.2","book.aristoteles.de-anima","Livro II, caps. 1–2 (a alma como forma do corpo vivo)",P,BK)
R("ref.aristoteles.etica.1-2","book.aristoteles.etica-nicomaco","Livro I, cap. 7 (felicidade e função) e Livro II, caps. 1–6 (virtude e mediania)",P,BK)
R("ref.aristoteles.metafisica.a9","book.aristoteles.metafisica","Livro I (A), cap. 9 (crítica à teoria das Formas)",P,BK)
R("ref.aristoteles.etica.1-6","book.aristoteles.etica-nicomaco","Livro I, cap. 6 (crítica à Forma do Bem)",P,BK)
R("ref.aristoteles.politica.1","book.aristoteles.politica","Livro I, cap. 2 (a cidade e o animal político)",P,BK)
# ---- China
R("ref.confucio.analectos.f02","book.confucio.analectos","2.1, 2.3, 4.15, 12.1, 12.2, 13.3 e 13.18 (numeração usual de livro e passagem)",P,"Numeração usual dos Analectos (livro e passagem); pode variar em uma unidade em algumas traduções")
B("book.mengzi",["Mêncio (Mengzi) e discípulos"],"Mêncio","Mengzi","chinês clássico","séc. IV a.C. (compilação posterior)","DIALOGO",P,"Chinesa clássica (confucionismo)","CHN","Período dos Reinos Combatentes",notes="Citado por livro, parte (A/B) e seção, como 2A6.")
R("ref.mengzi.2a6-6a","book.mengzi","2A6 (os quatro brotos; a criança à beira do poço) e 6A1–6A6 (debate com Gaozi sobre a natureza humana)",P,"Numeração tradicional (livro, parte, seção), independente da edição")
B("book.xunzi",["Xunzi e escola"],"Xunzi","Xunzi","chinês clássico","séc. III a.C.","TRATADO",P,"Chinesa clássica (confucionismo)","CHN","Período dos Reinos Combatentes",notes="Coletânea de ensaios; citada pelo número e título do capítulo.")
R("ref.xunzi.23","book.xunzi","cap. 23, «A natureza humana é má» (Xing e)",P,"Divisão tradicional em 32 capítulos, independente da edição")
B("book.mozi",["Mozi (Mo Di) e escola moísta"],"Mozi","Mozi","chinês clássico","séc. V–III a.C.","COLETANEA",P,"Chinesa clássica (moísmo)","CHN","Período dos Reinos Combatentes",notes="Os capítulos centrais têm três versões cada; os capítulos dialéticos 40–45 (chamados livros em F07) são estudados em F07.")
R("ref.mozi.14-16","book.mozi","caps. 14–16, «Cuidado inclusivo» (Jian ai), três versões",P,"Divisão tradicional em capítulos, independente da edição")
B("book.daodejing",["Laozi (atribuição tradicional)"],"Tao Te Ching (Daodejing)","Daodejing","chinês clássico","datação debatida (séc. IV a.C. ou antes, em versões que circularam)","AFORISMOS",P,"Chinesa clássica (daoísmo)","CHN","Período dos Reinos Combatentes",notes="81 capítulos na versão recebida; manuscritos de Mawangdui (séc. II a.C.) e Guodian (c. 300 a.C.) mostram versões diferentes.")
R("ref.daodejing.sel","book.daodejing","caps. 1, 2, 11, 25 e 37",P,"Numeração dos 81 capítulos da versão recebida")
R("ref.zhuangzi.1-2","book.zhuangzi","caps. 1 («Passeio livre») e 2 («Qiwulun»)",P,"Divisão tradicional em 33 capítulos (internos 1–7), independente da edição")
B("book.hanfeizi",["Han Fei e escola legista (atribuição; autoria de parte dos capítulos debatida)"],"Han Feizi","Han Feizi","chinês clássico","séc. III a.C.","TRATADO",P,"Chinesa clássica (legismo)","CHN","Período dos Reinos Combatentes",notes="Coletânea de 55 capítulos; a autoria de alguns é debatida.")
R("ref.hanfeizi.5-49","book.hanfeizi","caps. 5 («O caminho do governante») e 49 («Os cinco parasitas»)",P,"Divisão tradicional em 55 capítulos, independente da edição")
# ---- Índia
B("book.upanisad.brhadaranyaka",["Anônimo (tradição védica)"],"Bṛhadāraṇyaka Upaniṣad","Bṛhadāraṇyaka Upaniṣad","sânscrito","datação debatida (geralmente situada antes do budismo)","OBRA",P,"Indiana (Upaniṣads)","IND","Período védico tardio",notes="Texto anônimo da tradição védica; citado por capítulo, seção e verso.")
R("ref.brhadaranyaka.2-4-3","book.upanisad.brhadaranyaka","2.4 (Yājñavalkya e Maitreyī) e 3.6 e 3.8 (as perguntas de Gārgī)",P,"Numeração tradicional (capítulo, seção), independente da edição")
B("book.sutta.dhammacakka",["Atribuído ao Buda (Siddhattha Gotama) pela tradição; registro do cânone páli"],"Discurso que põe em movimento a roda do Dhamma","Dhammacakkappavattana Sutta","páli","datação debatida (cânone páli; transmissão oral)","SERMAO",P,"Indiana (budismo antigo)","IND","Período do Buda e cânone páli",notes="Saṃyutta Nikāya 56.11.")
R("ref.sutta.sn56-11","book.sutta.dhammacakka","Saṃyutta Nikāya 56.11 (integral)",P,"Numeração do cânone páli (coleção, capítulo, discurso)")
B("book.sutta.anattalakkhana",["Atribuído ao Buda (Siddhattha Gotama) pela tradição; registro do cânone páli"],"Discurso sobre a característica do não-eu","Anattalakkhaṇa Sutta","páli","datação debatida (cânone páli; transmissão oral)","SERMAO",P,"Indiana (budismo antigo)","IND","Período do Buda e cânone páli",notes="Saṃyutta Nikāya 22.59.")
R("ref.sutta.sn22-59","book.sutta.anattalakkhana","Saṃyutta Nikāya 22.59 (integral)",P,"Numeração do cânone páli (coleção, capítulo, discurso)")
B("book.dhammapada",["Anônimo (cânone páli; versos atribuídos ao Buda pela tradição)"],"Dhammapada","Dhammapada","páli","datação debatida (cânone páli)","POEMA",P,"Indiana (budismo antigo)","IND","Cânone páli",notes="423 versos em 26 capítulos (vagga).")
R("ref.dhammapada.1-20","book.dhammapada","cap. 1 (Yamakavagga, «Os pares»), vv. 1–20",P,"Numeração tradicional dos versos")
B("book.therigatha",["Monjas budistas antigas (autoria atribuída pela tradição)"],"Versos das monjas anciãs","Therīgāthā","páli","datação debatida (cânone páli)","POEMA",P,"Indiana (budismo antigo)","IND","Cânone páli",notes="Coletânea de poemas atribuídos a monjas (therī) da primeira comunidade budista; a atribuição individual é tradicional e debatida. Uma das mais antigas coletâneas de poesia atribuída a mulheres.")
B("book.milindapanha",["Anônimo (tradição budista páli)"],"As perguntas de Milinda","Milindapañha","conservado em páli; língua original debatida (há paralelo chinês do núcleo)","datação debatida (núcleo geralmente situado entre o séc. II a.C. e o séc. I d.C., com acréscimos posteriores)","DIALOGO",P,"Indiana (budismo antigo)","IND","Paracanônico; incluído no Khuddaka Nikāya só na tradição birmanesa",notes="Diálogo entre o rei indo-grego Milinda (Menandro I) e o monge Nāgasena; a historicidade do encontro e a composição em camadas são debatidas.")
R("ref.milindapanha.2-1-1","book.milindapanha","Livro II, cap. 1, § 1 (o carro), na divisão de Rhys Davids; Mil 3.1.1 na numeração do SuttaCentral",P,"Divisão em livros e capítulos da tradução de Rhys Davids e numeração do SuttaCentral, conferidas em 2026-12-21")
B("book.sutta.vajira",["Atribuído à monja Vajirā pela tradição; registro do cânone páli"],"Discurso de Vajirā","Vajirā Sutta","páli","datação debatida (cânone páli)","DISCURSO",P,"Indiana (budismo antigo)","IND","Cânone páli",notes="Versos atribuídos à monja Vajirā em resposta a Māra, no Bhikkhunī Saṃyutta.")
R("ref.sutta.sn5-10","book.sutta.vajira","Saṃyutta Nikāya 5.10 (integral)",P,"Numeração do cânone páli (coleção, capítulo, discurso), conferida em 2026-12-21")
B("book.vannorden.introducao",["Bryan W. Van Norden"],"Introdução à filosofia chinesa clássica (tradução literal do título)","Introduction to Classical Chinese Philosophy","inglês","2011","OBRA",S,"Filosofia chinesa clássica (estudo)","EUR","Século XXI",notes="Hackett, 2011.")
R("ref.vannorden.introducao.integral","book.vannorden.introducao","obra integral (capítulos sobre cada autor estudado)",S,"Catálogos de bibliotecas e editoras consultados em 2026-12-21")
B("book.graham.disputers",["A. C. Graham"],"Os disputadores do Tao (tradução literal do título)","Disputers of the Tao: Philosophical Argument in Ancient China","inglês","1989","OBRA",S,"Filosofia chinesa clássica (estudo)","EUR","Século XX",notes="Open Court, 1989.")
R("ref.graham.disputers.integral","book.graham.disputers","obra integral",S,"Resenha no Journal of Asian Studies (Cambridge) e catálogos de bibliotecas, consultados em 2026-12-21")
B("book.siderits.budismo",["Mark Siderits"],"O budismo como filosofia: uma introdução (tradução literal do título)","Buddhism as Philosophy: An Introduction","inglês","2007","OBRA",S,"Filosofia budista (estudo)","EUR","Século XXI",notes="Ashgate, 2007.")
R("ref.siderits.budismo.integral","book.siderits.budismo","obra integral (capítulos sobre as Quatro Verdades e o não-eu)",S,"Catálogos de bibliotecas (Academia Austríaca de Ciências e outras) consultados em 2026-12-21")
B("book.olivelle.upanisads",["Patrick Olivelle"],"As primeiras Upaniṣads: texto anotado e tradução (tradução literal do título)","The Early Upaniṣads: Annotated Text and Translation","inglês e sânscrito","1998","OBRA",S,"Estudos indianos (Upaniṣads)","EUR","Século XX",notes="Oxford University Press, 1998. Edição com tradução; usada aqui pela introdução e pelas notas.")
R("ref.olivelle.upanisads.introducao","book.olivelle.upanisads","introdução (datação, contexto védico e transmissão)",S,"WorldCat e catálogo da Universidade de Princeton, consultados em 2026-12-21")
R("ref.therigatha.sel","book.therigatha","poemas atribuídos a Paṭācārā (Thig 5.10), a Kisāgotamī (Thig 10.1) e a Subhā de Jīvakambavana (Thig 14.1, vv. 366–399)",P,"Numeração do cânone páli (capítulo e poema; versos de Thig 14.1 conferidos em traduções com numeração, 2026-12-21); demais versos a conferir em edição")
B("book.samkhyakarika",["Īśvarakṛṣṇa"],"Estrofes do Sāṃkhya","Sāṃkhyakārikā","sânscrito","datação debatida (geralmente séc. IV–V d.C.)","TRATADO",P,"Indiana (Sāṃkhya)","IND","Período clássico",notes="Texto mais antigo conservado da escola Sāṃkhya, que é anterior a ele.")
R("ref.samkhyakarika.1-21","book.samkhyakarika","estrofes 1–21",P,"Numeração das estrofes (o número total varia na transmissão: 72 na versão usual, embora o título Saptati sugira 70), independente da edição")
# ---- helenísticos
B("book.epicuro.meneceu",["Epicuro"],"Carta a Meneceu","Epistolē pros Menoikea","grego antigo","séc. III a.C.","CARTA",P,"Helenística (epicurismo)","EUR","Período helenístico",notes="Conservada por Diógenes Laércio, Vidas, Livro X.")
R("ref.epicuro.meneceu","book.epicuro.meneceu","integral (Diógenes Laércio X, 122–135)",P,"Divisão em livros e parágrafos de Diógenes Laércio, independente da edição")
B("book.epicteto.manual",["Epicteto (registro de Arriano)"],"Manual","Encheiridion","grego antigo","séc. II d.C.","MANUAL",P,"Helenística e romana (estoicismo)","EUR","Período romano",notes="Compilação de Arriano a partir dos ensinamentos de Epicteto.")
R("ref.epicteto.manual.1-8","book.epicteto.manual","caps. 1, 5 e 8",P,"Divisão em capítulos, independente da edição")
B("book.sexto.hipotiposes",["Sexto Empírico"],"Hipotiposes pirrônicas (Esboços do pirronismo)","Pyrrhōneioi hypotypōseis","grego antigo","séc. II–III d.C. (datação aproximada)","TRATADO",P,"Helenística e romana (ceticismo pirrônico)","EUR","Período romano")
R("ref.sexto.hp.1","book.sexto.hipotiposes","Livro I, §§ 1–30 e 164–177 (o que é o ceticismo; os cinco modos de Agripa)",P,"Divisão em livros e parágrafos, independente da edição")
R("ref.diogenes.vidas.7-39","book.diogenes.vidas","Livro VII, §§ 39–41 (as três partes da filosofia estoica)",P,"Divisão em livros e parágrafos usual nas edições")
B("book.plotino.eneadas",["Plotino (org. Porfírio)"],"Enéadas","Enneades","grego antigo","séc. III d.C.","TRATADO",P,"Neoplatonismo","EUR","Antiguidade tardia",notes="Organizadas por Porfírio em seis grupos de nove tratados; citadas por Enéada, tratado e capítulo.")
R("ref.plotino.1-6","book.plotino.eneadas","I.6 («Sobre o belo»)",P,"Numeração de Porfírio (Enéada, tratado), independente da edição")
R("ref.plotino.5-1","book.plotino.eneadas","V.1 («Sobre as três hipóstases principais»), caps. 1–7",P,"Numeração de Porfírio (Enéada, tratado, capítulo), independente da edição")
dump('bibliography/f02.json',{"fileType":"bibliography","books":books,"editions":[],"references":refs})
print(len(books),len(refs))
