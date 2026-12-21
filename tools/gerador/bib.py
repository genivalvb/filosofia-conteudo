from common import *
SEP='Stanford Encyclopedia of Philosophy'
books=[]; refs=[]
def B(id,authors,titlePt,orig,lang,date,wt,src,trad,region,period=None,notes=None,movement=None):
    b={"id":id,"authors":authors,"titlePt":titlePt,"titleOriginal":orig,"originalLanguage":lang,"originalDate":date,"workType":wt,"sourceType":src,"tradition":trad,"region":region}
    if period: b["period"]=period
    if movement: b["movement"]=movement
    if notes: b["notes"]=notes
    books.append(b)
def R(id,book,loc,src,source):
    refs.append({"id":id,"bookId":book,"locator":loc,"sourceType":src,"verification":ver(source)})
P,S='PRIMARY','SECONDARY'
B("book.platao.apologia",["Platão"],"Apologia de Sócrates","Apologia Sōkratous","grego antigo","séc. IV a.C. (data exata de composição debatida)","DISCURSO",P,"Filosofia grega clássica","EUR","Antiguidade")
B("book.platao.teeteto",["Platão"],"Teeteto","Theaitētos","grego antigo","séc. IV a.C. (data exata de composição debatida)","DIALOGO",P,"Filosofia grega clássica","EUR","Antiguidade")
B("book.platao.eutifron",["Platão"],"Eutífron","Euthyphrōn","grego antigo","séc. IV a.C. (data exata de composição debatida)","DIALOGO",P,"Filosofia grega clássica","EUR","Antiguidade")
B("book.aristoteles.metafisica",["Aristóteles"],"Metafísica","Ta meta ta physika","grego antigo","séc. IV a.C.","TRATADO",P,"Filosofia grega clássica","EUR","Antiguidade",notes="O título e a reunião dos livros vêm da organização posterior do corpus aristotélico, não do próprio Aristóteles.")
B("book.diogenes.vidas",["Diógenes Laércio"],"Vidas e doutrinas dos filósofos ilustres","Bioi kai gnōmai tōn en philosophiai eudokimēsantōn","grego antigo","séc. III d.C. (datação aproximada e debatida)","OBRA",P,"Doxografia grega tardia","EUR","Antiguidade tardia",notes="Fonte antiga sobre a história da filosofia grega; o título grego varia entre manuscritos e edições.")
B("book.seneca.cartas",["Sêneca"],"Cartas a Lucílio","Epistulae morales ad Lucilium","latim","c. 62–65 d.C. (datação aproximada)","CARTA",P,"Estoicismo romano","EUR","Antiguidade")
B("book.descartes.meditacoes",["René Descartes"],"Meditações sobre a filosofia primeira","Meditationes de prima philosophia","latim","1641","TRATADO",P,"Racionalismo moderno","EUR","Modernidade")
B("book.kant.esclarecimento",["Immanuel Kant"],"Resposta à pergunta: o que é esclarecimento?","Beantwortung der Frage: Was ist Aufklärung?","alemão","1784 (Berlinische Monatsschrift, dezembro)","ARTIGO",P,"Iluminismo alemão","EUR","Modernidade")
B("book.russell.problemas",["Bertrand Russell"],"Os problemas da filosofia","The Problems of Philosophy","inglês","1912","OBRA",P,"Filosofia analítica","EUR","Século XX")
B("book.midgley.encanamento",["Mary Midgley"],"Encanamento filosófico (tradução literal do título)","Philosophical Plumbing","inglês","1992","CAPITULO",P,"Filosofia britânica contemporânea","EUR","Século XX",notes="Capítulo de A. Phillips Griffiths (org.), The Impulse to Philosophise, Cambridge University Press, 1992. Sem tradução usual em português conhecida pelo autor do lote.")
B("book.sorjuana.resposta",["Sor Juana Inés de la Cruz"],"Resposta a sóror Filoteia da Cruz","Respuesta a sor Filotea de la Cruz","espanhol","1691 (data da carta; publicação póstuma)","CARTA",P,"Pensamento novo-hispano (barroco)","LAT","Século XVII")
B("book.confucio.analectos",["Confúcio (atribuição tradicional; ditos registrados por discípulos e compilados depois)"],"Analectos","Lunyu","chinês clássico","compilação entre os séc. V a.C. e o séc. II a.C. (datação e processo de compilação debatidos)","OBRA",P,"Confucionismo clássico","CHN","Período clássico chinês",notes="A autoridade do texto transmitido e sua datação são objeto de debate acadêmico recente.")
B("book.zhuangzi",["Zhuangzi (atribuição tradicional; obra de várias mãos)"],"Zhuangzi","Zhuangzi","chinês clássico","séc. IV a.C. em diante (capítulos internos atribuídos a Zhuangzi, hipótese debatida; demais capítulos posteriores)","OBRA",P,"Daoísmo clássico","CHN","Período clássico chinês")
B("book.upanisad.chandogya",["Anônimo (tradição védica)"],"Chāndogya Upaniṣad","Chāndogya Upaniṣad","sânscrito","período védico tardio (datação debatida)","OBRA",P,"Upaniṣads (pensamento védico tardio)","IND","Período védico tardio")
B("book.nyaya.sutra",["Gautama (Akṣapāda), atribuição tradicional"],"Nyāya-sūtra","Nyāyasūtra","sânscrito","primeiros séculos da era comum (datação debatida)","SUTRA",P,"Nyāya","IND","Período clássico indiano")
B("book.hountondji.filosofia-africana",["Paulin J. Hountondji"],"Sobre a «filosofia africana»: crítica da etnofilosofia (tradução literal do título)","Sur la «philosophie africaine»: critique de l'ethnophilosophie","francês","1976","OBRA",P,"Filosofia africana contemporânea","AFR","Século XX",notes="Paris, Maspero, 1976. Tradução inglesa: African Philosophy: Myth and Reality (1983).")
B("book.oruka.sagacidade",["Henry Odera Oruka (org.)"],"Filosofia da sagacidade: pensadores indígenas e o debate moderno sobre a filosofia africana (tradução literal do título)","Sage Philosophy: Indigenous Thinkers and Modern Debate on African Philosophy","inglês","1990","COLETANEA",P,"Filosofia africana contemporânea","AFR","Século XX",notes="Leiden, E. J. Brill, 1990. Reúne entrevistas com sábios quenianos e a exposição do projeto pelo organizador.")
B("book.hadot.filosofia-antiga",["Pierre Hadot"],"O que é a filosofia antiga?","Qu'est-ce que la philosophie antique?","francês","1995","OBRA",S,"Historiografia da filosofia antiga","EUR","Século XX")
B("book.vannorden.retomar",["Bryan W. Van Norden"],"Retomar a filosofia: um manifesto multicultural (tradução literal do título)","Taking Back Philosophy: A Multicultural Manifesto","inglês","2017","OBRA",S,"Filosofia comparada","EUR","Século XXI",notes="Columbia University Press, 2017.")
R("ref.platao.apologia.integral","book.platao.apologia","17a–42a (paginação Stephanus; obra integral)",P,"Corpus platônico, paginação Stephanus (Perseus / edições críticas usuais)")
R("ref.platao.apologia.38a","book.platao.apologia","37e–38a (paginação Stephanus)",P,"Corpus platônico, paginação Stephanus (Perseus / edições críticas usuais)")
R("ref.platao.teeteto.155d","book.platao.teeteto","155c–d (paginação Stephanus)",P,"Corpus platônico, paginação Stephanus; passagem do espanto em 155d discutida na literatura especializada")
R("ref.platao.eutifron.integral","book.platao.eutifron","2a–16a (paginação Stephanus; obra integral)",P,"Corpus platônico, paginação Stephanus (Projeto Gutenberg; edições usuais)")
R("ref.platao.eutifron.10a","book.platao.eutifron","9e–11b (paginação Stephanus)",P,"Corpus platônico, paginação Stephanus; passagem do «dilema de Eutífron» (10a)")
R("ref.aristoteles.metafisica.a2","book.aristoteles.metafisica","Livro I (A), cap. 2, 982b11–28 (paginação Bekker)",P,"Corpus aristotélico, paginação Bekker; passagem do espanto em 982b12")
R("ref.diogenes.vidas.prologo","book.diogenes.vidas","Livro I, Prólogo, §§ 1–12",P,"Tradução de R. D. Hicks (Loeb), Prólogo do Livro I, na edição eletrônica de LacusCurtius (Universidade de Chicago)")
R("ref.seneca.cartas.2-84","book.seneca.cartas","Cartas 2 e 84",P,"Epistulae morales, cartas 2 e 84 (Wikisource; Standard Ebooks, trad. Gummere)")
R("ref.descartes.meditacoes.m1","book.descartes.meditacoes","Meditação Primeira (AT VII 17–23)",P,"Edição Adam e Tannery, vol. VII (paginação AT)")
R("ref.kant.esclarecimento.integral","book.kant.esclarecimento","texto integral (Akademie-Ausgabe, vol. VIII)",P,"Wikisource alemão (texto de 1784); verbete «What Is Enlightenment?» (Wikipedia) para os dados de publicação")
R("ref.russell.problemas.cap1","book.russell.problemas","cap. I, «Appearance and Reality» (Aparência e realidade)",P,f"Exemplar digitalizado da Home University Library (Internet Archive), sumário; {SEP}, verbete «Bertrand Russell»")
R("ref.russell.problemas.cap15","book.russell.problemas","cap. XV, «The Value of Philosophy» (O valor da filosofia)",P,f"Exemplar digitalizado da Home University Library (Internet Archive), sumário; {SEP}, verbete «Bertrand Russell»")
R("ref.midgley.encanamento.integral","book.midgley.encanamento","ensaio integral",P,"Página do capítulo no Cambridge Core (The Impulse to Philosophise, 1992, pp. 139–152)")
R("ref.sorjuana.resposta.integral","book.sorjuana.resposta","carta integral",P,"Verbete «La Respuesta a Sor Filotea de la Cruz» (Wikipedia) e fontes acadêmicas indicadas na busca (Cambridge Core; Florida Philosophical Review)")
R("ref.confucio.analectos.sel","book.confucio.analectos","2.15, 2.17, 12.2 e 15.24 (numeração usual; algumas edições deslocam a numeração em uma passagem)",P,f"{SEP}, verbete «Confucius» (Mark Csikszentmihalyi, rev. 2024)")
R("ref.zhuangzi.cap2-17","book.zhuangzi","cap. 2 (capítulos internos) e cap. 17, diálogo de Zhuangzi e Huizi sobre a alegria dos peixes",P,f"{SEP}, verbete «Zhuangzi» (Chad Hansen, rev. 2024)")
R("ref.upanisad.chandogya.6","book.upanisad.chandogya","Livro 6 (6.1–6.16), diálogo de Uddālaka Āruṇi e Śvetaketu",P,"Texto e traduções do Livro 6 (wisdomlib; shlokam) e verbete «Uddālaka Āruṇi»")
R("ref.nyaya.sutra.1-1","book.nyaya.sutra","1.1.1–1.1.7",P,"Internet Encyclopedia of Philosophy, verbete «Nyāya»")
R("ref.hountondji.filosofia-africana.cap1","book.hountondji.filosofia-africana","cap. 1 (a leitura integral é recomendada)",P,"Verbete «Paulin Hountondji» (Wikipedia) e CODESRIA Bulletin, fev. 2024")
R("ref.oruka.sagacidade.exposicao","book.oruka.sagacidade","exposição do projeto pelo organizador, antes das entrevistas",P,f"{SEP}, verbete «African Sage Philosophy» (Dismas Masolo)")
R("ref.hadot.filosofia-antiga.integral","book.hadot.filosofia-antiga","obra integral",S,"Catálogo da Bibliothèque nationale de France (notice bibliographique) e verbete «Pierre Hadot»")
R("ref.vannorden.retomar.integral","book.vannorden.retomar","obra integral",S,"Resenha na LSE Review of Books (2018) e Project MUSE")
dump('bibliography/f01.json',{"fileType":"bibliography","books":books,"editions":[],"references":refs})
