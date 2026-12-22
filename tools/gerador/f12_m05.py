from f12_common import *
MOD="f12.m05"
u1=unit(MOD,1,"Nyāya e budismo: o debate sobre Īśvara",3,
["Expor argumentos de Udayana.","Expor a crítica budista de um criador permanente.","Comparar as formas de argumentar."],
r"""### Nyāya

Na filosofia indiana, a escola **Nyāya** defende a existência de um **Īśvara** (senhor) por inferências. Uma forma conhecida: o mundo, como um pote, é um efeito; todo efeito tem um agente inteligente; logo, o mundo tem um agente. Udayana, no *Nyāyakusumāñjali* (séc. XI), reúne várias razões, além da causalidade, entre elas a combinação dos átomos e a autoridade dos Vedas.

### Crítica budista

Dharmakīrti critica a ideia de um criador **permanente**: aquilo que não muda não pode produzir efeitos sucessivos; se a causa é permanente, por que não produz tudo de uma vez? Também se questiona se a semelhança entre um pote e o mundo basta para estender a regra observada em artefatos a tudo. A crítica budista não nega a causalidade: nega que haja uma primeira causa eterna.

Dharmakīrti é anterior a Udayana em alguns séculos; Udayana, por sua vez, responde a críticas budistas.

### Comparação

Há parentesco com o argumento do desígnio, mas não identidade: os conceitos de efeito, agente e inferência pertencem a uma teoria própria das fontes de conhecimento. A leitura dos textos em tradução exige cuidado com termos técnicos.""",
[("isvara","Īśvara","Senhor, o agente inteligente que o Nyāya infere."),
 ("permanencia","Objeção da permanência","O imutável não pode produzir efeitos sucessivos.")],
"Se um pote tem oleiro, o que tem o mundo?",
["Um agente eterno pode agir em sucessão?","A analogia de artefatos generaliza?"],
["ref.udayana.kusumanjali.5","ref.dharmakirti.pramana.2"],[],"ref.sep.r-dharmakirti.sel",
[("Como o Nyāya infere Īśvara?","De efeito a agente inteligente."),("Que objeção faz Dharmakīrti?","O permanente não produz efeitos sucessivos.")],
"Leia os trechos indicados de Udayana e Dharmakīrti.",
("LOGIC_EXERCISE","A inferência do agente","- Ponha o argumento do pote em premissas.\n- Formule a objeção da permanência como contraexemplo.",["c08","c10"]),
[S("A inferência do Nyāya, na forma do pote, vai:",["do mundo como efeito a um agente inteligente","do conceito de um ser perfeito à sua existência","da experiência mística a um dever moral","da ordem social a uma igreja instituída"],"Argumento da causalidade.","c04","ARGUMENTATION"),
 S("A crítica de Dharmakīrti dirige-se sobretudo a:",["um criador eterno e imutável como causa","a ideia de que há causas e efeitos","a existência de potes e de oleiros","o uso de inferências em qualquer assunto"],"Permanência.","c04","ARGUMENTATION"),
 V("A crítica budista exposta nega toda causalidade.",False,"Nega uma primeira causa eterna.","c13","CRITICAL_ANALYSIS"),
 V("Udayana reúne mais de um tipo de razão a favor de Īśvara.",True,"Nyāyakusumāñjali.","c04","KNOWLEDGE"),
 S("Comparar esse debate ao argumento do desígnio exige:",["notar semelhança sem apagar teorias próprias do conhecimento","supor que os autores leram Hume antes de escrever","dizer que as inferências são idênticas em tudo","ignorar os termos técnicos das duas tradições"],"Prudência.","c13","CRITICAL_ANALYSIS"),
 D("AUTHOR_COMPARISON","Compare o argumento do Nyāya e a crítica budista, apontando o que cada um precisaria para vencer.",["Reconstrói o Nyāya.","Reconstrói a objeção.","Declara critério.","Aponta o ônus de cada lado."],"rub.comparacao",["c08","c10"])],mins=(180,90))
u2=unit(MOD,2,"Vedānta: Śaṅkara e Rāmānuja sobre Brahman",3,
["Distinguir não dualismo e não dualismo qualificado.","Explicar o papel das escrituras.","Comparar as duas leituras."],
r"""### Brahman

O **Vedānta** interpreta os Upaniṣads sobre a realidade última, **Brahman**. Duas leituras principais divergem sobre a relação entre Brahman, o si-mesmo e o mundo.

### Śaṅkara

Na introdução ao comentário dos *Brahmasūtra*, Śaṅkara descreve a **superposição** (*adhyāsa*): atribui-se ao si-mesmo o que é do corpo, e a este o que é do si-mesmo. Na leitura **Advaita**, só Brahman é real em sentido último; o conhecimento que desfaz o erro é o caminho da libertação.

### Rāmānuja

Rāmānuja, no *Śrībhāṣya*, rejeita que o mundo e os si-mesmos sejam ilusão: são reais e dependem de Brahman como um corpo depende da alma. A analogia entre corpo e alma é desenvolvida em outros pontos do comentário; na passagem lida, o centro é a crítica à doutrina da ignorância (*avidyā*). É o **Viśiṣṭādvaita** (o «não dualismo qualificado»), em que Brahman é um Deus pessoal e a devoção tem lugar central.

### Método

Ambos argumentam a partir de textos considerados autoritativos e de razões; o papel da **escritura** como fonte de conhecimento é parte do argumento, e não se deve avaliá-los como se fossem provas sem pressupostos. Comparações com metafísicas europeias ajudam, mas podem impor categorias.""",
[("adhyasa","Superposição (adhyāsa)","Atribuição errônea de propriedades entre si-mesmo e corpo."),
 ("visistadvaita","Não dualismo qualificado","Mundo e si-mesmos reais, dependentes de Brahman.")],
"Confundir a corda com uma serpente muda o que se vê sem criar serpente.",
["O erro tem realidade?","A escritura é fonte de conhecimento?"],
["ref.sankara.bsbh.intro","ref.ramanuja.sribhasya.1-1-1-avidya"],["ref.upanisad.chandogya.6"],"ref.iep.advaita.sel",
[("O que é adhyāsa?","A superposição de propriedades."),("Como Rāmānuja vê o mundo?","Real e dependente de Brahman.")],
"Leia a introdução de Śaṅkara e o início do comentário de Rāmānuja.",
("COMPARISON","Dois não dualismos","- Compare o estatuto do mundo e do si-mesmo.\n- Indique que razões e que textos cada autor usa.",["c08","c10"]),
[S("A superposição, em Śaṅkara, é:",["atribuir a um termo o que pertence a outro","a união de duas escrituras numa só","a fundação de uma nova escola","a prova lógica da existência do mundo"],"Introdução.","c04","KNOWLEDGE"),
 S("Para Rāmānuja, os si-mesmos individuais são:",["reais e dependentes de Brahman","ilusórios e sem qualquer realidade","iguais a Brahman sem distinção","produtos do corpo material apenas"],"Śrībhāṣya.","c04","INTERPRETATION"),
 V("Śaṅkara e Rāmānuja concordam que o mundo é uma ilusão.",False,"Rāmānuja afirma sua realidade.","c04","INTERPRETATION"),
 V("A escritura entra como fonte de conhecimento na argumentação de ambos.",True,"Método.","c04","ARGUMENTATION"),
 S("Um risco da comparação com metafísicas europeias é:",["impor categorias que distorcem o argumento","encontrar pontos de contato entre tradições","ler os textos em tradução com cuidado","declarar o critério de comparação usado"],"Método comparativo.","c13","CRITICAL_ANALYSIS"),
 D("AUTHOR_COMPARISON","Compare Śaṅkara e Rāmānuja sobre o estatuto do mundo.",["Expõe a posição de cada um.","Usa localizador.","Declara critério.","Indica um limite."],"rub.comparacao",["c08","c10"])],mins=(240,90))
u3=unit(MOD,3,"China antiga: a vontade do Céu e o Céu sem vontade",3,
["Explicar a vontade do Céu entre os moístas.","Explicar o Céu em Xunzi.","Comparar as consequências práticas."],
r"""### Dois modos de falar do Céu

No pensamento chinês antigo, **Tian** (Céu) tem usos variados: fonte de normas, ordem natural, força que age. Dois textos opostos ajudam a pensar.

### Os moístas

Nos capítulos sobre a **vontade do Céu**, o *Mozi* sustenta que o Céu quer a justiça e a preocupação imparcial por todos, recompensa e pune; a vontade do Céu serve como **padrão** para julgar doutrinas e governantes, como o compasso para o artesão.

### Xunzi

No capítulo 17, *Discurso sobre o Céu*, Xunzi sustenta que o curso do Céu é constante e não muda conforme o bom ou o mau governante; desgraças dependem em larga medida da conduta humana. Convém distinguir as tarefas do Céu e as dos homens; a súplica por chuva, os ritos diante de eclipses e a adivinhação têm valor como ornamento (*wen*) da vida humana, sem eficácia sobre o Céu.

### Avaliação

Os dois pensam a relação entre ordem cósmica e conduta, mas discordam sobre a existência de uma vontade. O termo «religião» é uma categoria posterior para esses textos; usá-la pede cautela. A comparação com debates sobre providência deve respeitar as diferenças.""",
[("tianzhi","Vontade do Céu","Padrão de justiça atribuído ao Céu pelos moístas."),
 ("ceu-constante","Céu constante","Ordem sem resposta a méritos, em Xunzi.")],
"Uma seca pode ser lida como castigo ou como parte do curso da natureza.",
["De onde vem o padrão moral?","Um rito vale sem eficácia sobrenatural?"],
["ref.mozi.tianzhi.26-28","ref.xunzi.tianlun.17"],["ref.sep.r-xunzi.sel"],"ref.sep.r-mohism.sel",
[("Que função tem a vontade do Céu no Mozi?","Padrão para julgar."),("Como Xunzi vê o Céu?","Ordem constante, sem resposta a méritos.")],
"Leia os capítulos 26 a 28 do Mozi e o capítulo 17 do Xunzi.",
("COMPARISON","Vontade ou constância","- Compare os dois textos quanto à fonte das normas.\n- Relacione com o problema do mal.",["c10","c08"]),
[S("Nos capítulos sobre a vontade do Céu, ela funciona como:",["padrão para julgar condutas e doutrinas","descrição do movimento dos planetas","mito sem qualquer pretensão normativa","técnica para prever colheitas anuais"],"Mozi 26–28.","c04","INTERPRETATION"),
 S("Para Xunzi, o curso do Céu:",["é constante e não muda com os governantes","premia cada ato justo com bom tempo","depende das preces feitas nos templos","é uma ilusão da mente humana apenas"],"Cap. 17.","c04","INTERPRETATION"),
 V("Xunzi recomenda abandonar os ritos por serem sem valor.",False,"Têm valor humano, sem efeito mágico.","c13","CRITICAL_ANALYSIS"),
 V("Os moístas atribuem ao Céu a vontade de justiça.",True,"Tese central.","c04","KNOWLEDGE"),
 S("Aplicar a palavra «religião» a esses textos:",["pede cautela por ser categoria posterior","é a única forma correta de lê-los","não tem qualquer utilidade filosófica","prova que os textos são idênticos"],"Delimitação.","c10","CRITICAL_ANALYSIS"),
 D("AUTHOR_COMPARISON","Compare o Céu no Mozi e em Xunzi e suas consequências para a conduta.",["Expõe cada posição.","Usa localizador.","Declara critério.","Indica limite da comparação."],"rub.comparacao",["c08","c10"])],mins=(180,90))
module(5,"Tradições indianas e chinesas","Īśvara, Brahman e o Céu.",[u1,u2,u3])
