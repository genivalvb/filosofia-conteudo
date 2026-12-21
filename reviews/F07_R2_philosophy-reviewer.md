# Parecer philosophy-reviewer — F07 Lógica e Argumentação (lote 2, rodada 2, conferência)

- Data: 2026-12-21. Revisor: philosophy-reviewer (banca independente; não produziu o conteúdo). Lote: commit 48f87b1.
- Limites declarados: só arquivos locais, sem edições, catálogos nem rede; não executou o validador (usou F07_R2_cobertura.md).
- Resumo transcrito da resposta do revisor; tratamento em `F07_R2_TRATAMENTO.md`.

## Veredito

**APROVADO COM RESSALVAS**, sem achado bloqueante nem alto. Dos 37 achados da R1: 32 RESOLVIDOS e 5 PARCIAIS aceitos (R-12, R-13, R-16, R-17, R-35). Achados novos: 3 médios (N-01 a N-03) e 11 baixos (N-04 a N-14). Módulos: m01, m03 e m06 com ressalvas (N-03, N-01, N-02); m02, m04, m05, m07 e final APROVADOS.

## Achados novos

| ID | Entidade | Sev. | Problema | Correção |
|---|---|---|---|---|
| N-01 | unit.f07.m03.u05 (∀I); rp.f07.m03.u05.03 | Média | Falta a condição de c não ocorrer em ∀x A(x). | Acrescentar «nem em ∀x A(x)». |
| N-02 | unit.f07.m06.u05; q.f07.m06.u05.004 | Média | Na leitura de re, a inferência vale; gabarito contestável; «matar» não é verbo de atitude. | Fixar a leitura de dicto, explicar de re/de dicto, «embora por outro motivo». |
| N-03 | q.f07.m01.u04.004 | Média | Gabarito marca a subconclusão como PREMISSA. | Papel SUBCONCLUSAO (se o player suportar) ou reescrever como SINGLE_CHOICE. |
| N-04 | m03.u05 (reflexão 1) | Baixa | Indecidibilidade pressuposta sem ser ensinada. | Frase sobre Church e Turing (1936) e o fragmento monádico. |
| N-05 | m03.u05 | Baixa | Domínio não vazio não dito; exemplo «Erro de ∀I» descreve uso legítimo. | Acrescentar; renomear. |
| N-06 | q.f07.m03.u05.004 | Baixa | Distrator «variável livre» é certo em outros sistemas. | «No sistema do manual» ou trocar. |
| N-07 | q.f07.m03.u05.005 | Baixa | Explicação seca. | Explicar com o exemplo da mãe. |
| N-08 | m01.u04 | Baixa | «Derruba o argumento» só sem outro apoio; origem da técnica sem referência. | «derruba esse apoio»; manter formulação genérica. |
| N-09 | m02.u04 | Baixa | «Prova direta» impreciso para o intuicionismo. | «prova construtiva». |
| N-10 | m02.u01 | Baixa | Disjunção estoica exclusiva; Diógenes relato tardio. | Duas orações. |
| N-11 | m07.u01 | Baixa | Ignora o sistema de primeira ordem do m03.u05. | Mencionar. |
| N-12 | q.f07.final.022 | Baixa | Integração Leibniz × Barcan só aparente. | Fazer depender do contraste (opcional). |
| N-13 | q.f07.m07.u03.005 | Baixa | Dimensão CRITICAL_ANALYSIS inadequada. | KNOWLEDGE e INTERPRETATION. |
| N-14 | DECISIONS P-12 | Baixa | Remissão pode se perder na produção de F02, F03, F08. | Registrar a obrigação. |

## Neutralidade e referências

- As 167 questões passam no §7; 165 podem receber neutralityChecked agora, e m01.u04.004 e m06.u05.004 junto com N-03 e N-02. Rubricas continuam aprovadas.
- Referências aptas como PARTIAL com localizador canônico: todas, exceto ref.mozi.canones.sel e ref.gangesa.joia.vyapti, que não impedem APPROVED em preview mas precisam de conferência em edição antes do `stable` (ou rebaixamento a complementares, com o verbete da SEP como obrigatória). ref.mozi.xiaoqu aceitável (Mozi, cap. 45).

## Condição para APPROVED

Corrigir N-01, N-02 e N-03; com as redações propostas, basta conferência pontual dessas três entidades. N-04 a N-14 podem ser aplicados sem nova rodada. Antes do `stable`: R-12, R-13, P-11 e P-12/N-14.
