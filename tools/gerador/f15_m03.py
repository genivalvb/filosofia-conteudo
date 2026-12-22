from f15_common import *
MOD="f15.m03"
u1=unit(MOD,1,"A estrutura do ensaio",3,
["Organizar o ensaio por sua função argumentativa.","Escrever introdução e conclusão que façam trabalho.","Revisar a unidade do texto."],
r"""### Um corpo organizado

No *Fedro*, Sócrates compara o bom discurso a um ser vivo, que não é sem cabeça nem sem pés, com partes que convêm umas às outras. O ensaio filosófico não precisa de uma forma única, mas cada parte deve ter uma **função** em relação à tese.

### Um esquema útil

Introdução: problema, tese e plano, em poucas linhas, sem história universal do tema. Desenvolvimento: conceitos necessários, argumento principal, melhor objeção, resposta. Conclusão: o que se ganhou, o que fica aberto, sem novidades de última hora.

### Parágrafos

Um parágrafo, uma ideia: a primeira frase diz o que ele faz. Palavras como «portanto», «porém» e «pois» precisam corresponder a relações reais; se você apagá-las e o sentido não mudar, talvez não haja relação.

### O ensaio como exploração

Ensaístas como Virginia Woolf, em *Um teto todo seu*, mostram que o percurso pode incluir narrativa e exemplo sem perder o argumento. A liberdade de forma não dispensa que o leitor saiba o que se defende e por quê.""",
[("funcao","Função das partes","Cada seção trabalha para a tese."),
 ("plano","Plano do ensaio","Anúncio curto da ordem do argumento.")],
"Uma introdução que só conta a biografia do autor não ajuda o argumento.",
["O que cada parágrafo faz?","Sua conclusão diz o que ficou aberto?"],
["ref.platao.fedro.264c","ref.woolf.teto.cap1"],["ref.weston.rulebook.ensaio"],None,
[("Que comparação usa o Fedro?","O discurso como ser vivo."),("O que a introdução deve conter?","Problema, tese e plano.")],
"Leia Fedro 264b–266c e o capítulo 1 de Woolf.",
("ESSAY","Esboço do ensaio","- Escreva o plano de um ensaio com a função de cada parte.\n- Redija a introdução e a conclusão provisórias.",["c14","c11"]),
[S("A comparação do Fedro sugere que o discurso deve ter:",["partes que convêm umas às outras como num ser vivo","o maior número de citações que for possível","uma conclusão sem relação com o começo","apenas exemplos, sem nenhuma tese declarada"],"Fedro 264c.","c14","INTERPRETATION"),
 V("Uma introdução adequada deve adiar a tese até a conclusão, para surpreender o leitor.",False,"O leitor precisa saber o que se defende.","c14","ARGUMENTATION"),
 S("Se um «portanto» pode ser apagado sem mudar o sentido, convém:",["verificar se há de fato relação de consequência","mantê-lo, porque o leitor já supõe a ligação","repeti-la no parágrafo seguinte do texto","substituí-la por um adjetivo elogioso ao autor"],"Conectivos.","c05","ARGUMENTATION"),
 S("O ensaio de Woolf ilustra que:",["forma livre não dispensa que se saiba o que se defende","o argumento é impossível quando há narrativa","toda narrativa substitui as razões apresentadas","só o tratado sistemático pode ser filosófico"],"Forma ensaística.","c14","CRITICAL_ANALYSIS"),
 D("TEXT_INTERPRETATION","Analise a função de duas partes de um ensaio que você leu.",["Identifica o ensaio.","Descreve a função de cada parte.","Relaciona com a tese.","Aponta um limite."],"rub.producao-curta",["c14","c13"],("INTERPRETATION",)),
 D("SHORT_ANSWER","Apresente o plano do seu ensaio e justifique a ordem das partes.",["Plano com funções.","Justificação da ordem.","Lugar da objeção.","Conclusão prevista."],"rub.producao-curta",["c14","c11"]),
 D("ESSAY","Escreva a introdução de um ensaio com problema, tese e plano.",["Problema.", "Tese.", "Plano."],"rub.producao-curta",["c14","c15"])],mins=(300,600))
u2=unit(MOD,2,"Objeções e respostas",3,
["Construir a melhor objeção.","Responder sem caricaturar.","Reconhecer quando recuar."],
r"""### A melhor objeção

A melhor objeção é a que um opositor inteligente faria, nos termos que ele aceitaria. Em *Sobre a liberdade* (cap. 2), Mill afirma que quem conhece apenas o próprio lado do caso pouco conhece dele. Atacar a versão mais fraca não prova nada.

### Três tipos

Objeções podem atingir uma **premissa** (é falsa ou não justificada), a **inferência** (não se segue) ou a **conclusão** (há um contraexemplo ou consequência inaceitável). Saber qual tipo está em jogo orienta a resposta.

### Responder

Você pode mostrar que a objeção se apoia em algo falso, que não atinge a tese, ou **restringir** a tese. Restringir é um ganho, não uma derrota. Também pode admitir que a objeção permanece em aberto.

### Como se testa

Peça a alguém que leia a objeção sem ler a resposta e diga se reconhece uma posição que alguém defenderia. Na forma escolástica da questão disputada, as objeções são apresentadas antes da resposta; no debate indiano, o Nyāya distingue a discussão em busca da verdade (*vāda*) de formas que visam apenas vencer. Apresentar o adversário com fidelidade é um bom critério de honestidade para o primeiro tipo.""",
[("objecao","Objeção","Razão contra premissa, inferência ou conclusão."),
 ("restricao","Restrição da tese","Reduzir o alcance para responder à objeção.")],
"Se a resposta vence porque o adversário foi mal descrito, não venceu.",
["Seu adversário reconheceria a objeção?","O que você cederia?"],
["ref.mill.liberty.2","ref.tomas.st.1-2-3"],["ref.nyaya.sutra.1-2"],None,
[("Três alvos de objeção?","Premissa, inferência e conclusão."),("Restringir a tese é derrota?","Não.")],
"Leia o capítulo 2 de Sobre a liberdade e revisite o artigo de Tomás.",
("DEBATE","Defender o adversário","- Escreva a melhor objeção à sua tese como se a defendesse.\n- Responda em separado, marcando o que cede.",["c13","c12"]),
[S("Segundo Mill, quem conhece apenas o próprio lado do caso:",["conhece pouco dele, mesmo que tenha razão","já sabe o bastante para decidir a disputa","não precisa ouvir os que pensam diferente","ganha a discussão por ter mais convicção"],"Sobre a liberdade, cap. 2.","c13","INTERPRETATION"),
 V("Uma objeção pode atingir a inferência sem negar as premissas.",True,"Três tipos.","c05","ARGUMENTATION"),
 S("Restringir a tese em resposta a uma objeção é:",["uma forma legítima de responder","sempre um sinal de que o ensaio fracassou","proibido em qualquer texto filosófico sério","o mesmo que ignorar a objeção apresentada"],"Resposta.","c12","ARGUMENTATION"),
 S("Uma objeção bem construída é aquela que:",["um opositor reconheceria como sua","se refuta em uma única frase curta","depende de um erro evidente do adversário","não se refere a nenhuma premissa declarada"],"Critério.","c13","CRITICAL_ANALYSIS"),
 D("ARGUMENT_CONSTRUCTION","Apresente a melhor objeção à sua tese e responda, dizendo o que ela atinge.",["Objeção forte.","Identifica alvo.","Resposta.","Declara o que cede."],"rub.argumento",["c13","c12"],("ARGUMENTATION","INTELLECTUAL_PRODUCTION")),
 D("SHORT_ANSWER","Explique por que a objeção fraca não testa a tese.",["Define objeção fraca.","Exemplo.","Contraste com a forte.","Consequência."],"rub.producao-curta",["c13","c05"]),
 D("ESSAY","Escreva um diálogo curto entre você e um opositor sobre a sua tese.",["Opositor reconhecível.", "Objeção forte.", "Resposta ou concessão."],"rub.producao-curta",["c14","c15"])],mins=(300,600))
module(3,"Estrutura do ensaio e objeções","Organizar, objetar e responder.",[u1,u2])
