# Tratamento do parecer F01 R2

- Data: 2026-12-21. Todos os 13 achados novos aplicados nos scripts de `tools/gerador/` e no JSON gerado.

| ID | Tratamento |
|---|---|
| N-01 | Nível 3 de crit.argumento.ligacao: "decorre das premissas ou é apoiada por elas na força pretendida, sem passos faltando" |
| N-02 | Texto: "por volta de 1990, acrescentou outras duas"; t02 pede as quatro correntes e as duas novas só "se o texto lido as trouxer"; fonte da ref.oruka registra "obra em que aparecem a conferir" |
| N-03 | "a própria classificação também é criticada por simplificar uma história mais complexa"; nenhuma obra de Barbour preenchida |
| N-04 | "publicou *La philosophie bantoue*, em tradução francesa do original neerlandês, cujos capítulos tinham saído antes em revistas" (os capítulos em revistas neerlandesas, *Equatoria* e *Band*, constam do verbete «Bantu Philosophy»); `originalLanguage` = neerlandês (primeira edição em livro em tradução francesa). O nome do tradutor não foi conferido e não foi escrito |
| N-05 | Nota "fim do capítulo" retirada |
| N-06 | DECISIONS P-10 e F01_R1_TRATAMENTO corrigidos |
| N-07 a N-13 | Aplicados como sugerido |

Verificação: `fjcontent build` saída 0, 67.416 bytes, SHA-256 `635dbca6879a31f486a5abfa799f1f18fa4086113a247a4cc84950c7c6fddd22`; `schema_check.py` 0 erros.
