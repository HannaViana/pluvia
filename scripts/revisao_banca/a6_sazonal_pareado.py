"""
A6 — Comparação sazonal x anual nas MESMAS sub-bacias e nos MESMOS dias.

A Tabela 4 da dissertação compara a média anual (390 ajustes, 39 sub-bacias,
dias do ano todo) com a média de inverno (126 ajustes, 13 sub-bacias, só dias de
inverno). Aqui, para cada combinação sub-bacia x estação x duração que tem ajuste
sazonal, aplicamos aos mesmos dias daquela estação:
  (i)  o limiar sazonal (como na Tabela 4)
  (ii) o limiar anual da mesma sub-bacia/duração
e comparamos de forma pareada (Wilcoxon), tanto para o limiar inferior quanto
para o sistema completo (3 zonas + curva API).

Parte 2: validação temporal simples do limiar inferior (calibra até 2021,
testa em 2022-2024), sazonal x anual, nos mesmos dias de teste.

Saídas: results/revisao_banca/a6_*.csv
"""

import sys

import numpy as np
import pandas as pd
from scipy.stats import wilcoxon

sys.path.insert(0, str(__import__('pathlib').Path(__file__).parent))
from common import (OUT_DIR, SUB_DIR, TS_COLS, TS_LABELS, antecedent_matrix,
                    api_from_matrix, load_daily, load_events, metrics, predict_system,
                    tolerance_thresholds)

LAB = dict(zip(['1/6', '1/2', '1', '2', '3', '6', '8', '10', '12', '24'], TS_LABELS))
COL = dict(zip(TS_LABELS, TS_COLS))
ORDER = ['Verao', 'Outono', 'Inverno', 'Primavera']
SPLIT = pd.Timestamp('2022-01-01')


def load_params(name):
    p = pd.read_csv(SUB_DIR / name)
    p['ts'] = p['time_step'].astype(str).map(LAB)
    return p


def paired_in_sample(ev, daily):
    ann = load_params('api_threshold_parameters_per_subbacia.csv').set_index(['shi_cd', 'ts'])
    sea = load_params('api_threshold_parameters_seasonal.csv')
    sea = sea[sea['lower_tol'].notna()]

    rows = []
    for shi, g in sea.groupby('shi_cd'):
        es = ev[ev['shi_cd'] == shi].reset_index(drop=True)
        P = antecedent_matrix(es, daily[daily['shi_cd'] == shi])
        for _, r in g.iterrows():
            if (shi, r['ts']) not in ann.index:
                continue
            a = ann.loc[(shi, r['ts'])]
            col = COL[r['ts']]
            m = ((es['season'] == r['season']) & es[col].notna()).values
            I, y, Pm = es.loc[m, col].values, es.loc[m, 'y'].values, P[m]
            out = dict(shi_cd=shi, shi_nm=r['shi_nm'], season=r['season'], ts=r['ts'],
                       n=len(y), n_ea=int(y.sum()), has_curve_sea=np.isfinite(r['a']),
                       has_curve_ann=np.isfinite(a['a']))
            for tag, par in [('sea', r), ('ann', a)]:
                low = metrics(y, (I >= par['lower_tol']).astype(int))
                out.update({f'{tag}_low_{k}': v for k, v in low.items()})
                if np.isfinite(par['a']):
                    api = api_from_matrix(Pm, par['best_k'], int(par['best_antecedent_days']))
                    pred = predict_system(I, api, par['upper_tol'], par['lower_tol'],
                                          par['a'], par['b'], par['c'])
                    out.update({f'{tag}_sys_{k}': v for k, v in metrics(y, pred).items()})
            rows.append(out)
    return pd.DataFrame(rows)


def summarize(df, prefix_pairs, label):
    res = []
    for season in ORDER:
        d = df[df['season'] == season]
        for comp in prefix_pairs:
            dd = d.dropna(subset=[f'sea_{comp}_FAR', f'ann_{comp}_FAR'])
            if dd.empty:
                continue
            row = dict(analise=label, estacao=season, limiar=comp, n_pares=len(dd),
                       n_subbacias=dd['shi_cd'].nunique())
            for m in ['POD', 'FAR', 'PPV', 'score']:
                row[f'{m}_sazonal'] = dd[f'sea_{comp}_{m}'].mean()
                row[f'{m}_anual'] = dd[f'ann_{comp}_{m}'].mean()
            diff = dd[f'sea_{comp}_FAR'] - dd[f'ann_{comp}_FAR']
            row['p_wilcoxon_FAR'] = wilcoxon(diff).pvalue if (diff != 0).sum() >= 5 else np.nan
            diffp = dd[f'sea_{comp}_POD'] - dd[f'ann_{comp}_POD']
            row['p_wilcoxon_POD'] = wilcoxon(diffp).pvalue if (diffp != 0).sum() >= 5 else np.nan
            # métricas agregadas (soma das matrizes de confusão)
            for tag, nm in [('sea', 'sazonal'), ('ann', 'anual')]:
                tp, fp, fn, tn = (dd[f'{tag}_{comp}_{x}'].sum() for x in ['TP', 'FP', 'FN', 'TN'])
                row[f'POD_pool_{nm}'] = tp / (tp + fn)
                row[f'FAR_pool_{nm}'] = fp / (fp + tn)
                row[f'PPV_pool_{nm}'] = tp / (tp + fp) if tp + fp else 0
            res.append(row)
    return pd.DataFrame(res)


def temporal_lower(ev):
    """Limiar inferior: calibra em <2022, testa em >=2022, sazonal x anual."""
    rows = []
    for shi, es in ev.groupby('shi_cd'):
        tr, te = es[es['date'] < SPLIT], es[es['date'] >= SPLIT]
        for col, lab in zip(TS_COLS, TS_LABELS):
            t = tr[tr[col].notna()]
            if len(t) < 10 or t['y'].sum() < 2 or (t['y'] == 0).sum() < 2:
                continue
            up_a, lo_a = tolerance_thresholds(t.loc[t.y == 1, col].values, t.loc[t.y == 0, col].values)
            for season in ORDER:
                ts_ = t[t['season'] == season]
                if len(ts_) < 10 or ts_['y'].sum() < 3 or (ts_['y'] == 0).sum() < 3:
                    continue
                up_s, lo_s = tolerance_thresholds(ts_.loc[ts_.y == 1, col].values,
                                                  ts_.loc[ts_.y == 0, col].values)
                v = te[(te['season'] == season) & te[col].notna()]
                if v.empty:
                    continue
                I, y = v[col].values, v['y'].values
                out = dict(shi_cd=shi, season=season, ts=lab, test_n=len(y), test_n_ea=int(y.sum()))
                for tag, lo in [('sea', lo_s), ('ann', lo_a)]:
                    out.update({f'{tag}_low_{k}': x for k, x in metrics(y, (I >= lo).astype(int)).items()})
                rows.append(out)
    return pd.DataFrame(rows)


def main():
    ev, daily = load_events(), load_daily()

    pares = paired_in_sample(ev, daily)
    pares.to_csv(OUT_DIR / 'a6_pares_in_sample.csv', index=False)
    s1 = summarize(pares, ['low', 'sys'], 'in-sample, mesmos dias')

    # referência "como na Tabela 4" restrita às 13 sub-bacias com ajuste de inverno
    ann = load_params('api_threshold_parameters_per_subbacia.csv')
    inv_subs = pares.loc[pares['season'] == 'Inverno', 'shi_cd'].unique()
    ref = pd.DataFrame([
        dict(conjunto='Anual, todas (Tabela 4)', n=ann['lower_tol'].notna().sum(),
             POD=ann['POD_lower_tol'].mean(), FAR=ann['FAR_lower_tol'].mean()),
        dict(conjunto='Anual, só as 13 sub-bacias de inverno', n=ann[ann.shi_cd.isin(inv_subs)]['lower_tol'].notna().sum(),
             POD=ann[ann.shi_cd.isin(inv_subs)]['POD_lower_tol'].mean(),
             FAR=ann[ann.shi_cd.isin(inv_subs)]['FAR_lower_tol'].mean()),
    ])
    ref.to_csv(OUT_DIR / 'a6_referencia_tabela4.csv', index=False)

    temp = temporal_lower(ev)
    temp.to_csv(OUT_DIR / 'a6_validacao_temporal_limiar_inferior.csv', index=False)
    s2 = summarize(temp.dropna(subset=['sea_low_POD']), ['low'], 'fora da amostra (2022-24)')

    resumo = pd.concat([s1, s2], ignore_index=True)
    resumo.to_csv(OUT_DIR / 'a6_resumo.csv', index=False)
    pd.set_option('display.width', 250)
    print(ref.round(3).to_string(index=False))
    print(resumo.round(3).to_string(index=False))


if __name__ == '__main__':
    main()
