set -e
cd "/c/Users/Hanna/work/projects/rain-and-flood-analysis"
python scripts/correcao_thiessen/10_eventos_estacao.py ~/work/data/meteorologia/processed/thiessen_analysis/thiessen_polygons_rio.gpkg data/processed/correcao_thiessen/estacao_validacao_gpkg_antigo/api_analysis_events.csv
python scripts/correcao_thiessen/10_eventos_estacao.py data/processed/correcao_thiessen/thiessen_polygons_rio_corrigido.gpkg data/processed/correcao_thiessen/estacao_13/api_analysis_events.csv
python scripts/correcao_thiessen/10_eventos_estacao.py data/processed/correcao_thiessen/thiessen_polygons_rio_corrigido.gpkg data/processed/correcao_thiessen/estacao_33/api_analysis_events.csv --todas
API_DIR=data/processed/correcao_thiessen/estacao_13 python scripts/correcao_thiessen/11_ajustar_limiares_estacao.py > data/processed/correcao_thiessen/estacao_13/log_ajuste.txt 2>&1
API_DIR=data/processed/correcao_thiessen/estacao_33 python scripts/correcao_thiessen/11_ajustar_limiares_estacao.py > data/processed/correcao_thiessen/estacao_33/log_ajuste.txt 2>&1
echo FIM_ESTACAO
