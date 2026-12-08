"""
Figura 3 (Métodos) — Polígonos de Thiessen da rede Alerta Rio.

Gerada a partir de artigo/dados_figuras/ (thiessen_polygons_rio.gpkg,
limite_municipio_rio_de_janeiro.gpkg, estacoes_alertario__Figura_11.csv).
Saída: results/revisao_banca/figuras/Figura_03_poligonos_thiessen.png
"""

import pathlib

import geopandas as gpd
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.patches import FancyArrow

ROOT = pathlib.Path(__file__).resolve().parents[2]
DADOS = ROOT / 'artigo' / 'dados_figuras'
OUT = ROOT / 'results' / 'revisao_banca' / 'figuras'
OUT.mkdir(parents=True, exist_ok=True)

th = gpd.read_file(DADOS / 'thiessen_polygons_rio.gpkg').to_crs(4326)
lim = gpd.read_file(DADOS / 'limite_municipio_rio_de_janeiro.gpkg').to_crs(4326)
est = pd.read_csv(DADOS / 'estacoes_alertario__Figura_11.csv')
est = gpd.GeoDataFrame(est, geometry=gpd.points_from_xy(est.longitude, est.latitude), crs=4326)
est = est[est.id_estacao.isin(th.id_estacao)]

plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 9})
fig, ax = plt.subplots(figsize=(10, 6.2), dpi=300)

th.plot(ax=ax, column='id_estacao', cmap='tab20', alpha=0.35, edgecolor='none')
th.boundary.plot(ax=ax, color='#4a4a4a', linewidth=0.6)
lim.boundary.plot(ax=ax, color='black', linewidth=1.0)
est.plot(ax=ax, color='#d95f02', edgecolor='black', markersize=22, zorder=5, linewidth=0.5)

for _, r in est.iterrows():
    ax.annotate(str(r.id_estacao), (r.geometry.x, r.geometry.y), xytext=(3, 3),
                textcoords='offset points', fontsize=7, fontweight='bold', zorder=6,
                bbox=dict(boxstyle='round,pad=0.12', fc='white', ec='none', alpha=0.75))

# barra de escala (10 km) e seta do norte
x0, y0 = -43.78, -23.07
km_deg = 10 / (111.32 * 0.920)       # 10 km em graus de longitude a ~23° S
ax.plot([x0, x0 + km_deg], [y0, y0], color='black', lw=2.5)
ax.text(x0 + km_deg / 2, y0 + 0.008, '10 km', ha='center', fontsize=8)
ax.add_patch(FancyArrow(-43.13, -23.06, 0, 0.035, width=0.004, head_width=0.014,
                        head_length=0.012, color='black'))
ax.text(-43.13, -23.008, 'N', ha='center', fontsize=10, fontweight='bold')

ax.set_xlabel('Longitude (°)')
ax.set_ylabel('Latitude (°)')
ax.set_xlim(-43.82, -43.08)
ax.set_ylim(-23.10, -22.73)
ax.grid(color='#cccccc', lw=0.4, ls='--')
ax.set_aspect(1 / 0.920)
ax.scatter([], [], color='#d95f02', edgecolor='black', s=22, label='Pluviômetro Alerta Rio (n = 33)')
ax.plot([], [], color='#4a4a4a', lw=0.8, label='Limite dos polígonos de Thiessen')
ax.plot([], [], color='black', lw=1.0, label='Limite municipal')
ax.legend(loc='upper left', frameon=True, fontsize=8)

fig.tight_layout()
fig.savefig(OUT / 'Figura_03_poligonos_thiessen.png', bbox_inches='tight')
print('ok', OUT / 'Figura_03_poligonos_thiessen.png')
