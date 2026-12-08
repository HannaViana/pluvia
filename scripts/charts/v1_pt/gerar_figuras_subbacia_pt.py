"""
Gera em português as figuras do capítulo de sub-bacia da dissertação
(Figuras 18 a 22, exemplo: Micro bacia do Centro, shi_cd = 50).

Mesma abordagem de gerar_figuras_artigo_pt.py: as figuras são montadas pelas
funções originais de scripts/charts/v1 (chart_19 a chart_23, sem alteração) e
só depois os textos são traduzidos. O título geral (suptitle) é removido; a
legenda da figura no texto identifica a sub-bacia.

As Tabelas 3 e 4 já são renderizadas em português pelos scripts table_03 e
table_04 e são apenas copiadas.

Uso (a partir da raiz do repositório):
    python scripts/charts/v1_pt/gerar_figuras_subbacia_pt.py            # gera em PT
    python scripts/charts/v1_pt/gerar_figuras_subbacia_pt.py --validar  # confere contra results/charts/v1
"""

import os
import shutil
import sys

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'v1'))
sys.path.insert(0, AQUI)

import chart_19_api_alert_zones_per_subbacia_v2 as c19
import chart_20_api_id_thresholds_per_subbacia_v2 as c20
import chart_21_seasonal_thresholds as c21
import chart_22_seasonal_id_thresholds_per_subbacia as c22
import chart_23_seasonal_alert_zones_per_subbacia as c23
import traducao_pt

DIR_REFERENCIA = 'results/charts/v1'
DIR_SAIDA = 'results/charts/v1_pt/capitulo_subbacia'
SUBBACIA = 50  # Micro bacia do Centro

TABELAS = [
    ('table_03_top_subbacias.png', 'Tabela_03_subbacias_melhor_desempenho.png'),
    ('table_04_seasonal_performance.png', 'Tabela_04_desempenho_sazonal.png'),
]


def _nome(params):
    return params['shi_nm'].iloc[0] if 'shi_nm' in params.columns and not params.empty else ''


def fig_18():
    eventos, limiares, composto = c19.load_data()
    params = limiares[limiares['shi_cd'] == SUBBACIA]
    return c19.create_alert_zone_chart_for_subbacia(
        SUBBACIA, _nome(params),
        eventos[eventos['shi_cd'] == SUBBACIA].copy(), params,
        composto[composto['shi_cd'] == SUBBACIA].copy())


def fig_19():
    eventos, limiares = c20.load_data()
    params = limiares[limiares['shi_cd'] == SUBBACIA]
    return c20.create_id_threshold_chart_for_subbacia(
        SUBBACIA, _nome(params), eventos[eventos['shi_cd'] == SUBBACIA], params)


def fig_20():
    # Reproduz c21.main() sem salvar
    c21.setup_plot_style()
    validos, anual = c21.load_data()
    fig, axes = plt.subplots(1, 3, figsize=(20, 7))
    c21.panel_a_metrics(axes[0], validos, anual)
    c21.panel_b_thresholds(axes[1], validos, anual)
    c21.panel_c_k_distribution(axes[2], validos)
    fig.suptitle(f'Seasonal API Rainfall Thresholds — {c21.STUDY_LOCATION}, {c21.STUDY_PERIOD}',
                 fontsize=c21.FONT_SIZES['title'], fontweight='bold', y=1.01)
    plt.tight_layout()
    return fig


def fig_21():
    params_sazonais, eventos = c22.load_data()
    params = params_sazonais[params_sazonais['shi_cd'] == SUBBACIA]
    return c22.create_chart_for_subbacia(
        SUBBACIA, _nome(params), eventos[eventos['shi_cd'] == SUBBACIA], params)


def fig_22():
    params_sazonais, eventos, composto = c23.load_data()
    params = params_sazonais[params_sazonais['shi_cd'] == SUBBACIA]
    return c23.create_chart_for_subbacia(
        SUBBACIA, _nome(params), eventos[eventos['shi_cd'] == SUBBACIA].copy(), params,
        composto[composto['shi_cd'] == SUBBACIA].copy())


# (construtor, referência em results/charts/v1, nome de saída em PT, dpi do script original)
FIGURAS = [
    (fig_18, 'chart_19_api_alert_zones_per_subbacia_v2/subbacia_050.png',
     'Figura_18_zonas_alerta_API_K_otimizado_subbacia_050.png', 300),
    (fig_19, 'chart_20_api_id_thresholds_per_subbacia_v2/subbacia_050.png',
     'Figura_19_limiares_ID_K_otimizado_subbacia_050.png', 300),
    (fig_20, 'chart_21_seasonal_thresholds/seasonal_summary.png',
     'Figura_20_resumo_sazonal_limiares_API.png', 300),
    (fig_21, 'chart_22_seasonal_id_thresholds/subbacia_050.png',
     'Figura_21_limiares_ID_sazonais_subbacia_050.png', 300),
    (fig_22, 'chart_23_seasonal_alert_zones/subbacia_050.png',
     'Figura_22_zonas_alerta_API_sazonais_subbacia_050.png', 150),
]


if __name__ == '__main__':
    if '--validar' in sys.argv:
        traducao_pt.validar(FIGURAS, DIR_REFERENCIA)
    else:
        traducao_pt.gerar(FIGURAS, DIR_SAIDA)
        for origem, destino in TABELAS:
            shutil.copyfile(os.path.join(DIR_REFERENCIA, origem), os.path.join(DIR_SAIDA, destino))
            print(f'{destino} (copiada de {origem})')
