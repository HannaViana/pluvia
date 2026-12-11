"""
Etapa 6 — Figuras 18 a 22 e Tabelas 3 e 4 da Seção 4.5, no tamanho final da
página (16 cm de largura, A4 com margens ABNT), 300 dpi, fontes de 7 a 8 pt.

Substitui, para o texto da dissertação, as figuras de 04_figuras.py, que foram
desenhadas com 35 a 55 cm de largura e ficariam com letras de 3 a 4 pt.

Usa as mesmas funções de desenho do apêndice (05_apendice.py), para que as
figuras do texto e do apêndice sejam idênticas no estilo.

Figura 22: no texto mostra 4 durações representativas (15 min, 1 h, 6 h, 24 h)
x 4 estações; a grade completa (10 x 4) não cabe legível numa página.

Saídas em results/correcao_thiessen/figuras_dissertacao/ea{criterio}/:
  Figura_18 ... Figura_22, Tabela_03, Tabela_04 (.png)
  Figuras_secao_4_5.docx  (figuras com legendas e tabelas como tabelas do Word)

Uso: python scripts/reproducao_subbacia/06_figuras_texto.py [--criterio 1] [--subbacia 50]
"""

import argparse
import importlib.util
import pathlib

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

ROOT = pathlib.Path(__file__).resolve().parents[2]
_spec = importlib.util.spec_from_file_location('ap', ROOT / 'scripts/correcao_thiessen/25_apendice.py')
ap = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ap)

CM, W = ap.CM, ap.LARGURA_CM
TS, DUR, SEASONS = ap.TS, ap.DUR, ap.SEASONS
K_VALUES = [0.60, 0.70, 0.75, 0.80, 0.85, 0.90, 0.95]
K_CORES = ['#053061', '#2166ac', '#4393c3', '#92c5de', '#f4a582', '#d6604d', '#b2182b']
EST_CURTO = {'Verao': 'Verão\n(DJF)', 'Outono': 'Outono\n(MAM)', 'Inverno': 'Inverno\n(JJA)',
             'Primavera': 'Primavera\n(SON)', 'Anual': 'Anual'}


def salvar(fig, caminho):
    fig.savefig(caminho, dpi=300)
    plt.close(fig)
    print(caminho.name)


# ---------------------------------------------------------------------------
# Figura 19: limiares I-D anuais (sem e com tolerância)
# ---------------------------------------------------------------------------

def figura_19(ev_sb, p_an, caminho):
    fig, axes = plt.subplots(1, 2, figsize=(W * CM, 8.5 * CM), sharey=True)
    p = p_an.set_index('time_step_col').reindex(TS)
    ea = ev_sb[ev_sb.classificacao == 'EA']
    esa = ev_sb[ev_sb.classificacao == 'ESA']
    xs = np.arange(len(TS))
    for ax, (sup, inf, tit) in zip(axes, [('upper_raw', 'lower_raw', '(a) Sem tolerância'),
                                          ('upper_tol', 'lower_tol', '(b) Com tolerância')]):
        for i, ts in enumerate(TS):
            ax.scatter(np.full(len(esa), i - 0.15), esa[ts], s=4, marker='s', color=ap.ESA_COR,
                       alpha=0.35, lw=0, zorder=2)
            ax.scatter(np.full(len(ea), i + 0.15), ea[ts], s=8, marker='o', color=ap.EA_COR,
                       edgecolor='black', lw=0.25, alpha=0.9, zorder=3)
        ax.plot(xs, p[sup], color='#b2182b', lw=1.3, zorder=5)
        ax.plot(xs, p[inf], color='#2166ac', lw=1.3, ls='--', zorder=5)
        ax.set_yscale('log')
        ax.set_xlim(-0.6, len(TS) - 0.4)
        ax.set_xticks(xs)
        ax.set_xticklabels(DUR, rotation=45, ha='right', rotation_mode='anchor')
        ax.yaxis.set_major_formatter(ap.VIRGULA)
        ax.grid(True, which='major', lw=0.3, alpha=0.5)
        ax.set_title(tit, fontweight='bold')
        ax.set_xlabel('Duração')
    axes[0].set_ylabel('Intensidade máxima (mm h$^{-1}$)')
    leg = [Line2D([], [], marker='o', ls='', color=ap.EA_COR, mec='black', mew=0.3, ms=4,
                  label=f'EA (n = {len(ea)})'),
           Line2D([], [], marker='s', ls='', color=ap.ESA_COR, alpha=0.6, ms=3,
                  label=f'ESA (n = {len(esa)})'),
           Line2D([], [], color='#b2182b', lw=1.3, label='Limiar superior'),
           Line2D([], [], color='#2166ac', lw=1.3, ls='--', label='Limiar inferior')]
    fig.legend(handles=leg, loc='lower center', ncol=4, frameon=False, bbox_to_anchor=(0.5, 0))
    fig.tight_layout(rect=(0, 0.06, 1, 1), w_pad=1.0)
    salvar(fig, caminho)


# ---------------------------------------------------------------------------
# Figura 20: resumo sazonal
# ---------------------------------------------------------------------------

def figura_20(an, sz, caminho):
    fig = plt.figure(figsize=(W * CM, 15.5 * CM))
    gs = fig.add_gridspec(2, 2, height_ratios=[1, 1.05], width_ratios=[1, 1.25])
    ax_a, ax_c, ax_b = fig.add_subplot(gs[0, 0]), fig.add_subplot(gs[0, 1]), fig.add_subplot(gs[1, :])
    lt_s = sz[sz.lower_tol.notna()]
    lt_a = an[an.lower_tol.notna()]

    # (a) métricas do limiar inferior
    def met(d):
        pod, far, ppv = d.POD_lower_tol.mean(), d.FAR_lower_tol.mean(), d.PPV_lower_tol.mean()
        return pod, far, pod * ppv * (1 - far)
    m = np.array([met(lt_s[lt_s.season == s]) for s in SEASONS])
    ref = met(lt_a)
    x = np.arange(4)
    w = 0.26
    for j, (nome, cor) in enumerate([('POD', '#2166ac'), ('FAR', '#d6604d'), ('Score', '#35978f')]):
        b = ax_a.bar(x + (j - 1) * w, m[:, j], w, color=cor, label=nome)
        ax_a.axhline(ref[j], color=cor, lw=0.8, ls='--', alpha=0.8)
        if nome == 'FAR':
            for r in b:
                ax_a.text(r.get_x() + r.get_width() / 2, r.get_height() + 0.015,
                          ap.num(r.get_height()), ha='center', va='bottom', fontsize=6)
    ax_a.set_xticks(x)
    ax_a.set_xticklabels([EST_CURTO[s] for s in SEASONS])
    ax_a.set_ylim(0, 1.22)
    ax_a.set_yticks([0, 0.2, 0.4, 0.6, 0.8, 1.0])
    ax_a.set_ylabel('Valor')
    ax_a.yaxis.set_major_formatter(ap.VIRGULA)
    ax_a.legend(loc='upper center', ncol=3, fontsize=6.5, frameon=False, handlelength=1.2,
                columnspacing=0.8, title='(tracejado = média anual)', title_fontsize=6)
    ax_a.set_title('(a) Desempenho do limiar inferior', fontweight='bold')
    ax_a.grid(axis='y', lw=0.3, alpha=0.5)
    ax_a.set_axisbelow(True)

    # (c) identificação de K
    grupos = SEASONS + ['Anual']
    base = np.zeros(len(grupos))
    ns = []
    camadas = {'ind': [], 'par': [], **{k: [] for k in K_VALUES}}
    for g in grupos:
        d = an if g == 'Anual' else sz[sz.season == g]
        d = d[d.best_k.notna()]
        ns.append(len(d))
        emp = d.k_empatados.astype(str).str.count(';') + 1
        ind = d.k_indiferente.astype(bool)
        camadas['ind'].append(100 * ind.mean())
        camadas['par'].append(100 * (~ind & (emp > 1)).mean())
        uni = d[~ind & (emp == 1)]
        for k in K_VALUES:
            camadas[k].append(100 * np.isclose(uni.best_k, k).sum() / len(d))
    xg = np.arange(len(grupos))
    ax_c.bar(xg, camadas['ind'], 0.65, color='#bdbdbd', label='K indiferente')
    base += camadas['ind']
    ax_c.bar(xg, camadas['par'], 0.65, bottom=base, color='#f7f7f7', edgecolor='#969696', lw=0.4,
             hatch='////', label='Empate parcial')
    base += camadas['par']
    for k, cor in zip(K_VALUES, K_CORES):
        ax_c.bar(xg, camadas[k], 0.65, bottom=base, color=cor, label=f'K único = {ap.num(k)}')
        base += camadas[k]
    for i, n in enumerate(ns):
        ax_c.text(i, 101.5, f'n = {n}', ha='center', va='bottom', fontsize=6)
    ax_c.set_xticks(xg)
    ax_c.set_xticklabels([EST_CURTO[g] for g in grupos])
    ax_c.set_ylim(0, 110)
    ax_c.set_ylabel('% dos casos com curva API')
    ax_c.legend(loc='center left', bbox_to_anchor=(1.01, 0.5), fontsize=6, frameon=False,
                handlelength=1.2)
    ax_c.set_title('(c) Identificação de K', fontweight='bold')
    ax_c.grid(axis='y', lw=0.3, alpha=0.5)
    ax_c.set_axisbelow(True)

    # (b) limiar inferior por estação e duração
    pos0 = np.arange(len(TS)) * 5.2
    for j, s in enumerate(SEASONS):
        dados = [lt_s[(lt_s.season == s) & (lt_s.time_step_col == ts)].lower_tol.values for ts in TS]
        ax_b.boxplot(dados, positions=pos0 + j, widths=0.75, patch_artist=True, showfliers=False,
                     medianprops=dict(color='black', lw=0.9), whiskerprops=dict(lw=0.6),
                     capprops=dict(lw=0.6),
                     boxprops=dict(facecolor=ap.SEASON_COR[s], alpha=0.75, lw=0.5))
    media_an = lt_a.groupby('time_step_col').lower_tol.mean().reindex(TS)
    for i, v in enumerate(media_an):
        ax_b.plot([pos0[i] - 0.6, pos0[i] + 3.6], [v, v], color='black', lw=1, ls='--', zorder=5)
    ax_b.set_yscale('log')
    ax_b.set_xticks(pos0 + 1.5)
    ax_b.set_xticklabels(DUR)
    ax_b.yaxis.set_major_formatter(ap.VIRGULA)
    ax_b.set_ylabel('Limiar inferior (mm h$^{-1}$)')
    ax_b.set_xlabel('Duração')
    ax_b.grid(axis='y', which='major', lw=0.3, alpha=0.5)
    ax_b.set_axisbelow(True)
    leg = [Patch(facecolor=ap.SEASON_COR[s], alpha=0.75, label=ap.SEASON_PT[s]) for s in SEASONS]
    leg.append(Line2D([], [], color='black', ls='--', lw=1, label='Média anual'))
    ax_b.legend(handles=leg, ncol=2, loc='lower left', fontsize=6.5, frameon=True, framealpha=0.9)
    ax_b.set_title('(b) Limiar inferior por estação e duração', fontweight='bold')
    fig.tight_layout(h_pad=1.2, w_pad=1.0)
    salvar(fig, caminho)


# ---------------------------------------------------------------------------
# Figura 22: zonas de alerta sazonais (4 durações x 4 estações)
# ---------------------------------------------------------------------------

DUR_22 = ['I_15min', 'I_1h', 'I_6h', 'I_24h']


def figura_22(ev_sb, p_sz, serie, caminho):
    fig, axes = plt.subplots(len(DUR_22), 4, figsize=(W * CM, 17.5 * CM))
    for c, s in enumerate(SEASONS):
        ev_s = ev_sb[ev_sb.season == s].reset_index(drop=True)
        for r, ts in enumerate(DUR_22):
            ax = axes[r, c]
            linha = p_sz[(p_sz.season == s) & (p_sz.time_step_col == ts)]
            painel_r = linha.iloc[0] if len(linha) else None
            ap.painel_zona(ax, ev_s, painel_r, serie, DUR[TS.index(ts)], titulo_curto=True)
            ax.tick_params(labelsize=5.5)
            if r == 0:
                ax.annotate(ap.SEASON_PT[s], xy=(0.5, 1.28), xycoords='axes fraction', ha='center',
                            fontsize=7.5, fontweight='bold', color=ap.SEASON_COR[s])
            if c == 0:
                ax.set_ylabel(f'{DUR[TS.index(ts)]}\nI (mm h$^{{-1}}$)')
            if r == len(DUR_22) - 1:
                ax.set_xlabel('API (mm)')
    ap.legenda_zonas(fig, ncol=7)
    fig.tight_layout(rect=(0, 0.03, 1, 0.985), h_pad=0.9, w_pad=0.5)
    salvar(fig, caminho)


# ---------------------------------------------------------------------------
# Tabelas 3 e 4 (dados)
# ---------------------------------------------------------------------------

def dados_tabela_3(an, n=12):
    fit = an[an.best_k.notna()]
    best = fit.loc[fit.groupby('shi_cd').score_api.idxmax()].sort_values('score_api', ascending=False)
    cols = ['Sub-bacia', 'Duração', 'Janela (d)', 'K', 'POD', 'FAR', 'PPV', 'Score', 'EA', 'ESA']
    linhas = [[r.shi_nm, DUR[TS.index(r.time_step_col)], str(int(r.best_antecedent_days)),
               'indif.' if bool(r.k_indiferente) else ap.num(r.best_k),
               ap.num(r.POD_api, 3), ap.num(r.FAR_api, 3), ap.num(r.PPV_api, 3), ap.num(r.score_api, 3),
               str(int(r.n_ea)), str(int(r.n_esa))] for r in best.head(n).itertuples()]
    return cols, linhas


def dados_tabela_4(an, sz, ev, criterio):
    ea = ev[ev.n_ocorrencias >= criterio]
    dias = ea.date.dt.month.map(ap.MONTH_TO_SEASON).value_counts()
    lt_a, fit_a = an[an.lower_tol.notna()], an[an.best_k.notna()]
    ref = lt_a.set_index(['shi_cd', 'time_step_col']).lower_tol.rename('a')

    def lin(nome, x, y, d, acima):
        sc = (x.POD_lower_tol * x.PPV_lower_tol * (1 - x.FAR_lower_tol)).mean()
        return [nome, str(x.shi_cd.nunique()), f'{d:,}'.replace(',', '.'), ap.num(x.POD_lower_tol.mean(), 3),
                ap.num(x.FAR_lower_tol.mean(), 3), ap.num(x.PPV_lower_tol.mean(), 3), ap.num(sc, 3),
                f'{100 * (x.FAR_lower_tol < 0.6).mean():.0f}%', acima,
                f'{100 * y.k_indiferente.astype(bool).mean():.0f}%', ap.num(y.best_antecedent_days.mean(), 1)]
    linhas = []
    for s in SEASONS:
        x = sz[(sz.season == s) & sz.lower_tol.notna()]
        y = sz[(sz.season == s) & sz.best_k.notna()]
        j = pd.concat([x.set_index(['shi_cd', 'time_step_col']).lower_tol, ref], axis=1, join='inner')
        linhas.append(lin(ap.SEASON_PT[s], x, y, int(dias.get(s, 0)), f'{100 * (j.lower_tol > j.a).mean():.0f}%'))
    linhas.append(lin('Anual (ref.)', lt_a, fit_a, len(ea), '—'))
    cols = ['Estação', 'Sub-bacias', 'Dias EA', 'POD', 'FAR', 'PPV', 'Score', 'FAR < 0,60',
            'Limiar > anual', 'K indif.', 'Janela (d)']
    return cols, linhas


QUEBRA = {'Sub-bacias': 'Sub-\nbacias', 'Janela (d)': 'Janela\n(d)', 'FAR < 0,60': 'FAR\n< 0,60',
          'Limiar > anual': 'Limiar\n> anual', 'K indif.': 'K\nindif.', 'Dias EA': 'Dias\nEA'}


def tabela_png(cols, linhas, larguras, caminho, negrito_linha=None, negrito_col=None):
    alt = 0.62 * (len(linhas) + 2) + 0.3
    fig, ax = plt.subplots(figsize=(W * CM, alt * CM * 1.0))
    ax.axis('off')
    cols = [QUEBRA.get(c, c) for c in cols]
    t = ax.table(cellText=linhas, colLabels=cols, cellLoc='center', loc='center',
                 colWidths=[l / sum(larguras) for l in larguras], bbox=[0, 0, 1, 1])
    t.auto_set_font_size(False)
    t.set_fontsize(7)
    for (r, c), cel in t.get_celld().items():
        cel.set_edgecolor('#bfbfbf')
        cel.set_linewidth(0.4)
        if r == 0:
            cel.set_facecolor('#d9d9d9')
            cel.set_text_props(fontweight='bold')
        else:
            cel.set_facecolor('white' if r % 2 else '#f5f5f5')
            if (negrito_linha is not None and r - 1 == negrito_linha) or c == negrito_col:
                cel.set_text_props(fontweight='bold')
        if c == 0 and r > 0:
            cel.set_text_props(ha='left')
            cel.PAD = 0.03
    fig.subplots_adjust(0, 0, 1, 1)
    salvar(fig, caminho)


# ---------------------------------------------------------------------------
# Documento Word com as figuras e as tabelas como tabelas do Word
# ---------------------------------------------------------------------------

LEGENDAS = {
    18: 'Zonas de alerta API anuais na Micro Bacia do Centro (critério EA ≥ 1). Em cada painel, a '
        'duração, a janela antecedente e o K escolhidos pela regra da Seção 3.8.',
    19: 'Limiares de intensidade-duração anuais na Micro Bacia do Centro: (a) sem tolerância; '
        '(b) com tolerância (P99 das intensidades ESA e P5 das intensidades EA).',
    20: 'Resumo sazonal dos limiares API (critério EA ≥ 1): (a) desempenho médio do limiar inferior '
        'por estação, com a referência anual tracejada; (b) limiar inferior por estação e duração; '
        '(c) identificação de K: K indiferente, empate parcial e K único.',
    21: 'Limiares de intensidade-duração sazonais na Micro Bacia do Centro, com o limiar inferior '
        'anual como referência.',
    22: 'Zonas de alerta API sazonais na Micro Bacia do Centro, para quatro durações representativas. '
        'Em cada painel, a janela antecedente e o K; "K indif." indica que os sete valores de K '
        'produzem o mesmo score.',
}


def documento(figs, t3, t4, caminho):
    from docx import Document
    from docx.enum.table import WD_TABLE_ALIGNMENT
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    from docx.shared import Cm, Pt

    doc = Document()
    sec = doc.sections[0]
    sec.page_height, sec.page_width = Cm(29.7), Cm(21.0)
    sec.left_margin, sec.top_margin, sec.right_margin, sec.bottom_margin = Cm(3), Cm(3), Cm(2), Cm(2)
    st = doc.styles['Normal']
    st.font.name, st.font.size = 'Times New Roman', Pt(12)
    st.element.rPr.rFonts.set(qn('w:eastAsia'), 'Times New Roman')

    def par(txt, tam=10, alinh=WD_ALIGN_PARAGRAPH.CENTER, antes=0, depois=4, manter=False):
        p = doc.add_paragraph()
        p.alignment = alinh
        p.paragraph_format.space_before, p.paragraph_format.space_after = Pt(antes), Pt(depois)
        p.paragraph_format.keep_with_next = manter
        p.add_run(txt).font.size = Pt(tam)
        return p

    def fonte():
        par('Fonte: elaboração própria.', depois=18)

    def tabela(num, titulo, cols, linhas, larg, negrito_linha=None, negrito_col=None, nota=None):
        par(f'Tabela {num} – {titulo}', antes=6, manter=True)
        tb = doc.add_table(rows=1, cols=len(cols))
        tb.style = 'Table Grid'
        tb.alignment = WD_TABLE_ALIGNMENT.CENTER
        tb.autofit = False
        for i, c in enumerate(cols):
            tb.rows[0].cells[i].text = c
            shd = OxmlElement('w:shd')
            shd.set(qn('w:val'), 'clear'); shd.set(qn('w:fill'), 'D9D9D9')
            tb.rows[0].cells[i]._tc.get_or_add_tcPr().append(shd)
        for li in linhas:
            cs = tb.add_row().cells
            for i, v in enumerate(li):
                cs[i].text = v
        # Larguras fixas: layout "fixed" + grade de colunas + largura de cada célula
        tbl_pr = tb._tbl.tblPr
        layout = OxmlElement('w:tblLayout')
        layout.set(qn('w:type'), 'fixed')
        tbl_pr.append(layout)
        margens = OxmlElement('w:tblCellMar')
        for lado in ('left', 'right'):
            m = OxmlElement(f'w:{lado}')
            m.set(qn('w:w'), '57')  # 0,1 cm
            m.set(qn('w:type'), 'dxa')
            margens.append(m)
        tbl_pr.append(margens)
        for ci, col in enumerate(tb.columns):
            col.width = Cm(larg[ci])
        for gc, l in zip(tb._tbl.tblGrid.findall(qn('w:gridCol')), larg):
            gc.set(qn('w:w'), str(int(l / 2.54 * 1440)))
        for ri, row in enumerate(tb.rows):
            for ci, cel in enumerate(row.cells):
                cel.width = Cm(larg[ci])
                if ri == 0:
                    cel.text = QUEBRA.get(cel.text, cel.text)
                for p in cel.paragraphs:
                    p.alignment = WD_ALIGN_PARAGRAPH.LEFT if (ci == 0 and ri > 0) else WD_ALIGN_PARAGRAPH.CENTER
                    p.paragraph_format.space_after = Pt(0)
                    for r in p.runs:
                        r.font.size = Pt(8.5)
                        r.bold = ri == 0 or ri - 1 == negrito_linha or ci == negrito_col
        if nota:
            par(nota, tam=9, alinh=WD_ALIGN_PARAGRAPH.LEFT, antes=2, depois=2)
        fonte()

    par('Figuras e tabelas da Seção 4.5 (copiar para os locais correspondentes)', tam=12,
        depois=12).runs[0].bold = True
    ordem = [(18, None), (19, None), ('T3', None), (20, None), ('T4', None), (21, None), (22, None)]
    for item, _ in ordem:
        if item == 'T3':
            tabela(3, 'Sub-bacias com melhor desempenho do sistema completo (critério EA ≥ 1; melhor '
                   'duração de cada sub-bacia)', *t3, [5.1, 1.5, 1.2, 0.95, 1.05, 1.05, 1.05, 1.1, 0.9, 0.9],
                   negrito_col=7, nota='POD, FAR e PPV do sistema completo (limiares com tolerância + '
                   'curva API). FAR = FP/(FP + VN).')
        elif item == 'T4':
            tabela(4, 'Desempenho médio do limiar inferior por estação do ano (critério EA ≥ 1; média '
                   'sobre sub-bacias e durações)', *t4, [2.6, 1.2, 1.2, 1.1, 1.1, 1.1, 1.2, 1.3, 1.4, 1.2, 1.3],
                   negrito_linha=4)
        else:
            par(f'Figura {item} – {LEGENDAS[item]}', antes=6, manter=True,
                alinh=WD_ALIGN_PARAGRAPH.JUSTIFY)
            doc.add_picture(str(figs[item]), width=Cm(W))
            doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
            doc.paragraphs[-1].paragraph_format.keep_with_next = True
            fonte()
    doc.save(caminho)
    print(caminho.name)


# ---------------------------------------------------------------------------

def main():
    a = argparse.ArgumentParser()
    a.add_argument('--criterio', type=int, default=1, choices=[1, 4])
    a.add_argument('--subbacia', type=int, default=50)
    args = a.parse_args()

    ev, comp, an, sz = ap.carregar(args.criterio)
    serie = comp.set_index(['shi_cd', 'date'])['daily_total_mm']
    sb = args.subbacia
    ev_sb = ev[ev.shi_cd == sb].reset_index(drop=True)
    p_an, p_sz = an[an.shi_cd == sb], sz[sz.shi_cd == sb]

    out = ROOT / f'results/correcao_thiessen/figuras_dissertacao/ea{args.criterio}'
    out.mkdir(parents=True, exist_ok=True)
    figs = {18: out / 'Figura_18_zonas_alerta_API_anual.png',
            19: out / 'Figura_19_limiares_ID_anual.png',
            20: out / 'Figura_20_resumo_sazonal.png',
            21: out / 'Figura_21_limiares_ID_sazonais.png',
            22: out / 'Figura_22_zonas_alerta_API_sazonais.png'}

    ap.figura_zonas(ev_sb, p_an, serie, figs[18]); print(figs[18].name)
    figura_19(ev_sb, p_an, figs[19])
    figura_20(an, sz, figs[20])
    ap.figura_sazonal(ev_sb, p_an, p_sz, figs[21]); print(figs[21].name)
    figura_22(ev_sb, p_sz, serie, figs[22])

    t3 = dados_tabela_3(an)
    t4 = dados_tabela_4(an, sz, ev, args.criterio)
    tabela_png(*t3, [5.1, 1.5, 1.2, 0.95, 1.05, 1.05, 1.05, 1.1, 0.9, 0.9], out / 'Tabela_03_subbacias.png',
               negrito_col=7)
    tabela_png(*t4, [2.6, 1.2, 1.2, 1.1, 1.1, 1.1, 1.2, 1.3, 1.4, 1.2, 1.3], out / 'Tabela_04_sazonal.png',
               negrito_linha=4)
    documento(figs, t3, t4, out / 'Figuras_secao_4_5.docx')
    print('ok ->', out)


if __name__ == '__main__':
    main()
