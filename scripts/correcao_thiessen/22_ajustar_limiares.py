"""
Etapa 2 — Ajuste dos limiares API por sub-bacia (anual ou sazonal), com:

  * critério de EA configurável (>= 1 ou >= 4 ocorrências no sub-bacia-dia);
  * API calculado diretamente da série diária composta (sem reconstrução);
  * mesma grade e mesmas métricas dos scripts originais
      K ∈ {0,60; 0,70; 0,75; 0,80; 0,85; 0,90; 0,95}, janelas 1–10 dias,
      a (50) × b (20, de −1 a −0,01) × c (50), score = POD × PPV × (1 − FAR)
      avaliado na zona intermediária (entre lower_tol e upper_tol);
  * NOVA REGRA DE DESEMPATE. Entre todas as combinações (K, n) que atingem o
    score máximo (tolerância 1e-9), escolhe-se:
        1º o K mais próximo de 0,85 (valor de referência de Ramos Filho et al., 2021);
        2º a menor janela antecedente (parcimônia);
        3º o menor K (só desempata 0,80 × 0,90).
    E registra-se:
        k_indiferente      — todos os 7 valores de K atingem o score máximo;
        n_indiferente      — todas as janelas válidas atingem o máximo com o K escolhido;
        k_empatados        — lista dos K que atingem o máximo;
        k_regra_antiga     — K que a regra antiga (primeiro estritamente maior) escolheria;
        score_k085         — melhor score com K = 0,85 (para medir o ganho de otimizar K).

Uso:
  python 02_ajustar_limiares.py --criterio 1 --modo anual
  python 02_ajustar_limiares.py --criterio 4 --modo sazonal
"""

import argparse
import pathlib
from multiprocessing import Pool

import numpy as np
import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[2]
BASE = ROOT / 'data/processed/correcao_thiessen/subbacia'

TIME_STEP_COLS = ['I_15min', 'I_30min', 'I_1h', 'I_2h', 'I_3h', 'I_6h', 'I_8h', 'I_10h', 'I_12h', 'I_24h']
K_VALUES = [0.60, 0.70, 0.75, 0.80, 0.85, 0.90, 0.95]
K_REF = 0.85
MAX_N = 10
GRID_A, GRID_B, GRID_C = 50, 20, 50
B_MIN, B_MAX = -1.0, -0.01
TOL = 1e-9
SEASONS = {'Verao': [12, 1, 2], 'Outono': [3, 4, 5], 'Inverno': [6, 7, 8], 'Primavera': [9, 10, 11]}
# mínimos (iguais aos scripts originais)
MIN = {'anual': dict(total=10, ea=2, esa=2), 'sazonal': dict(total=10, ea=3, esa=3)}


def metrics(y, p):
    tp = int((y & p).sum()); fp = int((~y & p).sum()); fn = int((y & ~p).sum()); tn = int((~y & ~p).sum())
    pod = tp / (tp + fn) if tp + fn else 0.0
    far = fp / (fp + tn) if fp + tn else 0.0
    ppv = tp / (tp + fp) if tp + fp else 0.0
    return pod, far, ppv


def fit_curve(I, api, y):
    """Busca em grade vetorizada; mesma ordem (a→b→c) e mesmo critério do loop original,
    portanto devolve exatamente o mesmo (a, b, c)."""
    i_ea = I[y]
    a_vals = np.linspace(max(0.1, i_ea.min() * 0.1), i_ea.max() * 3.0, GRID_A)
    b_vals = np.linspace(B_MIN, B_MAX, GRID_B)
    c_vals = np.linspace(0.0, i_ea.mean(), GRID_C)
    E = np.exp(b_vals[:, None] * api[None, :])                      # (B, n)
    best = (-np.inf, None)
    npos, nneg = y.sum(), (~y).sum()
    for ia, a in enumerate(a_vals):
        thr = a * E[:, None, :] + c_vals[None, :, None]              # (B, C, n)
        pred = I[None, None, :] >= thr
        tp = (pred & y).sum(-1); fp = (pred & ~y).sum(-1)
        fn = npos - tp; tn = nneg - fp
        pod = np.where(tp + fn > 0, tp / np.maximum(tp + fn, 1), 0.0)
        far = np.where(fp + tn > 0, fp / np.maximum(fp + tn, 1), 0.0)
        ppv = np.where(tp + fp > 0, tp / np.maximum(tp + fp, 1), 0.0)
        score = pod * ppv * (1 - far)
        j = int(np.argmax(score))
        if score.flat[j] > best[0]:
            ib, ic = divmod(j, GRID_C)
            best = (score.flat[j], dict(a=a, b=b_vals[ib], c=c_vals[ic], POD=pod.flat[j],
                                        FAR=far.flat[j], PPV=ppv.flat[j]))
    return best[0], best[1]


def api_table(dates, comp):
    """API_n(t) = Σ_{i=1..n} K^i P(t−i), para todos K e n. NaN se faltar algum dia."""
    P = np.stack([comp.reindex(dates - pd.Timedelta(days=i)).values for i in range(1, MAX_N + 1)], 1)
    out = {}
    for k in K_VALUES:
        cum = np.cumsum(P * (k ** np.arange(1, MAX_N + 1))[None, :], axis=1)   # NaN se propaga
        for n in range(1, MAX_N + 1):
            out[(k, n)] = cum[:, n - 1]
    return out


def fit_case(ev, comp, ts, mins):
    """Ajusta um caso (sub-bacia [× estação do ano] × duração)."""
    ev = ev[ev[ts].notna()]
    I_all = ev[ts].values.astype(float); y_all = ev['EA'].values.astype(bool)
    row = dict(time_step_col=ts, n_ea=int(y_all.sum()), n_esa=int((~y_all).sum()))
    if len(ev) < mins['total'] or row['n_ea'] < mins['ea'] or row['n_esa'] < mins['esa']:
        return row, []
    i_ea, i_esa = I_all[y_all], I_all[~y_all]
    upper_raw, lower_raw = i_esa.max(), i_ea.min()
    upper_tol, lower_tol = np.percentile(i_esa, 99), np.percentile(i_ea, 5)
    if upper_tol <= lower_tol:
        upper_tol, lower_tol = upper_raw, lower_raw
    for nome, thr in [('upper_raw', upper_raw), ('lower_raw', lower_raw),
                      ('upper_tol', upper_tol), ('lower_tol', lower_tol)]:
        row[nome] = thr
        row[f'POD_{nome}'], row[f'FAR_{nome}'], row[f'PPV_{nome}'] = metrics(y_all, I_all >= thr)

    mid = (I_all >= lower_tol) & (I_all < upper_tol)
    if mid.sum() < mins['total']:
        return row, []
    apis = api_table(pd.to_datetime(ev['date']).values, comp)
    detail = []
    for k in K_VALUES:
        for n in range(1, MAX_N + 1):
            api = apis[(k, n)]
            ok = mid & ~np.isnan(api)
            if ok.sum() < 5 or y_all[ok].sum() < 2 or (~y_all[ok]).sum() < 2:
                continue
            s, p = fit_curve(I_all[ok], api[ok], y_all[ok])
            detail.append(dict(time_step_col=ts, k=k, antecedent_days=n, score=s, **p))
    if not detail:
        return row, []
    d = pd.DataFrame(detail)
    smax = d['score'].max()
    top = d[d['score'] >= smax - TOL].copy()
    top['dist'] = (top['k'] - K_REF).abs()
    choice = top.sort_values(['dist', 'antecedent_days', 'k']).iloc[0]
    # regra antiga: percorre K e n em ordem e fica com o 1º score estritamente maior
    best_old = -np.inf; k_old = n_old = None
    for _, r in d.iterrows():
        if r['score'] > best_old:
            best_old, k_old, n_old = r['score'], r['k'], r['antecedent_days']
    kmax = d.groupby('k')['score'].max()
    k_tied = sorted(kmax[kmax >= smax - TOL].index)
    n_tied = d[(d['k'] == choice['k']) & (d['score'] >= smax - TOL)]['antecedent_days']
    n_valid = d[d['k'] == choice['k']]['antecedent_days']

    # sistema completo (limiares + curva) para a escolha e para o melhor com K = 0,85
    def full(k, n, a, b, c):
        api = apis[(k, n)]; ok = ~np.isnan(api)
        I, y, A = I_all[ok], y_all[ok], api[ok]
        pred = I >= upper_tol
        m = (~pred) & (I >= lower_tol)
        pred[m] = I[m] >= a * np.exp(b * A[m]) + c
        return metrics(y, pred)

    row.update(best_k=choice['k'], best_antecedent_days=int(choice['antecedent_days']),
               a=choice['a'], b=choice['b'], c=choice['c'],
               score=choice['score'], POD_mid=choice['POD'], FAR_mid=choice['FAR'], PPV_mid=choice['PPV'],
               k_indiferente=len(k_tied) == len(K_VALUES) and len(kmax) == len(K_VALUES),
               n_indiferente=len(n_tied) == len(n_valid),
               k_empatados=';'.join(f'{k:.2f}' for k in k_tied),
               k_regra_antiga=k_old, n_regra_antiga=int(n_old))
    row['POD_api'], row['FAR_api'], row['PPV_api'] = full(choice['k'], int(choice['antecedent_days']),
                                                          choice['a'], choice['b'], choice['c'])
    row['score_api'] = row['POD_api'] * row['PPV_api'] * (1 - row['FAR_api'])
    d85 = d[d['k'] == K_REF]
    if len(d85):
        r85 = d85.sort_values(['score', 'antecedent_days'], ascending=[False, True]).iloc[0]
        row['score_k085'] = r85['score']
        p, f, v = full(K_REF, int(r85['antecedent_days']), r85['a'], r85['b'], r85['c'])
        row['score_api_k085'] = p * v * (1 - f)
    return row, detail


def work(task):
    shi_cd, shi_nm, season, ev, comp, mins = task
    rows, det = [], []
    for ts in TIME_STEP_COLS:
        r, d = fit_case(ev, comp, ts, mins)
        r.update(shi_cd=shi_cd, shi_nm=shi_nm, season=season)
        rows.append(r)
        for x in d:
            x.update(shi_cd=shi_cd, season=season)
        det.extend(d)
    return rows, det


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--criterio', type=int, choices=[1, 4], required=True)
    ap.add_argument('--modo', choices=['anual', 'sazonal'], required=True)
    ap.add_argument('--procs', type=int, default=4)
    args = ap.parse_args()

    ev = pd.read_csv(BASE / 'eventos_subbacia_base.csv', parse_dates=['date'])
    ev['EA'] = ev['n_ocorrencias'] >= args.criterio
    comp = pd.read_csv(BASE / 'subbacia_daily_composite.csv', parse_dates=['date'])
    full_idx = pd.date_range(comp.date.min(), comp.date.max(), freq='D')
    comps = {s: g.set_index('date')['daily_total_mm'].reindex(full_idx) for s, g in comp.groupby('shi_cd')}
    month = ev['date'].dt.month
    ev['season'] = 'Anual'
    if args.modo == 'sazonal':
        ev['season'] = month.map({m: s for s, ms in SEASONS.items() for m in ms})

    tasks = [(s, g['shi_nm'].iloc[0], se, gg, comps[s], MIN[args.modo])
             for s, g in ev.groupby('shi_cd') for se, gg in g.groupby('season')]
    print(f'critério EA >= {args.criterio} | modo {args.modo} | {len(tasks)} tarefas | '
          f'EA={int(ev.EA.sum())} ESA={int((~ev.EA).sum())}', flush=True)
    rows, det = [], []
    with Pool(args.procs) as pool:
        for i, (r, d) in enumerate(pool.imap_unordered(work, tasks), 1):
            rows.extend(r); det.extend(d)
            if i % 10 == 0 or i == len(tasks):
                print(f'  {i}/{len(tasks)}', flush=True)

    out = BASE / f'ea{args.criterio}'
    out.mkdir(exist_ok=True)
    pd.DataFrame(rows).sort_values(['shi_cd', 'season']).to_csv(
        out / f'parametros_{args.modo}.csv', index=False, float_format='%.6f')
    pd.DataFrame(det).to_csv(out / f'metricas_{args.modo}.csv', index=False, float_format='%.6f')
    print('ok ->', out)


if __name__ == '__main__':
    main()
