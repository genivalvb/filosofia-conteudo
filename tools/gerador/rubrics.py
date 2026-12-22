from common import *
L=["Insuficiente","Em desenvolvimento","Proficiente","Avançado"]
def crit(rid,key,title,desc,dim,d,w=1):
    return {"id":f"crit.{rid}.{key}","title":title,"description":desc,"dimension":dim,"weight":w,
            "levels":[{"level":i+1,"label":L[i],"descriptor":d[i]} for i in range(4)]}
rubs=[]
r="interpretacao"
rubs.append({"id":"rub."+r,"title":"Rubrica de interpretação de texto","appliesTo":["TEXT_INTERPRETATION","SHORT_ANSWER"],"neutralityChecked":True,"reviewStatus":ST,"criteria":[
 crit(r,"fidelidade","Fidelidade ao texto","A resposta reconstrói o que o texto diz, sem atribuir ao autor o que ele não sustenta.","INTERPRETATION",[
  "A tese central do trecho está ausente, errada ou contradita pela resposta.",
  "A tese central está correta, mas ao menos uma afirmação secundária atribuída ao texto não é sustentada por ele.",
  "Todas as afirmações atribuídas ao texto podem ser localizadas nele.",
  "Além do nível 3, a resposta separa explicitamente o que o texto diz do que é interpretação de quem responde e traz ao menos um elemento verificável que não está no material da unidade (outra passagem do autor, uma leitura alternativa ou uma distinção) para esclarecer o trecho."]),
 crit(r,"evidencia","Apoio textual","A leitura é sustentada por passagens identificadas do texto.","INTERPRETATION",[
  "Nenhuma passagem do texto é indicada.",
  "Há referência genérica ao texto («o autor diz que...»), sem indicar a passagem.",
  "Ao menos uma passagem é indicada por localizador ou paráfrase identificável e usada para apoiar a leitura.",
  "Além do nível 3, a resposta usa ao menos uma passagem ou fonte que não está no material da unidade, com localizador, e mostra como ela esclarece o trecho."]),
 crit(r,"conceitos","Precisão conceitual","Os conceitos centrais do trecho são usados com o sentido que têm nele.","KNOWLEDGE",[
  "Um conceito central é usado com sentido incompatível com o do trecho.",
  "Os conceitos aparecem com o sentido certo, mas ao menos um fica sem explicação.",
  "Cada conceito central é explicado na primeira vez em que aparece, de forma compatível com o trecho.",
  "Além do nível 3, a resposta distingue um conceito do trecho de outro vizinho com que poderia ser confundido, numa distinção que não foi apresentada na unidade."])]})
r="argumento"
rubs.append({"id":"rub."+r,"title":"Rubrica de construção de argumento","appliesTo":["ARGUMENT_CONSTRUCTION"],"neutralityChecked":True,"reviewStatus":ST,"criteria":[
 crit(r,"estrutura","Estrutura explícita","Premissas e conclusão são identificáveis.","ARGUMENTATION",[
  "Não é possível identificar qual é a conclusão defendida.",
  "A conclusão é identificável, mas ao menos uma premissa necessária fica implícita.",
  "A conclusão e as premissas estão enunciadas, cada uma em frase própria.",
  "Além do nível 3, a resposta indica quais premissas são as mais discutíveis e traz ao menos um elemento verificável que não está no material da unidade (exemplo, caso ou fonte) para sustentar ou testar uma delas."]),
 crit(r,"ligacao","Ligação lógica","A conclusão decorre das premissas ou é fortemente apoiada por elas.","ARGUMENTATION",[
  "A conclusão não tem relação clara com as premissas.",
  "Há relação, mas a conclusão afirma mais do que as premissas permitem.",
  "A conclusão decorre das premissas ou é apoiada por elas na força pretendida, sem passos faltando.",
  "Além do nível 3, a resposta deixa claro, em qualquer vocabulário metodológico, a força pretendida para a conclusão e não afirma mais do que as premissas sustentam, usando para isso ao menos um elemento que não está no material da unidade (por exemplo, um caso-limite ou uma distinção)."]),
 crit(r,"objecao","Objeção e resposta","O argumento enfrenta ao menos uma objeção.","CRITICAL_ANALYSIS",[
  "Nenhuma objeção é considerada.",
  "Uma objeção é mencionada, mas não respondida.",
  "Uma objeção relevante é apresentada e respondida.",
  "Além do nível 3, a objeção é formulada na sua versão mais forte, com ao menos um elemento que não está no material da unidade, e a resposta enfrenta essa versão."])]})
r="comparacao"
rubs.append({"id":"rub."+r,"title":"Rubrica de comparação entre autores e tradições","appliesTo":["AUTHOR_COMPARISON"],"neutralityChecked":True,"reviewStatus":ST,"criteria":[
 crit(r,"problema","Problema comum","A comparação parte de um problema que as duas posições realmente enfrentam.","INTERPRETATION",[
  "Não há problema comum identificado; as posições são apenas descritas lado a lado.",
  "Um problema comum é nomeado, mas uma das posições não trata dele nos textos indicados.",
  "O problema comum é formulado e mostrado nos textos das duas posições.",
  "Além do nível 3, a resposta indica em que medida o problema é formulado de modo diferente em cada uma, com ao menos um elemento verificável que não está no material da unidade (outra passagem, fonte ou distinção)."]),
 crit(r,"fidelidade","Fidelidade às duas posições","Cada posição é apresentada como seus textos a sustentam.","INTERPRETATION",[
  "Uma das posições é apresentada de forma que seus textos não sustentam.",
  "As duas aparecem, mas uma delas é apresentada de forma vaga ou só por rótulos.",
  "As duas posições são apresentadas com apoio nos textos indicados.",
  "Além do nível 3, cada posição é apresentada na sua versão mais forte, com o contexto em que foi formulada, usando ao menos um elemento verificável que não está no material da unidade."]),
 crit(r,"analise","Semelhanças e diferenças","A comparação aponta semelhanças e diferenças que importam para o problema.","CRITICAL_ANALYSIS",[
  "Só aparecem semelhanças ou só diferenças, sem relação com o problema.",
  "Aparecem semelhanças e diferenças, mas não se diz por que importam.",
  "Ao menos uma semelhança e uma diferença relevantes são explicadas.",
  "Além do nível 3, a resposta evita tratar uma tradição como medida da outra e diz o que cada uma permite ver que a outra não vê, com ao menos um elemento verificável que não está no material da unidade."])]})
r="ensaio-geral"
E=[("correcao","Correção conceitual","KNOWLEDGE",["Algum conceito central é usado com sentido diferente do da obra estudada, sem sinalizar a mudança de sentido","Os conceitos centrais aparecem com o sentido certo, mas ao menos um é usado sem definição ou com imprecisão que muda o argumento","Cada conceito central é definido ou caracterizado na primeira ocorrência, de forma compatível com a obra","Além do nível 3, o texto distingue explicitamente ao menos um par de conceitos vizinhos que costumam ser confundidos"]),
("historia","Compreensão histórica","INTERPRETATION",["Atribui ao autor uma tese que a obra indicada não sustenta","Atribuições corretas, mas sem indicar obra ou contexto","Cada atribuição indica a obra e, quando relevante, o contexto do debate","Além do nível 3, usa localizadores (livro, capítulo, seção) e mostra como o contexto altera a leitura do argumento"]),
("coerencia","Coerência","ARGUMENTATION",["Há ao menos uma contradição entre afirmações do texto","Sem contradições, mas há passagens cuja ligação com a tese não é dita","Cada parágrafo tem função identificável em relação à tese, sem contradições","Além do nível 3, o texto deixa claro, em qualquer vocabulário metodológico, o grau de certeza ou a força pretendida para a conclusão, e não afirma mais do que as razões apresentadas sustentam"]),
("fundamentacao","Fundamentação","ARGUMENTATION",["Afirmações centrais sem nenhuma razão ou texto de apoio","Apoio presente, mas principalmente por autoridade («X disse»)","Cada passo central tem uma razão explícita ou um texto citado com referência","Além do nível 3, ao menos uma razão vem de fonte primária com localizador e é discutida, não só citada"]),
("argumentativa","Capacidade argumentativa","ARGUMENTATION",["Não há posição defendida reconhecível","A posição aparece, mas só no fim ou de forma ambígua","Os argumentos a favor da tese são apresentados em ordem e cada um é desenvolvido","Além do nível 3, o texto antecipa os limites da própria posição (casos em que não vale)"]),
("critica","Análise crítica","CRITICAL_ANALYSIS",["Nenhuma objeção é mencionada","Uma objeção é mencionada, mas não respondida","Ao menos uma objeção relevante é apresentada e respondida","A objeção apresentada é formulada na sua versão mais forte (leitura caridosa) e a resposta enfrenta essa versão"]),
("producao","Produção intelectual (tese e clareza)","INTELLECTUAL_PRODUCTION",["Não há frase que enuncie a tese; o texto é difícil de seguir","A tese existe, mas é vaga ou ampla demais; a organização exige releitura","A tese aparece em uma frase explícita no início; a organização é clara","Além do nível 3, a tese tem escopo delimitado e o texto é econômico (sem repetições nem digressões)"])]
rubs.append({"id":"rub."+r,"title":"Rubrica geral de ensaio (ASSESSMENT_FRAMEWORK §5.2)","appliesTo":["ESSAY"],"neutralityChecked":True,"reviewStatus":ST,"criteria":[
 crit(r,k,t,"Critério da rubrica geral de ensaio (BL §10).",dim,d) for k,t,dim,d in E]})
r="producao-curta"
rubs.append({"id":"rub."+r,"title":"Rubrica de texto curto de produção","appliesTo":["ESSAY","SHORT_ANSWER","TEXT_INTERPRETATION"],"neutralityChecked":True,"reviewStatus":ST,"criteria":[
 crit(r,"tarefa","Atendimento ao enunciado","O texto faz o que o enunciado pede.","INTELLECTUAL_PRODUCTION",["O texto não faz o que foi pedido","Faz parte do que foi pedido","Faz tudo o que foi pedido","Além do nível 3, justifica as escolhas feitas"]),
 crit(r,"clareza","Clareza e organização","O texto é claro e ordenado.","INTELLECTUAL_PRODUCTION",["Não é possível entender o que se afirma","Entende-se com releitura","Cada frase central se entende sem releitura e a ordem das partes é identificável","Além do nível 3, é econômico, sem repetições"]),
 crit(r,"rigor","Rigor e fidelidade","Afirmações e atribuições são sustentadas.","CRITICAL_ANALYSIS",["Há atribuição falsa ou contradição","Há afirmação central sem apoio","Afirmações centrais têm razão ou referência","Além do nível 3, distingue o que é fonte, comentário e juízo próprio"])]})
r="ensaio-f15"
rubs.append({"id":"rub."+r,"title":"Rubrica do ensaio final de síntese (F15)","appliesTo":["ESSAY"],"neutralityChecked":True,"reviewStatus":ST,"criteria":[
 crit(r,k,t,"Critério da rubrica geral de ensaio, com peso 3 para a produção em F15.",dim,d,3 if k=="producao" else 1) for k,t,dim,d in E]})
dump('rubrics.json',{"fileType":"rubrics","rubrics":rubs})
