# Parecer philosophy-reviewer — F02 Filosofia Antiga (lote 3, rodada 1)

- Data: 2026-12-21. Revisor: philosophy-reviewer (banca independente; não produziu o conteúdo). Lote: commit 5257be7 deste repositório.
- Limite declarado pelo revisor: consultou apenas os arquivos locais, sem edições, catálogos nem rede; o que não pôde sustentar ficou marcado "verificar". Nenhum arquivo foi alterado.
- Texto transcrito da resposta do revisor; a tabela de tratamento está em `F02_R1_TRATAMENTO.md`.

## Veredito

**APROVADO COM RESSALVAS** (disciplina e os sete módulos). Nenhum achado bloqueante nem alto; 9 médios e 16 baixos. Nada inventado na bibliografia, nenhuma alegação de equivalência a diploma, nenhuma questão, gabarito ou rubrica que premie adesão a posição religiosa, política ou filosófica. Localizadores conferidos de memória corretos, salvo R-13, R-15 e R-20. Nenhuma entidade deve ir para `APPROVED` nem receber `neutralityChecked = true` antes de corrigir R-01 (erro de conteúdo), R-02, R-03, R-04 e R-09 (rigor e diversidade) e os ajustes de neutralidade de R-18. R-05 a R-08 podem ser resolvidos por correção ou por registro em DECISIONS.

| Módulo | Veredito | Principais ressalvas |
|---|---|---|
| m01 Pré-socráticos | APROVADO COM RESSALVAS | R-11, R-18, R-20, R-24 |
| m02 Sofistas e Sócrates | APROVADO COM RESSALVAS | R-01, R-07 |
| m03 China | APROVADO COM RESSALVAS | R-03, R-04, R-12, R-19, R-25 |
| m04 Índia | APROVADO COM RESSALVAS | R-02, R-03, R-04, R-09, R-10, R-16 |
| m05 Platão | APROVADO COM RESSALVAS | R-13, R-17 |
| m06 Aristóteles | APROVADO COM RESSALVAS | R-22, R-23 |
| m07 Helenísticos e Plotino | APROVADO COM RESSALVAS | R-14, R-15, R-23 |
| Disciplina | APROVADO COM RESSALVAS | R-05, R-06, R-07, R-08, R-22 |

## Achados

| ID | Entidade(s) | Sev. | Problema | Correção sugerida |
|---|---|---|---|---|
| F02-R-01 | unit.f02.m02.u02 (exemplos, 2º item) | Média | Inverte o *Laques* 193c: quem mergulha sabendo nadar é mais sensato e parece menos corajoso; o exemplo contradiz a teoria e o ponto esperado de q.f02.m02.u02.005. | Reescrever conforme 193c. |
| F02-R-02 | mod.f02.m04; asmt.f02.m04.*; asmt.f02.final | Média | Rigor do m04 abaixo dos demais: 11,4 h; m04.u03 com 135 min; uma só discursiva; a final não cobre Upaniṣads, Dhammapada nem Therīgāthā (CURRICULUM §6). | Discursiva de interpretação em m04.u01 ou u03; ampliação (debate budista e bramânico sobre o eu, jainismo ou Cārvāka, fonte a verificar); 1–2 questões na final. |
| F02-R-03 | unit.f02.m03.u01–u03 (ref.vannorden.retomar.integral); mod.f02.m04 | Média | Secundária do m03 é um manifesto metafilosófico; m04 sem secundária. | Incluir secundárias reconhecidas como COMPLEMENTARY, com dados a conferir (candidatas a verificar: Van Norden 2011; Graham 1989; Siderits 2007; Olivelle 1998; Larson 1969). |
| F02-R-04 | unit.f02.m03.u01, unit.f02.m04.u01, unit.f02.m04.u04, ementa | Média | Falta dizer onde a periodização europeia não se aplica bem (Sāṃkhyakārikā séc. IV–V d.C.; fixação escrita do cânone páli). | Parágrafo de periodização em m03.u01 e m04.u01; frase em m04.u04. |
| F02-R-05 | discipline.json × unidades | Média | 127,9 h × 150 h (−14,7%); módulos não europeus entre os mais curtos. | Aplicar a diferença em R-02, R-03, R-24 ou registrar ADR. |
| F02-R-06 | asmt.f02.m03.u03 e asmt.f02.m06.u06; relatório §7 | Média | Produção intelectual em 0,4% × 10%: artefato da métrica (ensaio vale 1 questão). | Registrar em DECISIONS ou ponderar no relatório (já em F07-R-31). |
| F02-R-07 | q.f02.m01.u01.003, q.f02.m01.u04.004, q.f02.m02.u01.005, q.f02.m02.u02.001, q.f02.m06.u01.004, q.f02.m06.u02.002, q.f02.m06.u06.004, q.f02.m07.u04.001, q.f02.final.006, entre outras | Média | Distratores implausíveis reduzem o poder discriminante. | Distratores de doutrinas vizinhas ou leituras rivais. |
| F02-R-08 | todos os bancos | Média | Sem variantes de 1,5× (mesma pendência de F07-R-16). | Acrescentar ou registrar. |
| F02-R-09 | curation.json; D-8 | Média | D-8 em 10,2% depende das Therīgāthā (atribuição debatida); falta nota de periodização exigida em CURRICULUM §6. Correto não contar Maitreyī, Gārgī, Diotima. | Registrar regra de contagem e nota de periodização em DECISIONS; avaliar mais poemas das Therīgāthā (Subhā, Sumedhā; verificar). |
| F02-R-10 | unit.f02.m04.u04; q.f02.m04.u04.005 | Baixa | O exemplo do gergelim parece vir dos comentários, não da kārikā (verificar). | Marcar como exemplo da tradição comentarial. |
| F02-R-11 | unit.f02.m01.u02 | Baixa | "Deus único" de Xenófanes como fato; B23–B26 fora das leituras. | Marcar como debatido; acrescentar B23–B26 (verificar). |
| F02-R-12 | unit.f02.m03.u04 | Baixa | Cap. 37 citado pela versão recebida; Mawangdui e Guodian parecem diferir (verificar). | Uma frase sobre a variação textual. |
| F02-R-13 | unit.f02.m05.u04 | Baixa | "Letras maiores" nasce em II 368c–369a. | Corrigir o localizador. |
| F02-R-14 | unit.f02.m07.u02; task.f02.m07.u02.t02 | Baixa | Reavaliação da lógica estoica é do séc. XX (séc. XIX hostil, Prantl); a nota do "ou" exclusivo está junto do 5.º indemonstrável, válido também com o inclusivo. | "Século XX"; mover a nota para o 4.º. |
| F02-R-15 | unit.f02.m07.u01; concept.f02.ataraxia | Baixa | § 131 usa fórmulas verbais; *ataraxía* em 128; *aponía* em outro lugar (136; verificar). | Ajustar localizadores. |
| F02-R-16 | unit.f02.m04.u02; unit.f02.m04.u01; curation.json | Baixa | Datas do Buda sem a cronologia curta; "escrito por homens" é suposição. | "Cronologias longa e curta"; "texto anônimo transmitido por linhagens bramânicas". |
| F02-R-17 | q.f02.m05.u06.005; unit.f02.m05.u06 | Baixa | "Enumerar por acaso" simplifica 207d–208b (Teeteto/Teodoro). | Usar o exemplo do texto. |
| F02-R-18 | q.f02.m04.u01.005; q.f02.final.002; q.f02.m01.u02.005 (3º ponto) | Baixa | Interpretações como gabarito fechado (checklist §7, item 6). | "Segundo a leitura apresentada na unidade..."; ponto esperado aberto. |
| F02-R-19 | q.f02.m03.u05.004; asmt.f02.m03.u05 | Baixa | 4º ponto esperado sem critério em rub.comparacao; só 3 objetivas. | Ligar ou retirar o ponto; acrescentar uma objetiva. |
| F02-R-20 | ref.therigatha.sel; ref.dk.pluralistas; ref.dk.parmenides-zenao; ref.krs.presocraticos; ref.hadot.filosofia-antiga.integral (task.f02.m05.u05.t04); ref.platao.teeteto.201-210; ref.confucio.analectos.f02 | Baixa | Localizadores: Therīgāthā sem numeração; "DK 67 e 68 B9, B125" ambíguo; "DK 29" genérico; KRS e Hadot sem capítulo; Teeteto até 210b mas tarefas usam 210d; 12.2 falta nos Analectos. | Corrigir (números a conferir). |
| F02-R-21 | book.hanfeizi; ref.samkhyakarika.1-21 | Baixa | "Han Fei" sem "e escola"; número de estrofes da kārikā varia (verificar). | Ajustar autoria e nota. |
| F02-R-22 | asmt.f02.final | Baixa | Cobertura incompleta; .014 e .015 quase cópias; .007 com terminologia divergente. | Ampliar, reformular, unificar. |
| F02-R-23 | asmt.f02.m06.u04, asmt.f02.m07.u01, asmt.f02.m07.u03; CURRICULUM §8 | Baixa | Avaliações além da matriz não registradas; ensaio "Sobre a justiça" (F02 ou F11) não está em F02. | Registrar em DECISIONS; declarar que fica em F11. |
| F02-R-24 | mod.f02.m01; mod.f02.m07; unit.f02.m06.u01 | Baixa | Sem pitagóricos, sem fonte latina, ceticismo acadêmico só citado, Antifonte sem apresentação. | Candidatos para as horas de R-05 (não exigência da ementa). |
| F02-R-25 | unit.f02.m03.u01; q.f02.m03.u03.001 | Baixa | "Confúcio criticaria" (juízo atual); enunciado negativo sem destaque. | "(aplicação nossa)"; destacar o "não". |

## Pontos de atenção

- Neutralidade: temas sensíveis (morte, alma, deus de Aristóteles, budismo, escravidão) tratados com cuidado; 180 de 187 questões aprovadas no mérito; ajustes em R-18 e R-25; R-10 e R-17 avaliadas após correção.
- Gabaritos: todos os objetivos conferidos e corretos; ressalvas em R-10, R-17, R-18; discursivas coerentes com as rubricas, salvo R-19.
- Diversidade: D-9 atendida; China com rigor comparável ao da Grécia; Índia abaixo (R-02 a R-04); comparações entre tradições em m05–m07 evitam o padrão de apêndice.
- P-12 (lógica estoica): **atendida** em unit.f02.m07.u02. Melhorias opcionais: Sexto, HP II 156–158; debate Fílon × Diodoro sobre o condicional (a verificar); R-14.
- Níveis e sequência adequados; profundidade de graduação.

## Pontos fortes

Leitura direta das fontes com localizador canônico; distinção entre fragmento e testemunho, texto e comentário, atribuição e autoria; controvérsias marcadas; tratamento exemplar de Política I; tarefas de caridade intelectual; bibliografia sem invenções.

## Referências promovíveis (após conferência em fonte autorizada)

Todas as de Platão e Aristóteles; DK milésios, Xenófanes e Heráclito, sofistas; Analectos.f02 (com 12.2), Mengzi, Xunzi, Mozi 14–16, Daodejing, Zhuangzi 1–2, Han Feizi; BU 2.4/3.6/3.8, SN 56.11, SN 22.59, Dhammapada 1–20, Sāṃkhyakārikā 1–21; Meneceu, Manual 1/5/8, HP I, DL VII 39–41, Enéadas I.6 e V.1. Depois de ajuste (R-20): therigatha.sel, dk.pluralistas, dk.parmenides-zenao, krs.presocraticos, platao.teeteto.201-210.

## O que o revisor não pôde verificar

Numeração das Therīgāthā; fonte comentarial do gergelim; cap. 37 em Guodian e Mawangdui; *aponía* em DL X 136; datas de Łukasiewicz e Mates; cronologia do Buda e fixação do cânone páli; número de estrofes da kārikā; tradução portuguesa de KRS; subdivisões de linha de Bekker e Stephanus; dados das secundárias sugeridas; qualquer edição ou tradução.
