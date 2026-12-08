"""
Etapa 3 — Gera todos os números da Seção 4.5 da dissertação a partir dos CSVs
das etapas 1 e 2, para os critérios EA >= 1 e EA >= 4.

Saída: data/processed/reproducao_subbacia/numeros_secao_4_5.md
"""

import pathlib

import numpy as np
import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[2]
BASE = ROOT / 'data/processed/correcao_thiessen/subbacia'
SEASONS = ['Verao', 'Outono', 'Inverno', 'Primavera']
DUR = {'I_15min': '15 min', 'I_30min': '30 min', 'I_1h': '1 h', 'I_2h': '2 h', 'I_3h': '3 h',
       'I_6h': '6 h', 'I_8h': '8 h', 'I_10h': '10 h', 'I_12h': '12 h', 'I_24h': '24 h'}
L = []


def p(s=''):
    L.append(s)


def f(x, d=3):
    return '—' if pd.isna(x) else f'{x:.{d}f}'.replace('.', ',')


def pct(x):
    return f'{100 * x:.0f}%'


def table(df):
    p('| ' + ' | '.join(df.columns) + ' |')
    p('|' + '---|' * len(df.columns))
    for _, r in df.iterrows():
        p('| ' + ' | '.join(str(v) for v in r.values) + ' |')
    p()


def k_block(fit, titulo):
    n = len(fit)
    ind = fit['k_indiferente'].astype(bool)
    sens = fit[~ind]
    p(f'**{titulo}** — {n} casos com curva ajustada')
    p(f'- K indiferente (os 7 valores de K empatam no score máximo): {ind.sum()} ({pct(ind.mean())})')
    p(f'- K sensível: {len(sens)} ({pct(1 - ind.mean())})')
    p(f'- Janela indiferente (todas as janelas empatam com o K escolhido): '
      f'{int(fit.n_indiferente.astype(bool).sum())} ({pct(fit.n_indiferente.astype(bool).mean())})')
    rows = []
    for k in [0.60, 0.70, 0.75, 0.80, 0.85, 0.90, 0.95]:
        rows.append([f(k, 2), int(np.isclose(sens.best_k, k).sum()),
                     pct(np.isclose(sens.best_k, k).mean()) if len(sens) else '—',
                     int(np.isclose(fit.k_regra_antiga, k).sum()), pct(np.isclose(fit.k_regra_antiga, k).mean())])
    table(pd.DataFrame(rows, columns=['K', 'casos sensíveis (regra nova)', '% sensíveis',
                                      'todos os casos (regra antiga)', '% (regra antiga)']))
    p(f'- Janela antecedente escolhida: média {f(fit.best_antecedent_days.mean(), 1)} dias; '
      f'moda {int(fit.best_antecedent_days.mode().iloc[0])} dia(s); '
      f'nos casos com K sensível: média {f(sens.best_antecedent_days.mean(), 1)} dias')
    p()


def criterio(c):
    d = BASE / f'ea{c}'
    an = pd.read_csv(d / 'parametros_anual.csv')
    sz = pd.read_csv(d / 'parametros_sazonal.csv')
    p(f'## Critério EA ≥ {c} ocorrência(s) por sub-bacia-dia')
    p()

    # ---------------- anual
    lt = an[an['lower_tol'].notna()]
    fit = an[an['best_k'].notna()].copy()
    p('### Anual')
    p(f'- Sub-bacias com limiares inferior/superior: {lt.shi_cd.nunique()} ({len(lt)} casos sub-bacia × duração)')
    p(f'- Sub-bacias com curva API ajustada: {fit.shi_cd.nunique()} ({len(fit)} casos)')
    p(f'- Limiar inferior (tolerância), média dos casos: POD {f(lt.POD_lower_tol.mean())}, '
      f'FAR {f(lt.FAR_lower_tol.mean())}, PPV {f(lt.PPV_lower_tol.mean())}; '
      f'casos com FAR < 0,60: {pct((lt.FAR_lower_tol < 0.6).mean())}')
    p(f'- Sistema completo (limiares + curva API), faixa entre casos: POD {f(fit.POD_api.min())}–{f(fit.POD_api.max())}, '
      f'FAR {f(fit.FAR_api.min())}–{f(fit.FAR_api.max())}, PPV {f(fit.PPV_api.min())}–{f(fit.PPV_api.max())}')
    p()
    k_block(fit, 'Distribuição de K (anual)')

    fit['ganho'] = fit['score_api'] - fit['score_api_k085']
    g = fit.groupby('shi_nm')['ganho'].max().sort_values(ascending=False)
    p(f'- Ganho do sistema completo com K otimizado vs. K = 0,85 (máximo por sub-bacia): '
      f'{int((g > 0.005).sum())} sub-bacias com ganho > 0,005; '
      f'{int((g.abs() <= 1e-9).sum())} sem ganho algum')
    if (g > 0.005).any():
        p('  - maiores ganhos: ' + '; '.join(f'{n} (+{f(v)})' for n, v in g.head(5).items()))
    p()
    best = fit.loc[fit.groupby('shi_cd')['score_api'].idxmax()].sort_values('score_api', ascending=False)
    p('**Tabela 3 — melhor duração por sub-bacia (ordenado pelo score do sistema completo), top 12**')
    p()
    t = best.head(12)
    table(pd.DataFrame({
        'Sub-bacia': t.shi_nm, 'Duração': t.time_step_col.map(DUR), 'Dias API': t.best_antecedent_days,
        'K': [('indif. (0,85)' if ki else f(k, 2)) for k, ki in zip(t.best_k, t.k_indiferente.astype(bool))],
        'POD': t.POD_api.map(f), 'FAR': t.FAR_api.map(f), 'PPV': t.PPV_api.map(f), 'Score': t.score_api.map(f),
        'EA': t.n_ea, 'ESA': t.n_esa}))

    # ---------------- sazonal
    p('### Sazonal')
    lts = sz[sz['lower_tol'].notna()]
    fits = sz[sz['best_k'].notna()]
    p(f'- Combinações sub-bacia × estação × duração avaliadas: {len(sz)}; com limiares: {len(lts)} '
      f'({pct(len(lts) / len(sz))}); com curva API: {len(fits)}')
    p()
    ann = lt.set_index(['shi_cd', 'time_step_col'])
    rows = []
    for s in SEASONS:
        x = lts[lts.season == s]
        y = fits[fits.season == s]
        j = x.set_index(['shi_cd', 'time_step_col'])[['lower_tol']].join(ann[['lower_tol']], rsuffix='_anual').dropna()
        sc = x.POD_lower_tol * x.PPV_lower_tol * (1 - x.FAR_lower_tol)
        rows.append([s, x.shi_cd.nunique(), len(x), int(sz[sz.season == s].groupby('shi_cd').n_ea.max().sum()),
                     f(x.POD_lower_tol.mean()), f(x.FAR_lower_tol.mean()), f(x.PPV_lower_tol.mean()), f(sc.mean()),
                     pct((x.FAR_lower_tol < 0.6).mean()) if len(x) else '—',
                     pct((j.lower_tol > j.lower_tol_anual).mean()) if len(j) else '—',
                     pct(y.k_indiferente.astype(bool).mean()) if len(y) else '—',
                     f(y.best_antecedent_days.mean(), 1)])
    sc_a = lt.POD_lower_tol * lt.PPV_lower_tol * (1 - lt.FAR_lower_tol)
    rows.append(['Anual (ref.)', lt.shi_cd.nunique(), len(lt), int(an.groupby('shi_cd').n_ea.max().sum()),
                 f(lt.POD_lower_tol.mean()), f(lt.FAR_lower_tol.mean()), f(lt.PPV_lower_tol.mean()), f(sc_a.mean()),
                 pct((lt.FAR_lower_tol < 0.6).mean()), '—',
                 pct(fit.k_indiferente.astype(bool).mean()), f(fit.best_antecedent_days.mean(), 1)])
    p('**Tabela 4 — desempenho médio do limiar inferior por estação do ano**')
    p()
    table(pd.DataFrame(rows, columns=['Estação', 'Sub-bacias', 'Casos', 'Dias EA', 'POD', 'FAR', 'PPV', 'Score',
                                      'FAR<0,60', 'Limiar > anual', 'K indiferente', 'Janela média (d)']))
    for s in SEASONS:
        y = fits[fits.season == s]
        if len(y):
            k_block(y, f'Distribuição de K — {s}')
    w = lts[lts.season == 'Inverno'].groupby('shi_nm').FAR_lower_tol.mean()
    a = lt.groupby('shi_nm').FAR_lower_tol.mean()
    dd = (w - a).dropna().sort_values()
    if len(dd):
        p('- Maiores reduções de FAR no inverno vs. anual: ' +
          '; '.join(f'{n} ({f(a[n])} → {f(w[n])})' for n in dd.index[:4]))
    nsub = an.shi_cd.nunique()
    p(f'- Sub-bacias sem ajuste no inverno (mínimo de 3 EA e 3 ESA): '
      f'{nsub - lts[lts.season == "Inverno"].shi_cd.nunique()} de {nsub}')
    p()
    return dict(c=c, sub_lim=lt.shi_cd.nunique(), sub_api=fit.shi_cd.nunique(), casos=len(fit),
                kind=fit.k_indiferente.astype(bool).mean(), far=lt.FAR_lower_tol.mean(), pod=lt.POD_lower_tol.mean(),
                far_inv=lts[lts.season == 'Inverno'].FAR_lower_tol.mean(),
                sub_inv=lts[lts.season == 'Inverno'].shi_cd.nunique())


def main():
    p('# Números da Seção 4.5 — reprodução por sub-bacia')
    p()
    p('Gerado por `scripts/reproducao_subbacia/03_resumo_numeros.py`. Não editar à mão.')
    p()
    fl = pd.read_csv(BASE / 'fluxo_ocorrencias.csv')
    w = pd.read_csv(BASE / 'subbacia_weights.csv')
    p('## Fluxo das ocorrências e cobertura')
    p()
    table(fl.assign(n=fl.n.map(lambda v: f'{v:,}'.replace(',', '.'))))
    p(f'- Pares estação–sub-bacia: {len(w)}, em {w.shi_cd.nunique()} sub-bacias')
    p()
    res = [criterio(c) for c in (1, 4)]
    p('## Comparação EA ≥ 1 × EA ≥ 4')
    p()
    table(pd.DataFrame([[f'≥ {r["c"]}', r['sub_lim'], r['sub_api'], r['casos'], f(r['pod']), f(r['far']),
                         pct(r['kind']), f(r['far_inv']), r['sub_inv']] for r in res],
                       columns=['Critério EA', 'Sub-bacias c/ limiares', 'Sub-bacias c/ curva API', 'Casos c/ curva',
                                'POD limiar inf.', 'FAR limiar inf.', 'K indiferente', 'FAR inverno', 'Sub-bacias inverno']))
    out = BASE / 'numeros_secao_4_5.md'
    out.write_text('\n'.join(L), encoding='utf-8')
    print('salvo em', out)


if __name__ == '__main__':
    main()
