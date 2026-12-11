"""
Validação temporal (fora da amostra) dos limiares — dados com ids do Thiessen corrigidos.

Calibração: 16/04/2015 a 31/12/2021 | Teste: 01/01/2022 a 27/03/2024.

Os limiares (inferior P5, superior P99 e curva API) são ajustados SÓ no período de calibração,
com as MESMAS funções dos scripts originais (importadas, não copiadas):
  * sub-bacia: fit_case de 22_ajustar_limiares.py (K otimizado em 7 valores e K fixo em 0,85);
  * estação agregada (33 pluviômetros juntos, K = 0,85): fit_station_timestep de 11_ajustar_limiares_estacao.py.
Depois, os parâmetros congelados são aplicados aos dias do período de teste.

Modelos comparados no teste:
  intensidade  — alerta se I >= limiar inferior (sem API)
  api          — sistema completo: I >= superior → alerta; entre inferior e superior → curva API
  api_k085     — idem, com K fixo em 0,85 (só sub-bacia)

Métricas iguais às da dissertação: POD = TP/(TP+FN), FAR = FP/(FP+TN), PPV = TP/(TP+FP),
score = POD × PPV × (1 − FAR). As tabelas "agregadas" somam TP/FP/FN/TN de todas as unidades.

Saídas (pastas novas; nada existente é sobrescrito):
  data/processed/correcao_thiessen/validacao_temporal/
  results/correcao_thiessen/validacao_temporal/RESUMO_validacao_temporal.md
"""
import importlib.util
import os
import pathlib
import sys
from multiprocessing import Pool

import numpy as np
import pandas as pd

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
BASE = ROOT / 'data/processed/correcao_thiessen'
# Entradas e saídas podem ser trocadas por variáveis de ambiente (para rodar nos dados antigos);
# sem elas, roda a versão corrigida, como na primeira execução.
EST_EVENTS = pathlib.Path(os.environ.get('VT_ESTACAO', BASE / 'estacao_33/api_analysis_events.csv'))
SB_DIR = pathlib.Path(os.environ.get('VT_SUBBACIA', BASE / 'subbacia'))
OUT_DATA = pathlib.Path(os.environ.get('VT_OUT_DATA', BASE / 'validacao_temporal'))
OUT_RES = pathlib.Path(os.environ.get('VT_OUT_RES', ROOT / 'results/correcao_thiessen/validacao_temporal'))
ROTULO = os.environ.get('VT_ROTULO', 'ids do Thiessen corrigidos')
PREF_EST = os.environ.get('VT_PREFIXO_EST', 'estacao33')
TIT_EST = os.environ.get('VT_TITULO_EST', '33 pluviômetros')
CORTE = pd.Timestamp('2022-01-01')
TS = ['I_15min', 'I_30min', 'I_1h', 'I_2h', 'I_3h', 'I_6h', 'I_8h', 'I_10h', 'I_12h', 'I_24h']


def _load(name, fname):
    spec = importlib.util.spec_from_file_location(name, HERE / fname)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


os.environ.setdefault('API_DIR', str(BASE / 'estacao_33'))   # exigido pelo módulo 11 (só leitura)
SB = _load('ajuste_subbacia', '22_ajustar_limiares.py')
ST = _load('ajuste_estacao', '11_ajustar_limiares_estacao.py')


def conf(y, p):
    y = np.asarray(y, bool); p = np.asarray(p, bool)
    return dict(TP=int((y & p).sum()), FP=int((~y & p).sum()), FN=int((y & ~p).sum()), TN=int((~y & ~p).sum()))


def scores(d):
    tp, fp, fn, tn = d['TP'], d['FP'], d['FN'], d['TN']
    pod = tp / (tp + fn) if tp + fn else np.nan
    far = fp / (fp + tn) if fp + tn else np.nan
    ppv = tp / (tp + fp) if tp + fp else np.nan
    sc = pod * ppv * (1 - far) if not any(np.isnan([pod, far, ppv])) else np.nan
    return dict(POD=pod, FAR=far, PPV=ppv, score=sc)


def predict(I, A, lower, upper, a, b, c):
    """Sistema completo: acima do superior → alerta; entre os limiares → curva API; abaixo → sem alerta."""
    pred = I >= upper
    m = (~pred) & (I >= lower)
    if not np.isnan(a):
        pred[m] = I[m] >= a * np.exp(b * A[m]) + c
    else:
        pred[m] = False
    return pred


# ---------------------------------------------------------------------------- sub-bacia
def sb_work(task):
    shi, nome, crit, kset, ev_tr, ev_te, comp = task
    SB.K_VALUES = kset
    out = []
    for ts in TS:
        row, _ = SB.fit_case(ev_tr, comp, ts, SB.MIN['anual'])
        if 'best_k' not in row:
            continue
        k, n = row['best_k'], int(row['best_antecedent_days'])
        for periodo, ev in [('calibracao', ev_tr), ('teste', ev_te)]:
            e = ev[ev[ts].notna()]
            if not len(e):
                continue
            api = SB.api_table(pd.to_datetime(e['date']).values, comp)[(k, n)]
            ok = ~np.isnan(api)
            I, y, A = e[ts].values[ok].astype(float), e['EA'].values[ok], api[ok]
            years = e['date'].dt.year.values[ok]
            p_api = predict(I, A, row['lower_tol'], row['upper_tol'], row['a'], row['b'], row['c'])
            p_int = I >= row['lower_tol']
            for modelo, p in [('api', p_api), ('intensidade', p_int)]:
                base = dict(shi_cd=shi, shi_nm=nome, criterio=crit, kset='otimo' if len(kset) > 1 else 'k085',
                            time_step_col=ts, periodo=periodo, modelo=modelo, best_k=k, n_dias=n,
                            score_cal_meio=row['score'])
                out.append({**base, 'ano': 'todos', **conf(y, p)})
                if periodo == 'teste':
                    for yr in np.unique(years):
                        s = years == yr
                        out.append({**base, 'ano': int(yr), **conf(y[s], p[s])})
    return out


def run_subbacia(procs):
    ev = pd.read_csv(SB_DIR / 'eventos_subbacia_base.csv', parse_dates=['date'])
    comp = pd.read_csv(SB_DIR / 'subbacia_daily_composite.csv', parse_dates=['date'])
    idx = pd.date_range(comp.date.min(), comp.date.max(), freq='D')
    comps = {s: g.set_index('date')['daily_total_mm'].reindex(idx) for s, g in comp.groupby('shi_cd')}
    tasks = []
    for crit in (1, 4):
        e = ev.assign(EA=ev['n_ocorrencias'] >= crit)
        for kset in (SB.K_VALUES, [0.85]):
            for shi, g in e.groupby('shi_cd'):
                tasks.append((shi, g['shi_nm'].iloc[0], crit, list(kset),
                              g[g.date < CORTE], g[g.date >= CORTE], comps[shi]))
    rows = []
    with Pool(procs) as pool:
        for i, r in enumerate(pool.imap_unordered(sb_work, tasks), 1):
            rows.extend(r)
            if i % 25 == 0 or i == len(tasks):
                print(f'  sub-bacia {i}/{len(tasks)}', flush=True)
    return pd.DataFrame(rows)


# ---------------------------------------------------------------------------- estação agregada
def run_estacao():
    ev = pd.read_csv(EST_EVENTS, parse_dates=['date'])
    tr, te = ev[ev.date < CORTE], ev[ev.date >= CORTE]
    rows = []
    for ts, lab in zip(ST.TIME_STEP_COLS, ST.TIME_STEP_LABELS):
        par, _ = ST.fit_station_timestep(tr, ts, lab)
        n = int(par['best_antecedent_days'])
        print(f'  estação agregada {ts}: inf={par["lower_tol"]:.1f} sup={par["upper_tol"]:.1f} n={n}', flush=True)
        for periodo, e in [('calibracao', tr), ('teste', te)]:
            e = e[e[ts].notna()]
            if n:
                e = e[e[f'api_{n}d'].notna()]
                A = e[f'api_{n}d'].values
            else:
                A = np.zeros(len(e))
            I, y = e[ts].values.astype(float), (e['classificacao'] == 'EA').values
            years = e['date'].dt.year.values
            p_api = predict(I, A, par['lower_tol'], par['upper_tol'], par['a'], par['b'], par['c'])
            p_int = I >= par['lower_tol']
            for modelo, p in [('api', p_api), ('intensidade', p_int)]:
                base = dict(time_step_col=ts, periodo=periodo, modelo=modelo, lower_tol=par['lower_tol'],
                            upper_tol=par['upper_tol'], n_dias=n, a=par['a'], b=par['b'], c=par['c'])
                rows.append({**base, 'ano': 'todos', **conf(y, p)})
                if periodo == 'teste':
                    for yr in np.unique(years):
                        s = years == yr
                        rows.append({**base, 'ano': int(yr), **conf(y[s], p[s])})
    return pd.DataFrame(rows)


# ---------------------------------------------------------------------------- resumo
def pooled(df, keys):
    g = df.groupby(keys)[['TP', 'FP', 'FN', 'TN']].sum().reset_index()
    return pd.concat([g, pd.DataFrame([scores(r) for _, r in g.iterrows()])], axis=1)


def md(df):
    cols = [str(c) for c in df.columns]
    rows = [' | '.join(str(v) for v in r) for r in df.astype(object).values]
    return chr(10).join(['| ' + ' | '.join(cols) + ' |', '|' + '---|' * len(cols)] + ['| ' + r + ' |' for r in rows])


def fmt(df, cols):
    d = df.copy()
    for c in ['POD', 'FAR', 'PPV', 'score']:
        d[c] = d[c].map(lambda v: '—' if pd.isna(v) else f'{v:.3f}')
    return md(d[cols])


def main():
    procs = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    OUT_DATA.mkdir(parents=True, exist_ok=False)   # falha se a pasta já existir: nada é sobrescrito
    OUT_RES.mkdir(parents=True, exist_ok=False)

    print(f'Estação agregada ({TIT_EST}) — {EST_EVENTS}', flush=True)
    st = run_estacao()
    st.to_csv(OUT_DATA / f'{PREF_EST}_agregado_confusao.csv', index=False, float_format='%.6f')

    print('Sub-bacias (anual, EA >= 1 e >= 4)', flush=True)
    sb = run_subbacia(procs)
    sb.to_csv(OUT_DATA / 'subbacia_confusao.csv', index=False)

    L = [f'# Validação temporal dos limiares ({ROTULO})', '', f'Entradas: {EST_EVENTS}; {SB_DIR}', '',
         'Calibração: 16/04/2015 a 31/12/2021. Teste: 01/01/2022 a 27/03/2024.',
         'Os parâmetros foram ajustados só na calibração e aplicados sem alteração ao teste.',
         'As métricas somam TP, FP, FN e TN de todas as unidades. A FAR segue a definição do código: FP/(FP+TN).', '']

    s_all = st[st.ano == 'todos']
    t = pooled(s_all, ['time_step_col', 'modelo', 'periodo'])
    t['time_step_col'] = pd.Categorical(t['time_step_col'], TS, ordered=True)
    t = t.sort_values(['time_step_col', 'modelo', 'periodo'])
    t.to_csv(OUT_DATA / f'{PREF_EST}_agregado_metricas.csv', index=False, float_format='%.6f')
    L += [f'## 1. Estação agregada ({TIT_EST}, EA ≥ 4, K = 0,85)', '',
          fmt(t, ['time_step_col', 'modelo', 'periodo', 'TP', 'FP', 'FN', 'TN', 'POD', 'FAR', 'PPV', 'score']), '']
    sy = pooled(st[(st.ano != 'todos') & (st.time_step_col == 'I_1h')], ['modelo', 'ano'])
    L += ['Teste por ano (1 h):', '', fmt(sy, ['modelo', 'ano', 'TP', 'FP', 'FN', 'TN', 'POD', 'FAR', 'PPV', 'score']), '']

    for crit in (1, 4):
        d = sb[(sb.criterio == crit) & (sb.ano == 'todos')]
        t = pooled(d, ['kset', 'time_step_col', 'modelo', 'periodo'])
        t['time_step_col'] = pd.Categorical(t['time_step_col'], TS, ordered=True)
        t = t.sort_values(['kset', 'time_step_col', 'modelo', 'periodo'])
        t.to_csv(OUT_DATA / f'subbacia_ea{crit}_metricas.csv', index=False, float_format='%.6f')
        n_sb = d[d.kset == 'otimo'].shi_cd.nunique()
        L += [f'## 2.{crit} Sub-bacias, EA ≥ {crit} (anual): {n_sb} sub-bacias com limiar ajustado na calibração', '',
              fmt(t[t.kset == 'otimo'], ['time_step_col', 'modelo', 'periodo', 'TP', 'FP', 'FN', 'TN',
                                         'POD', 'FAR', 'PPV', 'score']), '']
        k = t[(t.periodo == 'teste') & (t.modelo == 'api')].pivot(index='time_step_col', columns='kset', values='score')
        L += [f'K otimizado × K = 0,85, score no teste (EA ≥ {crit}):', '', md(k.round(3).reset_index()), '']
        y = pooled(sb[(sb.criterio == crit) & (sb.kset == 'otimo') & (sb.ano != 'todos') & (sb.time_step_col == 'I_1h')],
                   ['modelo', 'ano'])
        L += [f'Teste por ano (1 h, EA ≥ {crit}):', '', fmt(y, ['modelo', 'ano', 'TP', 'FP', 'FN', 'TN',
                                                               'POD', 'FAR', 'PPV', 'score']), '']

    (OUT_RES / 'RESUMO_validacao_temporal.md').write_text('\n'.join(L), encoding='utf-8')
    print('ok ->', OUT_RES / 'RESUMO_validacao_temporal.md')


if __name__ == '__main__':
    main()
