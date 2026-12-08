"""
Etapa 1 — Processamento por sub-bacia com os MESMOS dados e parâmetros do artigo
(Viana & Polifke, 2026, Urban Climate 68, 103091).

Diferenças em relação a scripts/processing/process_api_analysis_subbacia.py:
  * lê os dados brutos locais (os mesmos que reproduzem o artigo — ver
    reproduzir_api_events.py);
  * mesmo período do artigo: chuva restrita ao intervalo das ocorrências;
  * o filtro de 10 mm é aplicado ao total diário DA SUB-BACIA (média ponderada
    de todas as estações com dado no dia), e não a cada estação antes da média;
  * guarda o NÚMERO de ocorrências por sub-bacia-dia, de modo que os critérios
    EA >= 1 e EA >= 4 sejam derivados do mesmo arquivo;
  * salva a série diária composta completa (todos os dias), usada para
    calcular o API com qualquer K sem reconstrução;
  * registra a contagem de ocorrências em cada etapa (tabela de fluxo).

Saídas em data/processed/reproducao_subbacia/:
  subbacia_weights.csv, subbacia_daily_composite.csv,
  eventos_subbacia_base.csv, fluxo_ocorrencias.csv
"""

import os
import pathlib

import geopandas as gpd
import numpy as np
import pandas as pd

# ------------------------------------------------------------------------------
# Parâmetros (idênticos ao artigo)
# ------------------------------------------------------------------------------
TIME_STEPS_MIN = [15, 30, 60, 120, 180, 360, 480, 600, 720, 1440]
TIME_STEP_COLS = [f'I_{d}min' if d < 60 else f'I_{d // 60}h' for d in TIME_STEPS_MIN]
MIN_DAILY_RAINFALL_MM = 10.0
FLOOD_EVENT_TYPES = ["Bolsão d'água em via", 'Alagamento', 'Enchente', 'Alagamentos e enchentes']
SUBBACIA_IDS_EXCLUDE = [1, 103, 110, 152]   # corpo d'água e ilhas oceânicas sem nome
CRS_GEOGRAPHIC = 'EPSG:4326'
CRS_PROJECTED = 'EPSG:31983'

# ------------------------------------------------------------------------------
# Caminhos
# ------------------------------------------------------------------------------
ROOT = pathlib.Path(__file__).resolve().parents[2]
DATA = pathlib.Path(os.path.expanduser('~/work/data/meteorologia'))
ALERTARIO_CSV = DATA / 'clean/clima_pluviometro/taxa_precipitacao_alertario.csv'
OCORRENCIAS_CSV = DATA / 'clean/adm_cor_comando/ocorrencias.csv'
THIESSEN_GPKG = ROOT / 'data/processed/correcao_thiessen/thiessen_polygons_rio_corrigido.gpkg'
SUBBACIAS_GEOJSON = DATA / 'raw/bacias/Sub_Bacias_Hidrogr%C3%A1ficas.geojson'
POPS_CSV = ROOT / 'data/raw/adm_cor_comando/pops.csv'
OUT = ROOT / 'data/processed/correcao_thiessen/subbacia'


def peak_intensities(values):
    """Intensidade máxima (mm/h) em janelas móveis — mesma função do artigo."""
    out = {}
    s = pd.Series(values)
    for col, dur in zip(TIME_STEP_COLS, TIME_STEPS_MIN):
        w = dur // 15
        out[col] = np.nan if w > len(values) else s.rolling(w).sum().max() / (dur / 60.0)
    return out


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    fluxo = []

    # --- Ocorrências (mesmo filtro do artigo) -------------------------------
    occ = pd.read_csv(OCORRENCIAS_CSV)
    fluxo.append(('Banco bruto COR-Rio', len(occ)))
    pops = pd.read_csv(POPS_CSV, index_col=0)
    occ['data_inicio'] = pd.to_datetime(occ['data_inicio'])
    occ['tipo'] = occ['id_pop'].map(pops.set_index('id')['titulo'])
    occ = occ[occ['tipo'].isin(FLOOD_EVENT_TYPES)].copy()
    fluxo.append(('Tipos de inundação (bolsão, alagamento, enchente, combinados)', len(occ)))
    occ_valid = occ.dropna(subset=['latitude', 'longitude'])
    fluxo.append(('... com coordenadas válidas', len(occ_valid)))
    d0, d1 = occ['data_inicio'].min().date(), (occ['data_inicio'].max() + pd.Timedelta(days=1)).date()
    print(f'Período das ocorrências: {d0} -> {d1}')

    # --- Sub-bacias e pesos de Thiessen -------------------------------------
    thiessen = gpd.read_file(THIESSEN_GPKG).to_crs(CRS_PROJECTED)
    sb = gpd.read_file(SUBBACIAS_GEOJSON).to_crs(CRS_PROJECTED)
    sb = sb[~sb['shi_cd'].isin(SUBBACIA_IDS_EXCLUDE)]
    inter = gpd.overlay(sb[['shi_cd', 'shi_nm', 'geometry']], thiessen[['id_estacao', 'geometry']],
                        how='intersection')
    inter['area'] = inter.geometry.area
    inter['weight'] = inter['area'] / inter.groupby('shi_cd')['area'].transform('sum')
    weights = (inter[['shi_cd', 'shi_nm', 'id_estacao', 'weight']]
               .sort_values(['shi_cd', 'weight'], ascending=[True, False]).reset_index(drop=True))
    weights.to_csv(OUT / 'subbacia_weights.csv', index=False, float_format='%.6f')
    print(f'Pesos: {len(weights)} pares estação-sub-bacia em {weights.shi_cd.nunique()} sub-bacias '
          f'(sub-bacias no arquivo após exclusões: {len(sb)})')

    gocc = gpd.GeoDataFrame(occ_valid, geometry=gpd.points_from_xy(occ_valid.longitude, occ_valid.latitude),
                            crs=CRS_GEOGRAPHIC).to_crs(CRS_PROJECTED)
    occ_sb = gpd.sjoin(gocc, sb[['shi_cd', 'geometry']], how='inner', predicate='within')
    occ_sb = occ_sb[occ_sb['shi_cd'].isin(weights['shi_cd'])]
    occ_sb['date'] = occ_sb['data_inicio'].dt.date
    fluxo.append(('... dentro de sub-bacias com cobertura pluviométrica', len(occ_sb)))
    n_occ = occ_sb.groupby(['shi_cd', 'date']).size().rename('n_ocorrencias')

    # --- Chuva 15 min (leitura em blocos; arquivo de ~2,9 GB) ---------------
    parts = []
    for ch in pd.read_csv(ALERTARIO_CSV, usecols=['id_estacao', 'acumulado_chuva_15_min', 'timestamp'],
                          chunksize=2_000_000):
        ch['timestamp'] = pd.to_datetime(ch['timestamp'])
        ch['date'] = ch['timestamp'].dt.date
        ch = ch[(ch['date'] >= d0) & (ch['date'] <= d1)]
        if len(ch):
            ch['acumulado_chuva_15_min'] = pd.to_numeric(ch['acumulado_chuva_15_min'],
                                                         errors='coerce').fillna(0).astype('float32')
            parts.append(ch)
    rain = pd.concat(parts, ignore_index=True).sort_values(['id_estacao', 'timestamp'])
    rain = rain[rain['id_estacao'].isin(weights['id_estacao'].unique())]
    print(f'Chuva: {len(rain):,} registros, {rain.id_estacao.nunique()} estações')

    # --- Totais e picos diários por estação ---------------------------------
    rec = []
    for (sid, day), g in rain.groupby(['id_estacao', 'date'], sort=False):
        v = g['acumulado_chuva_15_min'].values
        tot = float(v.sum())
        r = {'id_estacao': sid, 'date': day, 'daily_total_mm': tot}
        r.update(peak_intensities(v) if tot > 0 else {c: (0.0 if (d // 15) <= len(v) else np.nan)
                                                       for c, d in zip(TIME_STEP_COLS, TIME_STEPS_MIN)})
        rec.append(r)
    st = pd.DataFrame(rec)
    print(f'Estação-dia: {len(st):,}')

    # --- Composição ponderada por sub-bacia (todas as estações com dado) ----
    m = st.merge(weights[['shi_cd', 'id_estacao', 'weight']], on='id_estacao')
    cols = ['daily_total_mm'] + TIME_STEP_COLS
    agg = {}
    for c in cols:
        ok = m[c].notna()
        num = (m[c].where(ok, 0) * m['weight']).groupby([m['shi_cd'], m['date']]).sum()
        den = m['weight'].where(ok, 0).groupby([m['shi_cd'], m['date']]).sum()
        agg[c] = num / den.replace(0, np.nan)
    comp = pd.DataFrame(agg).reset_index()
    comp[['shi_cd', 'date', 'daily_total_mm']].to_csv(OUT / 'subbacia_daily_composite.csv', index=False,
                                                     float_format='%.4f')

    ev = comp[comp['daily_total_mm'] >= MIN_DAILY_RAINFALL_MM].copy()
    ev = ev.merge(weights.drop_duplicates('shi_cd')[['shi_cd', 'shi_nm']], on='shi_cd')
    ev = ev.merge(n_occ.reset_index(), on=['shi_cd', 'date'], how='left')
    ev['n_ocorrencias'] = ev['n_ocorrencias'].fillna(0).astype(int)
    ev = ev.sort_values(['shi_cd', 'date'])
    ev.to_csv(OUT / 'eventos_subbacia_base.csv', index=False)

    occ_in_days = int(ev['n_ocorrencias'].sum())
    fluxo.append(('... em sub-bacia-dias com chuva >= 10 mm (entram na análise)', occ_in_days))
    fluxo.append(('... em sub-bacia-dias com chuva < 10 mm ou sem dado (descartadas)', len(occ_sb) - occ_in_days))
    fluxo.append(('Sub-bacia-dias com chuva >= 10 mm', len(ev)))
    fluxo.append(('... EA com >= 1 ocorrência', int((ev.n_ocorrencias >= 1).sum())))
    fluxo.append(('... EA com >= 4 ocorrências', int((ev.n_ocorrencias >= 4).sum())))
    fluxo.append(('Sub-bacias com pelo menos 1 dia avaliado', ev.shi_cd.nunique()))
    pd.DataFrame(fluxo, columns=['etapa', 'n']).to_csv(OUT / 'fluxo_ocorrencias.csv', index=False)
    print('\nFLUXO DAS OCORRÊNCIAS')
    for e, n in fluxo:
        print(f'  {n:>8,}  {e}')
    print(f'\nPeríodo dos sub-bacia-dias: {ev.date.min()} -> {ev.date.max()}')


if __name__ == '__main__':
    main()
