# Tratamento do parecer F01 R1 (philosophy-reviewer)

- Data: 2026-12-21. Autor das correções: philosophy-curriculum-designer (mesma autoria do lote). Parecer: `F01_R1_philosophy-reviewer.md`.
- As fontes continuam geradas pelos scripts de `tools/gerador/` (a partir deste commit, os scripts e o JSON gerado andam juntos no mesmo commit).
- Nada foi promovido a `APPROVED` nem marcado `neutralityChecked = true`: isso cabe ao revisor na rodada 2.
- Fontes consultadas na web nesta rodada (2026-12-21): SEP «African Sage Philosophy»; D. Ochieng, *Quest* XXI (datas das correntes de Oruka); sumário de *Sage Philosophy* (cópia digital, Universidade de Hildesheim); sumário de *African Philosophy: Myth and Reality* (2.ª ed., cópia digital, Universidade de Hildesheim); Hountondji, *Radical Philosophy* 35 (1983); verbetes «Bantu Philosophy» e «Placide Tempels» (Wikipedia); *Studia Kantiana* (UFPR), citação WA, AA 08: 35; cópia do texto de Kant com a referência à *Berlinische Monatsschrift* (dez. 1784, pp. 481–494); texto da *Respuesta* na página do curso Spanish 3349 (Columbia University); registro da obra em data.bnf.fr.

## Achados

| ID | Tratamento | Onde |
|---|---|---|
| R-01 | Enunciado reformulado: «qual caso mostra que dizer algo falso **não basta** para mentir?»; distrator (a) trocado por «quem afirma algo verdadeiro sabendo que é verdadeiro»; explicação distingue suficiência de necessidade | q.f01.m02.u02.003 |
| R-02 | Contraste Platão × Aristóteles apresentado como «leitura frequente», com a ressalva de 982b17–18 e a passagem de 983a11–21; referência estendida a 982b11–983a21; tarefa, revisão e pontos esperados ajustados | unit.f01.m01.u01, rp.f01.m01.u01.02/04, task t01, q.006, ref.aristoteles.metafisica.a2 |
| R-03 | Definição de Hountondji com autoria e autodescrição; explicações das questões atualizadas | unit.f01.m04.u04, q.f01.m04.u04.001, q.f01.final.015, rp.f01.m04.u04.02 |
| R-04 | Quatro correntes datadas (trabalho apresentado em 1978, publicado em 1981) e seis no livro de 1990 (hermenêutica e artística ou literária); atividade alinhada | unit.f01.m04.u04, task.f01.m04.u04.t02 |
| R-05 | Datas: pesquisas de Oruka desde meados dos anos 1970 (livro de 1990); crítica de Hountondji em ensaios desde o início dos anos 1970 (livro de 1976). O ano exato do primeiro artigo de Hountondji (1970, segundo o revisor) não foi conferido e não foi escrito | unit.f01.m04.u04, q.f01.m04.u04.002 |
| R-06 | Tempels: missionário franciscano no Congo Belga, título original, capítulos antes em neerlandês, livro dirigido a missionários e administradores europeus e ligado à «missão civilizadora» | unit.f01.m04.u04, rp.f01.m04.u04.01 |
| R-07 | Fonte trocada pelo texto da *Respuesta* (Columbia, frase sobre Aristóteles conferida) e pelo registro da BnF; edição crítica ainda não conferida, a referência segue PARTIAL e não promovível | ref.sorjuana.resposta.integral |
| R-08 | Localizador por parte e capítulo, com títulos, conferido no sumário do livro: Parte I, caps. 1–3, pp. 1–32; Parte II, cap. 7 | ref.oruka.sagacidade.exposicao, task t02 |
| R-09 | Kant: AA VIII, definição em VIII 35 (conferido), e *Berlinische Monatsschrift*, dez. 1784, pp. 481–494; o intervalo completo de páginas na AA não foi conferido e não foi escrito. Hountondji: título do cap. 1 na tradução inglesa («An Alienated Literature», conferido no sumário); título francês do capítulo a conferir | ref.kant.esclarecimento.integral, ref.hountondji.filosofia-africana.cap1 |
| R-10 | Relação filosofia × ciência × religião apresentada como questão disputada, com a classificação de Ian Barbour (conflito, independência, diálogo, integração) e as duas visões da filosofia diante das ciências; objetivo da unidade reescrito | unit.f01.m02.u03 |
| R-11 | Três questões de construção de argumento passam a declarar também INTELLECTUAL_PRODUCTION; duas reconstruções passam a declarar ARGUMENTATION; quatro questões objetivas novas de ARGUMENTATION (m01.u02.007, m02.u02.006, m03.u02.006, m04.u01.006). Relatório por dimensão acrescentado ao `fjcontent` (seção 7). Resultado: K 53,4% · I 32,0% · A 6,7% · AC 6,7% · P 1,1% (alvo 40/25/15/10/10). **Desvio registrado**: com contagem igual por questão, F01 (só objetivas na final, nível 1) não chega ao alvo; a decisão sobre o peso das discursivas e o reforço do banco fica para o passe de banco de questões (ver R-13) e para o responsável | avaliações; `fjcontent` |
| R-12 | Tempos de leitura realistas: Midgley + Sor Juana 110 → 150 min; Kant 70 → 90; Hountondji 80 → 100; Oruka 70 → 100; Chāndogya 70 → 90; Zhuangzi 70 → 80. Total das unidades 46,5 h → 48,8 h (−18,7% sobre 60 h; CURRICULUM §5 não fixa tolerância; a skill de produção pede justificativa acima de 25%; correção da rodada 2, N-06). **Decisão pendente do responsável**: manter 60 h na ementa (a diferença cobre revisão espaçada e releituras não contadas nas atividades) ou reduzir para cerca de 50 h com ADR | atividades |
| R-13 | **Pendência registrada**: variantes (meta 1,5×, ASSESSMENT_FRAMEWORK §8) serão produzidas num passe próprio de banco de questões antes do pacote `stable`, junto com o reforço de dimensões (R-11) | — |
| R-14 | Nível 4 de todos os critérios de rub.interpretacao e rub.argumento passa a exigir um elemento verificável que não está no material da unidade (§5.1) | rubrics.json |
| R-15 | crit.argumento.ligacao, nível 4: «em qualquer vocabulário metodológico», sem a oposição dedutivo × provável | rubrics.json |
| R-16 | Sequência corrigida: saber sacrificar e orar (14b–c); «comércio» como reformulação de Sócrates (14e); retorno ao «caro aos deuses» (15b–c) | unit.f01.m03.u01 |
| R-17 | Absolvição condicionada a deixar de filosofar em 29c–d; exílio e silêncio em 37e–38a | unit.f01.m01.u02 |
| R-18 | «Teeteto»; «ninguém é sábio senão o deus»; relato atribuído a Heraclides Pôntico | unit.f01.m01.u01 |
| R-19 | «complementa» | unit.f01.m03.u03 |
| R-20 | *Seelsorger*: «diretor espiritual» («quem cuida da alma») que tem consciência moral por mim | unit.f01.m02.u03 |
| R-21 | Roteiro mínimo de três passos para escrever um raciocínio, em m01 (antes das tarefas que o pedem), com remissão ao módulo 3 | unit.f01.m01.u02 |
| R-22 | 6.1.4: a modificação é só um nome, apoio da fala; *nāmarūpa* em 6.3; refrão a partir de 6.8.7; «mais tarde» substituído; questão 002 e exemplos ajustados | unit.f01.m04.u03, q.f01.m04.u03.002 |
| R-23 | Citação entre aspas, com «[tradução nossa]» e localizador | unit.f01.m03.u03 (exemplos) |
| R-24 | Exemplo trocado por «mais ciclovias → proibir os carros» | q.f01.m03.u02.004 |
| R-25 | Tempels incluído como leitura complementar primária (PARTIAL; local de publicação a conferir; autor europeu, não conta para diversidade) | bibliography/f01.json, unit.f01.m04.u04 |
| R-26 | Distrator trocado por «ela se baseia em entrevistas com sábios», com explicação | q.f01.final.015 |
| R-27 | Nível 1: tese central ausente, errada ou contradita; nível 2: tese central certa, afirmação secundária sem apoio | crit.interpretacao.fidelidade |
| R-28 | «Na tradução usada na unidade» | q.f01.m04.u02.001 |
| R-29 | Nozick: cap. 3; Hegel: *Lições sobre a história da filosofia*, parte sobre a «filosofia oriental»; a frase sobre críticos de Van Norden virou objeções apresentadas sem atribuição, para o estudante avaliar | m02.u02 exemplos; unit.f01.m04.u01 |
| R-30 | «Ensaio não é exigido em F01; as discursivas curtas das unidades, corrigidas por rubrica, integram as avaliações das unidades» | disc.f01.approvalCriteria |
| R-31 | Competências da disciplina alinhadas à matriz (C01–C05 e C14, secundária); C14 marcada na atividade de argumento escrito de m01.u03. Outras competências que aparecem em atividades e questões ficam como contato inicial | disc.f01, task.f01.m01.u03.t03 |
| R-32 | Registrado para o planejamento dos próximos lotes: D-1 também fora do último módulo nas disciplinas F02–F05 (D-9), autoras em unidades diferentes, Salazar Bondy e Zea (F05) e a tese egípcia (Diop, Obenga) no debate das origens (F02) | — |
| R-33 | Frase sobre *pramāṇa* e *prameya* no Nyāya, com remissão ao módulo 4 | unit.f01.m02.u01 |
| R-34 | Outros sentidos de dialética (Aristóteles; Hegel e Marx) | unit.f01.m02.u02 |
| R-35 | «o veneno que a tradição identifica como cicuta» | unit.f01.m01.u02 |

## Referências: `checkedBy`

Cada referência registra agora o resultado da rodada 1: as 18 listadas como promovíveis indicam «conferidos pelo philosophy-reviewer no parecer F01 R1, só com os arquivos do lote, sem edição nem catálogo»; Kant e Hountondji indicam a correção e a nova conferência pendente; Sor Juana, Oruka e Tempels indicam «ainda não promovível». Todas seguem PARTIAL: a promoção a VERIFIED depende de conferência em fonte autorizada.

## Verificação

- `fjcontent build fontes f01.fjpkg --report f01-cobertura.md`: saída 0; 6 arquivos; 67.284 bytes; SHA-256 `07386ea94eb73bf2d4b51767532d5bf3b78dc00c17f28f96288695ed3d60504b`.
- `schema_check.py`: 6 arquivos, 0 erros.
- Relatório: 13 unidades dentro das faixas; 52 atividades; 89 questões (79 objetivas, 10 discursivas); 48,8 h; D-1 23,1%, D-3 atingida, D-8 11,8%.
