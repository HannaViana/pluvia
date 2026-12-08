"""
Script temporario: reproduz api_analysis_events.csv sem sobrescrever resultados.
"""

import os, pathlib
import pandas as pd
import geopandas as gpd
import numpy as np
from tqdm.auto import tqdm

INPUT_DATA_DIR = os.path.expanduser('~/work/data/meteorologia/clean')
ALERTARIO_CSV  = f'{INPUT_DATA_DIR}/clima_pluviometro/taxa_precipitacao_alertario.csv'
STATIONS_CSV   = f'{INPUT_DATA_DIR}/clima_pluviometro/estacoes_alertario.csv'
OCORRENCIAS_CSV= f'{INPUT_DATA_DIR}/adm_cor_comando/ocorrencias.csv'
POPS_CSV       = 'data/raw/adm_cor_comando/pops.csv'
THIESSEN_GPKG  = os.path.expanduser('~/work/data/meteorologia/processed/thiessen_analysis/thiessen_polygons_rio.gpkg')

TIME_STEPS_MIN  = [15, 30, 60, 120, 180, 360, 480, 600, 720, 1440]
TIME_STEP_COLS  = [f'I_{d}min' if d < 60 else f'I_{d//60}h' for d in TIME_STEPS_MIN]
DECAY_RATE_K    = 0.85
MAX_ANTECEDENT_DAYS = 10
MIN_DAILY_RAINFALL_MM = 10.0
MIN_FLOOD_RECORDS = 4
STATION_IDS_FILTER = [4, 7, 9, 12, 21, 22, 24, 25, 27, 28, 31, 32, 33]
FLOOD_EVENT_TYPES = [
    "Bolsão d'água em via", 'Alagamento', 'Enchente', 'Alagamentos e enchentes'
]
CRS_GEOGRAPHIC = 'EPSG:4326'
CRS_PROJECTED  = 'EPSG:31983'

OUTPUT_REPRODUCED = 'artigo/dados_figuras/api_analysis_events_reproduced.csv'
ORIGINAL          = 'data/processed/api_analysis/api_analysis_events.csv'

os.makedirs('artigo/dados_figuras', exist_ok=True)

def compute_daily_peak_intensities(day_data, time_steps_min):
    results = {}
    values = day_data.values
    for i, duration in enumerate(time_steps_min):
        window_size = duration // 15
        if window_size < 1 or window_size > len(values):
            results[TIME_STEP_COLS[i]] = np.nan
            continue
        rolling_sum = pd.Series(values).rolling(window=window_size).sum()
        results[TIME_STEP_COLS[i]] = rolling_sum.max() / (duration / 60.0)
    return results

def compute_api(daily_totals, target_date, k, n_days):
    api = 0.0
    for t in range(1, n_days + 1):
        ant_date = (pd.Timestamp(target_date) - pd.Timedelta(days=t)).date()
        if ant_date in daily_totals.index:
            api += daily_totals[ant_date] * (k ** t)
        else:
            return np.nan
    return api

print('=== STEP 1: Loading data ===')
alertario = pd.read_csv(ALERTARIO_CSV)
alertario['timestamp'] = pd.to_datetime(alertario['timestamp'])
alertario['acumulado_chuva_15_min'] = pd.to_numeric(
    alertario['acumulado_chuva_15_min'], errors='coerce').fillna(0)
alertario['date'] = alertario['timestamp'].dt.date

stations = pd.read_csv(STATIONS_CSV)
pops     = pd.read_csv(POPS_CSV, index_col=0)

ocorrencias = pd.read_csv(OCORRENCIAS_CSV)
ocorrencias['data_inicio'] = pd.to_datetime(ocorrencias['data_inicio'])
ocorrencias['data_fim']    = pd.to_datetime(ocorrencias['data_fim'])
ocorrencias['tipo'] = ocorrencias['id_pop'].map(pops.set_index('id')['titulo'])
ocorrencias = ocorrencias[ocorrencias['tipo'].isin(FLOOD_EVENT_TYPES)]

min_occ_date = ocorrencias['data_inicio'].min()
max_occ_date = ocorrencias['data_inicio'].max()
print(f'  Ocorrencias range: {min_occ_date.date()} -> {max_occ_date.date()}')

# Filter alertario to occurrence date range (both bounds, exact dates)
alertario = alertario[alertario['date'] >= min_occ_date.date()]
alertario = alertario[alertario['date'] <= (max_occ_date + pd.Timedelta(days=1)).date()]
print(f'  Alertario filtered: {alertario["timestamp"].min()} -> {alertario["timestamp"].max()}')

print('=== STEP 2: Spatial join ===')
ocorrencias_gdf = gpd.GeoDataFrame(
    ocorrencias,
    geometry=gpd.points_from_xy(ocorrencias.longitude, ocorrencias.latitude),
    crs=CRS_GEOGRAPHIC
).to_crs(CRS_PROJECTED)

thiessen = gpd.read_file(THIESSEN_GPKG)
if thiessen.crs != CRS_PROJECTED:
    thiessen = thiessen.to_crs(CRS_PROJECTED)

floods_with_station = gpd.sjoin(
    ocorrencias_gdf,
    thiessen[['id_estacao', 'geometry']],
    how='inner', predicate='within'
)[['id_evento', 'data_inicio', 'id_estacao']].reset_index(drop=True)
floods_with_station['flood_date'] = floods_with_station['data_inicio'].dt.date
print(f'  {len(floods_with_station):,} ocorrencias associadas')

print('=== STEP 3: Daily peaks + API ===')
station_ids = [s for s in alertario['id_estacao'].unique() if s in STATION_IDS_FILTER]
all_daily_records = []

for station_id in tqdm(station_ids, desc='Estacoes'):
    station_data   = alertario[alertario['id_estacao'] == station_id]
    station_floods = floods_with_station[floods_with_station['id_estacao'] == station_id]
    daily_totals   = station_data.groupby('date')['acumulado_chuva_15_min'].sum()
    rainy_days     = daily_totals[daily_totals >= MIN_DAILY_RAINFALL_MM].index

    for day in rainy_days:
        day_data     = station_data[station_data['date'] == day]['acumulado_chuva_15_min']
        intensities  = compute_daily_peak_intensities(day_data, TIME_STEPS_MIN)
        n_floods     = (station_floods['flood_date'] == day).sum()
        classificacao= 'EA' if n_floods >= MIN_FLOOD_RECORDS else 'ESA'

        record = {'id_estacao': station_id, 'date': day, 'classificacao': classificacao}
        record.update(intensities)
        for n_days in range(1, MAX_ANTECEDENT_DAYS + 1):
            record[f'api_{n_days}d'] = compute_api(daily_totals, day, DECAY_RATE_K, n_days)
        all_daily_records.append(record)

reproduced = pd.DataFrame(all_daily_records)
reproduced.to_csv(OUTPUT_REPRODUCED, index=False)
print(f'\nSalvo: {OUTPUT_REPRODUCED}  ({len(reproduced):,} linhas)')

print('\n=== COMPARACAO ===')
original = pd.read_csv(ORIGINAL)
original['date'] = original['date'].astype(str)
reproduced['date'] = reproduced['date'].astype(str)

orig_keys = set(zip(original['id_estacao'], original['date']))
repr_keys = set(zip(reproduced['id_estacao'], reproduced['date']))

print(f'Original:    {len(original):,} | EA={( original["classificacao"]=="EA").sum()} ESA={(original["classificacao"]=="ESA").sum()}')
print(f'Reproduzido: {len(reproduced):,} | EA={(reproduced["classificacao"]=="EA").sum()} ESA={(reproduced["classificacao"]=="ESA").sum()}')
print(f'Only in original:   {len(orig_keys - repr_keys)}')
print(f'Only in reproduced: {len(repr_keys - orig_keys)}')

if orig_keys == repr_keys:
    print('\nRESULTADO: Reproducao 100% identica.')
else:
    print('\nRESULTADO: Ainda ha divergencias.')
