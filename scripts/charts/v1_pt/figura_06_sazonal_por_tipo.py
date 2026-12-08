"""
Figura 6 do artigo: distribuição mensal e totais sazonais por tipo de severidade.

O script original desta figura não está no repositório (só o PNG em
artigo/figures/Figure_06_seasonal_by_type.png). Esta é uma reconstrução que
reproduz aquele PNG pixel a pixel quando renderizada em inglês (verificado com
gerar_figuras_artigo_pt.py --validar).

Detalhe de cálculo recuperado: a média mensal de cada tipo usa apenas os anos
em que aquele tipo ocorre (Tipo I: 2017-2024; Tipos II e III: 2015-2024),
preenchendo com zero os meses sem registro dentro desses anos.
"""

import os
import sys

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'v1'))
from config import (setup_plot_style, COLORS, FONT_SIZES,
                    add_subfigure_label, add_sample_size_annotation)
import chart_02_temporal_patterns as c2

TYPES = ['Flood Type I', 'Flood Type II', 'Flood Type III']
TYPE_LABELS = {
    'Flood Type I': "Type I (Lâmina d'água, 0–15 cm)",
    'Flood Type II': "Type II (Bolsão d'água, 15–30 cm)",
    'Flood Type III': "Type III (Alagamento, 30–50 cm)",
}
TYPE_COLORS = {
    'Flood Type I': '#92c5de',
    'Flood Type II': COLORS['primary'],
    'Flood Type III': COLORS['secondary'],
}
MONTHS = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
          'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
SEASONS = ['Summer', 'Autumn', 'Winter', 'Spring']


def load_and_prepare_data():
    ocorrencias = c2.load_and_prepare_data()
    ocorrencias['year'] = ocorrencias['data_inicio'].dt.year
    ocorrencias['month'] = ocorrencias['data_inicio'].dt.month
    ocorrencias['season'] = ocorrencias['data_inicio'].apply(c2.get_season)
    return ocorrencias


def monthly_stats_for_type(events):
    years = sorted(events['year'].unique())
    full_index = pd.MultiIndex.from_product([years, range(1, 13)], names=['year', 'month'])
    counts = (events.groupby(['year', 'month']).size()
              .reindex(full_index, fill_value=0).reset_index(name='count'))
    monthly = counts.groupby('month')['count'].agg(['mean', 'sem', 'count'])
    ci = monthly['sem'] * stats.t.ppf(0.975, monthly['count'] - 1)
    monthly['ci_lower'] = (monthly['mean'] - ci).clip(lower=0)
    monthly['ci_upper'] = monthly['mean'] + ci
    return monthly


def create_seasonal_by_type_chart(ocorrencias):
    setup_plot_style()
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

    # Panel A: monthly mean per type with 95% CI
    for t in TYPES:
        monthly = monthly_stats_for_type(ocorrencias[ocorrencias['tipo'] == t])
        ax1.plot(MONTHS, monthly['mean'].values, marker='o', color=TYPE_COLORS[t],
                 linewidth=1.8, markersize=5, label=TYPE_LABELS[t])
        ax1.fill_between(range(12), monthly['ci_lower'], monthly['ci_upper'],
                         color=TYPE_COLORS[t], alpha=0.15)
    ax1.set_xlabel('Month', fontsize=FONT_SIZES['axis_label'], fontweight='bold')
    ax1.set_ylabel('Mean monthly events', fontsize=FONT_SIZES['axis_label'], fontweight='bold')
    ax1.set_title('Monthly distribution by flood severity type', fontsize=FONT_SIZES['subtitle'], pad=10)
    ax1.grid(True, linestyle='--', alpha=0.3)
    ax1.set_axisbelow(True)
    ax1.legend(loc='upper right', fontsize=FONT_SIZES['annotation'])
    add_subfigure_label(ax1, '(a)')

    # Panel B: seasonal totals per type
    x = np.arange(len(SEASONS))
    width = 0.25
    for i, t in enumerate(TYPES):
        values = (ocorrencias.loc[ocorrencias['tipo'] == t, 'season']
                  .value_counts().reindex(SEASONS, fill_value=0).values)
        bars = ax2.bar(x + (i - 1) * width, values, width, color=TYPE_COLORS[t],
                       edgecolor='black', linewidth=0.4, label=TYPE_LABELS[t])
        for bar, count in zip(bars, values):
            ax2.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 5, f'{count}',
                     ha='center', va='bottom', fontsize=8)
    ax2.set_xticks(x)
    ax2.set_xticklabels(SEASONS)
    ax2.set_xlabel('Season', fontsize=FONT_SIZES['axis_label'], fontweight='bold')
    ax2.set_ylabel('Total events', fontsize=FONT_SIZES['axis_label'], fontweight='bold')
    ax2.set_title('Seasonal totals by flood severity type', fontsize=FONT_SIZES['subtitle'], pad=10)
    ax2.grid(axis='y', linestyle='--', alpha=0.3)
    ax2.set_axisbelow(True)
    ax2.legend(loc='upper right', fontsize=FONT_SIZES['annotation'])
    add_subfigure_label(ax2, '(b)')
    add_sample_size_annotation(ax2, len(ocorrencias))

    plt.tight_layout()
    return fig
