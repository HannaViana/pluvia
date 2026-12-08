"""
Eventos estação-dia (EA >= 4 / ESA) com K = 0,85 — mesma lógica de reproduzir_api_events.py,
mas com leitura da chuva em blocos e o Thiessen passado como argumento.

  python 10_eventos_estacao.py <thiessen.gpkg> <saida.csv> [--todas]

Sem --todas usa as 13 estações do artigo; com --todas usa as 33.
"""
import os, sys, pathlib
import numpy as np, pandas as pd, geopandas as gpd

ROOT = pathlib.Path(__file__).resolve().parents[2]
CLEAN = pathlib.Path(os.path.expanduser('~/work/data/meteorologia/clean'))
ALERTARIO_CSV = CLEAN / 'clima_pluviometro/taxa_precipitacao_alertario.csv'
OCORRENCIAS_CSV = CLEAN / 'adm_cor_comando/ocorrencias.csv'
POPS_CSV = ROOT / 'data/raw/adm_cor_comando/pops.csv'
TIME_STEPS_MIN = [15, 30, 60, 120, 180, 360, 480, 600, 720, 1440]
TIME_STEP_COLS = [f'I_{d}min' if d < 60 else f'I_{d//60}h' for d in TIME_STEPS_MIN]
K, NMAX, MIN_MM, MIN_REC = 0.85, 10, 10.0, 4
IDS_ARTIGO = [4, 7, 9, 12, 21, 22, 24, 25, 27, 28, 31, 32, 33]
FLOOD = ["Bolsão d'água em via", 'Alagamento', 'Enchente', 'Alagamentos e enchentes']

gpkg, out = sys.argv[1], pathlib.Path(sys.argv[2])
ids = list(range(1, 34)) if '--todas' in sys.argv else IDS_ARTIGO

occ = pd.read_csv(OCORRENCIAS_CSV)
occ['data_inicio'] = pd.to_datetime(occ['data_inicio'])
pops = pd.read_csv(POPS_CSV, index_col=0)
occ['tipo'] = occ['id_pop'].map(pops.set_index('id')['titulo'])
occ = occ[occ['tipo'].isin(FLOOD)]
d0, d1 = occ['data_inicio'].min().date(), (occ['data_inicio'].max() + pd.Timedelta(days=1)).date()

g = gpd.GeoDataFrame(occ, geometry=gpd.points_from_xy(occ.longitude, occ.latitude), crs='EPSG:4326').to_crs('EPSG:31983')
th = gpd.read_file(gpkg).to_crs('EPSG:31983')
fl = gpd.sjoin(g, th[['id_estacao', 'geometry']], how='inner', predicate='within')
fl['flood_date'] = fl['data_inicio'].dt.date
nflood = fl.groupby(['id_estacao', 'flood_date']).size()
print(f'{len(fl):,} ocorrências associadas a polígonos', flush=True)

parts = []
for ch in pd.read_csv(ALERTARIO_CSV, usecols=['id_estacao', 'acumulado_chuva_15_min', 'timestamp'], chunksize=2_000_000):
    ch = ch[ch['id_estacao'].isin(ids)]
    if not len(ch): continue
    ch['timestamp'] = pd.to_datetime(ch['timestamp']); ch['date'] = ch['timestamp'].dt.date
    ch = ch[(ch['date'] >= d0) & (ch['date'] <= d1)]
    ch['acumulado_chuva_15_min'] = pd.to_numeric(ch['acumulado_chuva_15_min'], errors='coerce').fillna(0)
    parts.append(ch)
rain = pd.concat(parts, ignore_index=True)   # ordem original do arquivo preservada (como no script do artigo)
print(f'chuva: {len(rain):,} registros', flush=True)

rec = []
for sid in [s for s in rain['id_estacao'].unique() if s in ids]:
    sd = rain[rain['id_estacao'] == sid]
    tot = sd.groupby('date')['acumulado_chuva_15_min'].sum()
    byday = dict(tuple(sd.groupby('date')['acumulado_chuva_15_min']))
    for day in tot[tot >= MIN_MM].index:
        v = byday[day].values; s = pd.Series(v)
        r = {'id_estacao': sid, 'date': day,
             'classificacao': 'EA' if nflood.get((sid, day), 0) >= MIN_REC else 'ESA'}
        for c, d in zip(TIME_STEP_COLS, TIME_STEPS_MIN):
            w = d // 15
            r[c] = np.nan if w > len(v) else s.rolling(w).sum().max() / (d / 60)
        for n in range(1, NMAX + 1):
            api = 0.0
            for t in range(1, n + 1):
                a = (pd.Timestamp(day) - pd.Timedelta(days=t)).date()
                if a not in tot.index: api = np.nan; break
                api += tot[a] * K ** t
            r[f'api_{n}d'] = api
        rec.append(r)
ev = pd.DataFrame(rec)
out.parent.mkdir(parents=True, exist_ok=True)
ev.to_csv(out, index=False)
print(f'salvo {out}: {len(ev):,} linhas | EA={(ev.classificacao=="EA").sum()} ESA={(ev.classificacao=="ESA").sum()}')
print(ev.groupby('id_estacao')['classificacao'].apply(lambda x: (x == 'EA').sum()).rename('EA').to_string())
