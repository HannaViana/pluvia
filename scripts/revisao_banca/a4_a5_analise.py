"""
Resumo de A4/A5 a partir de results/revisao_banca/a4a5_grid_long.csv.

Critério de seleção = o do script original (score da curva na zona intermediária,
primeiro máximo na ordem K crescente → n crescente). As métricas reportadas são
do sistema completo (3 zonas + curva).
Gera results/revisao_banca/a4a5_resumo.txt, CSVs auxiliares e duas figuras.
"""

import pathlib
import sys

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.stats import spearmanr

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from common import K_EXT, K_ORIG, OUT_DIR, SUB_DIR

L = pd.read_csv(OUT_DIR / 'a4a5_grid_long.csv')
T = pd.read_csv(OUT_DIR / 'a4a5_thresholds.csv')
L['k'] = L['k'].round(2)
KEY = ['dataset', 'shi_cd', 'ts']
lines = []


def out(s=''):
    print(s)
    lines.append(s)


def select(df, kset):
    d = df[df['k'].isin(kset)].sort_values(KEY + ['k', 'n'])
    return d.loc[d.groupby(KEY)['score'].idxmax()].set_index(KEY)


def pooled(df, pre):
    tp, fp, fn, tn = (df[f'{pre}{x}'].sum() for x in ['TP', 'FP', 'FN', 'TN'])
    pod, far = tp / (tp + fn), fp / (fp + tn)
    ppv = tp / (tp + fp) if tp + fp else 0
    return pod, far, ppv, pod * ppv * (1 - far)


orig = select(L, K_ORIG)
ext = select(L, K_EXT)
k85 = select(L, [0.85])

# --------------------------------------------------------------------------
out('=' * 78)
out('A4 — GRADE DE K AMPLIADA (todo o período, in-sample)')
out('=' * 78)

o_par = pd.read_csv(SUB_DIR / 'api_threshold_parameters_per_subbacia.csv')
lab = dict(zip(['1/6', '1/2', '1', '2', '3', '6', '8', '10', '12', '24'],
               ['15min', '30min', '1h', '2h', '3h', '6h', '8h', '10h', '12h', '24h']))
o_par['ts'] = o_par['time_step'].astype(str).map(lab)
o_par = o_par[o_par['a'].notna()].set_index(['shi_cd', 'ts'])
fo = orig.loc['full']
common = fo.index.intersection(o_par.index)
same = ((fo.loc[common, 'k'].values == o_par.loc[common, 'best_k'].round(2).values) &
        (fo.loc[common, 'n'].values == o_par.loc[common, 'best_antecedent_days'].values))
out(f'Reprodução do ajuste original (grade K original): {same.sum()}/{len(common)} '
    f'combinações com mesmo K e n ({same.mean():.1%}).')
out(f'Sub-bacias com curva ajustada: {fo.index.get_level_values(0).nunique()} '
    f'| combinações sub-bacia x duração: {len(fo)}')

fe = ext.loc['full']
out('\nDistribuição do K ótimo (sub-bacia x duração):')
dist = pd.DataFrame({'grade_original': fo['k'].value_counts().sort_index(),
                     'grade_ampliada': fe['k'].value_counts().sort_index()}).fillna(0).astype(int)
out(dist.to_string())
out(f'\nNa grade original, K = 0,60 (limite inferior) em {np.mean(fo.k == 0.60):.1%} dos casos.')
moved = fo.loc[fo.k == 0.60].index
out(f'Desses casos, com a grade ampliada o ótimo passa para K < 0,60 em '
    f'{np.mean(fe.loc[moved, "k"] < 0.60):.1%}.')
out(f'Na grade ampliada, K no limite inferior (0,30) em {np.mean(fe.k == 0.30):.1%} '
    f'e no superior (0,99) em {np.mean(fe.k == 0.99):.1%}.')

# janela n = 1: K e b confundidos
out(f'\nCasos com janela ótima n = 1: {np.mean(fe.n == 1):.1%} (grade ampliada).')
out('Com n = 1, API = K·P(t−1): K apenas reescala o eixo e se confunde com b '
    '(o ajuste só "vê" o produto b·K). O K escolhido nesses casos não tem leitura física.')

# empates e planura da superfície de score
full = L[L.dataset == 'full']
perk = full.groupby(['shi_cd', 'ts', 'k'])['score'].max().unstack()
best = perk.max(axis=1)
ties = (perk.ge(best.values[:, None] - 1e-9)).sum(axis=1)
rng = best - perk.min(axis=1)
out(f'\nCombinações em que mais de um K atinge o score máximo (empate exato): '
    f'{np.mean(ties > 1):.1%}')
within = (perk.ge(best.values[:, None] * 0.95)).sum(axis=1)
out(f'Mediana do nº de valores de K (de {len(K_EXT)}) com score ≥ 95% do máximo: '
    f'{within.median():.0f}  → superfície de score plana em K.')
out(f'Amplitude mediana do score entre o melhor e o pior K: {rng.median():.3f} '
    f'(score máximo mediano: {best.median():.3f})')

g = pd.DataFrame({'ext': fe['score'], 'orig': fo['score'], 'k85': k85.loc['full', 'score']})
out('\nGanho in-sample de score (zona intermediária) por sub-bacia x duração:')
out(f'  grade original − K fixo 0,85: mediana {(g.orig - g.k85).median():.4f}, '
    f'> 0,005 em {np.mean(g.orig - g.k85 > 0.005):.1%}')
out(f'  grade ampliada − grade original: mediana {(g.ext - g.orig).median():.4f}, '
    f'> 0,005 em {np.mean(g.ext - g.orig > 0.005):.1%}')

# estabilidade de K entre períodos
tr = ext.loc['train']
ci = tr.index.intersection(fe.index)
rho = spearmanr(tr.loc[ci, 'k'], fe.loc[ci, 'k']).correlation
out(f'\nEstabilidade: K escolhido no período de calibração (2015–2021) igual ao do '
    f'período completo em {np.mean(tr.loc[ci, "k"].values == fe.loc[ci, "k"].values):.1%} '
    f'das combinações (Spearman ρ = {rho:.2f}).')

# --------------------------------------------------------------------------
out('\n' + '=' * 78)
out('A5 — VALIDAÇÃO TEMPORAL (calibra 2015-04 → 2021-12, testa 2022-01 → 2024-03)')
out('=' * 78)
Tt = T[T.dataset == 'train'].set_index(['shi_cd', 'ts'])
strategies = {'K fixo 0,85': k85.loc['train'], 'K grade original': orig.loc['train'],
              'K grade ampliada': ext.loc['train']}
idx = strategies['K fixo 0,85'].index
for s in strategies.values():
    idx = idx.intersection(s.index)
idx = idx[(Tt.loc[idx, 'test_n_ea'] > 0).values]
out(f'Combinações sub-bacia x duração com curva e ao menos 1 EA no teste: {len(idx)} '
    f'({idx.get_level_values(0).nunique()} sub-bacias)')
out(f'EA no teste (soma): {int(Tt.loc[idx, "test_n_ea"].sum())} | '
    f'dias no teste: {int(Tt.loc[idx, "test_n"].sum())}')

rows = []
for nm, pre_df, pre_ins, pre_te in [
    ('Só limiar inferior (P5 EA)', Tt.loc[idx], 'lower_', 'test_lower_'),
    ('Só limiar superior (P99 ESA)', Tt.loc[idx], 'upper_', 'test_upper_'),
] + [(k, v.loc[idx], 'ins_', 'test_') for k, v in strategies.items()]:
    ins = pooled(pre_df, pre_ins)
    te = pooled(pre_df, pre_te)
    rows.append(dict(estrategia=nm, POD_cal=ins[0], FAR_cal=ins[1], PPV_cal=ins[2], score_cal=ins[3],
                     POD_teste=te[0], FAR_teste=te[1], PPV_teste=te[2], score_teste=te[3]))
res = pd.DataFrame(rows)
res.to_csv(OUT_DIR / 'a5_validacao_temporal_resumo.csv', index=False)
out('\nMétricas agregadas (soma das matrizes de confusão de todas as combinações):')
out(res.round(3).to_string(index=False))

# melhor duração por sub-bacia escolhida na calibração (como a Tabela 3)
out('\nMelhor duração por sub-bacia escolhida na calibração (como na Tabela 3):')
rows = []
for nm, s in strategies.items():
    d = s.loc[idx].copy()
    d['ins_score_sys'] = d['ins_score']
    b = d.loc[d.groupby(level=0)['ins_score_sys'].idxmax()]
    ins, te = pooled(b, 'ins_'), pooled(b, 'test_')
    rows.append(dict(estrategia=nm, n_subbacias=len(b), score_cal=ins[3], score_teste=te[3],
                     POD_teste=te[0], FAR_teste=te[1], PPV_teste=te[2],
                     score_teste_mediana=b['test_score'].median()))
best_d = pd.DataFrame(rows)
best_d.to_csv(OUT_DIR / 'a5_melhor_duracao_resumo.csv', index=False)
out(best_d.round(3).to_string(index=False))

# teste pareado: K otimizado x K fixo, por combinação
from scipy.stats import wilcoxon
d1 = strategies['K grade original'].loc[idx, 'test_score'] - strategies['K fixo 0,85'].loc[idx, 'test_score']
d2 = strategies['K grade ampliada'].loc[idx, 'test_score'] - strategies['K fixo 0,85'].loc[idx, 'test_score']
for nm, d in [('grade original − K 0,85', d1), ('grade ampliada − K 0,85', d2)]:
    d = d.dropna()
    p = wilcoxon(d[d != 0]).pvalue if (d != 0).sum() > 5 else np.nan
    out(f'Score no teste, {nm}: mediana {d.median():+.4f}, melhora em {np.mean(d > 0):.0%}, '
        f'piora em {np.mean(d < 0):.0%}, Wilcoxon p = {p:.3f}')

(OUT_DIR / 'a4a5_resumo.txt').write_text('\n'.join(lines), encoding='utf-8')

# --------------------------------------------------------------------------
# Figuras
FIG = OUT_DIR / 'figuras'
FIG.mkdir(exist_ok=True)
plt.rcParams.update({'font.size': 9})

fig, axes = plt.subplots(1, 2, figsize=(11, 4), dpi=200)
ax = axes[0]
x = np.arange(len(K_EXT))
ax.bar(x - 0.2, dist['grade_original'].reindex(K_EXT).fillna(0), 0.4, label='Grade original (0,60–0,95)', color='#9ecae1')
ax.bar(x + 0.2, dist['grade_ampliada'].reindex(K_EXT).fillna(0), 0.4, label='Grade ampliada (0,30–0,99)', color='#08519c')
ax.set_xticks(x, [f'{k:.2f}'.replace('.', ',') for k in K_EXT])
ax.set_xlabel('K ótimo')
ax.set_ylabel('Nº de combinações sub-bacia × duração')
ax.set_title('(a) K ótimo: grade original x ampliada')
ax.legend(frameon=False)

ax = axes[1]
norm = perk.div(best, axis=0)
q = norm.quantile([0.1, 0.5, 0.9])
ax.fill_between(K_EXT, q.loc[0.1], q.loc[0.9], color='#9ecae1', alpha=0.6, label='Percentis 10–90')
ax.plot(K_EXT, q.loc[0.5], color='#08519c', marker='o', label='Mediana')
ax.axvspan(0.60, 0.95, color='grey', alpha=0.1, label='Grade original')
ax.set_xlabel('K')
ax.set_ylabel('Score / score máximo da combinação')
ax.set_title('(b) Sensibilidade do score a K (melhor n para cada K)')
ax.set_ylim(0, 1.02)
ax.legend(frameon=False, loc='lower center')
fig.tight_layout()
fig.savefig(FIG / 'A4_distribuicao_e_sensibilidade_K.png', bbox_inches='tight')

fig, ax = plt.subplots(figsize=(8, 4), dpi=200)
m = res.melt(id_vars='estrategia', value_vars=['score_cal', 'score_teste'])
piv = m.pivot(index='estrategia', columns='variable', values='value').reindex(res.estrategia)
y = np.arange(len(piv))
ax.barh(y + 0.2, piv['score_cal'], 0.4, label='Calibração 2015–2021 (in-sample)', color='#bdbdbd')
ax.barh(y - 0.2, piv['score_teste'], 0.4, label='Teste 2022–2024 (fora da amostra)', color='#d95f02')
ax.set_yticks(y, piv.index)
ax.invert_yaxis()
ax.set_xlabel('Score = POD × PPV × (1 − FAR), métricas agregadas')
ax.set_title('A5 — Validação temporal do sistema de limiares')
ax.legend(frameon=False, loc='upper center', bbox_to_anchor=(0.5, -0.18), ncol=2)
fig.tight_layout()
fig.savefig(FIG / 'A5_validacao_temporal.png', bbox_inches='tight')
print('figuras ok')
