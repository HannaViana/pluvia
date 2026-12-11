"""
Etapa 5 — Apêndice da dissertação: limiares API de todas as sub-bacias.

Para cada sub-bacia com limiares anuais (critério EA >= 1, 39 sub-bacias):
  - Figura A.n: zonas de alerta API anuais (10 durações, grade 5 x 2);
  - Tabela A.n: parâmetros e desempenho por duração;
  - Figura B.n: limiares I-D sazonais (2 x 2), quando há ajuste sazonal.

As figuras são dimensionadas para a área de texto de uma página A4 com margens
ABNT (16 cm de largura), em 300 dpi, com fontes de 7 a 8 pt no tamanho final.

Saídas em results/correcao_thiessen/apendice_subbacia/ea{criterio}/:
  figuras/A_XX_*.png, figuras/B_XX_*.png
  Apendice_limiares_subbacia.docx  (figuras, legendas e tabelas já formatadas)

Uso: python scripts/reproducao_subbacia/05_apendice.py [--criterio 1]
"""

import argparse
import pathlib
import re
import unicodedata

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
from matplotlib.ticker import FuncFormatter, LogLocator

ROOT = pathlib.Path(__file__).resolve().parents[2]
BASE = ROOT / 'data/processed/correcao_thiessen/subbacia'

TS = ['I_15min', 'I_30min', 'I_1h', 'I_2h', 'I_3h', 'I_6h', 'I_8h', 'I_10h', 'I_12h', 'I_24h']
DUR = ['15 min', '30 min', '1 h', '2 h', '3 h', '6 h', '8 h', '10 h', '12 h', '24 h']
SEASONS = ['Verao', 'Outono', 'Inverno', 'Primavera']
SEASON_PT = {'Verao': 'Verão (DJF)', 'Outono': 'Outono (MAM)', 'Inverno': 'Inverno (JJA)',
             'Primavera': 'Primavera (SON)'}
SEASON_COR = {'Verao': '#d73027', 'Outono': '#f46d43', 'Inverno': '#4393c3', 'Primavera': '#1a9850'}
MONTH_TO_SEASON = {12: 'Verao', 1: 'Verao', 2: 'Verao', 3: 'Outono', 4: 'Outono', 5: 'Outono',
                   6: 'Inverno', 7: 'Inverno', 8: 'Inverno', 9: 'Primavera', 10: 'Primavera',
                   11: 'Primavera'}
ZONAS = {'red': '#d73027', 'orange': '#fc8d59', 'yellow': '#fee090', 'blue': '#91bfdb'}
EA_COR, ESA_COR = '#d6604d', '#4d4d4d'

LARGURA_CM = 16.0
CM = 1 / 2.54

plt.rcParams.update({
    'font.family': 'DejaVu Sans', 'font.size': 7, 'axes.titlesize': 7.5, 'axes.labelsize': 7,
    'xtick.labelsize': 6.5, 'ytick.labelsize': 6.5, 'legend.fontsize': 7,
    'axes.linewidth': 0.6, 'xtick.major.width': 0.6, 'ytick.major.width': 0.6,
    'xtick.major.size': 2.5, 'ytick.major.size': 2.5, 'savefig.dpi': 300,
})


def num(x, d=2):
    return f'{x:.{d}f}'.replace('.', ',')


VIRGULA = FuncFormatter(lambda v, _: f'{v:g}'.replace('.', ','))


def slug(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode()
    return re.sub(r'[^A-Za-z0-9]+', '_', s).strip('_')[:40]


# ---------------------------------------------------------------------------
# Dados
# ---------------------------------------------------------------------------

def carregar(criterio):
    ev = pd.read_csv(BASE / 'eventos_subbacia_base.csv', parse_dates=['date'])
    ev['classificacao'] = np.where(ev.n_ocorrencias >= criterio, 'EA', 'ESA')
    ev['season'] = ev.date.dt.month.map(MONTH_TO_SEASON)
    comp = pd.read_csv(BASE / 'subbacia_daily_composite.csv', parse_dates=['date'])
    an = pd.read_csv(BASE / f'ea{criterio}/parametros_anual.csv')
    sz = pd.read_csv(BASE / f'ea{criterio}/parametros_sazonal.csv')
    return ev, comp, an, sz


def api(ev, serie, k, n):
    """API_n com K, como no ajuste: dia faltante -> NaN."""
    tot = np.zeros(len(ev))
    for i in range(1, n + 1):
        chave = pd.MultiIndex.from_arrays([ev.shi_cd, ev.date - pd.Timedelta(days=i)])
        tot = tot + k ** i * serie.reindex(chave).to_numpy()
    return tot


# ---------------------------------------------------------------------------
# Figura A: zonas de alerta anuais
# ---------------------------------------------------------------------------

def painel_zona(ax, ev_sb, r, serie, dur, titulo_curto=False):
    """Um painel I x API com as quatro zonas de alerta; r = linha de parâmetros (ou None)."""
    if r is None or pd.isna(r.lower_tol):
        ax.text(0.5, 0.5, 'Amostra\ninsuficiente', ha='center', va='center',
                transform=ax.transAxes, color='gray')
        ax.set_title(dur, fontweight='bold')
        ax.set_xticks([]); ax.set_yticks([])
        return
    tem_curva = pd.notna(r.best_k)
    if tem_curva:
        n, k = int(r.best_antecedent_days), r.best_k
        x = api(ev_sb, serie, k, n)
        kt = 'K indif.' if bool(r.k_indiferente) else f'K = {num(k)}'
        ax.set_title(f'{n} d · {kt}' if titulo_curto else f'{dur} · janela {n} d · {kt}',
                     fontweight='bold')
    else:
        x = api(ev_sb, serie, 0.85, 5)
        ax.set_title('sem curva API' if titulo_curto else f'{dur} · sem curva API', fontweight='bold')
    y = ev_sb[r.time_step_col].to_numpy()
    ok = ~np.isnan(x) & ~np.isnan(y)
    x, y, cl = x[ok], y[ok], ev_sb.classificacao.to_numpy()[ok]

    up, lo = r.upper_tol, r.lower_tol
    xmax = min(100, np.percentile(x, 99) * 1.15) if len(x) else 100
    ymax = up * 1.5
    xr = np.linspace(0, xmax, 300)
    ax.fill_between(xr, up, ymax, color=ZONAS['red'], alpha=0.75, lw=0)
    ax.fill_between(xr, 0, lo, color=ZONAS['blue'], alpha=0.75, lw=0)
    if tem_curva:
        cur = r.a * np.exp(r.b * xr) + r.c
        cc = np.clip(cur, lo, up)
        ax.fill_between(xr, cc, up, color=ZONAS['orange'], alpha=0.75, lw=0)
        ax.fill_between(xr, lo, cc, color=ZONAS['yellow'], alpha=0.75, lw=0)
        ax.plot(xr, np.clip(cur, 0, ymax), color='black', lw=0.9)
    else:
        ax.fill_between(xr, lo, up, color=ZONAS['orange'], alpha=0.5, lw=0)
    ax.axhline(up, color='darkred', lw=0.6, ls='--')
    ax.axhline(lo, color='darkblue', lw=0.6, ls='--')
    e = cl == 'ESA'
    ax.scatter(x[e], y[e], s=4, marker='s', color=ESA_COR, alpha=0.45, lw=0, zorder=2)
    ax.scatter(x[~e], y[~e], s=9, marker='o', color=EA_COR, edgecolor='black', lw=0.25,
               alpha=0.9, zorder=3)
    ax.set_xlim(0, xmax)
    ax.set_ylim(0, ymax)
    ax.xaxis.set_major_formatter(VIRGULA)
    ax.yaxis.set_major_formatter(VIRGULA)


def legenda_zonas(fig, ncol=7):
    leg = [Patch(color=ZONAS['red'], alpha=0.75, label='Vermelho'),
           Patch(color=ZONAS['orange'], alpha=0.75, label='Laranja'),
           Patch(color=ZONAS['yellow'], alpha=0.75, label='Amarelo'),
           Patch(color=ZONAS['blue'], alpha=0.75, label='Azul'),
           Line2D([], [], marker='o', ls='', color=EA_COR, mec='black', mew=0.3, ms=4, label='EA'),
           Line2D([], [], marker='s', ls='', color=ESA_COR, alpha=0.6, ms=3, label='ESA'),
           Line2D([], [], color='black', lw=0.9, label='Curva API')]
    fig.legend(handles=leg, loc='lower center', ncol=ncol, frameon=False, handlelength=1.4,
               columnspacing=1.0, bbox_to_anchor=(0.5, 0))


def figura_zonas(ev_sb, par_sb, serie, saida):
    fig, axes = plt.subplots(5, 2, figsize=(LARGURA_CM * CM, 19.8 * CM))
    for ax, ts, dur in zip(axes.flat, TS, DUR):
        r = par_sb[par_sb.time_step_col == ts]
        painel_zona(ax, ev_sb, r.iloc[0] if len(r) else None, serie, dur)
    for ax in axes[-1]:
        ax.set_xlabel('API (mm)')
    for ax in axes[:, 0]:
        ax.set_ylabel('Intensidade (mm h$^{-1}$)')
    legenda_zonas(fig)
    fig.tight_layout(rect=(0, 0.025, 1, 1), h_pad=0.8, w_pad=1.0)
    fig.savefig(saida, dpi=300)
    plt.close(fig)


# ---------------------------------------------------------------------------
# Figura B: limiares I-D sazonais
# ---------------------------------------------------------------------------

def figura_sazonal(ev_sb, par_an, par_sz, saida):
    fig, axes = plt.subplots(2, 2, figsize=(LARGURA_CM * CM, 13.5 * CM), sharex=True, sharey=True)
    lo_an = par_an.set_index('time_step_col').reindex(TS).lower_tol.to_numpy()
    dados = ev_sb[TS].to_numpy()
    ymin = np.nanmax([np.nanmin(dados[dados > 0]) * 0.7, 0.05]) if (dados > 0).any() else 0.1
    ymax = np.nanmax(dados) * 1.5 if np.isfinite(np.nanmax(dados)) else 100
    for ax, s in zip(axes.flat, SEASONS):
        e = ev_sb[ev_sb.season == s]
        ea, esa = e[e.classificacao == 'EA'], e[e.classificacao == 'ESA']
        p = par_sz[par_sz.season == s].set_index('time_step_col').reindex(TS)
        xs = np.arange(len(TS))
        for i, ts in enumerate(TS):
            ax.scatter(np.full(len(esa), i - 0.15), esa[ts], s=4, marker='s', color=ESA_COR,
                       alpha=0.35, lw=0, zorder=2)
            ax.scatter(np.full(len(ea), i + 0.15), ea[ts], s=8, marker='o', color=EA_COR,
                       edgecolor='black', lw=0.25, alpha=0.9, zorder=3)
        ax.plot(xs, lo_an, color='0.35', lw=0.8, ls=':', zorder=4)
        if p.lower_tol.notna().any():
            ax.plot(xs, p.upper_tol, color=SEASON_COR[s], lw=1.3, zorder=5)
            ax.plot(xs, p.lower_tol, color=SEASON_COR[s], lw=1.3, ls='--', zorder=5)
            nota = ''
        else:
            nota = '\namostra insuficiente para ajuste'
            ax.text(0.5, 0.06, 'sem limiar sazonal (mín. 3 EA e 3 ESA)', transform=ax.transAxes,
                    ha='center', color='0.3', fontsize=6.5, style='italic')
        ax.set_title(f'{SEASON_PT[s]} — EA = {len(ea)}, ESA = {len(esa)}{nota}', fontweight='bold',
                     color=SEASON_COR[s] if not nota else '0.3')
        ax.set_yscale('log')
        ax.set_ylim(ymin, ymax)
        ax.set_xlim(-0.6, len(TS) - 0.4)
        ax.set_xticks(xs)
        ax.set_xticklabels(DUR, rotation=45, ha='right', rotation_mode='anchor')
        ax.yaxis.set_major_locator(LogLocator(base=10))
        ax.yaxis.set_major_formatter(VIRGULA)
        ax.grid(True, which='major', lw=0.3, alpha=0.5)
    for ax in axes[-1]:
        ax.set_xlabel('Duração')
    for ax in axes[:, 0]:
        ax.set_ylabel('Intensidade máxima (mm h$^{-1}$)')
    leg = [Line2D([], [], marker='o', ls='', color=EA_COR, mec='black', mew=0.3, ms=4, label='EA'),
           Line2D([], [], marker='s', ls='', color=ESA_COR, alpha=0.6, ms=3, label='ESA'),
           Line2D([], [], color='0.2', lw=1.3, label='Limiar superior sazonal'),
           Line2D([], [], color='0.2', lw=1.3, ls='--', label='Limiar inferior sazonal'),
           Line2D([], [], color='0.35', lw=0.8, ls=':', label='Limiar inferior anual')]
    fig.legend(handles=leg, loc='lower center', ncol=5, frameon=False, handlelength=2,
               columnspacing=1.0, bbox_to_anchor=(0.5, 0))
    fig.tight_layout(rect=(0, 0.04, 1, 1), h_pad=1.0, w_pad=1.0)
    fig.savefig(saida, dpi=300)
    plt.close(fig)


# ---------------------------------------------------------------------------
# Documento Word
# ---------------------------------------------------------------------------

def documento(itens, criterio, saida):
    from docx import Document
    from docx.enum.table import WD_TABLE_ALIGNMENT
    from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    from docx.shared import Cm, Pt

    doc = Document()
    sec = doc.sections[0]
    sec.page_height, sec.page_width = Cm(29.7), Cm(21.0)
    sec.left_margin, sec.top_margin = Cm(3), Cm(3)
    sec.right_margin, sec.bottom_margin = Cm(2), Cm(2)
    st = doc.styles['Normal']
    st.font.name = 'Times New Roman'
    st.font.size = Pt(12)
    st.element.rPr.rFonts.set(qn('w:eastAsia'), 'Times New Roman')

    def par(texto, tam=12, negrito=False, alinh=WD_ALIGN_PARAGRAPH.JUSTIFY, antes=0, depois=6):
        p = doc.add_paragraph()
        p.alignment = alinh
        p.paragraph_format.space_before = Pt(antes)
        p.paragraph_format.space_after = Pt(depois)
        run = p.add_run(texto)
        run.font.size = Pt(tam)
        run.bold = negrito
        return p

    def legenda(texto):
        p = par(texto, tam=10, alinh=WD_ALIGN_PARAGRAPH.CENTER, antes=6, depois=3)
        p.paragraph_format.keep_with_next = True
        return p

    def fonte():
        par('Fonte: elaboração própria.', tam=10, alinh=WD_ALIGN_PARAGRAPH.CENTER, depois=8)

    def sombrear(cel, cor):
        tc = cel._tc.get_or_add_tcPr()
        shd = OxmlElement('w:shd')
        shd.set(qn('w:val'), 'clear'); shd.set(qn('w:color'), 'auto'); shd.set(qn('w:fill'), cor)
        tc.append(shd)

    crit = '≥ 1 ocorrência' if criterio == 1 else f'≥ {criterio} ocorrências'
    par('APÊNDICE A — LIMIARES API POR SUB-BACIA HIDROGRÁFICA', negrito=True,
        alinh=WD_ALIGN_PARAGRAPH.CENTER, depois=12)
    par('Este apêndice apresenta, para cada sub-bacia com amostra suficiente, os limiares ajustados '
        f'pelo procedimento das Seções 3.6 a 3.9 (critério EA {crit} por sub-bacia-dia). '
        'As sub-bacias estão em ordem alfabética.')
    par('Para cada sub-bacia são apresentadas: (i) as zonas de alerta API anuais nas dez durações, '
        'com a janela antecedente e o coeficiente K escolhidos pela regra da Seção 3.8 ("K indif." '
        'indica que os sete valores de K produzem o mesmo score e adotou-se K = 0,85); (ii) uma tabela '
        'com os limiares, os parâmetros da curva I = a·e^(b·API) + c e o desempenho do sistema completo; '
        'e (iii) os limiares de intensidade-duração sazonais, quando a estação atingiu a amostra '
        'mínima (3 dias EA e 3 dias ESA).')
    par('Na tabela, "K" marcado com asterisco (*) indica empate parcial: mais de um valor de K, mas não '
        'todos, atinge o score máximo. POD, FAR e PPV referem-se ao sistema completo (limiares com '
        'tolerância + curva API), com FAR = FP/(FP + VN). Os valores foram obtidos dentro da amostra '
        '(ver limitações na Seção 4.5).')

    for i, it in enumerate(itens, start=1):
        doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
        par(f'A.{i} {it["nome"]}', negrito=True, alinh=WD_ALIGN_PARAGRAPH.LEFT, depois=2)
        par(f'Dias avaliados: {it["n_ea"]} EA e {it["n_esa"]} ESA. Melhor desempenho: '
            f'{it["melhor"]}.', tam=10, alinh=WD_ALIGN_PARAGRAPH.LEFT, depois=4)
        if it['n_ea'] < 10:
            par(f'Atenção: apenas {it["n_ea"]} dias EA. Os limiares e a curva API desta sub-bacia '
                'dependem de pouquíssimos eventos e devem ser interpretados com cautela.',
                tam=10, alinh=WD_ALIGN_PARAGRAPH.LEFT, depois=4).runs[0].italic = True

        legenda(f'Figura A.{i} – Zonas de alerta API anuais — {it["nome"]}')
        doc.add_picture(str(it['figA']), width=Cm(LARGURA_CM))
        doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
        fonte()

        legenda(f'Tabela A.{i} – Limiares, parâmetros da curva API e desempenho — {it["nome"]}')
        cols = ['Duração', 'Lim. inf.', 'Lim. sup.', 'Janela (d)', 'K', 'a', 'b', 'c',
                'POD', 'FAR', 'PPV', 'Score']
        tab = doc.add_table(rows=1, cols=len(cols))
        tab.style = 'Table Grid'
        tab.alignment = WD_TABLE_ALIGNMENT.CENTER
        for c, nome in enumerate(cols):
            cel = tab.rows[0].cells[c]
            cel.text = nome
            sombrear(cel, 'D9D9D9')
        for linha in it['tabela']:
            cels = tab.add_row().cells
            for c, v in enumerate(linha):
                cels[c].text = v
        larg = [1.5, 1.3, 1.3, 1.2, 1.3, 1.1, 1.1, 1.1, 1.2, 1.2, 1.2, 1.5]
        for ri, row in enumerate(tab.rows):
            negrito = ri == 0 or row.cells[0].text == it['dur_melhor']
            for c, cel in enumerate(row.cells):
                cel.width = Cm(larg[c])
                for p in cel.paragraphs:
                    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    p.paragraph_format.space_after = Pt(0)
                    for r in p.runs:
                        r.font.size = Pt(8)
                        r.bold = negrito
        par('Lim. inf./sup.: limiares inferior (P5 das intensidades EA) e superior (P99 das ESA) com '
            'tolerância, em mm h⁻¹. Em negrito, a duração de maior score.', tam=9,
            alinh=WD_ALIGN_PARAGRAPH.LEFT, antes=2, depois=2)
        fonte()

        if it['figB']:
            legenda(f'Figura B.{i} – Limiares de intensidade-duração sazonais — {it["nome"]}')
            doc.add_picture(str(it['figB']), width=Cm(LARGURA_CM))
            doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
            fonte()
        else:
            par('Nenhuma estação do ano atingiu a amostra mínima para o ajuste sazonal nesta '
                'sub-bacia; recomenda-se o limiar anual.', tam=10, alinh=WD_ALIGN_PARAGRAPH.LEFT)
    doc.save(saida)



# ---------------------------------------------------------------------------

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--criterio', type=int, default=1, choices=[1, 4])
    args = ap.parse_args()

    ev, comp, an, sz = carregar(args.criterio)
    serie = comp.set_index(['shi_cd', 'date'])['daily_total_mm']
    out = ROOT / f'results/correcao_thiessen/apendice_subbacia/ea{args.criterio}'
    (out / 'figuras').mkdir(parents=True, exist_ok=True)

    lt = an[an.lower_tol.notna()]
    subs = lt.groupby('shi_cd').shi_nm.first().sort_values(key=lambda s: s.map(
        lambda n: unicodedata.normalize('NFKD', n).encode('ascii', 'ignore').decode().lower()))
    itens = []
    for i, (sb, nome) in enumerate(subs.items(), start=1):
        ev_sb = ev[ev.shi_cd == sb].reset_index(drop=True)
        p_an = an[an.shi_cd == sb]
        p_sz = sz[sz.shi_cd == sb]
        base = f'{i:02d}_{sb:03d}_{slug(nome)}'
        figA = out / 'figuras' / f'A_{base}.png'
        figura_zonas(ev_sb, p_an, serie, figA)
        figB = None
        if p_sz.lower_tol.notna().any():
            figB = out / 'figuras' / f'B_{base}.png'
            figura_sazonal(ev_sb, p_an, p_sz, figB)

        tabela = []
        for ts, dur in zip(TS, DUR):
            r = p_an[p_an.time_step_col == ts].iloc[0]
            if pd.isna(r.lower_tol):
                tabela.append([dur] + ['—'] * 11)
                continue
            if pd.notna(r.best_k):
                if bool(r.k_indiferente):
                    k = 'indif.'
                else:
                    k = num(r.best_k) + ('*' if ';' in str(r.k_empatados) else '')
                tabela.append([dur, num(r.lower_tol), num(r.upper_tol), str(int(r.best_antecedent_days)),
                               k, num(r.a), num(r.b), num(r.c), num(r.POD_api, 3), num(r.FAR_api, 3),
                               num(r.PPV_api, 3), num(r.score_api, 3)])
            else:
                tabela.append([dur, num(r.lower_tol), num(r.upper_tol)] + ['—'] * 9)
        fit = p_an[p_an.best_k.notna()]
        if len(fit):
            b = fit.loc[fit.score_api.idxmax()]
            dur_m = DUR[TS.index(b.time_step_col)]
            kk = 'K indiferente' if bool(b.k_indiferente) else f'K = {num(b.best_k)}'
            melhor = (f'{dur_m}, janela de {int(b.best_antecedent_days)} d, {kk} '
                      f'(score {num(b.score_api, 3)}; POD {num(b.POD_api, 3)}, FAR {num(b.FAR_api, 3)})')
        else:
            dur_m, melhor = '', 'sem curva API ajustada (apenas limiares)'
        itens.append(dict(nome=nome, figA=figA, figB=figB, tabela=tabela, melhor=melhor,
                          dur_melhor=dur_m, n_ea=int(p_an.n_ea.iloc[0]), n_esa=int(p_an.n_esa.iloc[0])))
        print(f'{i:02d}/{len(subs)} {sb:3d}', flush=True)

    documento(itens, args.criterio, out / 'Apendice_limiares_subbacia.docx')
    print('ok ->', out)


if __name__ == '__main__':
    main()
