# filosofia-conteudo — fontes do currículo (WBS 5)

Fontes JSON do conteúdo acadêmico do app *Filosofia — Jornada do Pensamento* (BL §15; ADR-005; CONTENT_ARCHITECTURE §3). O app só recebe o pacote `.fjpkg` gerado daqui.

- `fontes/`: layout de autoria aceito pela ferramenta `fjcontent` (ADR-040, no repositório do app).
- `fontes/curation.json`: anotações para o relatório de cobertura (não entra no pacote).
- `reviews/`: pareceres do revisor independente, por lote.
- `tools/gerador/`: scripts usados na primeira redação do lote F01; a fonte de verdade passa a ser o JSON em `fontes/`.

Gerar e validar (a partir do repositório do app):

```
tools/content-cli/build/install/fjcontent/bin/fjcontent build <este-repo>/fontes saida.fjpkg --report cobertura.md
python3 -I tools/content-cli/schema_check.py docs/schemas/content-package.schema.json saida.fjpkg
```
