#!/usr/bin/env bash
# Repite el análisis completo en results/reproduccion/ sin tocar los resultados originales.
set -euo pipefail
cd "$(dirname "$0")/.."
sal=results/reproduccion
mkdir -p "$sal"

mafft --auto --quiet data/secuencias/multifasta_matK_completo.fasta > "$sal/matK_alineado.fasta"

iqtree2 -s "$sal/matK_alineado.fasta" -m MFP -B 1000 -nt 2 -seed 38240 --prefix "$sal/matK_BIC" -redo
iqtree2 -s "$sal/matK_alineado.fasta" -m MFP --merit AIC -B 1000 -nt 2 -seed 258640 --prefix "$sal/matK_AIC" -redo

for m in taller4_binaria taller4_multiestado taller6_binaria; do
  python3 scripts/parsimonia.py "data/morfologia/$m.csv" > "$sal/$m.txt"
done
