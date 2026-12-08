"""
Gera em português as figuras do artigo (Urban Climate) produzidas em Python.

As figuras são montadas pelas MESMAS funções dos scripts originais em
scripts/charts/v1 (nenhum deles é alterado). Só depois de a figura estar pronta
os textos são traduzidos (traducao_pt.py), então dados, escalas, cores e
posições não mudam. Como no artigo, o título geral (suptitle) é removido.

Uso (a partir da raiz do repositório):
    python scripts/charts/v1_pt/gerar_figuras_artigo_pt.py            # gera as figuras em PT
    python scripts/charts/v1_pt/gerar_figuras_artigo_pt.py --validar  # confere contra o artigo

O modo --validar:
  1. renderiza cada figura em inglês pelo mesmo pipeline e compara pixel a pixel
     com artigo/figures/ (as figuras do artigo);
  2. renderiza EN e PT com todos os textos e legendas ocultos e compara pixel a
     pixel, provando que só o texto difere entre as versões.

Figuras 1, 8, 9 e 10 (mapas) foram feitas em SIG e não são geradas aqui.
"""

import os
import sys
import types

import matplotlib
matplotlib.use('Agg')

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'v1'))
sys.path.insert(0, AQUI)

import chart_01_event_types as c01
import chart_02_temporal_patterns as c02
import chart_04_spatial_coverage as c04
import chart_05_hourly_by_season as c05
import chart_09_duration_distribution_by_type as c09
import figura_06_sazonal_por_tipo as f06
import traducao_pt

DIR_ARTIGO = 'artigo/figures'
DIR_SAIDA = 'artigo/figuras_pt'
DPI = 300


def importar_script_v1(nome):
    """Importa um script de scripts/charts/v1 sem alterar o arquivo.

    chart_16 e chart_18 usam barra invertida dentro de f-string no rótulo
    'Lower threshold', sintaxe aceita só a partir do Python 3.12. Em versões
    anteriores, a linha é reescrita em memória para uma expressão equivalente
    (mesmo texto resultante).
    """
    caminho = os.path.join(AQUI, '..', 'v1', f'{nome}.py')
    with open(caminho, encoding='utf-8') as arquivo:
        fonte = arquivo.read()
    original = 'label=f\'Lower threshold{"$_{{5\\\\%}}$" if use_tolerance else ""}\','
    if sys.version_info < (3, 12) and original in fonte:
        equivalente = 'label=\'Lower threshold\' + ("$_{{5\\\\%}}$" if use_tolerance else ""),'
        fonte = fonte.replace(original, equivalente)
    modulo = types.ModuleType(nome)
    modulo.__file__ = caminho
    exec(compile(fonte, caminho, 'exec'), modulo.__dict__)
    return modulo


c16 = importar_script_v1('chart_16_api_id_thresholds_per_station')


# ---------------------------------------------------------------------------
# Construção das figuras (mesmas funções/dados dos scripts originais)
# ---------------------------------------------------------------------------

def fig_02():
    return c01.create_event_type_chart(c01.load_and_prepare_data())


def _fig_duracao(tipos, titulo):
    ocorrencias = c09.load_and_prepare_data()
    grupo = ocorrencias[ocorrencias['tipo'].isin(tipos)].copy()
    fig, _ = c09.create_duration_distribution_chart_by_type(grupo, tipos, titulo)
    return fig


def fig_03():
    return _fig_duracao(['Flood Type I', 'Flood Type II'], 'Flood Type I and Flood Type II Events')


def fig_04():
    return _fig_duracao(['Flood Type III'], 'Flood Type III Events')


def fig_05():
    fig, *_ = c02.create_temporal_patterns_chart(c02.load_and_prepare_data())
    return fig


def fig_06():
    return f06.create_seasonal_by_type_chart(f06.load_and_prepare_data())


def fig_07():
    fig, _ = c05.create_hourly_by_season_chart(c05.load_and_prepare_data())
    return fig


def fig_11():
    ocorrencias, estacoes = c04.load_and_prepare_data()
    fig, *_ = c04.create_spatial_coverage_chart(c04.calculate_distances(ocorrencias, estacoes))
    return fig


def fig_12():
    eventos, limiares = c16.load_data()
    estacao = 24
    return c16.create_id_threshold_chart_for_station(
        estacao,
        eventos[eventos['id_estacao'] == estacao],
        limiares[limiares['id_estacao'] == estacao])


# (construtor, figura de referência no artigo, nome de saída em PT, dpi)
FIGURAS = [
    (fig_02, 'Figure_02_occurrence_types.png', 'Figura_02_tipos_de_ocorrencia.png', DPI),
    (fig_03, 'Figure_03_duration_types_I_II.png', 'Figura_03_duracao_tipos_I_II.png', DPI),
    (fig_04, 'Figure_04_duration_type_III.png', 'Figura_04_duracao_tipo_III.png', DPI),
    (fig_05, 'Figure_05_temporal_distribution.png', 'Figura_05_distribuicao_temporal.png', DPI),
    (fig_06, 'Figure_06_seasonal_by_type.png', 'Figura_06_sazonal_por_tipo.png', DPI),
    (fig_07, 'Figure_07_hourly_by_season.png', 'Figura_07_horario_por_estacao.png', DPI),
    (fig_11, 'Figure_11_distance_analysis.png', 'Figura_11_distancia_estacao.png', DPI),
    (fig_12, 'Figure_12_id_scatter_station24.png', 'Figura_12_dispersao_ID_estacao_24.png', DPI),
]


if __name__ == '__main__':
    if '--validar' in sys.argv:
        traducao_pt.validar(FIGURAS, DIR_ARTIGO)
    else:
        traducao_pt.gerar(FIGURAS, DIR_SAIDA)
