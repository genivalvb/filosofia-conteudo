#!/bin/sh
# Regenera todas as fontes do pacote (F01, F07, F02, F03, F04, F08, F10 e F14 aprovadas pela banca). O JSON é saída; edite os scripts.
set -e
cd "$(dirname "$0")"
rm -rf /home/user/filosofia-conteudo/fontes/disciplines/F07 /home/user/filosofia-conteudo/fontes/assessments/F07 /home/user/filosofia-conteudo/fontes/disciplines/F02 /home/user/filosofia-conteudo/fontes/assessments/F02 /home/user/filosofia-conteudo/fontes/disciplines/F03 /home/user/filosofia-conteudo/fontes/assessments/F03 /home/user/filosofia-conteudo/fontes/disciplines/F04 /home/user/filosofia-conteudo/fontes/assessments/F04 /home/user/filosofia-conteudo/fontes/disciplines/F08 /home/user/filosofia-conteudo/fontes/assessments/F08 /home/user/filosofia-conteudo/fontes/disciplines/F10 /home/user/filosofia-conteudo/fontes/assessments/F10 /home/user/filosofia-conteudo/fontes/disciplines/F14 /home/user/filosofia-conteudo/fontes/assessments/F14 /home/user/filosofia-conteudo/fontes/disciplines/F09 /home/user/filosofia-conteudo/fontes/assessments/F09
for s in base rubrics bib m01 m02 m03 m04 disc bib_f07 f07_m01 f07_m02 f07_m03 f07_m04 f07_m05 f07_m06 f07_m07 disc_f07 bib_f02 f02_m01 f02_m02 f02_m03 f02_m04 f02_m05 f02_m06 f02_m07 disc_f02 bib_f03 f03_m01 f03_m02 f03_m03 f03_m04 f03_m05 f03_m06 disc_f03 bib_f04 f04_m01 f04_m02 f04_m03 f04_m04 f04_m05 f04_m06 disc_f04 bib_f08 f08_m01 f08_m02 f08_m03 f08_m04 f08_m05 f08_m06 disc_f08 bib_f10 f10_m01 f10_m02 f10_m03 f10_m04 f10_m05 f10_m06 disc_f10 bib_f14 f14_m01 f14_m02 f14_m03 f14_m04 f14_m05 disc_f14 bib_f09 f09_m01 f09_m02 f09_m03 f09_m04 f09_m05 f09_m06 disc_f09; do
  python3 $s.py
done
echo "fontes regeneradas"
