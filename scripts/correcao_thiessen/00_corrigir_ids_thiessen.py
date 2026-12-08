"""
Corrige os ids dos polígonos de Thiessen: GeoSeries.voronoi_polygons() não preserva
a ordem dos pontos, então o id_estacao gravado em cada polígono não corresponde à
estação que está dentro dele. Aqui o id é reatribuído pelo pluviômetro que cai dentro
de cada polígono (geometrias inalteradas). Saída em data/processed/correcao_thiessen/.
"""
import os, pathlib
import geopandas as gpd
import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = pathlib.Path(os.path.expanduser('~/work/data/meteorologia/processed/thiessen_analysis/thiessen_polygons_rio.gpkg'))
EST = ROOT / 'artigo/dados_figuras/estacoes_alertario__Figura_11.csv'
OUT = ROOT / 'data/processed/correcao_thiessen'

th = gpd.read_file(SRC).to_crs('EPSG:31983').rename(columns={'id_estacao': 'id_antigo'})
est = pd.read_csv(EST)
est = est[est.id_estacao <= 33]   # o Voronoi original foi gerado com as estações 1–33 (40–43 são posteriores)
pts = gpd.GeoDataFrame(est, geometry=gpd.points_from_xy(est.longitude, est.latitude), crs='EPSG:4326').to_crs('EPSG:31983')
j = gpd.sjoin(th, pts[['id_estacao', 'estacao', 'geometry']], how='left', predicate='contains')
assert j.index.is_unique and j['id_estacao'].notna().all(), 'polígono sem estação ou com mais de uma'
assert j['id_estacao'].nunique() == len(th) == len(pts)
j['id_estacao'] = j['id_estacao'].astype(int)
j['weight'] = j.geometry.area / j.geometry.area.sum()
out = j[['id_estacao', 'estacao', 'id_antigo', 'area_m2', 'weight', 'geometry']]
out.to_file(OUT / 'thiessen_polygons_rio_corrigido.gpkg', driver='GPKG')
out.drop(columns='geometry').sort_values('id_estacao').to_csv(OUT / 'mapa_ids_thiessen.csv', index=False)
print(f'{len(out)} polígonos; ids que já estavam certos: {(out.id_estacao == out.id_antigo).sum()}')
