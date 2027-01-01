from exp380_base import unit, x

unit('m01.u01', 'o bilhete na geladeira',
     'Marina lê um bilhete: «O gás acabou porque o registro ficou aberto.» O irmão responde: «Prove que ele ficou aberto.» Ela percebe que o bilhete não tentava provar nada.',
     'Como saber se uma frase com «porque» oferece uma prova ou uma explicação?',
     'o que está em dúvida',
     'Duas falas sobre o leite.\n\n1. **«O leite azedou porque ficou fora da geladeira.»** Quem fala já viu que ele azedou.\n2. **Perguntar** o que está em dúvida: a causa é apresentada como sabida.\n3. **«O leite ficou fora da geladeira, porque azedou.»** Agora é isso que se quer estabelecer.\n4. **Testar** a segunda: há outra razão para azedar? Se há, o apoio é provável, não necessário.',
     'ao bilhete',
     'O bilhete explicava por que o gás acabou e não argumentava. O irmão podia, ainda assim, pedir um argumento para a causa alegada, e então ela passa a estar em questão. Veja como a unidade separa os dois usos de «porque».',
     [('Que três tipos de texto com várias frases a unidade distingue?',
       'Descrição, explicação e argumento.'),
      ('Que erro se comete ao cobrar necessidade de um argumento que só promete probabilidade?',
       'Um erro de leitura: julga-se o argumento por um padrão que ele não pretende cumprir.')])

unit('m01.u02', 'a conclusão simpática',
     'Num grêmio, alguém argumenta: «Toda boa medida é popular. A merenda grátis é popular. Logo, é uma boa medida.» Todos aplaudem, porque querem a merenda.',
     'Concordar com a conclusão basta para aceitar o argumento?',
     'duas perguntas, em ordem',
     '«Todo mineral é vivo; o quartzo é mineral; logo, o quartzo é vivo.»\n\n1. **Supor** as premissas verdadeiras.\n2. **Perguntar** se a conclusão poderia ser falsa nesse caso. Não poderia: é válido.\n3. **Agora** olhar as premissas: a primeira é falsa.\n4. **Dizer** os dois resultados: válido e não sólido.\n5. **Notar** que nada se aprendeu sobre o quartzo por este argumento.',
     'ao grêmio',
     'A merenda pode ser boa e o argumento ser ruim. Veja o método do contraexemplo e aplique a mesma forma a outros assuntos.',
     [('Um argumento inválido pode ter premissas e conclusão verdadeiras?',
       'Pode. A validade depende da relação entre elas, não do valor de cada uma.'),
      ('Quem publicou o diálogo da Tartaruga e Aquiles, quando e onde?',
       'Lewis Carroll, em 1895, na revista *Mind*.')])

unit('m01.u03', 'o aviso da portaria',
     'O aviso diz: «Entregadores e visitantes com documento podem subir.» Um entregador sem documento insiste que o «com documento» vale só para visitantes.',
     'Uma frase pode ter duas formas lógicas?',
     'duas simbolizações',
     '«Não vou e vejo o filme.» Sejam V = vou, F = vejo o filme.\n\n1. **Leitura A:** não vou, e vejo o filme: ¬V ∧ F.\n2. **Leitura B:** não é o caso que vou e vejo o filme: ¬(V ∧ F).\n3. **Procurar um caso que as separe:** vou e não vejo. A é falsa; B é verdadeira.\n4. **Decidir** pelo contexto antes de avaliar qualquer argumento que use a frase.',
     'à portaria',
     'A disputa é sobre o alcance de uma expressão. Veja o que a unidade chama de ambiguidade estrutural e por que simbolizar já é interpretar.',
     [('Que limite a comparação com o microscópio põe à linguagem de Frege?',
       'Ela serve a fins específicos e não substitui a linguagem comum.'),
      ('Por que «ninguém veio» engana quanto à forma?',
       'Tem a gramática de «João veio», mas «ninguém» não nomeia alguém.')])

unit('m01.u04', 'a ata embaralhada',
     'A ata do condomínio registra: «Trocar o portão. Ele emperra. O conserto custa quase o preço de um novo. Além disso, o atual é baixo.» Um morador diz que, derrubado o preço, caiu a proposta.',
     'Todas as razões de um texto sustentam a conclusão do mesmo modo?',
     'retirar uma razão',
     '«O ônibus vai atrasar: chove forte e, quando chove forte, a avenida alaga.»\n\n1. **Numerar:** (1) chove forte; (2) chuva forte alaga a avenida; (3) o ônibus vai atrasar.\n2. **Retirar (1):** (2) sozinha não diz nada sobre hoje.\n3. **Retirar (2):** (1) sozinha não chega a (3) por este caminho.\n4. **Concluir:** são ligadas.\n5. **Procurar o implícito:** o ônibus passa pela avenida.',
     'à ata',
     'O morador tratou razões separadas como se fossem uma só. Veja a diferença entre premissas ligadas e convergentes antes de mapear a ata.',
     [('Que marca representa uma objeção num mapa de argumento?',
       'Uma seta de outra cor ou a marca «mas».'),
      ('Que limite o princípio de caridade respeita ao escolher o mapa mais forte?',
       'A fidelidade ao texto.')])

unit('m02.u01', 'a promessa do guarda-chuva',
     'Um pai promete: «Se chover, eu busco você.» Não choveu e ele foi buscar assim mesmo. A filha pergunta se ele quebrou a promessa.',
     'Em que situações um «se... então» é desmentido?',
     'calcular uma linha',
     'Calcule (P ∨ Q) → ¬P com P = V e Q = F.\n\n1. **Parte interna:** P ∨ Q = V.\n2. **Negação:** ¬P = F.\n3. **Condicional:** antecedente V, consequente F.\n4. **Resultado:** F.\n5. **Conferir** a ordem: primeiro as partes, por último o conectivo principal.',
     'à promessa',
     'A promessa falava só do que aconteceria com chuva. Veja o único caso que o condicional material exclui e se ele serve aqui.',
     [('Quantas formas indemonstráveis os estoicos listaram e quem as resume?',
       'Cinco; Diógenes Laércio, em *Vidas* VII.'),
      ('Qual é o antecedente e qual é o consequente em P → Q?',
       'P é o antecedente e Q o consequente.')])

unit('m02.u02', 'o boletim que não erra',
     'Um apresentador anuncia com ar grave: «Amanhã vai chover ou não vai.» A plateia ri, e ele protesta: «Mas é verdade!»',
     'Uma frase pode ser sempre verdadeira e não informar nada?',
     'testar sem fazer todas as contas',
     'A fórmula (P ∧ Q) → P.\n\n1. **Perguntar** quando seria falsa: antecedente V e consequente F.\n2. **Antecedente V** exige P = V e Q = V.\n3. **Consequente F** exige P = F.\n4. **As exigências se contradizem:** não há tal linha.\n5. **Classificar:** tautologia.',
     'ao boletim',
     'O apresentador tem razão quanto à verdade, e o riso aponta outra coisa. Veja o que o *Tractatus* diz das tautologias.',
     [('Como se chama a fórmula verdadeira em algumas linhas e falsa em outras?',
       'Contingência.'),
      ('Quantas linhas teria a tabela de um argumento com dez letras?',
       '1.024.')])

unit('m02.u03', 'o passo que falta',
     'Num jogo de lógica, Davi escreve direto: «De R e de R → S, logo S ou T.» A colega diz que está certo, mas que ele pulou um degrau e não disse com que direito subiu.',
     'O que torna legítimo cada passo de uma demonstração?',
     'uma prova com as linhas justificadas',
     'Provar R, R → S ⊢ S ∨ T.\n\n1. R (premissa)\n2. R → S (premissa)\n3. S (→E, 1, 2)\n4. S ∨ T (∨I, 3)\n\nCada linha é premissa ou cita regra e linhas. T entrou sem apoio próprio: ∨I permite acrescentar qualquer fórmula a uma já obtida.',
     'ao jogo',
     'O degrau pulado era S, obtido por →E (linha 3 do exemplo). Veja como as regras de introdução e de eliminação nomeiam cada passagem.',
     [('A que estilo de notação correspondem as barras usadas aqui para as suposições?',
       'Ao estilo de Fitch.'),
      ('Como se lê o símbolo ⊢?',
       '«Prova-se».')])

unit('m02.u04', 'o álibi',
     'Um síndico diz: «Se Caio pegou a chave, assinou o livro e levou o crachá. O crachá está aqui na gaveta desde ontem.» E para, esperando que concluam.',
     'Como se chega a uma negação a partir do que a afirmação traria consigo?',
     'supor para derrubar',
     'Provar A → (B ∧ C), ¬C ⊢ ¬A.\n\n1. A → (B ∧ C) (premissa)\n2. ¬C (premissa)\n3. | A (suposição)\n4. | B ∧ C (→E, 1, 3)\n5. | C (∧E, 4)\n6. | ⊥ (¬E, 5, 2)\n7. ¬A (¬I, 3–6)\n\nA suposição é descartada na linha 7.',
     'à gaveta',
     'O síndico deixou implícito o último passo. Veja o que ¬I autoriza e confira se as premissas dele dizem mesmo o que ele pensa.',
     [('Como o manual pode tratar a dupla negação, em algumas versões?',
       'Como regra derivada; a básica, nessas versões, é a prova indireta.'),
      ('Como a prova de Euclides sobre os primos costuma ser apresentada, e o que se discute?',
       'Como redução ao absurdo; discute-se se a prova original não é construtiva.')])

x('m01.u01', [
    ('003', 'A definição de Aristóteles pede que algo diferente se siga necessariamente do que foi posto.'),
    ('006', 'A forma padrão numera as premissas e separa a conclusão; não decide se são verdadeiras.'),
    ('007', 'Acrescenta-se o que falta para a conclusão seguir-se e que o autor aceitaria.'),
    ('008', 'Se o que está em dúvida é o fato, é argumento; se o fato é dado, é explicação.'),
])
x('m01.u02', [
    ('007', 'Sólido soma duas coisas: forma válida e premissas todas verdadeiras.'),
    ('008', 'Acrescentar a regra como premissa pede outra regra, sem fim; o passo precisa ser dado.'),
    ('009', 'A falta de contraexemplo pode ser só falta de imaginação; provar validade pede outro método.'),
])
x('m01.u03', [
    ('001', 'Nos dois há um condicional, a afirmação do antecedente e a conclusão do consequente.'),
    ('004', 'Verdadeiro. O ∨ é inclusivo: só é falso quando P e Q são falsas.'),
    ('006', 'A negação pode alcançar cada aluno ou a frase inteira, e daí as duas leituras.'),
    ('007', 'O «e» comum pode sugerir sequência; o ∧ só diz que as duas frases são verdadeiras.'),
    ('008', 'Parece haver um termo médio, mas são dois sentidos sob a mesma palavra.'),
])
x('m01.u04', [
    ('001', 'Preço e proximidade são razões independentes: cada uma apoia sem a outra.'),
    ('002', 'Nenhuma das duas, sozinha, leva a dizer que o cobre conduz.'),
    ('005', 'Entre leituras fiéis, fica a que torna o argumento mais forte.'),
    ('006', 'Se, retirada uma, a outra deixa de apoiar, elas trabalham juntas.'),
    ('007', 'Ela é apoiada por baixo e apoia algo acima.'),
    ('008', 'Derrubar uma versão fraca deixa de pé o que o autor podia sustentar.'),
])
x('m02.u01', [
    ('001', 'Só há um caso excluído: antecedente verdadeiro com consequente falso.'),
    ('004', 'Há quatro letras, P, Q, R e S, e 2 elevado a 4 dá 16.'),
    ('006', 'Na disjunção inclusiva basta uma verdadeira; é falsa só com as duas falsas.'),
    ('007', 'Cada letra dobra as combinações: 2, 4, 8.'),
    ('008', 'Com antecedente falso, o caso excluído não pode ocorrer.'),
])
x('m02.u02', [
    ('001', 'Seja P verdadeira ou falsa, um dos lados da disjunção é verdadeiro.'),
    ('002', 'Negar a disjunção é negar cada parte: ¬P ∧ ¬Q.'),
    ('005', 'Verdadeiro. Para o *Tractatus*, ela não distingue uma situação de outra.'),
    ('006', 'Uma fórmula verdadeira de qualquer modo não exclui nenhum estado de coisas.'),
    ('007', 'Uma só linha com premissas verdadeiras e conclusão falsa já é contraexemplo.'),
    ('008', 'Inverter antecedente e consequente dá a recíproca, que pode ser falsa.'),
])
x('m02.u03', [
    ('001', 'De uma conjunção pode-se tirar cada um dos componentes: é ∧E.'),
    ('004', 'Falso. A linha dependia de uma suposição já descartada.'),
    ('006', 'Supõe-se A, chega-se a B e só então se afirma A → B.'),
    ('007', 'Como não se sabe qual lado vale, C tem de sair dos dois.'),
    ('008', 'A tabela diz se é válido; a prova exibe o caminho, regra por regra.'),
])
x('m02.u04', [
    ('001', 'Supõe-se o contrário do que se quer e busca-se uma contradição.'),
    ('002', 'O conectivo principal é o condicional, e ele indica →I.'),
    ('003', 'Falso. A lógica intuicionista exige uma construção de A.'),
    ('006', 'Se A leva a contradição, descarta-se A e afirma-se ¬A.'),
    ('007', 'A forma da conclusão sugere supor o antecedente.'),
    ('008', 'Basta o antecedente ser falso, mesmo que Q nada tenha a ver com P.'),
])
