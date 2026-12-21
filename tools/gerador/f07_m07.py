import helpers  # F07 aprovada pela banca (R2 + conferência, 2026-12-21)
from helpers import *
import json
MOD="f07.m07"
# ---------- u01
uid=MOD+".u01"
u01=U(MOD,1,"Metalógica: correção e completude",2,
["Distinguir provar dentro de um sistema e provar algo sobre o sistema.",
 "Definir correção (soundness) e completude de um sistema dedutivo.",
 "Situar o teorema de completude de Gödel (1930) e distingui-lo dos teoremas de incompletude."],
r"""
### Dois níveis

Até aqui, usamos sistemas dedutivos para provar conclusões. A **metalógica** pergunta pelas propriedades dos próprios sistemas. Duas noções de consequência estão em jogo: a **semântica** (⊨: em toda interpretação em que as premissas são verdadeiras, a conclusão também é) e a **sintática** (⊢: há uma derivação da conclusão a partir das premissas pelas regras do sistema).

### Correção e completude

- Um sistema é **correto** (*sound*) quando tudo o que ele prova é consequência semântica: se Γ ⊢ φ, então Γ ⊨ φ. O sistema não «prova demais».
- Um sistema é **completo** quando prova toda consequência semântica: se Γ ⊨ φ, então Γ ⊢ φ. O sistema não «prova de menos».

O sistema de dedução natural estudado no módulo 2 é correto e completo para a lógica proposicional, e o sistema com as regras dos quantificadores (módulo 3, unidade 5) é correto e completo para a lógica de primeira ordem. Para a lógica de primeira ordem, Kurt Gödel provou a completude de um sistema de axiomas na sua tese de doutorado (1929), publicada em versão revista em 1930 («Die Vollständigkeit der Axiome des logischen Funktionenkalküls»). O resultado garante que as regras capturam exatamente a validade de primeira ordem.

### Completude e incompletude

Não confunda esse teorema com os **teoremas de incompletude** do mesmo Gödel (1931), que tratam de outra coisa: teorias aritméticas consistentes, efetivamente axiomatizadas (isto é, cujos axiomas podem ser reconhecidos por um procedimento mecânico) e suficientemente fortes deixam sem decisão alguma sentença da sua linguagem. A condição de axiomatização efetiva é essencial: o conjunto de todas as verdades aritméticas é consistente e completo, mas não é efetivamente axiomatizável. A completude de 1930 é sobre a **lógica**; a incompletude de 1931 é sobre **teorias** formuladas nela.

### Completude funcional

Outra noção de metalógica: um conjunto de conectivos é **funcionalmente completo** se com ele se exprime qualquer função de verdade. {¬, ∧} é funcionalmente completo; {∧, ∨} não é, porque não exprime a negação.
""",
[("metalogica","Metalógica","Estudo das propriedades dos sistemas lógicos."),
 ("consequencia-semantica","Consequência semântica","Γ ⊨ φ: toda interpretação que torna Γ verdadeiro torna φ verdadeira."),
 ("consequencia-sintatica","Consequência sintática","Γ ⊢ φ: há derivação de φ a partir de Γ pelas regras do sistema."),
 ("correcao","Correção (soundness)","Tudo o que o sistema prova é consequência semântica."),
 ("completude","Completude","Toda consequência semântica é provável no sistema.")],
r"""
- Um sistema com a regra «de P, conclua Q» seria **incorreto**: provaria conclusões que não se seguem.
- Um sistema sem a regra de introdução da conjunção seria **incompleto**: não provaria P ∧ Q a partir de P e de Q, embora se siga.
""",
["Por que a correção é uma exigência mínima de qualquer sistema dedutivo?",
 "O que perderíamos se a lógica de primeira ordem não fosse completa?",
 "Por que é tão comum confundir completude e incompletude de Gödel?"],
[("ref.forallx.meta","REQUIRED","INTERMEDIARIA"),("ref.godel.completude.integral","COMPLEMENTARY","AVANCADA")],
[("O que é um sistema correto?","Um sistema em que tudo o que se prova é consequência semântica."),
 ("O que é um sistema completo?","Um sistema que prova toda consequência semântica."),
 ("Qual é a diferença entre ⊢ e ⊨?","⊢ é derivabilidade no sistema; ⊨ é consequência semântica."),
 ("Sobre o que é o teorema de completude de 1930?","Sobre a lógica de primeira ordem; a incompletude de 1931 é sobre teorias aritméticas.")],
[T(uid,1,"READING","Estudar correção e completude no manual","Leitura das partes avançadas do forall x.","Conhecer as noções na apresentação do manual.",
 "- Estude no manual as seções sobre correção e completude funcional.\n- No caderno, faça um resumo de leitura com as definições e a ideia da prova de correção.",
 80,["ref.forallx.meta"],"Resumo de leitura registrado.","Compreensão das noções metalógicas.",["c05","c04"],RS("READING_SUMMARY")),
 T(uid,2,"LOGIC_EXERCISE","Testar sistemas modificados","Exercício com sistemas alterados.","Aplicar correção e completude.",
 "- Para quatro sistemas modificados (com uma regra a mais ou a menos), diga se continuam corretos e completos, com justificativa ou contraexemplo.\n- Registre no caderno como nota.",
 50,["ref.forallx.meta"],"Quatro sistemas avaliados.","Domínio das noções.",["c05","c06"],RS("NOTE"),pre(uid,1,"Pressupõe o estudo.")),
 T(uid,3,"LOGIC_EXERCISE","Provar completude funcional","Exercício com conjuntos de conectivos.","Exercitar provas metalógicas simples.",
 "- Mostre que {¬, ∧} é funcionalmente completo, definindo ∨ e →.\n- Explique por que {∧, ∨} não é.\n- Registre no caderno como argumento.",
 45,["ref.forallx.meta"],"Prova registrada.","Primeira prova metalógica própria.",["c05"],RS("ARGUMENT")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação objetiva.","Verificar as noções metalógicas.","- Faça a avaliação depois das atividades.",30,[],"Avaliação da unidade enviada.","Evidência de domínio da metalógica básica.",["c05"],{"assessmentId":"asmt."+uid},pre(uid,2,"A avaliação pressupõe o exercício."))])
a01=A(uid,"Avaliação — Correção e completude",[
 SC(uid,1,"«Se Γ ⊢ φ, então Γ ⊨ φ» define:",["Completude","Correção","Consistência","Decidibilidade"],"b","O sistema não prova demais.",["c05"],("KNOWLEDGE",)),
 SC(uid,2,"«Se Γ ⊨ φ, então Γ ⊢ φ» define:",["Completude","Correção","Completude funcional","Compacidade"],"a","O sistema não prova de menos.",["c05"],("KNOWLEDGE",)),
 TF(uid,3,"O teorema de completude de Gödel (1930) e os teoremas de incompletude (1931) contradizem-se.",False,"Um trata da lógica de primeira ordem; os outros, de teorias aritméticas formuladas nela.",["c05","c06"],("CRITICAL_ANALYSIS",)),
 SC(uid,4,"Um sistema que tem a regra «de P, conclua Q» é:",["Incompleto","Incorreto","Funcionalmente completo","Decidível"],"b","Prova conclusões que não se seguem.",["c05","c06"],("ARGUMENTATION",)),
 SC(uid,5,"Qual conjunto de conectivos é funcionalmente completo?",["{∧, ∨}","{¬, ∧}","{∧}","{∨}"],"b","Com ¬ e ∧ definem-se os demais.",["c05"],("ARGUMENTATION",))],kind="OBJECTIVE",instr=OBJ)
# ---------- u02
uid=MOD+".u02"
u02=U(MOD,2,"Lógica modal e a batalha naval",2,
["Usar os operadores de necessidade (□) e possibilidade (◇) e a dualidade entre eles.",
 "Distinguir a necessidade da consequência e a necessidade do consequente.",
 "Interpretar o argumento da batalha naval (*Da interpretação* 9) e as leituras em debate."],
r"""
### Necessidade e possibilidade

A **lógica modal** acrescenta operadores para «é necessário que» (□) e «é possível que» (◇). Eles são **duais**: ◇P equivale a ¬□¬P (é possível que P se e só se não é necessário que não P). Na semântica mais usada hoje, desenvolvida no século XX, □P é verdadeira quando P é verdadeira em todos os **mundos possíveis** acessíveis, e ◇P quando é verdadeira em algum.

### Duas necessidades

É preciso distinguir **□(P ∨ ¬P)**, que é verdadeira (é necessário que chova ou não chova), de **□P ∨ □¬P**, que diz que a chuva é necessária ou a falta dela é necessária. A diferença lembra a ambiguidade de escopo dos quantificadores. A tradição medieval falou em necessidade **da consequência** (□(P → Q)) e necessidade **do consequente** (P → □Q).

### A batalha naval

Em *Da interpretação* 9, Aristóteles pergunta se as afirmações sobre eventos futuros contingentes («amanhã haverá uma batalha naval») já são verdadeiras ou falsas hoje. Se fossem, parece que tudo aconteceria por necessidade e que deliberar seria inútil. Aristóteles responde que é necessário que amanhã haja ou não haja batalha naval, mas não é necessário que haja, nem que não haja.

Como ler essa resposta é um dos debates mais longos da história da lógica. Segundo uma leitura tradicional, Aristóteles abre uma exceção ao princípio de bivalência para os futuros contingentes (a afirmação ainda não é verdadeira nem falsa). Segundo outra, ele mantém a bivalência e só denuncia a confusão entre □(P ∨ ¬P) e □P ∨ □¬P. As duas leituras têm defensores sérios.
""",
[("necessidade-possibilidade","Necessidade e possibilidade","Operadores □ e ◇; ◇P equivale a ¬□¬P."),
 ("mundos-possiveis","Mundos possíveis","Recurso semântico moderno: □P é verdadeira se P vale em todos os mundos acessíveis."),
 ("necessidade-consequencia","Necessidade da consequência","Necessidade da ligação entre premissa e conclusão, distinta da necessidade do consequente."),
 ("futuros-contingentes","Futuros contingentes","Afirmações sobre eventos futuros que podem ou não ocorrer."),
 ("bivalencia","Bivalência","Princípio de que toda afirmação é verdadeira ou falsa.")],
r"""
- «Se você é solteiro, necessariamente não é casado.» Lida como □(solteiro → não casado), é verdadeira. Lida como «solteiro → □ não casado», diria que os solteiros não poderiam ter se casado, o que é falso.
- O fatalista diz: «Se é verdade hoje que farei a prova amanhã, não posso deixar de fazê-la.» A batalha naval é a versão antiga dessa preocupação.
""",
["O que a distinção entre □(P ∨ ¬P) e □P ∨ □¬P ensina sobre o fatalismo?",
 "Você acha que afirmações sobre o futuro já são verdadeiras ou falsas hoje?",
 "Por que o problema dos futuros contingentes importava para a deliberação, segundo Aristóteles?"],
[("ref.aristoteles.interpretacao.7-9","REQUIRED","INTERMEDIARIA"),("ref.forallx.meta","REQUIRED","INTERMEDIARIA")],
[("Como se define ◇ a partir de □?","◇P equivale a ¬□¬P."),
 ("Qual é a diferença entre □(P ∨ ¬P) e □P ∨ □¬P?","A primeira é verdadeira; a segunda diz que P é necessária ou ¬P é necessária."),
 ("Qual é a resposta de Aristóteles no cap. 9?","É necessário que haja ou não haja batalha, mas não que haja, nem que não haja."),
 ("Quais são as duas leituras principais do cap. 9?","Exceção à bivalência ou denúncia de uma confusão modal com bivalência mantida.")],
[T(uid,1,"READING","Ler Da interpretação 9","Leitura do capítulo sobre os futuros contingentes.","Conhecer o argumento na fonte.",
 "- Leia o capítulo 9.\n- No caderno, faça um resumo de leitura com o argumento fatalista que Aristóteles examina e a resposta que ele dá.",
 60,["ref.aristoteles.interpretacao.7-9"],"Resumo de leitura registrado.","Compreensão do argumento da batalha naval.",["c03","c01"],RS("READING_SUMMARY")),
 T(uid,2,"LOGIC_EXERCISE","Exercícios de lógica modal","Simbolização e dualidade.","Dominar □, ◇ e o escopo modal.",
 "- Estude no manual a apresentação da lógica modal.\n- Simbolize dez frases com □ e ◇, e reescreva cinco delas usando a dualidade.\n- Para três frases ambíguas, escreva as duas leituras de escopo.\n- Registre no caderno como nota.",
 70,["ref.forallx.meta"],"Nota com as simbolizações.","Domínio dos operadores modais.",["c05","c04"],RS("NOTE")),
 T(uid,3,"LOGIC_EXERCISE","Reconstruir o argumento fatalista","Reconstrução e diagnóstico.","Localizar a falácia modal no argumento fatalista.",
 "- Reconstrua o argumento fatalista em forma padrão.\n- Mostre em que passo há uma passagem de □(P ∨ ¬P) para □P ∨ □¬P, ou de □(P → Q) para P → □Q, e discuta se Aristóteles a denuncia.\n- Registre no caderno como argumento.",
 60,["ref.aristoteles.interpretacao.7-9"],"Argumento reconstruído e diagnóstico registrado.","Aplicação da lógica modal a um problema filosófico.",["c05","c06"],RS("ARGUMENT"),pre(uid,2,"Pressupõe os exercícios modais.")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação mista.","Verificar a lógica modal e a interpretação do cap. 9.","- Faça a avaliação depois das atividades.",55,[],"Avaliação da unidade enviada.","Evidência de domínio da lógica modal elementar.",["c05","c13"],{"assessmentId":"asmt."+uid},pre(uid,3,"A avaliação pressupõe a reconstrução."))])
a02=A(uid,"Avaliação — Lógica modal e a batalha naval",[
 SC(uid,1,"◇P equivale a:",["□P","¬□¬P","¬◇¬P","□¬P"],"b","Dualidade.",["c05"],("ARGUMENTATION",)),
 TF(uid,2,"□(P ∨ ¬P) implica □P ∨ □¬P.",False,"A necessidade da disjunção não distribui sobre os disjuntos.",["c05","c06"],("ARGUMENTATION",)),
 SC(uid,3,"Em *Da interpretação* 9, Aristóteles afirma que:",["É necessário que haja batalha naval amanhã","É necessário que haja ou não haja batalha, mas não que haja, nem que não haja","Nada sobre o futuro é possível","O futuro é conhecido pelos deuses"],"b","Esta é a resposta do capítulo.",["c03"],("INTERPRETATION",)),
 SC(uid,4,"Sobre a interpretação do cap. 9, é correto dizer que:",["Há consenso de que Aristóteles nega a bivalência","Há consenso de que ele a mantém","As duas leituras principais têm defensores sérios","O capítulo não trata do futuro"],"c","O debate continua.",["c03","c06"],("CRITICAL_ANALYSIS",)),
 DQ(uid,5,"ARGUMENT_CONSTRUCTION","Construa um argumento sobre a questão: se hoje já é verdade que algo acontecerá amanhã, ele acontecerá necessariamente? Use a distinção entre necessidade da consequência e do consequente, apresente a objeção mais forte e responda a ela.",
  ["Reconstrói o argumento fatalista com fidelidade.","Usa corretamente a distinção entre □(P → Q) e P → □Q, ou entre □(P ∨ ¬P) e □P ∨ □¬P.","Apresenta premissas explícitas para a posição defendida.","Apresenta e responde a uma objeção relevante."],
  "rub.argumento","Qualquer posição pode obter o nível máximo; avalia-se o raciocínio.",["c05","c13","c12"],("ARGUMENTATION","CRITICAL_ANALYSIS"))],rubric="rub.argumento")
# ---------- u03
uid=MOD+".u03"
u03=U(MOD,3,"Necessidade, mundos possíveis e identidade: de Leibniz a Ruth Barcan Marcus",2,
["Explicar a distinção de Leibniz entre verdades de razão e verdades de fato (*Monadologia* §§ 31–36).",
 "Situar a ideia de uma infinidade de mundos possíveis (§ 53) como antecedente da semântica modal.",
 "Apresentar a tese da necessidade da identidade e a ideia de nomes como «etiquetas» em Ruth Barcan Marcus (1961)."],
r"""
### Leibniz: dois princípios, duas verdades

Na *Monadologia* (1714), Leibniz diz que nossos raciocínios se fundam em dois grandes princípios: o **de contradição**, pelo qual julgamos falso o que envolve contradição, e o **de razão suficiente**, pelo qual nenhum fato é verdadeiro sem uma razão suficiente para ser assim e não de outro modo (§§ 31–32). Há, correspondentemente, duas espécies de verdades (§ 33): as **de razão**, necessárias, cujo oposto é impossível, e as **de fato**, contingentes, cujo oposto é possível. As verdades necessárias podem ser analisadas em ideias e verdades mais simples até chegar às primitivas (§ 33), que não precisam de prova (§ 35); as contingentes exigem uma razão suficiente que está fora da série das coisas contingentes (§ 36 e seguintes).

No § 53, Leibniz afirma que há uma infinidade de universos possíveis nas ideias de Deus e que só um pode existir, de modo que é preciso uma razão suficiente para a escolha. A semântica modal do século XX, que interpreta □ como verdade em todos os mundos possíveis, retoma a imagem leibniziana, embora sem o seu quadro teológico; a filiação é mais inspiração que doutrina.

### Ruth Barcan Marcus

Ruth Barcan Marcus (1921–2012) foi uma das criadoras da lógica modal quantificada; a **fórmula de Barcan**, que relaciona quantificadores e operadores modais, leva o seu nome. No artigo «Modalities and Intensional Languages» (1961), ela defende que, se a = b é verdadeira com dois nomes próprios genuínos, então é **necessariamente** verdadeira, e propõe ver os nomes próprios como **etiquetas** que se referem diretamente ao objeto, sem descrevê-lo. A tese da necessidade da identidade e a teoria da referência direta ganhariam grande influência nas décadas seguintes; a questão da prioridade entre Barcan Marcus e autores posteriores é ela mesma objeto de discussão.
""",
[("principio-contradicao","Princípio de contradição","Em Leibniz, o que envolve contradição é falso."),
 ("razao-suficiente","Princípio de razão suficiente","Em Leibniz, nenhum fato é verdadeiro sem razão suficiente para ser assim e não de outro modo."),
 ("verdades-razao-fato","Verdades de razão e de fato","Necessárias (oposto impossível) e contingentes (oposto possível)."),
 ("necessidade-identidade","Necessidade da identidade","Tese de que, se a = b com nomes genuínos, então necessariamente a = b."),
 ("nomes-etiquetas","Nomes como etiquetas","Concepção de Barcan Marcus dos nomes próprios como referência direta, sem descrição.")],
r"""
- «2 + 2 = 4» é verdade de razão; «Leibniz nasceu em Leipzig» é verdade de fato: poderia ter sido diferente.
- «Héspero é Fósforo»: os dois nomes designam o planeta Vênus. Se forem etiquetas, a identidade é necessária, segundo a tese de Barcan Marcus. A ideia de que ela seria, ao mesmo tempo, necessária e descoberta pela observação (necessária *a posteriori*) não está no artigo de 1961: foi desenvolvida depois por Saul Kripke, numa leitura influente e contestada.
""",
["Segundo a leitura de Kripke, «Héspero é Fósforo» seria necessária e conhecida pela observação. Você aceita essa separação entre necessidade e aprioridade? Por quê?",
 "Que papel o princípio de razão suficiente desempenha na explicação das verdades de fato?",
 "Por que a imagem dos mundos possíveis é útil para a lógica, mesmo sem o quadro teológico de Leibniz?"],
[("ref.leibniz.monadologia.31-53","REQUIRED","INTERMEDIARIA"),("ref.barcan.modalidades.integral","REQUIRED","AVANCADA")],
[("Quais são os dois grandes princípios de Leibniz?","Contradição e razão suficiente."),
 ("O que distingue verdades de razão e de fato?","O oposto das de razão é impossível; o das de fato é possível."),
 ("O que diz o § 53 da Monadologia?","Há infinitos universos possíveis nas ideias de Deus, e só um existe, por razão suficiente."),
 ("O que Barcan Marcus defende em 1961 sobre a identidade?","Que, com nomes genuínos, a = b verdadeira é necessariamente verdadeira.")],
[T(uid,1,"READING","Ler Monadologia §§ 31–36 e 53","Leitura dos parágrafos sobre os princípios e os mundos possíveis.","Conhecer a teoria leibniziana da necessidade na fonte.",
 "- Leia os §§ 31 a 36 e o § 53.\n- No caderno, faça um resumo de leitura com os dois princípios, as duas espécies de verdade e a ideia de mundos possíveis.",
 50,["ref.leibniz.monadologia.31-53"],"Resumo de leitura registrado.","Compreensão de Leibniz sobre a necessidade.",["c03","c01"],RS("READING_SUMMARY")),
 T(uid,2,"READING","Ler Barcan Marcus (1961)","Leitura do artigo «Modalities and Intensional Languages».","Conhecer a tese da necessidade da identidade na fonte.",
 "- Leia o artigo, concentrando-se na discussão da identidade e dos nomes próprios.\n- No caderno, faça um resumo de leitura com a tese, o argumento e a noção de etiqueta.",
 90,["ref.barcan.modalidades.integral"],"Resumo de leitura registrado.","Compreensão da tese de Barcan Marcus.",["c03","c01"],RS("READING_SUMMARY")),
 T(uid,3,"LOGIC_EXERCISE","Classificar verdades e testar identidades","Exercício com doze frases.","Aplicar as distinções modais.",
 "- Classifique doze frases como verdades de razão ou de fato, à maneira de Leibniz.\n- Para quatro identidades (com nomes ou descrições), diga se seriam necessárias segundo Barcan Marcus e por quê.\n- Registre no caderno como nota.",
 45,[],"Doze frases classificadas e quatro identidades avaliadas.","Uso das distinções modais.",["c05","c06"],RS("NOTE"),pre(uid,2,"Pressupõe as leituras.")),
 T(uid,4,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação objetiva.","Verificar Leibniz e Barcan Marcus.","- Faça a avaliação depois das atividades.",30,[],"Avaliação da unidade enviada.","Evidência de compreensão da necessidade e da identidade.",["c05","c03"],{"assessmentId":"asmt."+uid},pre(uid,3,"A avaliação pressupõe o exercício."))])
a03=A(uid,"Avaliação — Necessidade e identidade",[
 SC(uid,1,"Para Leibniz (*Monadologia* § 33), uma verdade de fato é aquela:",["Cujo oposto é impossível","Cujo oposto é possível","Que não tem razão suficiente","Conhecida só por revelação"],"b","Verdades de fato são contingentes.",["c03"],("INTERPRETATION",)),
 SC(uid,2,"O princípio de razão suficiente diz que:",["Tudo o que é possível existe","Nenhum fato é verdadeiro sem uma razão suficiente para ser assim e não de outro modo","Toda verdade é necessária","O que é contraditório é verdadeiro"],"b","§ 32.",["c03"],("KNOWLEDGE",)),
 TF(uid,3,"Segundo Barcan Marcus (1961), se «a = b» é verdadeira com dois nomes próprios genuínos, ela é necessariamente verdadeira.",True,"É a tese da necessidade da identidade.",["c03","c05"],("KNOWLEDGE",)),
 SC(uid,4,"Na concepção de Barcan Marcus, um nome próprio funciona como:",["Uma descrição abreviada","Uma etiqueta que se refere diretamente ao objeto","Um predicado","Um quantificador"],"b","Nomes como etiquetas.",["c03"],("INTERPRETATION",)),
 SC(uid,5,"Segundo a leitura influente (e contestada) que Saul Kripke desenvolveu depois de Barcan Marcus, o caso «Héspero é Fósforo» mostraria que:",["Toda verdade necessária é conhecida a priori","Uma verdade necessária pode ser descoberta empiricamente","A identidade é contingente","Os nomes não têm referência"],"b","Para Kripke, necessidade e aprioridade se separam. A questão pede a tese dessa leitura, não a adesão a ela; a tese não está no artigo de 1961.",["c06","c05"],("KNOWLEDGE","INTERPRETATION"))],kind="OBJECTIVE",instr=OBJ)
dump('disciplines/F07/modules/m07.json',M("f07",7,"Metalógica e lógica modal","Correção e completude, o teorema de Gödel de 1930, os operadores modais, a batalha naval de *Da interpretação* 9, Leibniz e os mundos possíveis, e a tese da necessidade da identidade de Ruth Barcan Marcus.",[u01,u02,u03]))
json.dump([a01,a02,a03],open('/home/user/gen/asm_f07_m07.json','w'),ensure_ascii=False)
