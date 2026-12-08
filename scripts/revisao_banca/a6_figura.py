"""Figura do A6: limiar inferior sazonal x anual nos mesmos dias (in-sample e fora da amostra)."""
import pathlib
import sys

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from common import OUT_DIR

r = pd.read_csv(OUT_DIR / 'a6_resumo.csv')
r = r[r.limiar == 'low']
nomes = {'Verao': 'Verão', 'Outono': 'Outono', 'Inverno': 'Inverno', 'Primavera': 'Primavera'}
fig, axes = plt.subplots(2, 2, figsize=(11, 6.5), dpi=200, sharey='row')
for j, an in enumerate(['in-sample, mesmos dias', 'fora da amostra (2022-24)']):
    d = r[r.analise == an].set_index('estacao').reindex(list(nomes))
    x = np.arange(len(d))
    for i, met in enumerate(['POD', 'FAR']):
        ax = axes[i, j]
        ax.bar(x - 0.2, d[f'{met}_anual'], 0.4, label='Limiar anual', color='#bdbdbd')
        ax.bar(x + 0.2, d[f'{met}_sazonal'], 0.4, label='Limiar sazonal', color='#2171b5')
        for xi, p in zip(x, d[f'p_wilcoxon_{met}']):
            if pd.notna(p):
                ax.text(xi, 1.01, f'p={p:.2g}', ha='center', fontsize=7)
        ax.set_xticks(x, [f'{nomes[s]}\n({int(n)} pares)' for s, n in zip(d.index, d.n_pares)])
        ax.set_ylim(0, 1.08)
        ax.set_ylabel(f'{met} médio')
        ax.set_title(f'{met} — {an}')
axes[0, 0].legend(frameon=False, loc='lower left')
fig.suptitle('A6 — Limiar inferior anual x sazonal, aplicados aos mesmos dias da estação', fontsize=11)
fig.tight_layout()
fig.savefig(OUT_DIR / 'figuras' / 'A6_sazonal_x_anual_pareado.png', bbox_inches='tight')
print('ok')
