"""
Figura I-D por estação em português (mesmo formato da Figura 12 da dissertação,
Figura_12_dispersao_ID_estacao_24.png), com os dados corrigidos do Thiessen.
Usa chart_16 (cópia py310) + traducao_pt, como gerar_figuras_artigo_pt.py.
O ajuste por estação só usa os eventos da própria estação, então estacao_13 e
estacao_33 dão o mesmo resultado para as 13 estações comuns; aqui usa-se estacao_33.
Saída: results/correcao_thiessen/figuras_ID_estacao_pt/
"""
import os, sys, pathlib, unicodedata
import matplotlib; matplotlib.use('Agg')
import pandas as pd
ROOT = pathlib.Path(__file__).resolve().parents[2]
os.chdir(ROOT)
for p in ['scripts/charts/v1', 'scripts/charts/v1_pt', 'scripts/correcao_thiessen']:
    sys.path.insert(0, str(ROOT / p))
import chart_16_py310 as c16
import traducao_pt

IN = 'data/processed/correcao_thiessen/estacao_33'
c16.EVENTS_PATH = f'{IN}/api_analysis_events.csv'
c16.THRESHOLDS_PATH = f'{IN}/api_threshold_parameters_per_station.csv'
OUT = 'results/correcao_thiessen/figuras_ID_estacao_pt'

eventos, limiares = c16.load_data()
nomes = pd.read_csv('data/processed/correcao_thiessen/mapa_ids_thiessen.csv').set_index('id_estacao')['estacao']
com_limiar = sorted(limiares.dropna(subset=['upper_tol'])['id_estacao'].unique())

def slug(s):
    return unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower().replace(' ', '_')

def construtor(est):
    return lambda: c16.create_id_threshold_chart_for_station(
        est, eventos[eventos['id_estacao'] == est], limiares[limiares['id_estacao'] == est])

figs = [(construtor(e), None, f'Figura_12_dispersao_ID_estacao_{e:02d}_{slug(nomes[e])}.png', 300) for e in com_limiar]
traducao_pt.gerar(figs, OUT)
print(f'{len(figs)} figuras em {OUT}; estações sem limiar (EA insuficiente): '
      f'{sorted(set(nomes.index) - set(com_limiar))}')
