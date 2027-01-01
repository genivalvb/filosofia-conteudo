# Pacote 3.2.0: expansão da melhoria pedagógica ao restante da F01 (módulos 2 a 4, ADR-050 do app).
# Parte sempre das fontes do 3.1.0 (commit BASE), por isso pode rodar de novo. Uso: python tools/gerador/expansao_320.py
# Não muda gabarito, enunciado, atividade nem ID existente. Casos e exemplos não trazem fato novo sobre autores:
# o que dizem deles já está no texto da própria unidade.
import json
import pathlib
import subprocess

REPO = pathlib.Path(__file__).resolve().parents[2]
BASE = 'f0e768a'
STATUS = 'APPROVED'  # só vale depois do parecer em reviews/EXPANSAO_F01_philosophy-reviewer.md


def load(rel):
    return json.loads(subprocess.run(['git', 'show', f'{BASE}:fontes/{rel}'], cwd=REPO, capture_output=True, check=True).stdout.decode('utf-8'))


def dump(rel, data):
    (REPO / 'fontes' / rel).write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8', newline='\n')


HIPOTESE = 'Antes de seguir, escreva uma hipótese em uma ou duas frases. Ela não vale nota e pode mudar. No fim do texto você volta a ela.'

UNITS = {}
# (unidade): (trecho existente, texto com o acréscimo)
THEORY = {
    'unit.f01.m02.u03': ('cada uma tem defensores com argumentos,',
                         'na independência, ciência e religião tratam de domínios ou perguntas distintos; no diálogo, continuam distintas, mas discutem pressupostos, métodos e perguntas de fronteira. Cada uma das quatro posições tem defensores com argumentos,'),
}


def unit(uid, title, case, question, example_title, example, back_title, back, prompts):
    UNITS[uid] = dict(
        open=f'### Antes de ler: {title}\n\n*Caso criado para este curso.* {case}\n\n**Pergunta da unidade:** {question}\n\n{HIPOTESE}',
        close=f'### Exemplo resolvido: {example_title}\n\n*Exemplo criado para este curso.* {example}\n\n### De volta {back_title}\n\nReleia a sua hipótese. {back} Diga o que você manteria e o que mudaria, e por quê.',
        prompts=prompts)


unit('unit.f01.m02.u01', 'a reunião do bairro',
     'Numa reunião, discute-se instalar câmeras em todas as ruas do bairro. Um morador pergunta se as câmeras reduzem furtos. Outra pergunta se é certo filmar quem apenas passa. Um terceiro quer saber o que conta como «segurança»: não ser roubado ou não sentir medo. Depois de uma hora, ninguém sabe dizer sobre o que está discordando.',
     'há uma discussão só na reunião, ou várias? O que muda se forem várias?',
     'separar uma pergunta misturada',
     'A pergunta é: «a escola deve exigir uniforme?»\n\n1. **Procurar o que se observa.** «O uniforme diminui as faltas?» se responde com dados. Começamos por aí para não discutir no escuro o que se pode verificar. O dado é empírico; perguntar como sabemos que ele é confiável já é uma pergunta epistemológica.\n2. **Procurar o conceito.** «O uniforme trata os alunos como iguais?» pede dizer o que é igualdade: vestir o mesmo ou ter as mesmas condições.\n3. **Procurar o dever.** «A escola pode decidir como o aluno se veste?» é pergunta de ética e de política, sobre liberdade e autoridade.\n4. **Ligar as partes.** Suponha que os dados mostrem menos faltas. Isso não resolve sozinho a pergunta inicial: falta a razão que diga por que esse ganho justifica a restrição.\n\nOs nomes das áreas servem para orientar, não para encerrar: a terceira parte toca a política e a ética ao mesmo tempo. Em «Decompor uma pergunta mista», o tema e a separação são seus.',
     'à reunião',
     'Quais das três falas se resolveriam com dados, e quais pedem o exame de um conceito ou de um dever?',
     [('Caso novo: «deve-se permitir que hospitais usem programas para decidir a ordem de atendimento?». Separe uma parte que dados ajudam a responder, uma parte conceitual e uma parte ética.',
       'Há várias boas divisões. Por exemplo: o programa erra menos que a triagem atual (dados); o que significa «urgência» (conceito); se é justo que um programa decida, e quem responde pelo erro (ética). Confira se cada parte pede um tipo de razão diferente e se você não deu a resposta geral só com os dados.'),
      ('Por que dizer que a divisão em áreas é uma convenção não é o mesmo que dizer que ela é inútil?',
       'Convenção quer dizer que o corte poderia ser outro e que os problemas o atravessam. Mesmo assim ele orienta: ajuda a ver que tipo de razão uma pergunta pede.')])

unit('unit.f01.m02.u02', 'a discussão sobre a promessa',
     'Bia e Caio discutem se é sempre errado quebrar uma promessa. Bia diz que sim, porque promessa é promessa. Caio pede: «Então imagine que você prometeu devolver uma chave hoje, e a pessoa diz que vai usá-la para entrar na casa de alguém sem permissão». Bia responde: «Isso nunca aconteceu comigo, não vale».',
     'um caso que nunca aconteceu pode servir de razão numa discussão? Para mostrar o quê?',
     'construir um experimento mental e dizer o que ele não mostra',
     'A tese a testar é «quebrar uma promessa é sempre errado».\n\n1. **Dizer a tese com precisão.** O «sempre» importa: um único caso aceito em que quebrar a promessa não é errado já a derruba.\n2. **Isolar o que se quer testar.** Imagine que você prometeu ir a um almoço e, no caminho, encontra alguém ferido que precisa de ajuda. Não há outra pessoa por perto, e o almoço pode ser remarcado. Fixamos esses detalhes para que a dúvida fique só no choque entre a promessa e a ajuda.\n3. **Registrar o julgamento e a razão dele.** Pergunte duas coisas: deve-se ajudar? E faltar ao almoço, nesse caso, é errado?\n4. **Tirar só o que se segue.** A tese, com o «sempre», cai para quem julga que ali faltar *não é errado*. Dizer apenas que se deve ajudar não basta: alguém pode sustentar que faltar continua sendo um erro, ainda que justificado, e que por isso se devem desculpas. E, mesmo que a tese caia, não se segue que promessas valham pouco.\n5. **Dizer o limite.** O caso foi montado com certezas que a vida raramente dá. E alguém pode responder que a promessa de um almoço traz uma exceção subentendida; então a discussão passa a ser sobre o que uma promessa inclui.\n\nEm «Criar um experimento mental», escolha outra tese.',
     'à chave de Caio',
     'O que a pergunta de Caio testava, e o que a resposta de Bia deixou de examinar?',
     [('Caio usa um experimento mental e outra pessoa usa uma definição com contraexemplo. O que os dois procedimentos têm em comum, e em que diferem?',
       'Os dois testam uma tese procurando um caso que ela não acomode. Na análise conceitual o alvo é o sentido de um conceito; o experimento mental monta uma situação para isolar um fator e ver o que julgamos. Nenhum dos dois prova sozinho como o mundo é.'),
      ('Escreva a objeção mais forte que você consegue à regra de Descartes de suspender o assentimento a tudo o que admite dúvida. Depois responda como um defensor da regra.',
       'Uma objeção: a regra pede mais do que o conhecimento precisa, já que agimos bem com crenças que admitem dúvida. Resposta possível: a regra não é um conselho para a vida diária, é um teste para achar um fundamento. Outras objeções valem, se atingirem a regra e a réplica responder a elas.')])

unit('unit.f01.m02.u03', 'o conselho repetido',
     'Há três anos, Renato toma um remédio para dormir porque um parente recomendou. Quando alguém pergunta se ele falou com um médico, responde: «Eu penso por mim mesmo, não preciso que médico me diga o que fazer».',
     'recusar uma autoridade é o mesmo que pensar por si mesmo?',
     'confiar sem abdicar do juízo',
     'A afirmação é: «quem consulta um especialista deixa de pensar por si».\n\n1. **Achar o que ela supõe.** Supõe que pensar por si é decidir sozinho. Sem essa premissa, a conclusão não se segue.\n2. **Confrontar com o texto.** Na unidade, pensar por si não é pensar sem fontes: é examinar razões.\n3. **Distinguir os casos.** Consultar um médico, perguntar por quê e conferir se a resposta faz sentido é usar uma fonte. Repetir o que qualquer um disse, sem saber por que confiar nele, é ser conduzido, ainda que não haja um cargo envolvido. O médico do exemplo de Kant é aquele que decide no nosso lugar, para não termos o trabalho de julgar; consultar e examinar a resposta é outra coisa.\n4. **Concluir.** A consulta, por si, não é menoridade. O que importa é se há razões para confiar e disposição para revê-las.\n\nA dificuldade que resta: ninguém consegue conferir tudo. Em «Mapear as próprias autoridades», você decide onde traçar a linha.',
     'a Renato',
     'Ele está mais perto de sair da menoridade ou de trocar um condutor por outro?',
     [('Caso novo: uma professora segue em sala um programa de ensino de que discorda e, como estudiosa, publica um artigo contra ele. Aplique a distinção de Kant e aponte uma dificuldade.',
       'Em sala, no cargo, é uso privado, que pode ser limitado; o artigo é uso público, que deve ser livre. Uma dificuldade possível: a fronteira entre os dois nem sempre é clara, e a obediência no cargo pode ser ampla. Outras dificuldades valem, se ligadas ao caso.'),
      ('Na classificação de Barbour, qual a diferença entre «independência» e «diálogo»? Por que a unidade não escolhe uma posição?',
       'Independência: ciência e religião tratam de coisas distintas, sem disputa. Diálogo: têm pontos de contato que valem ser conversados. A unidade não escolhe porque a relação é uma questão filosófica disputada, e o curso avalia o raciocínio, não a posição.')])

unit('unit.f01.m03.u01', 'a resposta pronta',
     'Lia abre um diálogo de Platão, encontra na segunda página uma frase com que discorda e fecha o livro: «Platão está errado». A frase era dita por um personagem que, três páginas depois, é levado a abandoná-la.',
     'o que Lia precisaria saber antes de poder discordar de Platão?',
     'ler um trecho em três camadas',
     'O trecho, inventado para o exercício: «NINA: Amigo é quem sempre concorda conosco. TEO: Então quem avisa você de um perigo, discordando, não é seu amigo? NINA: É... Não tinha pensado nisso.»\n\n1. **Reconhecimento.** Duas vozes; o assunto é o que é um amigo. Vemos isso antes de julgar para saber quem defende o quê.\n2. **Problema.** «O que faz de alguém um amigo?»\n3. **Tese e dono da tese.** «Amigo é quem sempre concorda» é de Nina, não do autor do trecho.\n4. **Razão contra.** Teo dá um contraexemplo: quem avisa de um perigo, discordando.\n5. **Só então a crítica.** O contraexemplo atinge o «sempre». Não mostra que a concordância não tenha lugar na amizade.\n\nRepare que o trecho termina sem definição nova: saber que uma resposta falhou já é um resultado. Em «Montar a tabela de definições», o diálogo é o de verdade.',
     'a Lia',
     'Qual camada ela pulou, e que confusão de vozes cometeu?',
     [('Caso novo: num artigo, o autor escreve «alguns dirão que a pena deve apenas punir» e, no parágrafo seguinte, responde a isso. Como não confundir as vozes?',
       'A primeira frase apresenta uma posição que o autor vai discutir; não é, só por estar no texto, a tese dele. Marcas como «alguns dirão» avisam. A tese se procura no que ele sustenta depois de responder.'),
      ('Por que o final sem resposta do *Eutífron* não torna a leitura inútil?',
       'Porque cada definição é recusada por uma dificuldade que se pode localizar e entender. Ao fim, sabe-se melhor o que uma definição de piedoso teria de fazer.')])

unit('unit.f01.m03.u02', 'a versão que ninguém disse',
     'Numa conversa, Paulo diz: «Acho que o celular deveria ficar desligado durante a aula». Rita responde: «Então você é contra a tecnologia? Quer voltar à máquina de escrever?». Paulo desiste de explicar.',
     'Rita respondeu ao que Paulo disse? O que teria de fazer para discordar dele de verdade?',
     'reconstruir com caridade',
     'O texto a reconstruir é a fala: «Música na biblioteca, não: ninguém consegue ler ouvindo música.»\n\n1. **Conclusão.** «Não se deve tocar música na biblioteca.»\n2. **Razão dita.** «Ninguém consegue ler ouvindo música.» Ao pé da letra, é fácil de refutar: há quem consiga.\n3. **Caridade.** «Música costuma atrapalhar quem lê.» Trocamos «ninguém consegue» por «costuma atrapalhar», mais fácil de defender, e é preciso dizer que trocamos.\n4. **Premissa implícita.** «O que costuma atrapalhar quem lê não deve acontecer na biblioteca.» Com ela, a conclusão se segue.\n5. **Agora dá para discutir.** Uma objeção: com fones, a música só pode atrapalhar quem escolheu ouvi-la, e isso é decisão dessa pessoa. Se ela for aceita, a premissa 4 precisa falar do que atrapalha *os outros*, e a conclusão se restringe ao som que os outros ouvem. Isso já é rever a tese, não reconstruí-la.\n\nA caridade tem um limite: ela escolhe a versão mais defensável do que foi dito, não uma tese nova. Em «Reconstruir o argumento de Sócrates», o texto é o de Platão.',
     'a Paulo e Rita',
     'Qual seria a versão mais forte da posição de Paulo, e que objeção a atingiria?',
     [('Nas duas metades do dilema, o que explica o quê? Por que não se podem aceitar as duas ao mesmo tempo?',
       'Numa, ser piedoso explica ser amado; na outra, ser amado explica ser piedoso. Juntas, a explicação seria circular.'),
      ('Um colega reconstrói «quase sempre» como «sempre», para o argumento ficar mais simples. Isso é caridade?',
       'Não: torna a tese mais fácil de refutar e atribui ao autor o que ele não disse.')])

unit('unit.f01.m03.u03', 'a frase que ele achava sua',
     'Escrevendo um trabalho, Hugo encontra no seu caderno uma frase bem construída, sem aspas e sem indicação. Gosta dela e a usa como sua. A professora a reconhece: era de um autor lido dois meses antes.',
     'Hugo quis enganar? O que no modo de anotar produziu o problema?',
     'consertar uma anotação misturada',
     'A nota, inventada para o exercício: «Lembrar é importante, quem esquece o que leu não leu, e acho que por isso devíamos ler menos coisas».\n\n1. **Separar as vozes.** Perguntamos, frase a frase, quem a disse. A primeira e a terceira são minhas; a segunda, «quem esquece o que leu não leu», veio do texto lido.\n2. **Marcar a citação.** A segunda vai entre aspas, com autor, obra e localizador. Se não sei de onde veio, escrevo «fonte a conferir» e não a apresento como minha.\n3. **Parafrasear.** «Para o autor, a leitura só se completa no que se retém.» A paráfrase também leva a fonte.\n4. **Comentar à parte.** «Comentário: penso que reter menos coisas e melhor vale mais; não sei se isso serve para quem precisa de uma visão geral.»\n\nO conserto é barato na hora e difícil dois meses depois. Em «Fazer um fichamento completo», a passagem é escolhida por você.',
     'a Hugo',
     'O que mudaria se ele tivesse separado citação, paráfrase e comentário no dia da leitura?',
     [('Na imagem das abelhas, da carta 84 de Sêneca, copiar o que se recolheu basta? Justifique.',
       'Não: as abelhas recolhem de muitas flores e transformam. O que a imagem pede é que o recolhido vire algo próprio, sem esconder de onde veio.'),
      ('Caso novo: você leu uma ideia num vídeo de que não lembra o nome e quer usá-la. O que a honestidade intelectual pede?',
       'Dizer que a ideia não é sua e que não tem certeza da fonte, sem inventar uma. Se der para localizar o vídeo, melhor indicá-lo.')])

unit('unit.f01.m04.u01', 'o prêmio da escola',
     'Uma escola cria um prêmio para «o melhor trabalho de filosofia». Chegam um ensaio com argumentos e objeções, uma coletânea de ditados ouvidos em casa, sem comentário, e um poema sobre o tempo. A comissão briga: cada membro tem uma ideia do que conta.',
     'é possível decidir o que conta como filosofia sem favorecer de antemão um dos trabalhos?',
     'examinar um critério',
     'O critério é o das instituições: «filosofia é o que se ensina nos departamentos de filosofia».\n\n1. **Aplicar a um caso claro.** Um tratado de Kant costuma ser ensinado; o critério o aceita.\n2. **Procurar um caso incômodo.** Um texto que examina razões e responde a objeções, mas não entra em nenhum currículo, fica de fora.\n3. **Perguntar o que o critério explica.** Ele diz o que se ensina, não por que se ensina. Para justificar a lista, precisaria de outro critério.\n4. **Concluir só o que se segue.** Ele descreve uma prática e não serve sozinho para julgá-la. Não se segue que os departamentos ensinem as coisas erradas.\n\nTeste com os outros critérios em «Testar os critérios de filosofia»; o argumento do nome fica para «Avaliar o argumento do nome».',
     'ao prêmio',
     'Que critério você daria à comissão, e que trabalho o poria em dificuldade?',
     [('Um texto examina razões e responde a objeções, mas só passa a ser ensinado cem anos depois de escrito. Pelo critério das instituições, quando ele se torna filosofia? Isso é um problema para o critério?',
       'Pelo critério, só quando passa a ser ensinado, sem que nada mude no texto. Quem estranha supõe que algo no próprio texto conta; quem aceita precisa dizer por que o ensino basta.'),
      ('Adotar o critério do método «como hipótese de trabalho» obriga a quê, na prática?',
       'A olhar os textos de cada tradição antes de decidir, a aplicar a mesma exigência a todos e a rever o critério se ele excluir ou incluir casos cuja exclusão ou inclusão não se consegue defender.')])

unit('unit.f01.m04.u02', 'a opinião sobre o remédio',
     'Num grupo de mensagens, alguém que nunca estudou o assunto explica com segurança por que um remédio não funciona. Outra pessoa repete, sem alterar uma vírgula, o que leu num livro. Uma terceira diz: «Não sei. Vou ver o que já se sabe e depois penso».',
     'qual dos três está aprendendo? O que falta a cada um dos outros dois?',
     'comparar sem igualar',
     'A comparação é entre o dito de *Analectos* 2.15, sobre aprender e pensar, e a «menoridade» de Kant, que você viu no módulo 2.\n\n1. **Dizer cada um no seu contexto.** 2.15 adverte contra aprender sem pensar e contra pensar sem aprender. Kant, em 1784, fala de servir-se do próprio entendimento sem a direção de outro.\n2. **Semelhança.** Os dois recusam a repetição que dispensa o próprio juízo.\n3. **Diferença.** 2.15 recusa também o pensar que dispensa o estudo, como parte da formação de quem aprende com uma tradição. O texto de Kant insiste na coragem de julgar diante de tutores e do poder.\n4. **Limite da conclusão.** A semelhança não mostra que um influenciou o outro, nem que querem dizer o mesmo.\n\nEm «Comparar Analectos 2.17 e Apologia 21d», o par é outro e o trabalho é seu.',
     'ao grupo de mensagens',
     'Como 2.15 descreveria cada uma das três pessoas?',
     [('Na ponte sobre o rio Hao, o que muda se a pergunta «como você sabe?» for entendida como «de que modo» ou como «de onde»?',
       'Como «de que modo», pede uma justificativa: por qual caminho um homem sabe de um peixe. Como «de onde», admite a resposta «daqui, de cima do rio». A resposta final de Zhuangzi joga com essa segunda leitura; se isso resolve a objeção é discutível.'),
      ('Caso novo: alguém diz que sabe que um amigo está triste sem que o amigo tenha dito. Use a objeção de Huizi e dê uma resposta possível.',
       'Objeção: você não é ele; como sabe? Respostas possíveis: pela experiência de conviver e perceber sinais, ou por analogia com o que se passa consigo. Nenhuma dá certeza; a questão é se o saber exige certeza.')])

unit('unit.f01.m04.u03', 'o filho que voltou sabendo tudo',
     'Depois de um curso, Davi volta para casa repetindo o que ouviu dos professores e corrige todos à mesa. A mãe pergunta: «E o que é que, sabendo, faz entender o resto?». Davi tem muitas informações e nenhuma resposta.',
     'saber muitas coisas é o mesmo que entender o que elas têm em comum? E como se sabe que se sabe?',
     'até onde vai uma analogia',
     'A analogia, criada para o exercício: «A mesma melodia pode ser tocada numa flauta ou num violão; quem a conhece a reconhece nos dois».\n\n1. **Dizer o que ela quer mostrar.** Há algo comum que não se reduz a nenhuma das execuções.\n2. **Ver o que ela supõe.** Que se pode distinguir a melodia de cada execução.\n3. **Ver onde ela para.** A melodia não é aquilo de que a flauta é feita; a argila é aquilo de que o pote é feito. Por isso a melodia não esclarece a ideia de um fundamento de que as coisas são feitas.\n4. **Concluir.** A analogia ajuda a entender a pergunta pelo que é comum. Não decide o que é o real, e isso teria de ser argumentado.\n\nCom a argila e com o sal, faça o mesmo: o que cada uma mostra, o que supõe e onde para.',
     'à mesa de Davi',
     'A pergunta da mãe se parece com qual pergunta de Uddālaka? Em que meio de conhecimento Davi se apoia, e o que seria preciso para confiar nele?',
     [('Caso novo: você vê fumaça atrás de um muro e conclui que há fogo; um vizinho confirma. Que meios de conhecimento do Nyāya aparecem?',
       'A fumaça é percebida; o fogo é inferido; a confirmação do vizinho é testemunho, que vale na medida em que a fonte é confiável. A comparação não aparece neste caso.'),
      ('Por que ver semelhança entre o diálogo de Uddālaka e os de Platão não autoriza dizer que são o mesmo?',
       'A semelhança é de forma: um discípulo é levado a compreender. Os problemas, os conceitos e os contextos são próprios de cada um, e é preciso examiná-los antes de igualar.')])

unit('unit.f01.m04.u04', 'o que a avó disse',
     'Um estudante grava a avó explicando por que não concorda com um costume da família: ela dá duas razões e responde a quem discorda. Um colega diz que aquilo não é filosofia, porque não está escrito. Outro diz que tudo o que as avós dizem é a filosofia de um povo.',
     'os dois colegas podem estar errados ao mesmo tempo? Por quê?',
     'aplicar um critério a um caso',
     'O caso é a gravação. Examinamos primeiro pela exigência de **discurso explícito de autores que discutem**.\n\n1. **Há discurso explícito?** Sim: ela enuncia razões, não se deduz o pensamento dela a partir de costumes.\n2. **Há autora identificável e discordância?** Sim: é ela quem fala, e responde a objeções.\n3. **E a escrita?** Ao definir a filosofia *africana*, Hountondji fala de textos escritos por africanos e descritos pelos autores como filosóficos. Não é, como está, um teste para qualquer fala em qualquer lugar. Quem quiser usá-lo aqui precisa defender essa extensão; se a defender, a gravação não atende à exigência de texto escrito.\n4. **E pela distinção de Oruka?** Se ela examina a crença e a julga por razões, e não só pelo costume, está do lado do sábio filósofo.\n5. **Concluir.** A resposta depende de exigir ou não a escrita, e essa exigência precisa ser defendida. Nada disso autoriza dizer que a fala dela representa o que «o povo» pensa.\n\nQual critério é melhor fica para a comparação que você vai fazer.',
     'à gravação',
     'O que cada colega supõe sobre o que conta como filosofia?',
     [('Escreva uma objeção à exigência de escrita e uma resposta a ela. Diga qual parte é posição de um autor e qual é sua.',
       'Exemplo: pensamento crítico pode existir na oralidade, como sustenta Oruka (posição do autor). Resposta: sem registro, é difícil saber o que foi dito e o que o pesquisador acrescentou (pode ser juízo seu). Aceitam-se outras, se as duas vozes estiverem separadas.'),
      ('Por que a etnofilosofia podia parecer, ao mesmo tempo, um avanço e um problema?',
       'Avanço: recusava a ideia colonial de que os africanos não pensavam. Problema: atribuía a um povo inteiro um sistema coletivo e unânime, reconstruído pelo pesquisador a partir de línguas, costumes e provérbios; no caso de Tempels, num contexto colonial.')])

# ---------------------------------------------------------------- explicações de questões (eram de até 8 palavras)
X = {}


def x(prefix, items):
    for n, text in items:
        X[f'q.f01.{prefix}.{n}'] = text


x('m01.u01', [('009', 'Não há uma resposta única. Confira se os dados respondem a algo que se observa ou conta, se a parte de autoridade se resolve consultando um texto que vale naquele contexto e se a parte conceitual pede o sentido de um termo e razões. O engano comum é deixar a parte conceitual para os dados.')])
x('m01.u03', [('003', 'A *Resposta* (1691) defende o estudo das mulheres e lembra mulheres sábias da história e das Escrituras, que servem de precedentes ao argumento. Não é um texto apenas sobre a vida de sua autora.'),
              ('008', 'Avalia-se o raciocínio, não a posição. Uma boa resposta escolhe um conceito confuso de fato, diz o que a imagem do encanamento esclarece e onde falha, e responde a uma objeção que atinja essa leitura.')])
x('m02.u01', [('004', 'É a definição do capítulo I: o que se conhece imediatamente na sensação. Não confunda com o objeto físico, cuja existência e natureza Russell ainda põe em questão, nem com uma crença formada depois.'),
              ('008', 'A epistemologia pergunta o que é conhecer e o que justifica uma crença. A lógica examina se a conclusão se segue das premissas, o que é outra pergunta.'),
              ('009', 'A Nyāya parte da distinção entre meios de conhecimento e objetos conhecidos. Isso mostra que o mapa atual é uma convenção, e não que a Nyāya ignorasse o conhecimento.'),
              ('010', 'A história é um modo de estudar os problemas de todas as áreas. Não é uma lista de datas nem uma área ao lado das outras.'),
              ('011', 'A pergunta é sobre o que existe, e isso é metafísica. Perguntar como sabemos que a mesa existe seria epistemologia.')])
x('m02.u02', [('002', 'O gênio maligno é uma hipótese montada para ver o que resiste à dúvida mais forte. Descartes não afirma que ele exista, e a hipótese não prova nada sobre o mundo.'),
              ('009', 'Avalia-se o raciocínio, não a posição. Uma boa resposta diz a tese, monta um caso que a teste, explica o que a reação mostra e reconhece um limite, como detalhes irreais ou intuições que nem todos têm.'),
              ('010', 'Um experimento mental mostra o que se segue das nossas ideias. Ele não substitui argumentos nem informa sozinho como o mundo é.'),
              ('011', 'Se os fundamentos caem, cai o que se apoia neles, sem precisar examinar cada opinião. Não se trata de proibição nem de supor que todas sejam falsas.'),
              ('012', 'A crítica indicada na unidade é que o método supõe um fundamento único e indubitável para o conhecimento. É uma objeção discutível, não um erro demonstrado.'),
              ('013', 'É um instrumento do argumento: uma hipótese para testar o que resiste à dúvida. Tratá-lo como crença de Descartes confunde o método com a conclusão.'),
              ('014', 'A descrição de como algo se apresenta é o ponto de partida da fenomenologia. Os outros procedimentos partem de teses, perguntas ou casos imaginados.')])
x('m02.u03', [('001', 'Kant diz que a culpa está na falta de decisão e de coragem, não na falta de entendimento. Quem não dispõe de entendimento não é culpado por depender de outro.'),
              ('006', 'São dois usos da razão: em serviço, o oficial obedece (uso privado); como estudioso, critica diante do público (uso público). Obedecer num cargo não implica concordar.'),
              ('008', '«Privado», em Kant, é o uso num cargo confiado. Engana quem lê a palavra no sentido de hoje, como algo secreto ou pessoal.'),
              ('009', 'Livro, diretor espiritual e médico podem poupar o esforço de julgar. O problema não é usá-los, e sim deixar que pensem em nosso lugar.'),
              ('010', 'Pensar por si não é dispensar fontes: é examinar as razões delas. Quem recusa toda fonte não ganha, com isso, razões melhores.'),
              ('011', 'Há quem note que a liberdade do uso público convive com ampla obediência na vida prática. É uma das leituras em disputa; outros veem no texto uma defesa da liberdade de pensamento.')])
x('m03.u01', [('001', 'Platão é citado pela paginação de Stephanus: página e letra. Bekker serve para Aristóteles, Adam e Tannery para Descartes, e a edição da Academia para Kant.'),
              ('002', 'Eutífron aponta um caso, o que está fazendo. Sócrates pede o que torna piedosas todas as coisas piedosas, e um exemplo não diz isso, mesmo que seja verdadeiro.'),
              ('004', 'O diálogo termina sem definição aceita, em aporia. O julgamento de Sócrates é posterior à cena e não é narrado ali.'),
              ('007', 'Sem saber qual é a tese, o leitor arrisca atacar algo que o texto não sustenta, como a fala de um personagem que será refutada.'),
              ('008', 'A primeira leitura é de reconhecimento: assunto, vozes e divisão. Julgar os argumentos fica para a terceira camada.'),
              ('009', 'O localizador permite voltar ao trecho e permite que outra pessoa confira, em qualquer tradução com a numeração. Ele não substitui a leitura.'),
              ('010', 'O risco é discordar ou concordar antes de entender. Reler e perguntar pelo problema são justamente o que a leitura em camadas pede.'),
              ('011', 'Em «10a», o número é a página e a letra é a seção da edição de Stephanus, que valem em qualquer tradução que traga a margem.')])
x('m03.u02', [('009', 'Avalia-se o raciocínio, não a posição. Uma boa reconstrução separa premissas e conclusão em frases completas, explicita a premissa que falta e não atribui a quem falou algo que ele não aceitaria.'),
              ('010', 'A pergunta de 10a é sobre a ordem da explicação: o que explica o quê, ser piedoso ou ser amado. Ela não pergunta quantos deuses há nem julga Sócrates.'),
              ('011', 'A premissa implícita completa o passo que falta e deve ser algo que o autor aceitaria. Acrescentar a tese do leitor muda o argumento em vez de reconstruí-lo.'),
              ('012', 'Reconstruir é dizer o que o argumento diz. Avaliar se é bom vem depois, e misturar os dois passos pode levar a julgar uma versão fraca.'),
              ('013', 'Generalizado, o dilema pergunta se os valores dependem de uma vontade ou se ela os reconhece. Há respostas para os dois lados e quem recuse a alternativa.'),
              ('014', 'A caridade prefere a leitura mais forte e coerente que o texto permita. Não é concordar nem corrigir o autor sem avisar.')])
x('m03.u03', [('004', 'Dizer a dúvida deixa o leitor saber o que ainda precisa ser conferido. Atribuir a ideia a um autor famoso ou inventar um localizador cria uma informação falsa.'),
              ('008', 'Citação (palavras do autor), paráfrase (ideia dele com as suas) e comentário (o que você pensa). Misturá-las é a origem comum do plágio involuntário.'),
              ('009', 'Na carta 2, Sêneca adverte contra a dispersão: demorar-se em poucos autores. Não é conselho para evitar a leitura nem a releitura.'),
              ('010', 'O resumo deve poder ser conferido por quem leu o original; a opinião vai à parte. Isso não proíbe opinar no curso.'),
              ('011', 'Diga que não tem certeza. Uma referência plausível inventada é pior que a falta de referência, porque parece conferida.')])
x('m04.u01', [('002', 'Nos §§ 3–4, Diógenes sustenta a origem grega, apoiado no nome. Ele relata as outras atribuições para discordar delas, o que não é o mesmo que adotá-las.'),
              ('009', 'Avalia-se o raciocínio, não a posição. Pelo critério do método, uma lista que só afirma provérbios não basta; se o texto os examina, dá razões e responde a objeções, o veredito muda. Enfrente também uma objeção.'),
              ('010', 'Dizer onde começou supõe um critério do que conta como filosofia. A data de um texto é histórica; contá-lo como filosófico é uma decisão que se precisa justificar.'),
              ('011', 'Mesmo recusando a origem estrangeira, ele descreve doutrinas atribuídas a outros povos. Relatar uma posição não é aceitá-la.'),
              ('012', 'Só pelos temas, qualquer visão de mundo sobre justiça ou morte entraria, mesmo sem exame crítico.'),
              ('013', 'A unidade o adota como hipótese de trabalho: pode ser posto à prova e revisto. Não é dogma nem fato comprovado.'),
              ('014', 'Supor antes da leitura que só uma tradição argumenta decide a questão sem examiná-la.')])
x('m04.u02', [('002', 'Os *Analectos* reúnem ditos atribuídos a Confúcio e discípulos, compilados depois. Não são um livro escrito por ele, e datação e autoridade do texto são debatidas.'),
              ('004', 'Falso: a unidade apresenta leituras diferentes do diálogo dos peixes e não declara uma delas a única correta.'),
              ('008', 'O dito de 2.15 equilibra as duas atividades: receber o que a tradição ensina e examiná-lo. Escolher só uma delas perde o sentido da advertência.'),
              ('009', '*Shu* é reciprocidade ou consideração: não impor aos outros o que não se deseja para si. Não é obediência nem interesse próprio.'),
              ('010', 'A comparação ajuda, mas os contextos diferem: formação moral e política num caso, exame público de quem tem fama de sábio no outro.'),
              ('011', 'O diálogo admite leituras distintas, como jogo com a palavra «como», saber situado ou ironia contra a exigência de prova. Há argumento, e não há vencedor declarado.'),
              ('012', 'Para o capítulo 2, «isto é assim» e «isto não é assim» dependem da posição de quem julga. Daí a sugestão de não se prender a uma só perspectiva.')])
x('m04.u03', [('004', '*Darśana* quer dizer «visão» ou «ponto de vista» e hoje traduz «sistema filosófico». Como outros termos, não tem equivalente exato.'),
              ('008', 'São quatro: percepção, inferência, comparação e testemunho. O engano comum é deixar de fora o testemunho, como se fosse só uma inferência.'),
              ('009', 'O sal dissolvido não se vê e está em cada gota (6.13): algo pode estar presente sem aparecer. A analogia não diz que o sal seja um deus nem que o invisível não exista.'),
              ('010', 'O ponto comum é a análise sistemática de como se conhece e se debate. Isso não torna iguais os problemas e conceitos das duas tradições.'),
              ('011', 'Escolas do Vedānta leem a fórmula como identidade estrita, identidade com diferença ou dependência. A disputa é sobre o sentido, não sobre a existência do texto.')])
x('m04.u04', [('008', 'Avalia-se o raciocínio, não a posição. Uma boa resposta formula a objeção na versão mais forte (por exemplo, a de que exigir escrita e academia adota um critério europeu), diz o que Hountondji poderia responder e separa o juízo de quem escreve.'),
              ('009', 'Etnofilosofia é a exposição de uma visão de mundo coletiva e implícita como se fosse a filosofia de um povo. A crítica de Hountondji é que filosofia pede discurso explícito de autores que discutem.'),
              ('010', 'O sábio popular transmite bem as crenças aceitas; o sábio filósofo as examina e julga pela razão. Examinar não obriga a rejeitar.'),
              ('011', 'Quem escolhe os sábios e conduz a entrevista influencia o que aparece como «crítico». É uma ressalva ao método, não a prova de que não haja sábios.'),
              ('012', 'Os dois valorizam exame crítico, razões e discordância, e aplicam o critério de modos diferentes, sobretudo quanto à escrita.')])
x('final', [('001', 'A frase está na *Apologia* (38a), na defesa de Sócrates. O *Eutífron* e o *Teeteto* tratam de outras perguntas.'),
            ('003', 'É a pergunta de *Eutífron* 10a, sobre o que explica o quê. Não se pergunta ali se os deuses existem nem se Sócrates é culpado.'),
            ('005', 'É a definição que abre o texto de 1784. Não é obedecer em tudo nem acumular ciência, e não é uma rejeição da religião.'),
            ('006', 'Mary Midgley usa o encanamento em «Philosophical Plumbing» (1992): conceitos sustentam a vida comum e pedem manutenção quando falham.'),
            ('007', 'O eixo da *Resposta* é o direito das mulheres ao estudo e ao exercício do entendimento. A carta não defende restringi-lo ao que é útil ao convento nem uma vida religiosa sem estudo.'),
            ('008', 'Aristóteles é citado pela paginação de Bekker: página, coluna e linha. Stephanus é usada para Platão.'),
            ('009', 'A opinião aparece como comentário, marcada como sua. Misturada à paráfrase, passa a parecer do autor.'),
            ('010', 'Nos §§ 3–4 do Prólogo, o argumento é o nome, que recusaria tradução. A premissa de que o nome grego prova a origem grega da prática é justamente o que se discute.'),
            ('011', 'É o que Confúcio responde a Zilu em 2.17: tomar o sabido como sabido e o não sabido como não sabido. Não é decorar nem vencer debates.'),
            ('012', 'Huizi (Hui Shi), amigo de Zhuangzi, faz a objeção na ponte sobre o rio Hao.'),
            ('013', 'Os quatro *pramāṇa* são percepção, inferência, comparação e testemunho. A «intuição mística» não está nessa lista.'),
            ('016', 'Em Oruka, o sábio filósofo examina as crenças pela razão; transmitir com habilidade é o que caracteriza o sábio popular. Escolaridade e escrita não são exigidas.'),
            ('017', 'Russell observa, no cap. XV, que um campo que passa a ter respostas seguras costuma virar uma ciência à parte. É uma tendência que ele descreve, e parte das perguntas permanece filosófica.')])


def main():
    changes = []

    def change(entity, kind, how, note):
        changes.append({"entityId": entity, "entityType": kind, "changeType": how, "note": note})

    prompts_total, done = 0, set()
    for mod in ('m02', 'm03', 'm04'):
        rel = f'disciplines/F01/modules/{mod}.json'
        data = load(rel)
        for u in data['module']['units']:
            uid = u['id']
            spec = UNITS[uid]
            done.add(uid)
            if uid in THEORY:
                old, new = THEORY[uid]
                assert u['theoryMarkdown'].count(old) == 1, old
                u['theoryMarkdown'] = u['theoryMarkdown'].replace(old, new)
            u['theoryMarkdown'] = f"{spec['open']}\n\n{u['theoryMarkdown']}\n\n{spec['close']}"
            first = len(u['reviewPrompts']) + 1
            for i, (prompt, hint) in enumerate(spec['prompts']):
                pid = f"rp.{uid[5:]}.{first + i:02d}"
                u['reviewPrompts'].append({"id": pid, "promptMarkdown": prompt, "answerHintMarkdown": hint})
                change(pid, 'REVIEW_PROMPT', 'ADDED', 'Pergunta de revisão nova.')
                prompts_total += 1
            change(uid, 'UNIT', 'MODIFIED_EDITORIAL', 'Caso inicial com hipótese, exemplo resolvido e duas perguntas de revisão.')
        dump(rel, data)
    assert done == set(UNITS), set(UNITS) - done

    left = dict(X)
    for name in ('m01', 'm02', 'm03', 'm04', 'final'):
        rel = f'assessments/F01/{name}.json'
        data = load(rel)
        for a in data['assessments']:
            for q in a['questions']:
                if q['id'] in left:
                    q['explanationMarkdown'] = left.pop(q['id'])
                    change(q['id'], 'QUESTION', 'MODIFIED_EDITORIAL', 'Explicação com o motivo; enunciado e gabarito não mudam.')
        dump(rel, data)
    assert not left, list(left)

    summary = 'Melhoria pedagógica no restante de Introdução à Filosofia (módulos 2 a 4).'
    m = load('manifest.json')
    m.update(packageVersion='3.2.0', previousPackageVersion='3.1.0', createdAt='2027-01-01T19:00:00Z', maintainer='Melhoria pedagógica — repositório de conteúdo',
             releaseNotes=f'{summary} Casos iniciais, exemplos resolvidos, {prompts_total} perguntas de revisão e explicações mais completas em {len(X)} questões. Nenhuma atividade nova; gabaritos iguais.')
    dump('manifest.json', m)
    dump('changes/3.1.0-to-3.2.0.json', {"fileType": "changes", "fromPackageVersion": "3.1.0", "toPackageVersion": "3.2.0",
         "fromCurriculumVersion": m['curriculumVersion'], "toCurriculumVersion": m['curriculumVersion'], "summary": summary, "changes": changes})
    print(f'3.2.0: {len(UNITS)} unidades, {prompts_total} perguntas, {len(X)} explicações, {len(changes)} mudanças')


if __name__ == '__main__':
    main()
