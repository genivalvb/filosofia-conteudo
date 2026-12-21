from f04_common import *
MOD="f04.m06"
u1=unit(MOD,1,"Kant: o projeto crítico",2,
["Explicar o «sono dogmático» e o problema da metafísica.","Distinguir juízos analíticos e sintéticos, a priori e a posteriori.","Entender a virada copernicana."],
r"""
### O problema

**Immanuel Kant** (1724–1804) conta nos *Prolegômenos* que a lembrança de Hume o despertou do **sono dogmático**. A metafísica, ao contrário da matemática e da física, não entrara no caminho seguro de uma ciência.

### Juízos

**Analítico**: o predicado está contido no conceito do sujeito; **sintético**: acrescenta. **A priori**: independente da experiência; **a posteriori**: dela. A questão da *Crítica* é: como são possíveis juízos **sintéticos a priori**?

### A virada

No prefácio da segunda edição (1787), Kant propõe supor que os objetos se regulem pelo nosso conhecimento, como Copérnico inverteu a relação entre observador e astros. Conhecemos das coisas a priori aquilo que nós mesmos pomos nelas.
""",
[("sintetico-priori","Juízo sintético a priori","Amplia o conhecimento sem depender da experiência."),
 ("virada-copernicana","Virada copernicana","Hipótese de que os objetos se regulam pelas formas do nosso conhecer.")],
"- «Todo corpo é extenso» é analítico; «tudo o que acontece tem uma causa» é, para Kant, sintético a priori (B 13).",
["A distinção analítico/sintético é nítida?","O que se perde com a virada?"],
["ref.kant.crp.prefacio-b","ref.kant.prolegomenos.prefacio"],["ref.hume.investigacao.7"],None,
[("Que autor despertou Kant do sono dogmático?","Hume."),("Qual é a pergunta central da Crítica?","Como são possíveis juízos sintéticos a priori.")],
"Leia o prefácio B e o prefácio e os §§ 1 a 5 dos Prolegômenos.",
("CONCEPT_STUDY","Classificar juízos","- Classifique oito juízos nas duas distinções e justifique os difíceis.",["c04","c09"]),
[S("Um juízo sintético:",["acrescenta ao conceito do sujeito algo que ele não contém","apenas explicita o conceito","é sempre a posteriori","é sempre falso"],"Introdução à CRP.","c04","KNOWLEDGE"),
 S("A analogia com Copérnico indica que:",["os objetos, enquanto conhecidos, se regulam pelas formas do conhecer","a Terra é o centro","a ciência dispensa o sujeito","a metafísica é impossível em todo sentido"],"Prefácio B.","c03"),
 V("Para Kant, todo juízo a priori é analítico.",False,"Há sintéticos a priori.","c09"),
 S("O problema da metafísica, segundo o prefácio, é que ela:",["não encontrou o caminho seguro de uma ciência","é idêntica à física","não tem perguntas","depende da astronomia"],"Prefácio B.","c01"),
 D("TEXT_INTERPRETATION","Interprete a proposta do prefácio B (B XVI–XVIII): o que se supõe, por analogia com quem, e o que isso muda sobre o que podemos conhecer a priori.",["Expõe a hipótese sobre objetos e conhecimento.","Explica a analogia com Copérnico e seu limite.","Liga a hipótese aos juízos sintéticos a priori.","Distingue texto e interpretação."],"rub.interpretacao",["c03","c09"])])
u2=unit(MOD,2,"Kant: espaço, tempo e fenômeno",2,
["Explicar a estética transcendental.","Distinguir fenômeno e coisa em si.","Avaliar leituras da distinção."],
r"""
### Intuição

Espaço e tempo não são coisas nem relações entre coisas em si: são **formas da intuição sensível**. Por isso a geometria e a aritmética valem a priori para tudo o que nos pode aparecer.

### Fenômeno e coisa em si

Conhecemos **fenômenos**, as coisas como aparecem sob nossas formas; das **coisas em si**, podemos pensar, não conhecer. Kant chama sua posição de idealismo transcendental, unido a um realismo empírico.

### Duas leituras

Para a leitura dos «dois mundos», há dois conjuntos de objetos; para a dos «dois aspectos», um só conjunto considerado de dois modos. A controvérsia é viva.
""",
[("formas-intuicao","Formas da intuição","Espaço e tempo como condições da sensibilidade."),
 ("fenomeno-coisa","Fenômeno e coisa em si","O que aparece sob nossas formas e o que se pensa à parte delas.")],
"- Óculos de lentes coloridas são uma imagem comum e imperfeita: as formas de Kant não são um filtro que se possa retirar.",
["Podemos pensar o que não podemos conhecer?","Qual leitura faz mais sentido do texto?"],
["ref.kant.crp.estetica"],["ref.berkeley.principios.1-33"],None,
[("O que são espaço e tempo?","Formas da intuição sensível."),("Conhecemos coisas em si?","Não; apenas fenômenos.")],
"Leia a Introdução e a Estética transcendental.",
("DEBATE","Debater Kant e Berkeley","- Kant recusa que seu idealismo seja o de Berkeley. Defenda e conteste a recusa.",["c13","c07"]),
[S("Espaço e tempo, na Estética, são:",["formas da intuição sensível","propriedades das coisas em si","conceitos empíricos tirados da experiência","substâncias infinitas"],"B 37–53.","c04"),
 S("«Coisa em si» designa:",["o que se pensa à parte das condições da sensibilidade e não se conhece","o fenômeno visto com atenção","um átomo material","uma ideia de Berkeley"],"Distinção central.","c04"),
 V("A leitura dos «dois aspectos» é a única aceita.",False,"Há controvérsia.","c13","CRITICAL_ANALYSIS"),
 S("A matemática vale a priori para a experiência porque:",["trata das formas sob as quais tudo nos aparece","foi abstraída de muitos objetos","é convenção arbitrária","vem da coisa em si"],"Estética.","c05","ARGUMENTATION")],mins=(240,75))
u3=unit(MOD,3,"Kant: a causalidade em resposta a Hume",2,
["Situar a segunda analogia.","Reconstruir o argumento da ordem objetiva.","Comparar com Hume."],
r"""
### O problema

Para Hume, a necessidade causal é sentimento da mente. Kant quer mostrar que a causalidade é condição da própria experiência de uma sucessão **objetiva**.

### O argumento

Ao ver uma casa, a ordem das minhas percepções é arbitrária: posso começar pelo telhado ou pelo chão. Ao ver um barco que desce o rio, não: a ordem é necessária. Distinguir uma sucessão dos objetos de uma sucessão só das percepções exige pensar o evento como determinado por uma **regra**: a causalidade (B 232–256).

### Alcance

O princípio vale para a experiência possível, não para coisas em si. Se isso responde a Hume ou assume o que ele questiona é debatido.
""",
[("analogia-segunda","Segunda analogia","Toda mudança acontece segundo a lei da conexão de causa e efeito."),
 ("ordem-objetiva","Ordem objetiva","Sucessão que não depende da ordem arbitrária das percepções.")],
"- A casa e o barco: o exemplo é de Kant.",
["O argumento prova causas particulares ou só o princípio?","Hume aceitaria a premissa de que há experiência objetiva?"],
["ref.kant.crp.analogia"],["ref.hume.investigacao.7"],None,
[("Que exemplos usa Kant?","A casa e o barco que desce o rio."),("O que a causalidade torna possível?","A experiência de uma sucessão objetiva.")],
"Leia a segunda analogia.",
("LOGIC_EXERCISE","Reconstruir a segunda analogia","- Forma padrão; indique a premissa que Hume contestaria.",["c05","c09"]),
[S("No exemplo do barco, a ordem das percepções:",["é necessária, não posso invertê-la","é arbitrária como na casa","não existe","depende da minha vontade"],"B 237–238.","c03"),
 S("Segundo o argumento, a causalidade é:",["condição de distinguir sucessão objetiva de sucessão subjetiva","um hábito adquirido","uma inferência da observação repetida","uma propriedade das coisas em si"],"Segunda analogia.","c05","ARGUMENTATION"),
 V("Para Kant, o princípio causal vale para os objetos da experiência possível.",True,"Alcance da segunda analogia.","c04"),
 S("Uma objeção é que o argumento:",["pressupõe a experiência objetiva que um cético poderia questionar","não menciona percepções","nega a sucessão temporal","é apenas indutivo"],"Crítica discutida.","c13","CRITICAL_ANALYSIS"),
 D("AUTHOR_COMPARISON","Compare Hume e Kant sobre a causalidade: o problema, a resposta de cada um e o que a resposta de Kant pressupõe.",
   ["Expõe Hume.","Expõe Kant com o exemplo.","Compara sob critério.","Discute o pressuposto."],"rub.comparacao",["c07","c09"])])
u4=unit(MOD,4,"Kant: as antinomias e os limites da razão",2,
["Explicar o que é uma antinomia.","Apresentar a primeira e a terceira antinomias.","Entender a solução crítica."],
r"""
### A razão contra si

Quando a razão busca o incondicionado, cai em **antinomias**: teses opostas com provas aparentemente boas. A primeira: o mundo tem começo no tempo e limite no espaço, ou é infinito. A terceira: há, além da causalidade natural, uma causalidade por liberdade, ou tudo ocorre segundo leis naturais.

### Solução

A distinção entre fenômeno e coisa em si desfaz o conflito: nas primeiras antinomias (matemáticas), tese e antítese são falsas; nas últimas (dinâmicas), ambas podem ser verdadeiras, em sentidos diferentes. Abre-se espaço para pensar a liberdade, sem conhecê-la: tema da moral (F10).
""",
[("antinomia","Antinomia","Conflito entre teses opostas, cada uma com prova aparente."),
 ("incondicionado","Incondicionado","Totalidade das condições que a razão busca.")],
"- «O mundo começou» e «o mundo sempre existiu» parecem esgotar as opções: a crítica nega que o mundo como totalidade seja um objeto dado.",
["Uma disputa sem solução empírica é sem sentido?","A solução salva a liberdade ou só a adia?"],
["ref.kant.crp.antinomias"],["ref.maimonides.guia.2-13","ref.ghazali.tahafut.1"],None,
[("O que é antinomia?","Conflito de teses com provas aparentes."),("Como resolve a terceira?","Liberdade e natureza podem valer em sentidos diferentes.")],
"Leia a primeira e a terceira antinomias (o intervalo B 454–479 traz também a segunda), a explicação da solução (B 525–535) e a solução da terceira (B 560–586).",
("COMPARISON","Comparar com o debate medieval","- Compare a primeira antinomia com o debate sobre a eternidade do mundo (F03).",["c07","c10"]),
[S("Na solução kantiana, nas antinomias matemáticas:",["tese e antítese são falsas","ambas são verdadeiras","só a tese é verdadeira","só a antítese é verdadeira"],"Solução das antinomias.","c04"),
 S("A terceira antinomia opõe:",["liberdade e causalidade natural como única","espaço e tempo","Deus e matéria","fenômeno e sensação"],"B 472–479.","c08","KNOWLEDGE"),
 V("A solução da terceira antinomia permite pensar a liberdade sem que se possa conhecê-la teoricamente.",True,"Solução crítica.","c09","CRITICAL_ANALYSIS"),
 S("A origem da antinomia é a razão tomar:",["o mundo como totalidade dada","a sensação como único juiz","a matemática como arbitrária","a linguagem como fenômeno"],"Diagnóstico crítico.","c06","CRITICAL_ANALYSIS")])
module(6,"Kant e a filosofia crítica","O projeto crítico, a Estética, a segunda analogia e as antinomias.",[u1,u2,u3,u4])
