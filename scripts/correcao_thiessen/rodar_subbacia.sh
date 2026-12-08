set -e
cd "/c/Users/Hanna/work/projects/rain-and-flood-analysis"
python scripts/correcao_thiessen/21_processar_subbacia.py
for c in 1 4; do for m in anual sazonal; do python scripts/correcao_thiessen/22_ajustar_limiares.py --criterio $c --modo $m --procs 4; done; done
python scripts/correcao_thiessen/23_resumo_numeros.py
echo FIM_SUBBACIA
