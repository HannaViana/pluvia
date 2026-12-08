"""
Funções comuns às análises de revisão (pré-banca).

Reimplementação vetorizada do ajuste de fit_api_thresholds_per_subbacia.py:
mesma grade de (a, b, c), mesma regra de desempate (primeiro máximo na ordem
a → b → c, depois K → n), mesmas zonas e métricas. Só muda a velocidade.

Nada aqui altera os arquivos de dados ou de resultados originais.
"""

import pathlib

import numpy as np
import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[2]
SUB_DIR = ROOT / 'data' / 'processed' / 'api_analysis_subbacia'
OUT_DIR = ROOT / 'results' / 'revisao_banca'
OUT_DIR.mkdir(parents=True, exist_ok=True)

EVENTS_PATH = SUB_DIR / 'api_analysis_events_subbacia.csv'
DAILY_PATH = SUB_DIR / 'subbacia_daily_composite_reconstructed.csv'

TS_COLS = ['I_15min', 'I_30min', 'I_1h', 'I_2h', 'I_3h',
           'I_6h', 'I_8h', 'I_10h', 'I_12h', 'I_24h']
TS_LABELS = ['15min', '30min', '1h', '2h', '3h', '6h', '8h', '10h', '12h', '24h']
MAX_N = 10

K_ORIG = [0.60, 0.70, 0.75, 0.80, 0.85, 0.90, 0.95]
K_EXT = [0.30, 0.40, 0.50, 0.60, 0.70, 0.75, 0.80, 0.85, 0.90, 0.95, 0.99]

GRID_A, GRID_B, GRID_C = 50, 20, 50
B_MIN, B_MAX = -1.0, -0.01

SEASONS = {'Verao': [12, 1, 2], 'Outono': [3, 4, 5],
           'Inverno': [6, 7, 8], 'Primavera': [9, 10, 11]}


def load_events():
    ev = pd.read_csv(EVENTS_PATH, parse_dates=['date'])
    ev['y'] = (ev['classificacao'] == 'EA').astype(int)
    month_to_season = {m: s for s, ms in SEASONS.items() for m in ms}
    ev['season'] = ev['date'].dt.month.map(month_to_season)
    return ev


def load_daily():
    d = pd.read_csv(DAILY_PATH, parse_dates=['date'])
    return d


def antecedent_matrix(ev_sub, daily_sub):
    """P[j, i-1] = chuva composta da sub-bacia no dia t_j - i (i = 1..10)."""
    pmap = pd.Series(daily_sub['daily_total_mm'].fillna(0.0).values,
                     index=pd.DatetimeIndex(daily_sub['date']))
    pmap = pmap[~pmap.index.duplicated()]
    dates = pd.DatetimeIndex(ev_sub['date'])
    P = np.zeros((len(dates), MAX_N))
    for i in range(1, MAX_N + 1):
        P[:, i - 1] = pmap.reindex(dates - pd.Timedelta(days=i)).fillna(0.0).values
    return P


def api_from_matrix(P, k, n):
    w = k ** np.arange(1, n + 1)
    return P[:, :n] @ w


def metrics(y, pred):
    tp = int(((y == 1) & (pred == 1)).sum())
    fp = int(((y == 0) & (pred == 1)).sum())
    fn = int(((y == 1) & (pred == 0)).sum())
    tn = int(((y == 0) & (pred == 0)).sum())
    pod = tp / (tp + fn) if tp + fn else np.nan
    far = fp / (fp + tn) if fp + tn else np.nan
    ppv = tp / (tp + fp) if tp + fp else 0.0
    score = pod * ppv * (1 - far) if not (np.isnan(pod) or np.isnan(far)) else np.nan
    return dict(TP=tp, FP=fp, FN=fn, TN=tn, POD=pod, FAR=far, PPV=ppv, score=score)


def tolerance_thresholds(i_ea, i_esa):
    upper_raw, lower_raw = i_esa.max(), i_ea.min()
    upper = np.percentile(i_esa, 99)
    lower = np.percentile(i_ea, 5)
    if upper <= lower:
        upper, lower = upper_raw, lower_raw
    return upper, lower


def grids_for(i_ea_mid):
    a_vals = np.linspace(max(0.1, i_ea_mid.min() * 0.1), i_ea_mid.max() * 3.0, GRID_A)
    b_vals = np.linspace(B_MIN, B_MAX, GRID_B)
    c_vals = np.linspace(0.0, i_ea_mid.mean(), GRID_C)
    return a_vals, b_vals, c_vals


def fit_curve(I, api, y, grids):
    """Busca em grade vetorizada. Retorna (score, a, b, c, POD, FAR, PPV)
    com a mesma regra de desempate do script original (primeiro máximo)."""
    a_vals, b_vals, c_vals = grids
    E = np.exp(np.outer(b_vals, api))                       # B x m
    ea, esa = y == 1, y == 0
    n_ea, n_esa = ea.sum(), esa.sum()
    tp = np.empty((GRID_A, GRID_B, GRID_C))
    fp = np.empty_like(tp)
    for ia, a in enumerate(a_vals):                         # A loop: memória limitada
        D = I[None, :] - a * E                              # B x m ; positivo se D >= c
        tp[ia] = (D[:, ea, None] >= c_vals).sum(1)
        fp[ia] = (D[:, esa, None] >= c_vals).sum(1)
    pod = tp / n_ea
    far = fp / n_esa
    with np.errstate(invalid='ignore', divide='ignore'):
        ppv = np.where(tp + fp > 0, tp / (tp + fp), 0.0)
    score = pod * ppv * (1 - far)
    idx = int(np.argmax(score))                             # 1º máximo em ordem C (a,b,c)
    ia, ib, ic = np.unravel_index(idx, score.shape)
    return dict(score=float(score.flat[idx]), a=a_vals[ia], b=b_vals[ib], c=c_vals[ic],
                POD_mid=pod[ia, ib, ic], FAR_mid=far[ia, ib, ic], PPV_mid=ppv[ia, ib, ic])


def predict_system(I, api, upper, lower, a, b, c):
    pred = (I >= upper).astype(int)
    mid = (I < upper) & (I >= lower)
    if np.isfinite(a):
        pred[mid] = (I[mid] >= a * np.exp(b * api[mid]) + c).astype(int)
    return pred
