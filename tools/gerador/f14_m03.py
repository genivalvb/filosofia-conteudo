from f14_common import *
MOD="f14.m03"
u1=unit(MOD,1,"Ler um texto filosófico criticamente",2,
["Identificar pergunta, tese e estratégia.","Separar exposição e crítica.","Formular objeção interna."],
r"""
### Quatro perguntas

Qual é a **pergunta**? Qual a **tese**? Que **estratégia** (exemplo, redução, distinção)? Que objeções o texto já antecipa?

### Objeção interna

A mais forte costuma ser a que usa o que o próprio autor aceita.

### Um exemplo

Em *Sobre a liberdade*, cap. 2, Mill defende a discussão livre mesmo de opiniões tidas por falsas: a suprimida pode ser verdadeira; pode conter parte da verdade; e a verdadeira, sem contestação, vira **dogma morto**.
""",
[("objecao-interna","Objeção interna","Crítica que parte de compromissos do próprio autor."),
 ("dogma-morto","Dogma morto","Opinião verdadeira sustentada sem compreensão de suas razões.")],
"- Saber apenas o próprio lado, diz Mill, é conhecer pouco dele.",
["Há opiniões cuja discussão não traz ganho?","Que premissa de Mill você atacaria?"],
["ref.mill.liberty.2"],[],None,
[("Quais os três casos de Mill?","Verdadeira, falsa e parcialmente verdadeira."),("O que é objeção interna?","A que usa premissas do autor.")],
"Leia o capítulo 2 inteiro.",
("LOGIC_EXERCISE","Mapear o argumento de Mill","- Faça o mapa dos três casos e escreva uma objeção interna.",["c03","c05"]),
[S("Mill sustenta que silenciar uma opinião supostamente falsa:",["priva do confronto que mantém viva a verdade","é sempre inofensivo","só prejudica quem fala","garante a certeza"],"Mesmo a opinião errada ajuda a compreender as razões da correta.","c03","INTERPRETATION"),
 S("A alegação de que a opinião suprimida pode ser verdadeira tem como alvo quem:",["se supõe infalível ao suprimi-la","nunca tem opinião","discute demais","escreve pouco"],"Suprimir por certeza de falsidade supõe não poder errar.","c05","ARGUMENTATION"),
 V("Para Mill, uma verdade nunca contestada corre o risco de ser mantida como fórmula sem compreensão.",True,"É o dogma morto.","c03","INTERPRETATION"),
 S("Uma objeção interna a Mill perguntaria:",["se o próprio valor do confronto vale quando a discussão só confunde os participantes","por que ele nasceu no século XIX","quem imprimiu o livro","se o capítulo é longo"],"Usa o critério do autor, o ganho em verdade, contra um caso.","c13")])
u2=unit(MOD,2,"Verdade de fato e opinião: Arendt",2,
["Distinguir verdade factual e opinião.","Explicar a fragilidade dos fatos na política.","Aplicar a distinção a um texto."],
r"""
### Fatos e opiniões

Arendt distingue **verdade racional** (como a matemática) e **verdade factual** (o que aconteceu). A segunda é especialmente frágil: depende de testemunhos e pode ser apagada.

### Opinião

A opinião é legítima e plural quando **se informa** pelos fatos; quando os fatos são tratados como mera opinião, perde-se o chão comum da discussão.

Arendt admite que os fatos são selecionados e narrados, mas nega que isso apague a diferença entre fato e interpretação: ela lembra a resposta atribuída a Clemenceau, de que ninguém dirá que a Bélgica invadiu a Alemanha.

### Lugar de quem diz a verdade

Quem busca dizer os fatos ocupa posições fora da disputa, como o historiador, o juiz e o repórter.
""",
[("verdade-factual","Verdade factual","Verdade sobre acontecimentos, dependente de testemunhos e registros."),
 ("opiniao-informada","Opinião informada","Juízo plural que respeita os fatos.")],
"- É opinião discutir o que um acontecimento significa; que ele ocorreu não é matéria de gosto.",
["Onde termina o fato e começa a interpretação?","Quem pode arbitrar fatos contestados?"],
["ref.arendt.truth.integral"],["ref.mill.liberty.2"],None,
[("Que tipos de verdade Arendt distingue?","Racional e factual."),("Por que a factual é frágil?","Depende de testemunhos e registros.")],
"Leia o ensaio inteiro.",
("CONCEPT_STUDY","Separar fato e opinião num texto","- Marque num texto público (sem identificar pessoas) afirmações de fato, de opinião e de mistura.",["c03","c06"]),
[S("Para Arendt, a verdade factual é frágil porque:",["depende de testemunhos e registros que podem ser apagados","é demonstrada como um teorema","é irrelevante para a política","não admite erro"],"Diferente da verdade racional, não se reconstrói pelo raciocínio.","c03","INTERPRETATION"),
 S("Segundo a distinção apresentada, a opinião legítima:",["pode divergir, mas deve respeitar os fatos","substitui os fatos","é o mesmo que um teorema","dispensa qualquer informação"],"Sem fatos comuns não há debate.","c13"),
 V("Tratar um acontecimento documentado como questão de gosto elimina o chão comum da discussão.",True,"É o risco que o ensaio descreve.","c13"),
 S("Uma dificuldade na aplicação da distinção entre fato e opinião é:",["separar fato de interpretação em casos em que a descrição já avalia","saber se há números","provar um silogismo","decidir o gênero do ensaio"],"Muitas descrições já vêm carregadas de avaliação.","c13")])
u3=unit(MOD,3,"Ensaio: análise crítica de um texto",2,
["Reconstruir a tese de um texto.","Avaliar premissas e inferências.","Escrever com tese própria."],
r"""
### O ensaio

Escolha um texto filosófico ou público estudado nesta disciplina e escreva de 1.000 a 1.500 palavras: reconstrução caridosa, avaliação das premissas, uma objeção forte, resposta possível e a sua conclusão.

### Critério

Avaliam-se a fidelidade e as razões, não a concordância com qualquer posição.

### Revisão

Antes de entregar, releia como se fosse o autor criticado: ele reconheceria a própria posição?
""",
[("analise-critica","Análise crítica","Reconstrução e avaliação fundamentada de um argumento."),
 ("teste-do-autor","Teste do reconhecimento","Perguntar se o autor aceitaria o resumo feito de sua posição.")],
"- Um resumo que o autor rejeitaria não é base para crítica.",
["O que o autor diria ao seu ensaio?","Qual premissa você aceitou sem exame?"],
["ref.mill.liberty.2","ref.arendt.truth.integral"],["ref.davidson.scheme.caridade"],None,
[("O que é o teste do reconhecimento?","O autor aceitaria o resumo?"),("O que se avalia?","Fidelidade e razões.")],
"Releia o texto escolhido com o mapa do argumento ao lado.",
("ESSAY","Ensaio: análise crítica","- Escreva o ensaio de 1.000 a 1.500 palavras com as partes pedidas.",["c05","c13","c15"]),
[S("Antes de criticar, um bom ensaio:",["reconstrói a posição de modo que o autor a reconheça","declara a posição errada","resume só as frases fracas","omite o texto"],"A crítica só vale contra a posição real.","c13"),
 S("Entre duas objeções, convém escolher:",["a que atinge uma premissa de que o argumento depende","a mais fácil de responder","a que xinga o autor","a que não toca a conclusão"],"Só essa testa o argumento.","c13","ARGUMENTATION"),
 V("A nota do ensaio depende de o estudante concordar com o texto analisado.",False,"Avaliam-se razões e fidelidade.","c15"),
 D("ESSAY","Análise crítica de um texto: envie, revisado, o ensaio redigido na atividade (1.000 a 1.500 palavras); não se trata de um segundo texto.",
   ["Reconstrução fiel.","Avaliação de premissas e inferência.","Objeção forte respondida.","Conclusão própria justificada."],"rub.ensaio-geral",["c05","c13","c15"],("INTELLECTUAL_PRODUCTION",))],mins=(120,240))
module(3,"Análise crítica de textos","Mill, Arendt e o ensaio de análise.",[u1,u2,u3])
