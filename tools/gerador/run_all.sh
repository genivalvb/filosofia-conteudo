#!/bin/sh
# Regenera todas as fontes do pacote (as quinze disciplinas). O JSON é saída; edite os scripts.
set -e
cd "$(dirname "$0")"
rm -rf /home/user/filosofia-conteudo/fontes/disciplines/F07 /home/user/filosofia-conteudo/fontes/assessments/F07 /home/user/filosofia-conteudo/fontes/disciplines/F02 /home/user/filosofia-conteudo/fontes/assessments/F02 /home/user/filosofia-conteudo/fontes/disciplines/F03 /home/user/filosofia-conteudo/fontes/assessments/F03 /home/user/filosofia-conteudo/fontes/disciplines/F04 /home/user/filosofia-conteudo/fontes/assessments/F04 /home/user/filosofia-conteudo/fontes/disciplines/F08 /home/user/filosofia-conteudo/fontes/assessments/F08 /home/user/filosofia-conteudo/fontes/disciplines/F10 /home/user/filosofia-conteudo/fontes/assessments/F10 /home/user/filosofia-conteudo/fontes/disciplines/F14 /home/user/filosofia-conteudo/fontes/assessments/F14 /home/user/filosofia-conteudo/fontes/disciplines/F09 /home/user/filosofia-conteudo/fontes/assessments/F09 /home/user/filosofia-conteudo/fontes/disciplines/F11 /home/user/filosofia-conteudo/fontes/assessments/F11 /home/user/filosofia-conteudo/fontes/disciplines/F05 /home/user/filosofia-conteudo/fontes/assessments/F05 /home/user/filosofia-conteudo/fontes/disciplines/F06 /home/user/filosofia-conteudo/fontes/assessments/F06 /home/user/filosofia-conteudo/fontes/disciplines/F13 /home/user/filosofia-conteudo/fontes/assessments/F13 /home/user/filosofia-conteudo/fontes/disciplines/F12 /home/user/filosofia-conteudo/fontes/assessments/F12 /home/user/filosofia-conteudo/fontes/disciplines/F15 /home/user/filosofia-conteudo/fontes/assessments/F15
for s in base rubrics bib m01 m02 m03 m04 disc bib_f07 f07_m01 f07_m02 f07_m03 f07_m04 f07_m05 f07_m06 f07_m07 disc_f07 bib_f02 f02_m01 f02_m02 f02_m03 f02_m04 f02_m05 f02_m06 f02_m07 disc_f02 bib_f03 f03_m01 f03_m02 f03_m03 f03_m04 f03_m05 f03_m06 disc_f03 bib_f04 f04_m01 f04_m02 f04_m03 f04_m04 f04_m05 f04_m06 disc_f04 bib_f08 f08_m01 f08_m02 f08_m03 f08_m04 f08_m05 f08_m06 disc_f08 bib_f10 f10_m01 f10_m02 f10_m03 f10_m04 f10_m05 f10_m06 disc_f10 bib_f14 f14_m01 f14_m02 f14_m03 f14_m04 f14_m05 disc_f14 bib_f09 f09_m01 f09_m02 f09_m03 f09_m04 f09_m05 f09_m06 disc_f09 bib_f11 f11_m01 f11_m02 f11_m03 f11_m04 f11_m05 f11_m06 disc_f11 bib_f05 f05_m01 f05_m02 f05_m03 f05_m04 f05_m05 f05_m06 disc_f05 bib_f06 f06_m01 f06_m02 f06_m03 f06_m04 f06_m05 disc_f06 bib_f13 f13_m01 f13_m02 f13_m03 f13_m04 f13_m05 f13_m06 disc_f13 bib_f12 f12_m01 f12_m02 f12_m03 f12_m04 f12_m05 f12_m06 disc_f12 bib_f15 f15_m01 f15_m02 f15_m03 f15_m04 f15_m05 disc_f15; do
  python3 $s.py
done
python3 banco.py
python3 banca_p11.py
python3 apply_verification.py
python3 figuras_f01.py
python3 acabamento_f01.py
python3 lotes.py
python3 rio.py
python3 correcoes_301.py
python3 plain.py
echo "fontes regeneradas"
