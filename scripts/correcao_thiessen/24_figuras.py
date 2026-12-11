"""
Etapa 4 — Figuras 18 a 22 e Tabelas 3 e 4 da Seção 4.5 com os resultados da
reprodução (etapas 1 a 3).

As figuras são montadas pelas mesmas funções de scripts/charts/v1 (chart_19 a
chart_23) e traduzidas por scripts/charts/v1_pt/traducao_pt.py. Só a fonte dos
dados muda:

- eventos: eventos_subbacia_base.csv, classificados EA/ESA pelo critério;
- parâmetros: ea{1,4}/parametros_{anual,sazonal}.csv;
- API: calculado da série composta como no ajuste (dia faltante -> API NaN).

Mudanças de conteúdo em relação às figuras antigas:
- painéis com K indiferente (os 7 valores empatam) mostram "K indif." em vez
  de um valor de K;
- Figura 20c separa K indiferente, empate parcial e K único, em vez de
  empilhar o "K ótimo" de todos os casos (o que reproduzia o artefato do
  desempate);
- Figura 22 indica janela e K em cada painel;
- Tabelas 3 e 4 são calculadas dos CSVs (antes os valores estavam digitados).

Uso (a partir da raiz do repositório):
    python scripts/reproducao_subbacia/04_figuras.py [--criterio 1] [--subbacia 50]
"""

import argparse
import os
import pathlib
import sys

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[2]
os.chdir(ROOT)
sys.path.insert(0, str(ROOT / 'scripts/charts/v1'))
sys.path.insert(0, str(ROOT / 'scripts/charts/v1_pt'))

import chart_19_api_alert_zones_per_subbacia_v2 as c19  # noqa: E402
import chart_20_api_id_thresholds_per_subbacia_v2 as c20  # noqa: E402
import chart_21_seasonal_thresholds as c21  # noqa: E402
import chart_22_seasonal_id_thresholds_per_subbacia as c22  # noqa: E402
import chart_23_seasonal_alert_zones_per_subbacia as c23  # noqa: E402
import traducao_pt  # noqa: E402
from config import COLORS, FONT_SIZES, setup_plot_style  # noqa: E402

BASE = ROOT / 'data/processed/correcao_thiessen/subbacia'
SEASONS = ['Verao', 'Outono', 'Inverno', 'Primavera']
MONTH_TO_SEASON = {12: 'Verao', 1: 'Verao', 2: 'Verao', 3: 'Outono', 4: 'Outono', 5: 'Outono',
                   6: 'Inverno', 7: 'Inverno', 8: 'Inverno', 9: 'Primavera', 10: 'Primavera',
                   11: 'Primavera'}
TS = c19.TIME_STEP_COLS
DUR_PT = {'I_15min': '15 min', 'I_30min': '30 min', 'I_1h': '1 h', 'I_2h': '2 h', 'I_3h': '3 h',
          'I_6h': '6 h', 'I_8h': '8 h', 'I_10h': '10 h', 'I_12h': '12 h', 'I_24h': '24 h'}

# Textos novos que traducao_pt ainda não conhece
traducao_pt.EXATOS.update({
    '(c) Identifiability of K by season': '(c) Identificação de K por estação',
    '% of cases with API curve': '% dos casos com curva API',
})


# ---------------------------------------------------------------------------
# Dados
# ---------------------------------------------------------------------------

def carregar(criterio):
    eventos = pd.read_csv(BASE / 'eventos_subbacia_base.csv', parse_dates=['date'])
    eventos['classificacao'] = np.where(eventos['n_ocorrencias'] >= criterio, 'EA', 'ESA')
    eventos['season'] = eventos['date'].dt.month.map(MONTH_TO_SEASON)
    composto = pd.read_csv(BASE / 'subbacia_daily_composite.csv', parse_dates=['date'])
    anual = pd.read_csv(BASE / f'ea{criterio}/parametros_anual.csv')
    sazonal = pd.read_csv(BASE / f'ea{criterio}/parametros_sazonal.csv')
    eventos = api_para_k(eventos, composto, 0.85, sufixo='api_{n}d')  # fallback dos scripts
    return eventos, composto, anual, sazonal


def api_para_k(eventos, composto, k, sufixo='_api_{n}d'):
    """API_n = sum_{i=1..n} K^i P(t-i), como no ajuste: qualquer dia faltante -> NaN."""
    out = eventos.copy()
    serie = composto.set_index(['shi_cd', 'date'])['daily_total_mm']
    acum = np.zeros(len(out))
    for i in range(1, 11):
        chave = pd.MultiIndex.from_arrays([out['shi_cd'], out['date'] - pd.Timedelta(days=i)])
        acum = acum + k ** i * serie.reindex(chave).to_numpy()  # NaN se faltar
        out[sufixo.format(n=i)] = acum
    return out


# ---------------------------------------------------------------------------
# Figuras
# ---------------------------------------------------------------------------

def _marcar_k(ax, linha):
    """Substitui o K do título/caixa por 'K indif.' quando os 7 valores empatam."""
    if not bool(linha.get('k_indiferente', False)):
        return
    for t in [ax.title] + list(ax.texts):
        s = t.get_text()
        if 'K=' in s:
            t.set_text(s.replace(f'K={linha.best_k:.2f}', 'K indif.'))


def construtores(criterio, sb):
    eventos, composto, anual, sazonal = carregar(criterio)
    ev_sb = eventos[eventos.shi_cd == sb].copy()
    comp_sb = composto[composto.shi_cd == sb].copy()
    an_sb = anual[anual.shi_cd == sb]
    sz_sb = sazonal[sazonal.shi_cd == sb]
    nome = an_sb.shi_nm.iloc[0]

    # API idêntico ao do ajuste nas funções originais
    c19.compute_api_for_k = lambda ev, daily, k: api_para_k(ev, daily, k)
    c23.compute_api_for_k = lambda ev, daily, k: api_para_k(ev, daily, k)

    def fig_18():
        fig = c19.create_alert_zone_chart_for_subbacia(sb, nome, ev_sb, an_sb, comp_sb)
        for ax, ts in zip(fig.axes, TS):
            linha = an_sb[an_sb.time_step_col == ts]
            if len(linha) and pd.notna(linha.best_k.iloc[0]):
                _marcar_k(ax, linha.iloc[0])
        return fig

    def fig_19():
        return c20.create_id_threshold_chart_for_subbacia(sb, nome, ev_sb, an_sb)

    def fig_20():
        setup_plot_style()
        validos = sazonal[sazonal.upper_tol.notna() & sazonal.POD_lower_tol.notna()]
        av = anual[anual.upper_tol.notna() & anual.POD_lower_tol.notna()]
        fig, axes = plt.subplots(1, 3, figsize=(20, 7))
        c21.panel_a_metrics(axes[0], validos, av)
        c21.panel_b_thresholds(axes[1], validos, av)
        painel_c_identificacao_k(axes[2], sazonal, anual)
        plt.tight_layout()
        return fig

    def fig_21():
        return c22.create_chart_for_subbacia(sb, nome, ev_sb, sz_sb)

    def fig_22():
        fig = c23.create_chart_for_subbacia(sb, nome, ev_sb, sz_sb, comp_sb)
        for r, ts in enumerate(TS):
            for c, s in enumerate(SEASONS):
                linha = sz_sb[(sz_sb.season == s) & (sz_sb.time_step_col == ts)]
                if not len(linha) or pd.isna(linha.best_k.iloc[0]):
                    continue
                linha = linha.iloc[0]
                k = 'K indif.' if bool(linha.k_indiferente) else f'K={linha.best_k:.2f}'
                fig.axes[r * 4 + c].text(
                    0.97, 0.95, f'{int(linha.best_antecedent_days)}d, {k}',
                    transform=fig.axes[r * 4 + c].transAxes, ha='right', va='top', fontsize=7,
                    bbox=dict(boxstyle='round,pad=0.2', facecolor='white', alpha=0.8))
        return fig

    tag = f'subbacia_{sb:03d}'
    return [
        (fig_18, None, f'Figura_18_zonas_alerta_API_K_otimizado_{tag}.png', 300),
        (fig_19, None, f'Figura_19_limiares_ID_K_otimizado_{tag}.png', 300),
        (fig_20, None, 'Figura_20_resumo_sazonal_limiares_API.png', 300),
        (fig_21, None, f'Figura_21_limiares_ID_sazonais_{tag}.png', 300),
        (fig_22, None, f'Figura_22_zonas_alerta_API_sazonais_{tag}.png', 150),
    ], anual, sazonal


def painel_c_identificacao_k(ax, sazonal, anual):
    """Barras empilhadas: K indiferente | empate parcial | K único (por valor de K)."""
    grupos = [('Verao', 'Summer\n(DJF)'), ('Outono', 'Autumn\n(MAM)'), ('Inverno', 'Winter\n(JJA)'),
              ('Primavera', 'Spring\n(SON)'), ('Anual', 'Annual')]
    dados = []
    for s, _ in grupos:
        d = anual if s == 'Anual' else sazonal[sazonal.season == s]
        d = d[d.best_k.notna()]
        n_emp = d.k_empatados.astype(str).str.count(';') + 1
        ind = d.k_indiferente.astype(bool)
        parcial = ~ind & (n_emp > 1)
        unico = d[~ind & (n_emp == 1)]
        dados.append(dict(n=len(d), ind=ind.mean() * 100, parcial=parcial.mean() * 100,
                          unicos={k: np.isclose(unico.best_k, k).sum() / len(d) * 100
                                  for k in c21.K_VALUES}))
    x = np.arange(len(grupos))
    base = np.zeros(len(grupos))
    ax.bar(x, [d['ind'] for d in dados], 0.6, color='#bdbdbd', label='K indifferent')
    base += [d['ind'] for d in dados]
    ax.bar(x, [d['parcial'] for d in dados], 0.6, bottom=base, color='#f0f0f0',
           edgecolor='#969696', hatch='///', label='Partial tie')
    base += [d['parcial'] for d in dados]
    for k, cor in zip(c21.K_VALUES, c21.K_COLORS):
        v = [d['unicos'][k] for d in dados]
        ax.bar(x, v, 0.6, bottom=base, color=cor, label=f'Unique K={k:.2f}')
        base += v
    for i, d in enumerate(dados):
        ax.text(i, 101, f'n={d["n"]}', ha='center', va='bottom', fontsize=8, fontweight='bold')
    ax.set_xticks(x)
    ax.set_xticklabels([g[1] for g in grupos], fontsize=FONT_SIZES['tick_label'])
    ax.set_ylabel('% of cases with API curve', fontsize=FONT_SIZES['axis_label'])
    ax.set_ylim(0, 108)
    ax.legend(fontsize=FONT_SIZES['legend'] - 1, ncol=1, loc='center left',
              bbox_to_anchor=(1.01, 0.5), framealpha=0.9)
    ax.grid(axis='y', linestyle='--', alpha=0.3)
    ax.set_axisbelow(True)
    ax.set_title('(c) Identifiability of K by season', fontsize=FONT_SIZES['subtitle'],
                 fontweight='bold')


traducao_pt.EXATOS.update({
    'Annual': 'Anual', 'K indifferent': 'K indiferente', 'Partial tie': 'Empate parcial',
})
traducao_pt.SUBSTITUICOES.append((r'^Unique K=', 'K único = '))


# ---------------------------------------------------------------------------
# Tabelas
# ---------------------------------------------------------------------------

def _f(x, d=3):
    return '—' if pd.isna(x) else f'{x:.{d}f}'.replace('.', ',')


def _tabela(linhas, colunas, titulo, saida, larguras=None, cor_linha=None, destaque=None):
    setup_plot_style()
    fig, ax = plt.subplots(figsize=(14, 0.42 * (len(linhas) + 1) + 0.5))
    ax.axis('off')
    ax.set_title(titulo, fontsize=FONT_SIZES['title'], fontweight='bold', pad=20)
    t = ax.table(cellText=linhas, colLabels=colunas, cellLoc='center', loc='center',
                 colWidths=larguras)
    t.auto_set_font_size(False)
    t.set_fontsize(FONT_SIZES['axis_label'] - 1)
    t.scale(1, 1.9)
    for c in range(len(colunas)):
        t[0, c].set_facecolor('#333333')
        t[0, c].set_text_props(color='white', fontweight='bold')
        t[0, c].set_edgecolor('white')
    for r in range(1, len(linhas) + 1):
        for c in range(len(colunas)):
            cel = t[r, c]
            cel.set_edgecolor('#dddddd')
            cel.set_facecolor(cor_linha(r - 1) if cor_linha else ('#f2f2f2' if r % 2 == 0 else 'white'))
            if c == 0:
                cel.set_text_props(ha='left')
            if destaque and destaque(r - 1, c):
                cel.set_text_props(fontweight='bold')
    fig.tight_layout()
    fig.savefig(saida, dpi=300, bbox_inches='tight', facecolor='white')
    plt.close(fig)
    print(os.path.basename(saida))


def tabela_3(anual, saida, n=12):
    fit = anual[anual.best_k.notna()]
    best = fit.loc[fit.groupby('shi_cd').score_api.idxmax()].sort_values('score_api', ascending=False)
    t = best.head(n)
    linhas = [[r.shi_nm, DUR_PT[r.time_step_col], int(r.best_antecedent_days),
               'indif.' if bool(r.k_indiferente) else _f(r.best_k, 2),
               _f(r.POD_api), _f(r.FAR_api), _f(r.PPV_api), _f(r.score_api),
               int(r.n_ea), int(r.n_esa)] for r in t.itertuples()]
    _tabela(linhas, ['Sub-bacia', 'Duração', 'Janela (dias)', 'K', 'POD', 'FAR', 'PPV', 'Score',
                     'EA', 'ESA'],
            'Sub-bacias com melhor desempenho do sistema completo\n'
            'Rio de Janeiro, 2015–2024 (melhor duração de cada sub-bacia)', saida,
            larguras=[0.30] + [0.70 / 9] * 9, destaque=lambda r, c: c == 7)


def tabela_4(anual, sazonal, eventos_ea, saida):
    nomes = {'Verao': 'Verão (DJF)', 'Outono': 'Outono (MAM)', 'Inverno': 'Inverno (JJA)',
             'Primavera': 'Primavera (SON)'}
    lt_a = anual[anual.lower_tol.notna()]
    fit_a = anual[anual.best_k.notna()]
    ref = lt_a.set_index(['shi_cd', 'time_step_col']).lower_tol
    linhas = []

    def linha(nome, x, y, dias_ea, acima):
        sc = (x.POD_lower_tol * x.PPV_lower_tol * (1 - x.FAR_lower_tol)).mean()
        return [nome, x.shi_cd.nunique(), f'{dias_ea:,}'.replace(',', '.'), _f(x.POD_lower_tol.mean()),
                _f(x.FAR_lower_tol.mean()), _f(x.PPV_lower_tol.mean()), _f(sc),
                f'{100 * (x.FAR_lower_tol < 0.6).mean():.0f}%', acima,
                f'{100 * y.k_indiferente.astype(bool).mean():.0f}%',
                _f(y.best_antecedent_days.mean(), 1)]

    for s in SEASONS:
        x = sazonal[(sazonal.season == s) & sazonal.lower_tol.notna()]
        y = sazonal[(sazonal.season == s) & sazonal.best_k.notna()]
        j = x.set_index(['shi_cd', 'time_step_col']).lower_tol
        j = pd.concat([j, ref.rename('a')], axis=1, join='inner')
        acima = f'{100 * (j.lower_tol > j.a).mean():.0f}%'
        linhas.append(linha(nomes[s], x, y, eventos_ea[s], acima))
    linhas.append(linha('Anual (ref.)', lt_a, fit_a, sum(eventos_ea.values()), '—'))
    cores = [COLORS['seasons'][k] for k in ('Summer', 'Autumn', 'Winter', 'Spring')] + ['#d9d9d9']

    def tinta(i):
        h = cores[i].lstrip('#')
        r, g, b = (int(h[k:k + 2], 16) / 255 for k in (0, 2, 4))
        return (r, g, b, 0.55 if i == 4 else 0.18)

    _tabela(linhas, ['Estação', 'Sub-bacias', 'Dias EA', 'POD', 'FAR', 'PPV', 'Score', 'FAR < 0,60',
                     'Lim. > anual', 'K indif.', 'Janela (d)'],
            'Desempenho médio do limiar inferior por estação do ano\n'
            'Rio de Janeiro, 2015–2024 (média sobre sub-bacias e durações)', saida,
            larguras=[0.16] + [0.84 / 10] * 10, cor_linha=tinta, destaque=lambda r, c: r == 4)


# ---------------------------------------------------------------------------

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--criterio', type=int, default=1, choices=[1, 4])
    ap.add_argument('--subbacia', type=int, default=50, help='shi_cd (50 = Micro bacia do Centro)')
    args = ap.parse_args()

    saida = ROOT / f'results/correcao_thiessen/capitulo_subbacia_reproducao/ea{args.criterio}'
    figuras, anual, sazonal = construtores(args.criterio, args.subbacia)
    traducao_pt.gerar(figuras, str(saida))

    eventos = pd.read_csv(BASE / 'eventos_subbacia_base.csv', parse_dates=['date'])
    ea = eventos[eventos.n_ocorrencias >= args.criterio]
    dias_ea = ea.date.dt.month.map(MONTH_TO_SEASON).value_counts().to_dict()
    tabela_3(anual, saida / 'Tabela_03_subbacias_melhor_desempenho.png')
    tabela_4(anual, sazonal, dias_ea, saida / 'Tabela_04_desempenho_sazonal.png')
    print('saída:', saida)


if __name__ == '__main__':
    main()
