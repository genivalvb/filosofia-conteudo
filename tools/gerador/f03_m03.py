import helpers  # F03 aprovada pela banca (R1, R2 e conferência, 2026-12-21)
from helpers import *
import json
MOD="f03.m03"
INT="Responda primeiro às questões objetivas. Na questão discursiva, escreva sem consultar os pontos esperados; eles aparecem depois do envio, com a rubrica, para a sua autoavaliação."
# ---------- u01
uid=MOD+".u01"
u01=U(MOD,1,"Saadia Gaon: razão, tradição e as fontes do conhecimento",2,
["Situar Saadia Gaon e o *Livro das crenças e opiniões*.",
 "Distinguir as quatro fontes do conhecimento apresentadas no tratado introdutório.",
 "Explicar por que, para Saadia, a revelação é útil mesmo quando a razão pode chegar à mesma verdade."],
r"""
### Saadia Gaon

**Saadia ben Joseph** (882–942), nascido no Egito, foi o dirigente (*gaon*) da academia rabínica de Sura, na Babilônia. Escreveu em **judeo-árabe**, isto é, árabe em caracteres hebraicos. O *Livro das crenças e opiniões* (c. 933) é uma das primeiras grandes obras sistemáticas de filosofia judaica e dialoga de perto com o kalām estudado no módulo anterior.

### O problema da dúvida

No tratado introdutório, Saadia parte de uma constatação: as pessoas erram e ficam em dúvida porque investigam mal, desistem cedo ou confundem o que é percebido com o que é inferido. Seu objetivo é levar quem crê sem examinar a crer com conhecimento e quem duvida a alcançar certeza.

### As fontes do conhecimento

Saadia apresenta três fontes comuns a todos e acrescenta uma quarta:

1. o conhecimento pelos **sentidos**;
2. o conhecimento imediato da **razão** (por exemplo, que dizer a verdade é bom e mentir é ruim);
3. o conhecimento **inferido necessariamente** (quem vê fumaça e não vê o fogo conclui que há fogo);
4. a **tradição confiável**, isto é, o testemunho transmitido por quem merece crédito.

A quarta fonte não é um salto para fora das outras: o testemunho depende de que alguém tenha percebido algo e de que a transmissão possa ser examinada.

### Razão e revelação

Se a razão pode conhecer as verdades religiosas, para que a revelação? Saadia responde que a investigação racional é longa, sujeita a interrupções e não está ao alcance de todos; a revelação dá a verdade desde o início, e a razão pode depois confirmá-la. Há leituras diferentes sobre quanto a razão é, para ele, autônoma e quanto já é orientada pela tradição que pretende confirmar.
""",
[("saadia-fontes","Fontes do conhecimento (Saadia)","Sentidos, razão imediata, inferência necessária e tradição confiável."),
 ("tradicao-confiavel","Tradição confiável","Testemunho transmitido por fontes dignas de crédito, sujeito a exame."),
 ("razao-revelacao","Razão e revelação","Relação entre o que se pode demonstrar e o que foi transmitido como revelado.")],
r"""
- Acreditar que uma cidade distante existe sem tê-la visto é confiar em testemunho. O problema é dizer quando o testemunho merece crédito.
- Um aluno pode receber o resultado de um cálculo do professor e só depois aprender a demonstrá-lo: é a analogia que ajuda a entender o papel provisório da autoridade.
""",
["O testemunho é uma fonte de conhecimento ou apenas de crença?",
 "Se a razão confirma o que a revelação diz, a revelação acrescenta algo?",
 "Um argumento que já sabe aonde quer chegar pode ser imparcial?"],
[("ref.saadia.crencas.intro","REQUIRED","INTERMEDIARIA"),("ref.adamson.islamico.integral","COMPLEMENTARY","INTRODUTORIA")],
[("Quem foi Saadia Gaon?","Dirigente da academia de Sura (séc. X), autor do Livro das crenças e opiniões."),
 ("Quais são as quatro fontes do conhecimento?","Sentidos, razão imediata, inferência necessária e tradição confiável."),
 ("Qual é o exemplo de inferência necessária?","Da fumaça vista conclui-se o fogo não visto."),
 ("Por que a revelação é útil, segundo Saadia?","A investigação é longa e nem todos a alcançam; a revelação dá a verdade desde o início.")],
[T(uid,1,"READING","Ler o tratado introdutório","Leitura do tratado introdutório.","Conhecer o texto na fonte.",
 "- Leia o tratado introdutório numa tradução.\n- No caderno, faça um resumo de leitura com as causas da dúvida e as fontes do conhecimento.",
 70,["ref.saadia.crencas.intro"],"Resumo de leitura registrado.","Conhecimento do texto.",["c03","c01"],RS("READING_SUMMARY")),
 T(uid,2,"CONCEPT_STUDY","Classificar fontes de crenças","Aplicação das quatro fontes.","Exercitar a distinção entre fontes.",
 "- Liste oito coisas em que você acredita e classifique cada uma segundo a fonte principal.\n- Escolha as que dependem de testemunho e diga que razões você tem para confiar.\n- Registre no caderno como nota.",
 40,["ref.saadia.crencas.intro"],"Classificação registrada.","Análise das razões das próprias crenças.",["c02","c15"],RS("NOTE"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,3,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação objetiva.","Verificar a compreensão.","- Faça a avaliação depois das atividades.",25,[],"Avaliação da unidade enviada.","Evidência de compreensão.",["c03"],{"assessmentId":"asmt."+uid},pre(uid,2,"A avaliação pressupõe o exercício."))])
a01=A(uid,"Avaliação — Saadia Gaon",[
 SC(uid,1,"O *Livro das crenças e opiniões* foi escrito originalmente em:",["Hebraico rabínico","Judeo-árabe","Aramaico","Grego"],"b","Árabe em caracteres hebraicos.",["c01"]),
 MC(uid,2,"Quais das seguintes são fontes do conhecimento no tratado introdutório? Marque todas as corretas.",["Percepção dos sentidos","Inferência necessária","Opinião da maioria","Tradição confiável"],["a","b","d"],"São quatro, com a razão imediata.",["c02"]),
 SC(uid,3,"Concluir que há fogo ao ver fumaça é, para Saadia, exemplo de:",["Percepção direta do fogo","Inferência necessária","Tradição","Revelação"],"b","Conhecimento inferido.",["c04"]),
 SC(uid,4,"Segundo Saadia, a revelação é útil mesmo quando a razão pode alcançar a verdade porque:",["A razão é sempre enganosa","A investigação é longa e nem todos a completam, e a revelação dá a verdade desde o início","A revelação proíbe investigar","A razão só trata de números"],"b","Argumento do tratado introdutório.",["c03","c10"],("ARGUMENTATION",)),
 TF(uid,5,"Para Saadia, o testemunho transmitido dispensa todo exame da fonte.",False,"A tradição precisa ser confiável.",["c02"])],kind="OBJECTIVE",instr=OBJ)
# ---------- u02
uid=MOD+".u02"
u02=U(MOD,2,"Maimônides: os atributos divinos e a via negativa",2,
["Situar Maimônides e o destinatário do *Guia dos perplexos*.",
 "Reconstruir o argumento contra os atributos essenciais afirmados de Deus.",
 "Distinguir atributos de ação e atributos negativos."],
r"""
### Maimônides e o *Guia*

**Moisés ben Maimon** (1138–1204), nascido em Córdoba, deixou al-Andalus sob o domínio almôada e viveu no Egito, onde foi médico e autoridade rabínica. O *Guia dos perplexos* (c. 1190), em judeo-árabe, é endereçado a um discípulo que conhece a filosofia e a lei e não sabe como conciliá-las quando o sentido literal das Escrituras parece contrariar a demonstração. O próprio autor avisa que o livro foi escrito para não entregar tudo à primeira leitura, o que alimenta até hoje uma disputa sobre suas posições reais.

### O problema dos atributos

As Escrituras dizem que Deus é sábio, poderoso, misericordioso, que se ira. Maimônides sustenta (I.50–60) que Deus é uno num sentido estrito: não tem partes nem composição. Ora, um atributo afirmado como algo **acrescentado** à essência introduziria multiplicidade; e um atributo que fosse parte da definição suporia composição. Logo, não se podem afirmar de Deus atributos essenciais.

### O que se pode dizer

Restam dois modos:

- **atributos de ação**: descrevem os efeitos ("é misericordioso" quer dizer que há no mundo efeitos como os que, num ser humano, viriam da misericórdia), sem afirmar um estado interior em Deus;
- **atributos negativos**: dizer que Deus não é corpo, não é múltiplo, não é ignorante. Quanto mais negações se demonstram, mais se conhece, porque se exclui o que não convém (I.58–60).

Maimônides ilustra com alguém que só sabe que existe um navio e vai eliminando o que ele não é: não é mineral, não é planta, não é animal, não é uma esfera, até chegar muito perto do que é.

### Objeções

Negar pode informar? Se cada negação só exclui, não se chega a um conteúdo positivo; e a oração e a linguagem religiosa parecem pressupor mais do que isso. A tradição posterior discutiu essa posição; Tomás de Aquino a examina na *Suma teológica* I, q. 13, a. 2.
""",
[("atributo-acao","Atributo de ação","Predicado que descreve efeitos da atividade divina, não um estado da essência."),
 ("via-negativa","Via negativa","Conhecer por demonstrar o que não convém a Deus."),
 ("unidade-divina","Unidade estrita","Tese de que em Deus não há composição de nenhum tipo.")],
r"""
- "Este juiz é misericordioso" pode significar que ele sente compaixão ou que suas sentenças poupam os fracos. Maimônides retém, para Deus, só o segundo tipo de descrição.
- Jogo de adivinhação: cada resposta "não é isto" reduz o campo. A analogia tem limite, porque no jogo o objeto pertence a um gênero conhecido.
""",
["Uma descrição feita só de negações diz alguma coisa?",
 "A leitura figurada de um texto religioso é fidelidade ou afastamento do texto?",
 "Um autor que declara esconder parte do que pensa pode ser interpretado com segurança?"],
[("ref.maimonides.guia.1-50","REQUIRED","AVANCADA"),("ref.tomas.st.1-13-2","COMPLEMENTARY","AVANCADA"),("ref.adamson.islamico.integral","COMPLEMENTARY","INTRODUTORIA")],
[("A quem se dirige o Guia?","A quem conhece a lei e a filosofia e está perplexo sobre como conciliá-las."),
 ("Por que não afirmar atributos essenciais de Deus?","Porque introduziriam multiplicidade ou composição."),
 ("O que são atributos de ação?","Descrições dos efeitos, não de estados da essência."),
 ("Que exemplo ilustra o conhecimento por negações?","O de quem descobre o que é um navio excluindo o que ele não é.")],
[T(uid,1,"READING","Ler o Guia, I.50–60","Leitura dos capítulos sobre os atributos.","Conhecer o texto na fonte.",
 "- Leia os capítulos I.50 a I.60.\n- No caderno, faça um resumo de leitura com o argumento contra os atributos essenciais e o exemplo do navio.",
 90,["ref.maimonides.guia.1-50"],"Resumo de leitura registrado.","Conhecimento do texto.",["c03","c10"],RS("READING_SUMMARY")),
 T(uid,2,"LOGIC_EXERCISE","Reconstruir o argumento da unidade","Reconstrução em forma padrão.","Analisar a validade e as premissas.",
 "- Reconstrua em forma padrão o argumento contra os atributos essenciais.\n- Indique a premissa que um crítico poderia recusar e como.\n- Registre no caderno como argumento.",
 50,["ref.maimonides.guia.1-50"],"Argumento reconstruído.","Análise de argumento.",["c05","c10"],RS("ARGUMENT"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,3,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação mista com interpretação de texto.","Verificar a interpretação.","- Faça a avaliação depois das atividades.",55,[],"Avaliação da unidade enviada.","Evidência de interpretação.",["c03","c10"],{"assessmentId":"asmt."+uid},pre(uid,2,"A avaliação pressupõe a reconstrução."))])
a02=A(uid,"Avaliação — Maimônides: atributos",[
 SC(uid,1,"O argumento de Maimônides contra os atributos essenciais parte da tese de que:",["Deus não existe","Deus é uno sem nenhuma composição","A linguagem é impossível","Só os profetas pensam"],"b","I.50–53.",["c03"],("ARGUMENTATION",)),
 SC(uid,2,"Dizer que Deus é misericordioso, como atributo de ação, significa:",["Que Deus sente uma emoção como a nossa","Que há efeitos semelhantes aos que a misericórdia produziria","Que a misericórdia é parte da essência divina","Nada"],"b","I.54.",["c03"],("INTERPRETATION",)),
 SC(uid,3,"O exemplo do navio serve para mostrar que:",["A navegação é um saber divino","A sucessão de negações aproxima de uma apreensão do objeto","Negações são sempre falsas","Só a percepção conhece"],"b","I.60.",["c04"],("INTERPRETATION",)),
 TF(uid,4,"O Guia declara expor todas as posições do autor de modo direto e sem reservas.",False,"O autor adverte o leitor de que o livro não entrega tudo de imediato.",["c01"]),
 DQ(uid,5,"TEXT_INTERPRETATION","Interprete a doutrina dos atributos em *Guia* I.50–60: por que os atributos essenciais afirmativos são recusados, o que os atributos de ação e os negativos permitem dizer, e que dificuldade você vê na posição. Use os localizadores e indique o que é interpretação sua.",
  ["Explica a recusa pela unidade sem composição.","Distingue atributos de ação e negativos.","Apresenta uma dificuldade e a examina.","Usa localizadores e marca o que é interpretação."],
  "rub.interpretacao","Avalia-se a leitura e o raciocínio, não a adesão a qualquer posição religiosa.",["c03","c10"],("INTERPRETATION","CRITICAL_ANALYSIS"))],rubric="rub.interpretacao",instr=INT)
# ---------- u03
uid=MOD+".u03"
u03=U(MOD,3,"Maimônides: criação, eternidade do mundo e o mal",2,
["Distinguir as três opiniões sobre a origem do mundo discutidas em *Guia* II.13.",
 "Explicar por que Maimônides julga não demonstradas tanto a eternidade quanto a criação.",
 "Expor a explicação do mal como privação e os três tipos de mal (III.10–12)."],
r"""
### Três opiniões

Em *Guia* II.13, Maimônides apresenta três posições: a da Lei, segundo a qual Deus criou o mundo do nada; a que atribui a Platão, segundo a qual o mundo foi feito de uma matéria eterna; e a atribuída a Aristóteles, para quem o mundo é eterno.

### O que se pode demonstrar

Ele sustenta que Aristóteles **não demonstrou** a eternidade do mundo e que o próprio Aristóteles sabia disso (II.15). O erro está em tirar, das propriedades do mundo já formado, conclusões sobre o modo como ele veio a ser (II.17): é como se alguém criado numa ilha, sem nunca ter visto um nascimento, concluísse que um ser humano não pode ter estado fechado num ventre sem respirar.

Maimônides também não pretende demonstrar a criação; procura mostrar que ela é possível e, por razões de peso, preferível. Sobre o texto sagrado, afirma (II.25) que passagens sobre a criação poderiam receber leitura figurada, como se faz com as que atribuem corpo a Deus, se a eternidade fosse demonstrada; como não é, mantém o sentido da criação. Alguns intérpretes julgam que sua posição real era outra; a maioria das discussões recentes trata isso como questão aberta.

### O mal

Em III.10–12, o mal é **privação**: não é algo que Deus produza por si, mas a falta de um bem (como a cegueira ou a ignorância). Há três tipos de males: os que decorrem de sermos seres materiais, sujeitos à geração e à corrupção; os que os seres humanos infligem uns aos outros; e os que cada um causa a si mesmo, que ele considera os mais numerosos. A tese também está em Plotino e em Agostinho (m01); a Maimônides ela chega pela filosofia árabe de matriz aristotélica e neoplatônica, sem dependência conhecida de Agostinho.
""",
[("criacao-eternidade","Criação e eternidade","Disputa sobre se o mundo começou ou existe desde sempre."),
 ("demonstracao-limite","Limite da demonstração","Tese de que certas questões não admitem prova decisiva em nenhum sentido."),
 ("mal-privacao-maimonides","Mal como privação","O mal como falta de um bem, com três fontes distintas nos assuntos humanos.")],
r"""
- O menino da ilha: quem só conhece adultos tem boas observações e, mesmo assim, conclui errado sobre o nascimento. O exemplo ataca a extrapolação do estado presente para a origem.
- Três males: uma doença ligada ao corpo, uma agressão, um dano causado pelos próprios excessos.
""",
["É legítimo preferir uma tese que não se pode demonstrar? Com que razões?",
 "A analogia do menino da ilha atinge os argumentos atuais sobre a origem do universo?",
 "A tese da privação explica o sofrimento intenso?"],
[("ref.maimonides.guia.2-13","REQUIRED","AVANCADA"),("ref.maimonides.guia.3-10","REQUIRED","INTERMEDIARIA"),("ref.boecio.consolacao.5","COMPLEMENTARY","INTERMEDIARIA"),("ref.adamson.islamico.integral","COMPLEMENTARY","INTRODUTORIA")],
[("Quais são as três opiniões de II.13?","Criação do nada, formação de matéria eterna e eternidade do mundo."),
 ("Que erro II.17 aponta?","Inferir o modo de origem a partir das propriedades da coisa já formada."),
 ("Maimônides diz ter demonstrado a criação?","Não; sustenta que é possível e preferível."),
 ("Quais são os três tipos de mal?","Os da condição material, os que os humanos causam uns aos outros e os que cada um causa a si.")],
[T(uid,1,"READING","Ler Guia II.13–25 e III.10–12","Leitura dos capítulos indicados.","Conhecer o texto na fonte.",
 "- Leia II.13, 15, 17 e 25 e III.10 a 12; consulte os demais capítulos do intervalo conforme o interesse.\n- No caderno, faça um resumo de leitura.",
 100,["ref.maimonides.guia.2-13","ref.maimonides.guia.3-10"],"Resumo de leitura registrado.","Conhecimento do texto.",["c03","c10"],RS("READING_SUMMARY")),
 T(uid,2,"LOGIC_EXERCISE","Avaliar o argumento do menino da ilha","Análise de um argumento por analogia.","Avaliar uma analogia e seu alcance.",
 "- Reconstrua o argumento de II.17 em forma padrão.\n- Diga em que condições a analogia vale e apresente uma objeção.\n- Registre no caderno como argumento.",
 50,["ref.maimonides.guia.2-13"],"Argumento registrado.","Avaliação de analogia.",["c05","c13"],RS("ARGUMENT"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,3,"COMPARISON","Comparar com al-Ghazālī e Agostinho","Comparação sobre criação e mal.","Situar Maimônides em debates comuns a três tradições religiosas.",
 "- Compare, em um dos dois temas (eternidade do mundo ou mal), Maimônides com al-Ghazālī (m02) ou com Agostinho (m01).\n- Indique convergência, divergência e o que não se pode afirmar sobre influência.\n- Registre no caderno como comparação.",
 45,["ref.maimonides.guia.2-13","ref.ghazali.tahafut.1","ref.agostinho.confissoes.7"],"Comparação registrada.","Comparação entre tradições.",["c07","c08"],RS("COMPARISON"),pre(uid,1,"Pressupõe a leitura.")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação objetiva.","Verificar a compreensão.","- Faça a avaliação depois das atividades.",25,[],"Avaliação da unidade enviada.","Evidência de compreensão.",["c03"],{"assessmentId":"asmt."+uid},pre(uid,2,"A avaliação pressupõe a análise."))])
a03=A(uid,"Avaliação — Criação, eternidade e mal",[
 SC(uid,1,"Sobre a eternidade do mundo, Maimônides sustenta que:",["Aristóteles a demonstrou","Ela não foi demonstrada","Ela é artigo da Lei","Não merece discussão"],"b","II.15.",["c03"],("KNOWLEDGE",)),
 SC(uid,2,"O menino criado na ilha ilustra o erro de:",["Confiar nos sentidos sobre cores","Inferir a origem de algo a partir de suas propriedades depois de formado","Aceitar testemunhos","Negar a existência do próprio corpo"],"b","II.17.",["c05","c04"],("ARGUMENTATION",)),
 TF(uid,3,"Para Maimônides, passagens sobre a criação jamais poderiam receber leitura figurada, mesmo diante de uma demonstração contrária.",False,"II.25 admite a leitura figurada caso houvesse demonstração.",["c03","c10"],("INTERPRETATION",)),
 SC(uid,4,"Entre os três tipos de mal de III.12, os mais numerosos, segundo ele, são os que:",["Vêm dos astros","Cada um causa a si mesmo","Vêm dos animais","Vêm diretamente de Deus"],"b","III.12.",["c03"]),
 SC(uid,5,"Chamar o mal de privação significa que ele é:",["Uma substância rival de Deus","A falta de um bem","Uma ilusão sem efeito","Sempre um castigo"],"b","III.10.",["c04"],("INTERPRETATION",))],kind="OBJECTIVE",instr=OBJ)
dump('disciplines/F03/modules/m03.json',M("f03",3,"Filosofia judaica","Saadia Gaon e as fontes do conhecimento; Maimônides sobre os atributos divinos, a criação e o mal.",[u01,u02,u03]))
json.dump([a01,a02,a03],open('/home/user/gen/asm_f03_m03.json','w'),ensure_ascii=False)
