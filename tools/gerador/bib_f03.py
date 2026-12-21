import common
common.LOTE="F03"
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
LB="divisão em livros e capítulos usual nas edições, independente da edição"
QA="divisão em parte, questão e artigo, independente da edição"
# ---- patrística e Boécio
B("book.agostinho.confissoes",["Agostinho de Hipona"],"Confissões","Confessiones","latim","c. 397–400","OBRA",P,"Cristã latina (patrística)","EUR","Antiguidade tardia")
R("ref.agostinho.confissoes.7","book.agostinho.confissoes","Livro VII, caps. 9–16 (os livros dos platônicos; o mal como privação)",P,LB)
R("ref.agostinho.confissoes.11","book.agostinho.confissoes","Livro XI, caps. 14–28 (o tempo)",P,LB)
B("book.agostinho.livre-arbitrio",["Agostinho de Hipona"],"O livre-arbítrio","De libero arbitrio","latim","c. 388–395","DIALOGO",P,"Cristã latina (patrística)","EUR","Antiguidade tardia")
R("ref.agostinho.livre-arbitrio.1-2","book.agostinho.livre-arbitrio","Livro I, cap. 1 (de onde vem o mal) e Livro II, caps. 3–15 (da certeza de existir à verdade acima da mente)",P,LB)
B("book.boecio.consolacao",["Boécio"],"A consolação da filosofia","De consolatione philosophiae","latim","c. 524","DIALOGO",P,"Latina (Antiguidade tardia)","EUR","Antiguidade tardia",notes="Alterna prosa e verso; citada por livro, prosa (ou metro) e seção.")
R("ref.boecio.consolacao.5","book.boecio.consolacao","Livro V, prosas 3–6 (presciência divina, liberdade e eternidade)",P,"Divisão em livros, prosas e metros, independente da edição")
B("book.boecio.isagoge",["Boécio"],"Comentário à Isagoge de Porfírio (segunda edição)","In Isagogen Porphyrii commenta, editio secunda","latim","c. 510 (data aproximada)","TRATADO",P,"Latina (Antiguidade tardia)","EUR","Antiguidade tardia")
R("ref.boecio.isagoge.1-10","book.boecio.isagoge","Livro I, caps. 10–11 (as questões de Porfírio sobre gêneros e espécies)",P,LB)
# ---- mundo islâmico
B("book.farabi.cidade",["al-Fārābī"],"Opiniões dos habitantes da cidade virtuosa","Mabādiʾ ārāʾ ahl al-madīna al-fāḍila","árabe","séc. X","TRATADO",P,"Islâmica (falsafa)","IJB","Período abássida")
R("ref.farabi.cidade.15-18","book.farabi.cidade","caps. 15–18 na divisão de R. Walzer (associação humana, cidade virtuosa e cidades opostas); numeração a conferir em edição",P,"Divisão em capítulos da edição de Walzer; a conferir")
B("book.tawhidi.imta",["Abū Ḥayyān al-Tawḥīdī"],"Livro do deleite e da convivência","Kitāb al-imtāʿ wa-l-muʾānasa","árabe","séc. X (c. 984)","COLETANEA",P,"Islâmica (adab e filosofia)","IJB","Período abássida",notes="Registra em «noites» conversas na corte de Bagdá; a oitava noite relata o debate de 932 entre o lógico Abū Bishr Mattā e o gramático Abū Saʿīd al-Sīrāfī.")
R("ref.tawhidi.imta.8","book.tawhidi.imta","Oitava noite (debate entre Abū Bishr Mattā e al-Sīrāfī sobre lógica e gramática)",P,"Divisão em noites; conferida em estudos sobre o debate (2026-12-21)")
B("book.avicena.nafs",["Ibn Sīnā (Avicena)"],"Livro da cura: Sobre a alma","Kitāb al-Shifāʾ: al-Nafs","árabe","séc. XI","TRATADO",P,"Islâmica (falsafa)","IJB","Período abássida")
R("ref.avicena.nafs.1-1","book.avicena.nafs","Livro I, cap. 1 (o «homem suspenso»), com retomada em Livro V, cap. 7",P,"Divisão em livros e capítulos; conferida em estudos sobre o argumento (2026-12-21)")
B("book.avicena.ilahiyyat",["Ibn Sīnā (Avicena)"],"Livro da cura: Metafísica","Kitāb al-Shifāʾ: al-Ilāhiyyāt","árabe","séc. XI","TRATADO",P,"Islâmica (falsafa)","IJB","Período abássida")
R("ref.avicena.ilahiyyat.1-5","book.avicena.ilahiyyat","Livro I, caps. 5–7 (noções primeiras; o necessário e o possível por si)",P,LB)
B("book.ghazali.tahafut",["al-Ghazālī"],"A incoerência dos filósofos","Tahāfut al-falāsifa","árabe","c. 1095","TRATADO",P,"Islâmica (kalām ashʿarita)","IJB","Período seljúcida")
R("ref.ghazali.tahafut.1","book.ghazali.tahafut","Primeira questão (contra a eternidade do mundo)",P,"Divisão em vinte questões, independente da edição")
R("ref.ghazali.tahafut.17","book.ghazali.tahafut","Décima sétima questão (causalidade; o algodão e o fogo)",P,"Divisão em vinte questões, independente da edição")
B("book.ghazali.munqidh",["al-Ghazālī"],"O libertador do erro","al-Munqidh min al-ḍalāl","árabe","c. 1106–1110 (datação debatida)","OBRA",P,"Islâmica (kalām e sufismo)","IJB","Período seljúcida")
R("ref.ghazali.munqidh.inicio","book.ghazali.munqidh","seções iniciais (a busca da certeza e a crise cética sobre os sentidos e a razão)",P,"Divisão em seções das traduções; parágrafos a conferir em edição")
B("book.averroes.fasl",["Ibn Rushd (Averróis)"],"Discurso decisivo","Faṣl al-maqāl","árabe","c. 1179","TRATADO",P,"Islâmica (falsafa)","IJB","al-Andalus (período almôada)")
R("ref.averroes.fasl.integral","book.averroes.fasl","integral",P,"Obra breve; leitura integral")
B("book.averroes.tahafut",["Ibn Rushd (Averróis)"],"A incoerência da Incoerência","Tahāfut al-tahāfut","árabe","c. 1180","TRATADO",P,"Islâmica (falsafa)","IJB","al-Andalus (período almôada)")
R("ref.averroes.tahafut.17","book.averroes.tahafut","resposta à décima sétima questão de al-Ghazālī (primeira questão das ciências naturais; causalidade)",P,"Segue a ordem das questões do Tahāfut de al-Ghazālī")
B("book.suhrawardi.ishraq",["Shihāb al-Dīn Yaḥyā al-Suhrawardī"],"A filosofia da iluminação","Ḥikmat al-ishrāq","árabe","1186","TRATADO",P,"Islâmica (iluminacionismo)","IJB","Período aiúbida")
R("ref.suhrawardi.ishraq.2-1","book.suhrawardi.ishraq","Parte II (sobre as luzes), primeiro discurso; numeração de parágrafos da edição de Walbridge e Ziai a conferir",P,"Divisão em partes e discursos; a conferir em edição")
B("book.adamson.islamico",["Peter Adamson"],"Filosofia no mundo islâmico (tradução literal do título)","Philosophy in the Islamic World","inglês","2016","OBRA",S,"Historiografia da filosofia no mundo islâmico","EUR","Século XXI",notes="Oxford University Press, 2016 (A History of Philosophy without any Gaps, vol. 3).")
R("ref.adamson.islamico.integral","book.adamson.islamico","obra integral (capítulos sobre cada autor estudado)",S,"Catálogos de bibliotecas (Academia Austríaca de Ciências, Santa Clara) consultados em 2026-12-21")
# ---- filosofia judaica
B("book.saadia.crencas",["Saadia Gaon"],"Livro das crenças e opiniões","Kitāb al-Amānāt wa-l-Iʿtiqādāt","judeo-árabe","c. 933 (data debatida)","TRATADO",P,"Judaica (kalām judaico)","IJB","Período abássida")
R("ref.saadia.crencas.intro","book.saadia.crencas","Tratado introdutório (as fontes do conhecimento e a relação entre razão e tradição)",P,"Divisão em tratados; conferida no verbete «Saadya» da Stanford Encyclopedia of Philosophy (2026-12-21)")
B("book.maimonides.guia",["Moisés Maimônides"],"Guia dos perplexos","Dalālat al-ḥāʾirīn","judeo-árabe","c. 1190","TRATADO",P,"Judaica (filosofia)","IJB","al-Andalus e Egito aiúbida")
R("ref.maimonides.guia.1-50","book.maimonides.guia","Parte I, caps. 50–60 (atributos divinos e teologia negativa)",P,"Divisão em partes e capítulos, independente da edição")
R("ref.maimonides.guia.2-13","book.maimonides.guia","Parte II, caps. 13–25 (eternidade ou criação do mundo)",P,"Divisão em partes e capítulos, independente da edição")
R("ref.maimonides.guia.3-10","book.maimonides.guia","Parte III, caps. 10–12 (o mal como privação; os três tipos de mal)",P,"Divisão em partes e capítulos, independente da edição")
# ---- escolástica
B("book.anselmo.proslogion",["Anselmo de Cantuária"],"Proslógio","Proslogion","latim","c. 1077–1078","TRATADO",P,"Escolástica (primeira)","EUR","Século XI")
R("ref.anselmo.proslogion.2-4","book.anselmo.proslogion","caps. 2–4",P,"Divisão em capítulos, independente da edição")
B("book.gaunilo.insipiente",["Gaunilo de Marmoutiers"],"Em favor do insensato","Pro insipiente","latim","c. 1078–1079 (data aproximada)","TRATADO",P,"Escolástica (primeira)","EUR","Século XI")
R("ref.gaunilo.insipiente.6","book.gaunilo.insipiente","§ 6 (a ilha perdida)",P,"Divisão em parágrafos, independente da edição")
B("book.heloisa.cartas",["Heloísa"],"Cartas a Abelardo","Epistolae","latim","séc. XII (autoria e integridade debatidas)","CARTA",P,"Cristã latina (século XII)","EUR","Século XII",notes="Na numeração usual da correspondência, a carta 1 é a Historia calamitatum de Abelardo e a carta 2 a primeira de Heloísa. A autenticidade das cartas foi debatida; hoje a maioria dos estudiosos as aceita, mas a questão não é unânime.")
R("ref.heloisa.cartas.2","book.heloisa.cartas","Carta 2 (primeira carta de Heloísa a Abelardo)",P,"Numeração usual da correspondência, independente da edição")
B("book.abelardo.etica",["Pedro Abelardo"],"Conhece-te a ti mesmo (Ética)","Scito te ipsum","latim","c. 1138–1139 (data aproximada)","TRATADO",P,"Escolástica (século XII)","EUR","Século XII")
R("ref.abelardo.etica.1","book.abelardo.etica","Livro I, seções iniciais (vício, vontade, consentimento e pecado; a intenção)",P,"Divisão em livros e seções das traduções; parágrafos a conferir em edição")
B("book.hildegarda.scivias",["Hildegarda de Bingen"],"Scivias («Conhece os caminhos»)","Scivias","latim","c. 1141–1151","OBRA",P,"Cristã latina (século XII)","EUR","Século XII")
R("ref.hildegarda.scivias.decl","book.hildegarda.scivias","Declaração inicial (Protestificatio) e Livro I, visão 1",P,"Divisão em livros e visões, independente da edição")
B("book.tomas.suma-teologica",["Tomás de Aquino"],"Suma teológica","Summa theologiae","latim","1265–1274","TRATADO",P,"Escolástica (século XIII)","EUR","Século XIII")
R("ref.tomas.st.1-2-3","book.tomas.suma-teologica","I, q. 2, a. 1–3 (a existência de Deus; as cinco vias)",P,QA)
R("ref.tomas.st.1-2-94","book.tomas.suma-teologica","I-II, q. 94, a. 2 (os preceitos da lei natural)",P,QA)
B("book.tomas.scg",["Tomás de Aquino"],"Suma contra os gentios","Summa contra gentiles","latim","c. 1259–1265","TRATADO",P,"Escolástica (século XIII)","EUR","Século XIII")
R("ref.tomas.scg.1-3","book.tomas.scg","Livro I, caps. 3–8 (verdades acessíveis à razão e verdades de fé; acordo entre razão e fé)",P,LB)
B("book.escoto.ordinatio",["João Duns Escoto"],"Ordinatio","Ordinatio","latim","início do séc. XIV","TRATADO",P,"Escolástica (séculos XIII–XIV)","EUR","Século XIV")
R("ref.escoto.ordinatio.1-3","book.escoto.ordinatio","I, dist. 3, parte 1, q. 1–2 (univocidade do conceito de ente)",P,"Divisão em livro, distinção, parte e questão, independente da edição")
R("ref.escoto.ordinatio.2-3","book.escoto.ordinatio","II, dist. 3, parte 1, q. 1–6 (o princípio de individuação)",P,"Divisão em livro, distinção, parte e questão, independente da edição")
B("book.ockham.summa",["Guilherme de Ockham"],"Suma de lógica","Summa logicae","latim","c. 1323","TRATADO",P,"Escolástica (século XIV)","EUR","Século XIV")
R("ref.ockham.summa.1-14","book.ockham.summa","Parte I, caps. 14–17 (os universais)",P,"Divisão em partes e capítulos, independente da edição")
R("ref.ockham.summa.1-63","book.ockham.summa","Parte I, caps. 63–64 (a suposição e as suas divisões)",P,"Divisão em partes e capítulos, independente da edição")
R("ref.ockham.summa.3-3-1","book.ockham.summa","Parte III-3, cap. 1 (as divisões das consequências)",P,"Divisão em partes e capítulos; a conferir em edição")
B("book.marenbon.medieval",["John Marenbon"],"Filosofia medieval: uma introdução histórica e filosófica (tradução literal do título)","Medieval Philosophy: An Historical and Philosophical Introduction","inglês","2007","OBRA",S,"Historiografia da filosofia medieval","EUR","Século XXI",notes="Routledge, 2007.")
R("ref.marenbon.medieval.integral","book.marenbon.medieval","obra integral",S,"Catálogo da Routledge e de bibliotecas, consultados em 2026-12-21")
# ---- Índia e China
B("book.sankara.bsbh",["Śaṅkara"],"Comentário aos Brahmasūtras","Brahmasūtrabhāṣya","sânscrito","séc. VIII–IX (debatido)","TRATADO",P,"Indiana (Advaita Vedānta)","IND","Período clássico tardio")
R("ref.sankara.bsbh.intro","book.sankara.bsbh","Introdução (sobre a superposição, adhyāsa) e comentário a 1.1.1",P,"Numeração dos sūtras (adhyāya, pāda, sūtra), independente da edição")
B("book.ramanuja.sribhasya",["Rāmānuja"],"Śrībhāṣya","Śrībhāṣya","sânscrito","séc. XI–XII (datas tradicionais da vida, 1017–1137, debatidas)","TRATADO",P,"Indiana (Viśiṣṭādvaita Vedānta)","IND","Período medieval")
R("ref.ramanuja.sribhasya.1-1-1","book.ramanuja.sribhasya","comentário a 1.1.1 (crítica à doutrina da avidyā; as objeções que a tradição posterior agrupou como «sete impossibilidades»)",P,"Numeração dos sūtras (adhyāya, pāda, sūtra), independente da edição")
B("book.jinsilu",["Zhu Xi e Lü Zuqian (orgs.)"],"Reflexões sobre coisas à mão","Jinsilu","chinês clássico","1175","COLETANEA",P,"Chinesa (neoconfucionismo)","CHN","Dinastia Song",notes="Antologia de falas e textos de Zhou Dunyi, Zhang Zai e dos irmãos Cheng, organizada em 14 capítulos.")
R("ref.jinsilu.1-3","book.jinsilu","cap. 1 (a substância do Dao; li e qi) e cap. 3 (a investigação das coisas e o estudo exaustivo do princípio)",P,"Divisão tradicional em 14 capítulos, conferida em sumários de traduções (2026-12-21)")
# ---- humanismo tardo-medieval
B("book.pizan.cidade",["Christine de Pizan"],"A cidade das damas","Le Livre de la cité des dames","francês médio","c. 1404–1405","OBRA",P,"Humanismo tardo-medieval","EUR","Século XV")
R("ref.pizan.cidade.1-1","book.pizan.cidade","Livro I, caps. 1–10 (a leitura de Mateolo; Razão, Retidão e Justiça; resposta aos detratores das mulheres)",P,"Divisão em livros e capítulos, conferida em sumários de traduções (2026-12-21)")
dump('bibliography/f03.json',{"fileType":"bibliography","books":books,"editions":[],"references":refs})
print(len(books),len(refs))
