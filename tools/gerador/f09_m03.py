from f09_common import *
MOD="f09.m03"
u1=unit(MOD,1,"Causalidade: Hume e Anscombe",2,
["Reconstruir a análise humeana da conexão necessária.","Apresentar a crítica de Anscombe.","Avaliar o que a regularidade explica."],
r"""
### Hume

Na seção VII da primeira *Investigação*, Hume procura a origem da ideia de **conexão necessária**. Nos casos isolados vemos um evento seguir outro, mas nenhuma força que os ligue. A repetição produz um **hábito** de esperar o efeito, e desse sentimento vem a ideia. Há debate sobre se Hume nega a necessidade nas coisas ou só o que podemos conhecer dela.

### Anscombe

Em *Causalidade e determinação*, Anscombe recusa que causar seja o mesmo que determinar. Causar é **derivar de**, e posso reconhecer causas (empurrar, cortar, molhar) sem uma lei que garanta o efeito. O caso do contágio é o exemplo usado: sei que alguém pegou a doença de outro, sem que o contato fosse suficiente.

### O que está em disputa

Para um, causação se liga à regularidade; para a outra, há causação singular sem necessidade. Contra a leitura regularista, objeta-se que sucessões podem ser regulares sem que um evento produza o outro (a noite segue o dia sem ser causada por ele).
""",
[("conexao-necessaria","Conexão necessária","Ligação que faria o efeito não poder deixar de seguir-se."),
 ("causacao-singular","Causação singular","Relação causal num caso particular, sem exigir lei.")],
"- Vejo a bola branca bater na vermelha e esta se mover; não vejo, além disso, uma «força» ligando as duas.",
["Uma causa precisa produzir sempre o mesmo efeito?","Que mudaria se não houvesse necessidade nas coisas?"],
["ref.hume.investigacao.7","ref.anscombe.causality.integral"],["ref.kant.crp.analogia"],"ref.sep.causalidade.sel",
[("De onde vem, para Hume, a ideia de necessidade?","Do hábito de esperar o efeito."),("O que Anscombe recusa?","Que causar seja determinar.")],
"Leia a seção VII da Investigação e a conferência de Anscombe.",
("COMPARISON","Comparar duas concepções","- Compare regularidade e causação singular a partir do exemplo do contágio.",["c07","c08"]),
[S("Para Hume, a ideia de conexão necessária nasce:",["do hábito formado pela repetição","da observação direta de uma força","de um conceito anterior à experiência","de uma demonstração matemática"],"Nada no caso isolado mostra ligação; a repetição gera a expectativa.","c03","INTERPRETATION"),
 S("Anscombe distingue causar de determinar porque:",["há causas sem garantia do efeito","todo efeito é completamente aleatório","nenhum evento tem causa conhecida","só as leis universais podem causar"],"Posso saber que algo causou sem que o resultado fosse inevitável.","c05","ARGUMENTATION"),
 S("O exemplo do contágio mostra que:",["sei a origem sem haver condição suficiente","todo contato produz sempre a doença","a causa precede sempre por muito tempo","só há causa quando há lei universal"],"A transmissão é causal mesmo sem ser necessária.","c04","ARGUMENTATION"),
 V("Há debate sobre se Hume nega a necessidade nas coisas ou apenas o nosso conhecimento dela.",True,"Intérpretes divergem entre leituras céticas e realistas.","c04","KNOWLEDGE"),
 S("Uma crítica à posição regularista é que ela:",["não distingue causa de mera sucessão regular","exige observar forças ocultas em cada caso","recusa qualquer uso da indução na ciência","faz toda causa depender de uma mente divina"],"Regularidades podem ocorrer sem que um evento produza o outro.","c13","CRITICAL_ANALYSIS"),
 D("ARGUMENT_CONSTRUCTION","Há causação sem necessidade? Argumente com um exemplo seu e responda a uma objeção.",["Tese.","Exemplo pertinente.","Objeção respondida."],"rub.argumento",["c08","c13"])])
u2=unit(MOD,2,"Tempo: McTaggart",2,
["Distinguir as séries A e B.","Reconstruir o argumento da irrealidade.","Avaliar onde ele pode falhar."],
r"""
### Duas maneiras de ordenar

McTaggart distingue a **série A** (passado, presente, futuro) da **série B** (antes de, depois de). Na série B, as relações não mudam; na série A, um evento passa de futuro a presente e a passado.

### O argumento

1. O tempo exige mudança.
2. A mudança exige a série A.
3. A série A é contraditória, porque cada evento teria as três propriedades, incompatíveis entre si.
4. Logo, o tempo não é real.

A resposta comum, de que um evento não tem essas propriedades **ao mesmo tempo**, é prevista por McTaggart: para dizer «em tempos diferentes» usamos de novo a série A, o que ele considera um regresso vicioso.

### Depois

Teorias posteriores aceitam uma série B sem A, ou defendem o presente como o único real.
""",
[("serie-a","Série A","Ordem por passado, presente e futuro."),
 ("serie-b","Série B","Ordem por relações de anterioridade e posterioridade.")],
"- «A batalha é passada» (série A) e «a batalha é anterior ao tratado» (série B) dizem coisas diferentes.",
["A mudança precisa de passado, presente e futuro?","O regresso é vicioso ou inofensivo?"],
["ref.mctaggart.unreality.integral"],["ref.aristoteles.fisica.4-10-14"],"ref.sep.tempo.sel",
[("Série A e série B?","Passado-presente-futuro; antes-depois."),("Que conclui McTaggart?","Que o tempo não é real.")],
"Leia o artigo de McTaggart.",
("LOGIC_EXERCISE","Analisar o argumento","- Numere as premissas e marque a que você rejeitaria.\n- Explique o que se segue se a rejeitar.",["c05","c08"]),
[S("A série B ordena os eventos por:",["anterioridade e posterioridade","passado, presente e futuro","causa e efeito necessários","distância entre lugares"],"As relações B não mudam com o passar do tempo.","c04","KNOWLEDGE"),
 S("McTaggart sustenta que a mudança exige:",["a série A","a série B sozinha","uma lei causal","um espaço absoluto"],"Sem passado, presente e futuro, nada passaria.","c03","INTERPRETATION"),
 S("A contradição apontada na série A é que cada evento:",["teria propriedades incompatíveis","não poderia ser lembrado","precederia sempre a si mesmo","seria simultâneo a todos"],"Ser passado, presente e futuro se excluem.","c05","ARGUMENTATION"),
 V("McTaggart ignora a réplica de que o evento tem as propriedades em tempos diferentes.",False,"Ele a prevê e sustenta que leva a um regresso vicioso.","c04","ARGUMENTATION"),
 S("Uma saída para evitar a conclusão é:",["negar que a mudança exija a série A","negar que haja relações de antes e depois","aceitar as três propriedades simultâneas","recusar toda definição de evento"],"Sem a premissa 2, o argumento não conclui.","c13","CRITICAL_ANALYSIS"),
 D("ARGUMENT_CONSTRUCTION","Escolha uma premissa do argumento e defenda sua rejeição ou sua aceitação.",["Premissa identificada.","Razão.","Consequência."],"rub.argumento",["c05","c13"])])
u3=unit(MOD,3,"Identidade pessoal: Locke e Hume",2,
["Explicar o critério da memória.","Apresentar objeções clássicas.","Comparar com a teoria do feixe."],
r"""
### Locke

No capítulo 27 do livro II do *Ensaio*, Locke distingue o **mesmo homem** (o mesmo organismo) da **mesma pessoa**, que é o ser que se reconhece a si, pela **consciência**, em tempos e lugares diferentes. A memória é o meio habitual desse reconhecimento.

### Objeções

Se a pessoa adulta não se lembra da infância, deixa de ser quem foi aquela criança? E se o velho general lembra o jovem oficial, que lembrava a criança, mas não lembra a criança, há contradição na transitividade (objeção ligada a Reid).

### Hume

No *Tratado* (I.4.6), Hume afirma que, ao olhar para dentro, encontra percepções e nunca um eu simples; o eu seria um feixe unido por semelhança e causalidade.
""",
[("criterio-memoria","Critério da memória","Continuidade de consciência como base da identidade pessoal."),
 ("feixe","Feixe de percepções","Concepção do eu como conjunto de percepções ligadas.")],
"- O homem que acorda sem lembrança do crime: é a mesma pessoa? Depende do critério adotado.",
["A responsabilidade moral pede memória?","Um eu pode ser real sem ser simples?"],
["ref.locke.ensaio.2-27","ref.hume.tratado.1-4-6"],[],"ref.sep.identidade.sel",
[("Mesmo homem e mesma pessoa?","Organismo versus consciência de si."),("Objeção de Reid?","A memória não é transitiva.")],
"Leia o capítulo II.27 do Ensaio e a seção I.4.6 do Tratado.",
("REFLECTION","Testar o critério","- Aplique o critério de Locke a um caso de amnésia.\n- Diga se o resultado é aceitável.",["c04","c08"]),
[S("Para Locke, a identidade da pessoa repousa:",["na continuidade da consciência","na mesma matéria do corpo","na mesma alma imaterial sempre","no nome que os outros usam"],"Locke separa pessoa, homem e substância.","c03","INTERPRETATION"),
 S("A objeção do general e da criança mostra que o critério:",["não preserva a transitividade da identidade","exige que ninguém esqueça coisa alguma","é idêntico à teoria do feixe de Hume","torna impossível qualquer lembrança"],"Identidade é transitiva; a memória direta não.","c05","ARGUMENTATION"),
 S("Hume, ao introspectar, afirma encontrar:",["percepções e não um eu simples","um eu indivisível e permanente","apenas sensações do mundo externo","a mesma alma em todos os momentos"],"A ideia de eu não vem de uma impressão única.","c04","KNOWLEDGE"),
 V("Para Locke, «mesmo homem» e «mesma pessoa» são noções idênticas.",False,"Ele as distingue expressamente.","c04","KNOWLEDGE"),
 S("Uma dificuldade para o critério de Locke em tribunais é que:",["a responsabilidade parece ir além do lembrado","ninguém pode provar que um corpo existe","a lei proíbe o uso da memória de testemunhas","os réus nunca se lembram de nada do passado"],"Punimos atos que o agente diz não lembrar.","c13","CRITICAL_ANALYSIS"),
 D("ARGUMENT_CONSTRUCTION","Há responsabilidade sem memória? Argumente a partir de Locke.",["Uso correto de Locke.","Argumento próprio.","Objeção."],"rub.argumento",["c08","c13"])])
u4=unit(MOD,4,"Parfit: importa a identidade?",2,
["Apresentar o caso da duplicação.","Explicar por que a identidade pode não ser o que importa.","Avaliar a resistência à tese."],
r"""
### Casos

Em *Razões e pessoas*, parte III, Parfit imagina um transportador que destrói um corpo e o recria em outro planeta, e uma versão em que surgem **duas** réplicas psicologicamente contínuas.

### O argumento

Ambas não podem ser idênticas a mim, pois são distintas entre si, e não há razão para preferir uma. Ainda assim, o que me importava na sobrevivência, a continuidade e a ligação psicológica, parece presente. Parfit conclui que **a identidade não é o que importa**.

### Reação

Muitos resistem: a minha vida futura deveria ser **minha**, e não de uma continuidade qualquer. A tese é debatida.

### Comparação

Há afinidades, notadas pelo próprio autor, com a análise budista do eu; afinidade não é identidade de doutrinas.
""",
[("continuidade-psicologica","Continuidade psicológica","Cadeias de memória, intenção e caráter que ligam fases de uma vida."),
 ("fissao","Fissão","Caso em que uma pessoa teria dois sucessores.")],
"- Duas réplicas lembram minha infância; nenhuma é «a» original.",
["O que você quer preservar ao querer sobreviver?","A fissão refuta o critério psicológico?"],
["ref.parfit.reasons.3-12"],["ref.milindapanha.2-1-1"],"ref.sep.identidade.sel",
[("Que conclui Parfit da fissão?","A identidade não é o que importa."),("O que importaria?","Continuidade e conexão psicológicas.")],
"Leia os capítulos 10 a 12 da parte III de Razões e pessoas.",
("LOGIC_EXERCISE","Reconstruir o dilema","- Liste as três opções sobre quem sobrevive e o custo de cada uma.",["c05","c13"]),
[S("No caso das duas réplicas, a dificuldade é que:",["não podem ambas ser idênticas a uma só","nenhuma delas tem lembranças do passado","o transportador é fisicamente impossível","a memória não pode ser copiada por máquinas"],"A identidade é uma relação um a um.","c05","ARGUMENTATION"),
 S("Parfit conclui que o que importa é:",["a continuidade e a conexão psicológicas","a identidade numérica em sentido estrito","a posse do mesmo corpo por toda a vida","a permanência de uma alma sem mudança"],"O que desejávamos preservar pode existir sem identidade.","c03","INTERPRETATION"),
 S("A resistência mais comum à tese sustenta que:",["o futuro deve ser meu, e não de um sucessor","nenhum ser muda ao longo da vida inteira","a ciência já decidiu a questão a favor dele","só o corpo tem valor para quem vive"],"Há quem pense que a identidade mantém valor próprio.","c13","CRITICAL_ANALYSIS"),
 V("Parfit nota afinidades entre sua posição e a análise budista do eu.",True,"Ele a menciona, sem dizer que as doutrinas coincidem.","c04","KNOWLEDGE"),
 S("Aproximar Parfit do budismo exige cuidado porque:",["afinidade de teses não é identidade de doutrinas","o budismo afirma um eu permanente e simples","Parfit rejeita qualquer comparação possível","os textos budistas não tratam do eu"],"Contexto, fins e vocabulário diferem.","c07","INTERPRETATION"),
 D("ARGUMENT_CONSTRUCTION","Você aceitaria ser transportado? Justifique, dizendo o que, para você, precisa sobreviver.",["Critério declarado.","Argumento.","Objeção."],"rub.argumento",["c08","c13"])])
module(3,"Causalidade, tempo e identidade pessoal","Causa e necessidade, a realidade do tempo e a persistência das pessoas.",[u1,u2,u3,u4])
