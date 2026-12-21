# Parecer philosophy-reviewer — F01 Introdução à Filosofia (lote 1, rodada 2)

- Data: 2026-12-21. Revisor: philosophy-reviewer (banca independente; não produziu o conteúdo nem as correções). Base: commit 1736d1a deste repositório.
- Limite declarado: só arquivos locais; nenhuma referência promovida a VERIFIED.
- Resumo transcrito da resposta do revisor; tratamento em `F01_R2_TRATAMENTO.md`.

## Veredito

**Disciplina: APROVADO COM RESSALVAS.** Rodada 1: 29 achados resolvidos, 1 resolvido na forma com conferência pendente (R-08), 5 pendências aceitáveis (R-07, R-11/P-11, R-12/P-10, R-13, R-32). Novos: 2 médios, 11 baixos.

| Módulo | Veredito | APPROVED agora |
|---|---|---|
| m01 | APROVADO | Sim (N-07 conferida pelo diff) |
| m02 | APROVADO | Sim (N-03 conferida pelo diff) |
| m03 | APROVADO | Sim (N-09 conferida pelo diff) |
| m04 | APROVADO COM RESSALVAS | u01–u03 sim; u04, task u04.t02 e ref.oruka depois da N-02 (e N-04) |
| rubrics.json | Parcial | rub.interpretacao e rub.ensaio-geral sim; rub.argumento depois da N-01; rub.comparacao depois da N-10 |
| Avaliação final | APROVADO | Sim |

P-10, P-11 e a verificação bibliográfica não bloqueiam o conteúdo didático no `preview`; bloqueiam o `stable`. P-10 citava uma tolerância de 25% que não existe em CURRICULUM §5 (N-06). P-11 é contradição entre CURRICULUM §5 (F01 sem produção escrita) e a linha F01 da matriz §3: decisão do responsável.

## Achados novos

| ID | Sev. | Entidade | Problema | Correção sugerida |
|---|---|---|---|---|
| N-01 | Média | crit.argumento.ligacao, nível 3 | "decorre das premissas" desfavorece argumentos não dedutivos (§7, item 8) | "decorre das premissas ou é apoiada por elas na força pretendida" |
| N-02 | Média | unit.f01.m04.u04; task t02; ref.oruka | Seis correntes atribuídas a *Sage Philosophy* sem conferência; pode ser *Trends in Contemporary African Philosophy* (1990, verificar) | "por volta de 1990"; não exigir achá-las no livro |
| N-03 | Baixa | unit.f01.m02.u03 | Barbour sem obra; tipologia também criticada | Dizer que é criticada; não preencher obra por estimativa |
| N-04 | Baixa | unit.f01.m04.u04; book.tempels | 1945 é tradução francesa do original neerlandês | Ajustar texto e `originalLanguage` |
| N-05 | Baixa | ref.aristoteles, `source` | "fim do capítulo em 983a21" impreciso | Retirar |
| N-06 | Baixa | DECISIONS P-10; tratamento R-12 | Tolerância de 25% inexistente em CURRICULUM §5 | Retirar |
| N-07 | Baixa | unit.f01.m01.u01 | "ela guarda" → "ele guarda" | — |
| N-08 | Baixa | q.f01.m04.u01.006 | Exemplo da matemática | "babilônica, indiana ou chinesa" |
| N-09 | Baixa | q.f01.m03.u02.006 (b) | Redação ambígua | "Se A é a razão de B, B não pode ser a razão de A" |
| N-10 | Baixa | rub.comparacao, nível 4 | Fora do §5.1 | Alinhar |
| N-11 | Baixa | ref.oruka, `locator` | "pp. 1–32" é dado de edição | Retirar |
| N-12 | Baixa | q.f01.m04.u02.001 | A unidade não usa tradução | "Na formulação apresentada na unidade" |
| N-13 | Baixa | task.f01.m04.u01.t01 | §§ 3–5 × §§ 3–4 | Harmonizar |

## Neutralidade (§7)

As 89 questões podem receber `neutralityChecked = true`. Rubricas: rub.interpretacao, rub.comparacao e rub.ensaio-geral sim; rub.argumento só depois da N-01.

## Referências

Nenhuma promovida (revisor sem acesso a fontes externas). Aptas à promoção depois de conferência autoritativa: Platão (5), Aristóteles, Diógenes, Sêneca, Descartes, Russell (2), Midgley (pp. 139–152 a verificar), Analectos, Zhuangzi, Chāndogya, Nyāya, Hadot, Van Norden, Kant (conferir também AA VIII 33–42), Hountondji (título francês do cap. 1). Não promovíveis: Sor Juana, Oruka, Tempels. Na promoção, `checkedBy` deve trazer a fonte autoritativa consultada e quem a consultou.
