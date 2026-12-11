"""
Gráficos da análise por estação com os dados corrigidos, reaproveitando os scripts de
scripts/charts/v1 sem alterá-los (só entrada/saída são redirecionadas):
  chart_13  limiares I-D agregados (todas as estações)       [requer ajuste agregado]
  chart_14  zonas de alerta API agregadas                    [requer ajuste agregado]
  chart_15  zonas de alerta API por estação
  chart_16  limiares I-D por estação
chart_13/16 usam cópias *_py310.py (o original tem f-string que só roda no Python 3.12).
Uso: python 12_graficos_estacao.py 13|33
"""
import os, sys, pathlib, importlib
import matplotlib; matplotlib.use('Agg')
ROOT = pathlib.Path(__file__).resolve().parents[2]
os.chdir(ROOT)
sys.path.insert(0, str(ROOT / 'scripts/charts/v1'))
sys.path.insert(0, str(ROOT / 'scripts/correcao_thiessen'))
conj = sys.argv[1]
IN = f'data/processed/correcao_thiessen/estacao_{conj}'
OUT = f'results/correcao_thiessen/estacao_{conj}'
os.makedirs(OUT, exist_ok=True)
graficos = [('chart_15_api_alert_zones_per_station', 'api_threshold_parameters_per_station.csv'),
            ('chart_16_py310', 'api_threshold_parameters_per_station.csv'),
            ('chart_13_py310', 'api_threshold_parameters.csv'),
            ('chart_14_api_alert_zones', 'api_threshold_parameters.csv')]
for nome, params in graficos:
    if not os.path.exists(f'{IN}/{params}'):
        print(f'pulando {nome}: falta {params}'); continue
    m = importlib.import_module(nome)
    m.API_ANALYSIS_DIR = IN
    m.EVENTS_PATH = f'{IN}/api_analysis_events.csv'
    m.THRESHOLDS_PATH = f'{IN}/{params}'
    m.OUTPUT_DIR = OUT
    m.main()
