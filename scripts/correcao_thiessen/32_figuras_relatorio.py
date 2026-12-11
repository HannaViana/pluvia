"""Figuras do relatório ABNT (correção do Thiessen e validação temporal).
Saída: results/correcao_thiessen/relatorio_abnt/figuras/ (pasta nova; o script recusa sobrescrever).

  Figura_mapa_erro_associacao.png  — mapa: de qual pluviômetro veio a chuva usada em cada polígono
  Figura_correlacao_distancia.png  — correlação da chuva diária × distância, ids corretos × ids do gpkg antigo
  Figura_validacao_temporal.png    — score no ajuste e no teste, versão da dissertação × corrigida
"""
import os
import pathlib
import sys

import geopandas as gpd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.stats import spearmanr

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / 'results/correcao_thiessen/relatorio_abnt/figuras'
CACHE = ROOT / 'data/processed/correcao_thiessen/relatorio_abnt'
TH_NEW = ROOT / 'data/processed/correcao_thiessen/thiessen_polygons_rio_corrigido.gpkg'
EST = ROOT / 'artigo/dados_figuras/estacoes_alertario__Figura_11.csv'
RAIN = pathlib.Path(os.path.expanduser('~/work/data/meteorologia/clean/clima_pluviometro/taxa_precipitacao_alertario.csv'))
VT = ROOT / 'data/processed'

if OUT.exists():
    sys.exit(f'{OUT} já existe: não sobrescrevo')
OUT.mkdir(parents=True)
CACHE.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({'font.family': 'Arial', 'font.size': 10, 'axes.spines.top': False, 'axes.spines.right': False,
                     'axes.unicode_minus': True})
from matplotlib.ticker import FuncFormatter
VIRG = FuncFormatter(lambda v, _: f'{v:g}'.replace('.', ',').replace('-', '−'))
num = lambda v, d=2: f'{v:.{d}f}'.replace('.', ',').replace('-', '−')
INK, MUTED, RED, BLUE, GREY = '#1F2933', '#5B6670', '#B83227', '#1F5F8B', '#9AA5B1'

th = gpd.read_file(TH_NEW)                                   # id_estacao = pluviômetro dentro; id_antigo = id gravado antes
est = pd.read_csv(EST)
est = est[est.id_estacao <= 33]
pts = gpd.GeoDataFrame(est, geometry=gpd.points_from_xy(est.longitude, est.latitude), crs='EPSG:4326').to_crs(th.crs)
xy = pts.set_index('id_estacao').geometry

# ------------------------------------------------------------------ 1. mapa
fig, (ax, ins) = plt.subplots(1, 2, figsize=(6.3, 3.4), dpi=300, gridspec_kw=dict(width_ratios=[3.2, 1]))
th.plot(ax=ax, facecolor='#F2F4F6', edgecolor='#B8C2CC', lw=0.6)
d = []
for _, r in th.iterrows():
    a, b = xy[r.id_estacao], xy[r.id_antigo]                 # pluviômetro dentro → pluviômetro cuja chuva foi usada
    dist = a.distance(b) / 1000
    d.append(dist)
    ax.annotate('', xy=(b.x, b.y), xytext=(a.x, a.y),
                arrowprops=dict(arrowstyle='-|>', lw=0.7, color=RED if dist > 20 else '#E08E45', alpha=0.85,
                                shrinkA=2, shrinkB=2, mutation_scale=7))
ax.scatter([p.x for p in xy], [p.y for p in xy], s=10, color=INK, zorder=5)
ax.set_axis_off()
ax.plot([], [], color=RED, lw=1, label='> 20 km')
ax.plot([], [], color='#E08E45', lw=1, label='≤ 20 km')
ax.scatter([], [], s=10, color=INK, label='pluviômetro')
ax.legend(loc='lower left', frameon=False, fontsize=8, title='Distância', title_fontsize=8)
ins.hist(d, bins=np.arange(0, 55, 5), color=MUTED, edgecolor='white')
ins.axvline(np.median(d), color=RED, lw=1)
ins.set_title(f'mediana = {num(np.median(d), 1)} km', fontsize=8)
ins.tick_params(labelsize=7)
ins.set_xlabel('Distância (km)', fontsize=8)
ins.set_ylabel('Polígonos', fontsize=8)
ins.set_box_aspect(1.4)
fig.tight_layout()
fig.savefig(OUT / 'Figura_mapa_erro_associacao.png')
plt.close(fig)
print('mapa ok; distância mediana', np.median(d))

# ------------------------------------------------------------------ 2. correlação × distância
cache = CACHE / 'chuva_diaria_estacoes_1a33.csv'
if cache.exists():
    daily = pd.read_csv(cache, index_col=0, parse_dates=True)
    daily.columns = daily.columns.astype(int)
else:
    parts = []
    for ch in pd.read_csv(RAIN, usecols=['id_estacao', 'acumulado_chuva_15_min', 'timestamp'], chunksize=2_000_000):
        ch = ch[ch.id_estacao <= 33]
        ch['date'] = pd.to_datetime(ch['timestamp']).dt.floor('D')
        ch['mm'] = pd.to_numeric(ch['acumulado_chuva_15_min'], errors='coerce')
        parts.append(ch.groupby(['date', 'id_estacao'])['mm'].sum())
    daily = pd.concat(parts).groupby(level=[0, 1]).sum().unstack()
    daily.to_csv(cache)
daily = daily.loc['2015-01-01':'2024-12-31']
wet = daily[(daily > 1).sum(axis=1) >= 5]                    # dias com chuva em pelo menos 5 pluviômetros
corr = wet.corr(min_periods=200)
cent_old = th.set_index('id_antigo').geometry.centroid       # posição "do id" segundo o gpkg antigo
rows = []
ids = sorted(xy.index)
for i in ids:
    for j in ids:
        if i < j and not np.isnan(corr.loc[i, j]):
            rows.append(dict(r=corr.loc[i, j], d_ok=xy[i].distance(xy[j]) / 1000,
                             d_old=cent_old[i].distance(cent_old[j]) / 1000))
cd = pd.DataFrame(rows)
rho_ok, rho_old = spearmanr(cd.d_ok, cd.r)[0], spearmanr(cd.d_old, cd.r)[0]
fig, axs = plt.subplots(1, 2, figsize=(6.3, 2.8), dpi=300, sharey=True)
for ax, col, rho, tit, c in [(axs[0], 'd_ok', rho_ok, '(a) ids corretos', BLUE),
                             (axs[1], 'd_old', rho_old, '(b) ids do arquivo antigo', RED)]:
    ax.scatter(cd[col], cd.r, s=5, color=c, alpha=0.5, lw=0)
    ax.set_title(tit, fontsize=10, loc='left')
    ax.text(0.97, 0.95, f'Spearman = {num(rho)}', transform=ax.transAxes, ha='right', va='top',
            fontsize=9, color=INK)
    ax.set_xlabel('Distância entre pluviômetros (km)')
axs[0].set_ylabel('Correlação da chuva diária')
axs[0].yaxis.set_major_formatter(VIRG)
fig.tight_layout()
fig.savefig(OUT / 'Figura_correlacao_distancia.png')
plt.close(fig)
print(f'correlação: rho_ok={rho_ok:.3f} rho_old={rho_old:.3f} pares={len(cd)}')
cd.to_csv(OUT / 'dados_correlacao_distancia.csv', index=False)

# ------------------------------------------------------------------ 3. validação temporal
def score(path, ts='I_1h', kset=None):
    m = pd.read_csv(path)
    if kset:
        m = m[m.kset == kset]
    m = m[m.time_step_col == ts]
    g = lambda mod, per: m[(m.modelo == mod) & (m.periodo == per)].score.iloc[0]
    return g('api', 'calibracao'), g('api', 'teste'), g('intensidade', 'teste')

casos = [('Pluviômetros\n(13 estações, EA ≥ 4)', 'estacao13_agregado_metricas.csv', None,
          VT / 'validacao_temporal_versao_dissertacao', VT / 'correcao_thiessen/validacao_temporal_13est'),
         ('Sub-bacias\n(EA ≥ 1)', 'subbacia_ea1_metricas.csv', 'otimo',
          VT / 'validacao_temporal_versao_dissertacao', VT / 'correcao_thiessen/validacao_temporal'),
         ('Sub-bacias\n(EA ≥ 4)', 'subbacia_ea4_metricas.csv', 'otimo',
          VT / 'validacao_temporal_versao_dissertacao', VT / 'correcao_thiessen/validacao_temporal')]
fig, axs = plt.subplots(1, 3, figsize=(6.3, 2.9), dpi=300)
for ax, (tit, f, k, old, new) in zip(axs, casos):
    vals = [score(old / f, kset=k), score(new / f, kset=k)]
    x = np.arange(2)
    w = 0.26
    ax.bar(x - w, [v[0] for v in vals], w, color=GREY, label='API, ajuste (2015–2021)')
    ax.bar(x, [v[1] for v in vals], w, color=BLUE, label='API, teste (2022–2024)')
    ax.bar(x + w, [v[2] for v in vals], w, color='#E08E45', label='Só intensidade, teste')
    ax.set_xticks(x, ['Dissertação', 'Corrigida'])
    ax.set_title(tit, fontsize=9)
    ax.set_ylim(0, 0.32)
    ax.yaxis.set_major_formatter(VIRG)
    for i, v in enumerate(vals):
        ax.text(i, v[1] + 0.006, num(v[1], 3), ha='center', fontsize=7, color=BLUE)
axs[0].set_ylabel('Score (1 h)')
h, l = axs[0].get_legend_handles_labels()
fig.legend(h, l, loc='lower center', ncol=3, frameon=False, fontsize=8)
fig.tight_layout(rect=(0, 0.09, 1, 1))
fig.savefig(OUT / 'Figura_validacao_temporal.png')
plt.close(fig)
print('validação ok')
