from exp380_base import unit, x

unit('m03.u01', 'a placa da feira',
     'Um feirante escreve: «Todas as minhas frutas são doces.» Uma freguesa prova um limão da banca e diz: «Então nenhuma é.» Ele responde que ela exagerou ao contrário.',
     'O que exatamente é preciso mostrar para negar uma afirmação sobre todos?',
     'negar sem ir longe demais',
     '«Todas as portas estão trancadas.»\n\n1. **Forma:** todo S é P (A).\n2. **Para ser falsa,** basta uma porta aberta: algum S não é P (O).\n3. **«Nenhuma porta está trancada»** (E) diz muito mais.\n4. **As duas, A e E,** podem ser falsas juntas, se umas portas estão trancadas e outras não.',
     'à feira',
     'O limão basta contra o «todas», mas não estabelece o «nenhuma». Veja quais pares do quadrado são contraditórios e quais são contrários.',
     [('O que significa converter uma proposição?',
       'Trocar sujeito e predicado.'),
      ('O que não podem ser as subcontrárias I e O, se há S?',
       'Ambas falsas.')])

unit('m03.u02', 'a gaveta do laboratório',
     'Uma técnica anota: «Nenhum mineral é ser vivo. Algumas coisas desta gaveta são minerais.» O estagiário quer saber o que já pode escrever na etiqueta sem abrir mais nada.',
     'O que duas premissas com um termo em comum permitem concluir?',
     'achar o termo que liga',
     'Retome as duas anotações da técnica.\n\n1. **Termo repetido:** «mineral», o médio.\n2. **Os outros dois:** «coisas da gaveta» (menor) e «ser vivo» (maior).\n3. **Formas:** E e I.\n4. **Conclusão:** algumas coisas da gaveta não são seres vivos (O).\n5. **Figura:** o médio é sujeito da premissa maior e predicado da menor: primeira figura, o modo EIO.',
     'à etiqueta',
     'A etiqueta pode falar de algumas coisas, não de todas. Veja as regras sobre distribuição e premissas negativas que impedem dizer mais.',
     [('Quando um termo está distribuído?',
       'Quando a proposição diz algo sobre todos os seus membros.'),
      ('Como Aristóteles mostra a validade dos silogismos das outras figuras?',
       'Reduzindo-os à primeira, por conversões ou por absurdo.')])

unit('m03.u03', 'três fichas na mesa',
     'Para conferir um raciocínio, uma professora escreve três fichas: as duas premissas e a negação da conclusão. «Se der para as três serem verdadeiras», diz, «o raciocínio caiu.»',
     'Dá para testar uma inferência olhando um conjunto de frases em vez de uma passagem?',
     'uma tríade que resiste',
     '«Todo P é M; todo S é M; logo todo S é P.»\n\n1. **Tríade:** todo P é M; todo S é M; algum S não é P.\n2. **Contar:** duas universais e uma particular.\n3. **Reescrever como exclusões:** nada é P e não M; nada é S e não M.\n4. **M aparece negado nas duas,** sem qualidades opostas: a tríade não é inconsistente.\n5. **Logo,** o silogismo é inválido.',
     'às fichas',
     'A professora troca «a conclusão se segue?» por «estas três podem valer juntas?». Veja por que as duas perguntas equivalem.',
     [('Segundo Ladd, que estrutura têm as tríades inconsistentes do silogismo?',
       'Duas universais e uma particular; o termo comum às universais aparece com qualidades opostas, e os outros dois na particular.'),
      ('Em que área Ladd-Franklin trabalhou depois, sobretudo?',
       'Na teoria da visão das cores.')])

unit('m03.u04', 'o quintal',
     'Alguém afirma: «Todo gato do quintal é preto.» Aparece um gato branco na sala. «Refutado!», grita o irmão.',
     'De quem, exatamente, a frase «todo» está falando?',
     'um antecedente composto',
     'Sejam G(x): gato; Q(x): está no quintal; P(x): é preto.\n\n1. **Ler:** todo x, se é gato e está no quintal, é preto.\n2. **Escrever:** ∀x ((G(x) ∧ Q(x)) → P(x)).\n3. **Contraexemplo** precisa de um gato, no quintal, não preto.\n4. **O gato da sala** não satisfaz o antecedente.',
     'ao gato branco',
     'O irmão esqueceu uma condição. Veja como os predicados e o quantificador guardam o que a lógica proposicional não via.',
     [('O que é o escopo de um quantificador?',
       'O seu alcance na frase.'),
      ('Quem chegou, na mesma época de Frege, a uma notação para quantificadores?',
       'Peirce e seus alunos.')])

unit('m03.u05', 'o clube vazio',
     'O regulamento diz que todo sócio fundador tem desconto, e há gente com desconto. Um rapaz conclui: «Logo, há sócios fundadores.» Não há nenhum.',
     'Como mostrar que premissas verdadeiras não obrigam essa conclusão?',
     'montar um mundo pequeno',
     'Testar ∀x (F(x) → G(x)), ∃x G(x) ⊢ ∃x F(x).\n\n1. **Domínio:** {1}.\n2. **Extensões:** F vazia; G = {1}.\n3. **Primeira premissa:** nada está em F, logo nenhum objeto a desmente: V.\n4. **Segunda:** 1 está em G: V.\n5. **Conclusão:** F vazia: F. O argumento é inválido.',
     'ao clube',
     'Uma regra sobre fundadores não cria fundadores. Veja o que é uma interpretação e como ela serve de contraexemplo.',
     [('Quem mostrou, em 1936, que não há procedimento geral que decida a validade de primeira ordem?',
       'Alonzo Church e Alan Turing.'),
      ('O que a unidade supõe sobre o domínio?',
       'Que não é vazio.')])

unit('m04.u01', 'o padeiro confiante',
     'Há vinte anos o fermento de um padeiro faz a massa crescer. O aprendiz pergunta: «Como sabe que amanhã cresce?» «Porque sempre cresceu», responde o padeiro.',
     'A experiência passada, sozinha, justifica a expectativa sobre o que ainda não vimos?',
     'procurar a premissa escondida',
     '«O sino tocou ao meio-dia todos os dias que ouvi; logo, tocará amanhã.»\n\n1. **Premissa dita:** os casos passados.\n2. **Para a conclusão seguir,** falta algo como «o que não observei será como o que observei».\n3. **Perguntar** como se sabe essa premissa.\n4. **Notar** que a pergunta é sobre a justificação, não sobre a chance de o sino tocar.',
     'à padaria',
     'A resposta do padeiro usa o passado para garantir que o futuro o imitará. Veja por que Hume vê aí um círculo e o que ele põe no lugar.',
     [('Em que duas seções da *Investigação* estão o desafio e a solução de Hume?',
       'Na IV e na V.'),
      ('Que debate há sobre o alcance do argumento de Hume?',
       'Se é um ceticismo radical sobre a ciência ou uma explicação naturalista de como raciocinamos.')])

unit('m04.u02', 'a sobra no caixa',
     'Uma comerciante fecha o caixa. As vendas anotadas explicam quase todo o dinheiro, e ainda sobra uma quantia.',
     'Como comparar o que se sabe com o que se observa para achar uma causa?',
     'raciocinar pelo que sobra',
     'A conta de água.\n\n1. **Total do mês:** um valor medido.\n2. **Partes conhecidas:** banho, cozinha, roupa.\n3. **Subtrair.**\n4. **O resto** pede um antecedente: um vazamento é candidato.\n5. **Conferir** se as partes «conhecidas» foram bem medidas antes de culpar o vazamento.',
     'ao caixa',
     'O que sobra aponta para algo não anotado, sem dizer o quê. Veja qual dos cânones de Mill é esse e que suposição ele faz.',
     [('Em que livro e capítulo Mill formula os métodos?',
       'No *Sistema de lógica*, Livro III, capítulo VIII.'),
      ('Por que o capítulo enuncia cinco cânones e fala em quatro métodos?',
       'Porque há também o método conjunto da concordância e da diferença.')])

unit('m04.u03', 'pegadas de barro',
     'Uma moradora vê barro no corredor e diz: «Foi o cachorro.» Sabe que o cachorro suja o chão quando volta do jardim, mas não o viu entrar.',
     'Do efeito e de uma regra, o que se pode dizer sobre a causa?',
     'os mesmos três enunciados, em outra ordem',
     'Regra: quem atravessa a tinta fresca mancha o sapato. Caso: Rui atravessou a tinta. Resultado: o sapato de Rui está manchado.\n\n1. **Regra + Caso ⇒ Resultado:** dedução.\n2. **Caso + Resultado ⇒ Regra:** indução, fraca com um só caso.\n3. **Regra + Resultado ⇒ Caso:** hipótese.\n4. **Conferir** a terceira: a mancha pode ter outra origem.',
     'ao corredor',
     'A moradora subiu do resultado ao caso. Veja por que Peirce chama isso de hipótese e o que falta para testá-la.',
     [('Em que série e posição saiu «Deduction, Induction, and Hypothesis»?',
       'É o sexto artigo de *Illustrations of the Logic of Science*, de 1878.'),
      ('Que nome Peirce deu depois à hipótese?',
       'Abdução.')])

unit('m04.u04', 'o filtro de mensagens',
     'Um filtro marca uma mensagem como indesejada. O dono conclui que é quase certo que seja, porque o filtro «pega a maioria».',
     'O valor de um alarme depende só de o detector acertar muito?',
     'contar em vez de intuir',
     'Em 1.000 mensagens, 50 são indesejadas.\n\n1. **O filtro marca** 40 das 50.\n2. **Das 950 boas,** marca por engano 19.\n3. **Total marcado:** 59.\n4. **Indesejadas entre as marcadas:** 40 de 59, cerca de 68%.\n5. **Mudar** a quantidade inicial de indesejadas mudaria esse resultado.',
     'ao filtro',
     'O que o dono quer saber é quantas das marcadas são indesejadas, e isso depende também de quantas havia. Veja a taxa de base.',
     [('Que outra concepção de probabilidade a unidade põe ao lado da frequentista?',
       'A de grau de crença racional.'),
      ('Em que princípio Peirce diz que a lógica está enraizada?',
       'No princípio social.')])

x('m03.u01', [
    ('001', 'A nega-se com O: basta um filósofo que não seja grego.'),
    ('003', 'E converte-se simplesmente: se nenhum S é P, nenhum P é S.'),
    ('004', '«Nenhum» indica E; «algum… não», O; «todo», A; «algum… é», I.'),
    ('006', 'Para negar «nenhum», basta que algum pássaro seja mamífero.'),
    ('007', 'Sem nenhum S, «todo S é P» vale na leitura moderna, e «algum S é P» não.'),
])
x('m03.u02', [
    ('001', '«Animal» está nas duas premissas e some na conclusão.'),
    ('002', '«Animal» é predicado de afirmativas, e assim não é tomado em toda a extensão.'),
    ('003', 'As vogais de Celarent são e, a, e: EAE.'),
    ('004', 'Verdadeiro. A validade deles é tomada como evidente, e os outros se reduzem a eles.'),
    ('005', 'Duas negativas não ligam os termos, e nada se segue.'),
    ('006', 'O médio relaciona menor e maior e não aparece na conclusão.'),
    ('007', 'Cão e gato podem ocupar partes diferentes dos animais, pois o médio não é tomado todo.'),
    ('008', 'Premissas verdadeiras com conclusão falsa na mesma forma mostram a invalidade.'),
])
x('m03.u03', [
    ('001', 'Validade equivale à inconsistência das premissas com a negação da conclusão.'),
    ('002', 'As premissas ficam, e a conclusão A é trocada por sua contraditória O.'),
    ('004', 'Saiu nos *Studies in Logic*, organizados por Peirce.'),
    ('005', 'Ladd identifica essa estrutura comum a todas as tríades inconsistentes.'),
    ('007', 'Uma só estrutura substitui a lista de modos e várias regras.'),
    ('008', 'Cumpriu os requisitos no início dos anos 1880 e o diploma só veio em 1926.'),
])
x('m03.u04', [
    ('001', 'A universal afirmativa é um condicional dentro de ∀x.'),
    ('002', 'Particular negativa: existe x que é aluno e não estudou.'),
    ('005', 'Frege analisa a frase em função e argumento, deixando sujeito e predicado.'),
    ('006', 'Nenhum gato é réptil: para todo x, se é gato, não é réptil.'),
    ('007', 'Em ∀x ∃y o y pode variar com x; em ∃y ∀x é o mesmo para todos.'),
    ('008', 'Com quantificadores encaixados, exprimem-se relações que sujeito e predicado não captam.'),
])
x('m03.u05', [
    ('001', 'O 2 está em F e em G, e isso torna verdadeiro o existencial com ∧.'),
    ('002', 'Há um F e há um G, mas nenhum objeto é os dois.'),
    ('004', 'Com nome novo e ausente da conclusão, nada se supõe sobre quem é o objeto.'),
    ('006', 'Ela fixa o domínio, os referentes dos nomes e as extensões dos predicados.'),
    ('007', 'Um nome sobre o qual há premissa não representa um objeto qualquer.'),
    ('008', 'Uma interpretação que separa premissas e conclusão é um contraexemplo.'),
])
x('m04.u01', [
    ('001', 'Negar que o Sol nasça não contradiz nada: é questão de fato.'),
    ('002', 'O raciocínio provável supõe a semelhança entre futuro e passado que deveria provar.'),
    ('003', 'Verdadeiro. A força indutiva torna provável, sem garantir.'),
    ('004', 'Não ser deduzida das observações não faz de uma teoria mera opinião.'),
    ('006', 'Relações de ideias são conhecidas pelo pensamento; negar uma questão de fato não contradiz.'),
    ('007', 'Usa-se a experiência para justificar o princípio de que ela depende.'),
    ('008', 'Hume explica a passagem pelo costume, sem oferecer uma razão que a fundamente.'),
])
x('m04.u02', [
    ('001', 'Concordância busca o comum; diferença, a única variação; resíduos, o que sobra; concomitantes, o que varia junto.'),
    ('002', 'A diferença corresponde ao experimento, em que se controla a mudança.'),
    ('003', 'Cidades maiores tendem a ter mais das duas coisas.'),
    ('005', 'Ele reúne a concordância e a diferença.'),
    ('006', 'Observa se um fenômeno muda quando o outro muda.'),
    ('007', 'Produzir uma só mudança e observar é o que faz o experimento.'),
    ('008', 'O fator não listado pode ser a causa, e a circunstância comum leva a culpa.'),
])
x('m04.u03', [
    ('004', 'Testável é a hipótese que arrisca previsões.'),
    ('005', 'Simplicidade ajuda a preferir entre hipóteses; não demonstra nenhuma.'),
    ('006', 'Da regra e do resultado sobe-se ao caso.'),
    ('007', 'Só na dedução a verdade das premissas garante a conclusão.'),
    ('008', 'O que é compatível com qualquer resultado não pode ser desmentido.'),
])
x('m04.u04', [
    ('001', 'A moeda honesta não guarda as jogadas anteriores.'),
    ('003', 'Falso. Os casos de «A e B» estão entre os casos de A.'),
    ('006', 'Com poucos doentes, mesmo 1% de erro entre muitos sadios produz mais falsos positivos do que verdadeiros.'),
    ('007', 'Acrescentar uma condição nunca aumenta o número de casos.'),
    ('008', 'Supõe uma compensação que eventos independentes não têm.'),
])
