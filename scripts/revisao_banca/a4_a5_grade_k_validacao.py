"""
A4/A5 — Grade de K ampliada + validação temporal (revisão pré-banca).

Para cada sub-bacia x duração roda a mesma busca em grade do ajuste original,
agora com K em {0,30 ... 0,99} (inclui a grade original {0,60 ... 0,95}), em dois
conjuntos de dados:

  full  : todo o período (2015-04 a 2024-03)  -> reprodução + diagnóstico de K
  train : até 2021-12-31  -> parâmetros aplicados ao período de teste
          2022-01-01 a 2024-03-27 (fora da amostra)

Saídas em results/revisao_banca/:
  a4a5_grid_long.csv     uma linha por (conjunto, sub-bacia, duração, K, n)
  a4a5_thresholds.csv    limiares superior/inferior e métricas de referência

Uso:  python scripts/revisao_banca/a4_a5_grade_k_validacao.py [--subs 50 33]
"""

import argparse
import sys
import time

import numpy as np
import pandas as pd

sys.path.insert(0, str(__import__('pathlib').Path(__file__).parent))
from common import (K_EXT, MAX_N, OUT_DIR, TS_COLS, TS_LABELS, antecedent_matrix,
                    api_from_matrix, fit_curve, grids_for, load_daily, load_events,
                    metrics, predict_system, tolerance_thresholds)

SPLIT_DATE = pd.Timestamp('2022-01-01')


def run_block(ev_fit, P_fit, ev_test, P_test, ts_col, k_list):
    """Ajusta em ev_fit e (se houver) avalia em ev_test. Replica os filtros do original."""
    ok = ev_fit[ts_col].notna().values
    ev_fit, P_fit = ev_fit[ok], P_fit[ok]
    if len(ev_fit) < 10:
        return None, []
    I, y = ev_fit[ts_col].values, ev_fit['y'].values
    if (y == 1).sum() < 2 or (y == 0).sum() < 2:
        return None, []

    upper, lower = tolerance_thresholds(I[y == 1], I[y == 0])
    thr = dict(upper_tol=upper, lower_tol=lower, n=len(y), n_ea=int(y.sum()))
    for nm, pred in [('lower', (I >= lower).astype(int)), ('upper', (I >= upper).astype(int))]:
        thr.update({f'{nm}_{k}': v for k, v in metrics(y, pred).items()})

    if ev_test is not None:
        okt = ev_test[ts_col].notna().values
        ev_test, P_test = ev_test[okt], P_test[okt]
        It, yt = ev_test[ts_col].values, ev_test['y'].values
        thr['test_n'], thr['test_n_ea'] = len(yt), int(yt.sum())
        for nm, pred in [('lower', (It >= lower).astype(int)), ('upper', (It >= upper).astype(int))]:
            thr.update({f'test_{nm}_{k}': v for k, v in metrics(yt, pred).items()})

    mid = (I >= lower) & (I < upper)
    rows = []
    if mid.sum() < 10:
        return thr, rows
    ym = y[mid]
    if ym.sum() < 2 or (ym == 0).sum() < 2:
        return thr, rows
    grids = grids_for(I[mid][ym == 1])

    for k in k_list:
        for n in range(1, MAX_N + 1):
            api = api_from_matrix(P_fit, k, n)
            r = fit_curve(I[mid], api[mid], ym, grids)
            r.update(k=k, n=n)
            pred = predict_system(I, api, upper, lower, r['a'], r['b'], r['c'])
            r.update({f'ins_{kk}': v for kk, v in metrics(y, pred).items()})
            if ev_test is not None and len(yt):
                apit = api_from_matrix(P_test, k, n)
                predt = predict_system(It, apit, upper, lower, r['a'], r['b'], r['c'])
                r.update({f'test_{kk}': v for kk, v in metrics(yt, predt).items()})
            rows.append(r)
    return thr, rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--subs', type=int, nargs='*')
    args = ap.parse_args()

    ev = load_events()
    daily = load_daily()
    subs = args.subs or sorted(ev['shi_cd'].unique())

    long_rows, thr_rows = [], []
    t0 = time.time()
    for s_i, shi in enumerate(subs):
        es = ev[ev['shi_cd'] == shi].sort_values('date').reset_index(drop=True)
        P = antecedent_matrix(es, daily[daily['shi_cd'] == shi])
        tr = (es['date'] < SPLIT_DATE).values
        for ts_col, ts_lab in zip(TS_COLS, TS_LABELS):
            for ds, (ef, Pf, et, Pt) in {
                'full': (es, P, None, None),
                'train': (es[tr], P[tr], es[~tr], P[~tr]),
            }.items():
                thr, rows = run_block(ef, Pf, et, Pt, ts_col, K_EXT)
                key = dict(dataset=ds, shi_cd=shi, shi_nm=es['shi_nm'].iloc[0], ts=ts_lab)
                if thr is not None:
                    thr_rows.append({**key, **thr})
                long_rows += [{**key, **r} for r in rows]
        print(f'[{s_i + 1}/{len(subs)}] sub-bacia {shi} — {time.time() - t0:.0f}s', flush=True)

    suffix = '' if not args.subs else '_teste'
    pd.DataFrame(long_rows).to_csv(OUT_DIR / f'a4a5_grid_long{suffix}.csv', index=False)
    pd.DataFrame(thr_rows).to_csv(OUT_DIR / f'a4a5_thresholds{suffix}.csv', index=False)
    print('ok', OUT_DIR)


if __name__ == '__main__':
    main()
