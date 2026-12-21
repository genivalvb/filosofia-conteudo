#!/bin/sh
# Regenera todas as fontes do pacote (F01 aprovada + F07 em revisão). O JSON é saída; edite os scripts.
set -e
cd "$(dirname "$0")"
rm -rf /home/user/filosofia-conteudo/fontes/disciplines/F07 /home/user/filosofia-conteudo/fontes/assessments/F07
for s in base rubrics bib m01 m02 m03 m04 disc bib_f07 f07_m01 f07_m02 f07_m03 f07_m04 f07_m05 f07_m06 f07_m07 disc_f07; do
  python3 $s.py
done
echo "fontes regeneradas"
