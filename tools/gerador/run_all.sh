#!/bin/sh
# Regenera todas as fontes do pacote (F01 e F07 aprovadas + F02 em revisão). O JSON é saída; edite os scripts.
set -e
cd "$(dirname "$0")"
rm -rf /home/user/filosofia-conteudo/fontes/disciplines/F07 /home/user/filosofia-conteudo/fontes/assessments/F07 /home/user/filosofia-conteudo/fontes/disciplines/F02 /home/user/filosofia-conteudo/fontes/assessments/F02
for s in base rubrics bib m01 m02 m03 m04 disc bib_f07 f07_m01 f07_m02 f07_m03 f07_m04 f07_m05 f07_m06 f07_m07 disc_f07 bib_f02 f02_m01 f02_m02 f02_m03 f02_m04 f02_m05 f02_m06 f02_m07 disc_f02; do
  python3 $s.py
done
echo "fontes regeneradas"
