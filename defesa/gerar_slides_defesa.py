"""Gera defesa/Slides_defesa_com_roteiro.pptx: slides + roteiro nas notas do apresentador."""
import sys
from pathlib import Path
from PIL import Image
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION, XL_LABEL_POSITION

ROOT = Path(sys.argv[1])
OUT = ROOT / "defesa" / "Slides_defesa_com_roteiro_v4.pptx"

FIG = {
    "f1": ROOT / "artigo/figuras_pt/Figura_fluxograma_metodologia.png",
    "f2": ROOT / "artigo/figuras_pt/Figura_01_area_de_estudo.png",
    "f3": ROOT / "results/revisao_banca/figuras/Figura_03_poligonos_thiessen.png",
    "f4": ROOT / "artigo/figuras_pt/Figura_02_tipos_de_ocorrencia.png",
    "f5": ROOT / "artigo/figuras_pt/Figura_03_duracao_tipos_I_II.png",
    "f6": ROOT / "artigo/figuras_pt/Figura_04_duracao_tipo_III.png",
    "f9": ROOT / "artigo/figuras_pt/Figura_07_horario_por_estacao.png",
    "f12": ROOT / "artigo/figuras_pt/Figura_08_densidade_por_tipo.png",
    "f15": ROOT / "artigo/figuras_pt/Figura_11_distancia_estacao.png",
    "f17": ROOT / "artigo/figuras_pt/Figura_14_declividade_tipo_III.png",
    "f18": ROOT / "artigo/figuras_pt/Figura_12_dispersao_ID_estacao_24.png",
    "f19": ROOT / "results/figuras_dissertacao/ea1/Figura_18_zonas_alerta_API_anual.png",
    "f20": ROOT / "results/figuras_dissertacao/ea1/Figura_19_limiares_ID_anual.png",
    "f21": ROOT / "results/figuras_dissertacao/ea1/Figura_20_resumo_sazonal.png",
    "f23": ROOT / "results/figuras_dissertacao/ea1/Figura_22_zonas_alerta_API_sazonais.png",
    "esq": ROOT / "defesa/figuras_slides/esquema_curva_API.png",
    "esqT": ROOT / "defesa/figuras_slides/esquema_thiessen_subbacia.png",
    "f7": ROOT / "artigo/figuras_pt/Figura_05_distribuicao_temporal.png",
    "f8": ROOT / "artigo/figuras_pt/Figura_06_sazonal_por_tipo.png",
    "f10": ROOT / "defesa/figuras_pdf/Figura_10_mapa_pontos.jpeg",
    "f11": ROOT / "defesa/figuras_pdf/Figura_11_bairros.jpeg",
    "f13": ROOT / "artigo/figuras_pt/Figura_09_densidade_sazonal.png",
    "f14": ROOT / "artigo/figuras_pt/Figura_10_poligonos_thiessen.png",
    "f16": ROOT / "artigo/figuras_pt/Figura_13_topografia_drenagem.png",
    "f22": ROOT / "results/figuras_dissertacao/ea1/Figura_21_limiares_ID_sazonais.png",
}
for k, p in FIG.items():
    assert p.exists(), p

NAVY = RGBColor(0x0B, 0x25, 0x45)
TEAL = RGBColor(0x13, 0x60, 0x7C)
SKY = RGBColor(0x8D, 0xA9, 0xC4)
TINT = RGBColor(0xEA, 0xF1, 0xF6)
ORANGE = RGBColor(0xD9, 0x6C, 0x1A)
RED = RGBColor(0xB8, 0x32, 0x27)
GREEN = RGBColor(0x2E, 0x7D, 0x4F)
GRAY = RGBColor(0x5B, 0x66, 0x70)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
INK = RGBColor(0x1E, 0x29, 0x33)
HEAD, BODY = "Cambria", "Calibri"

prs = Presentation()
prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
TITLE_ONLY = prs.slide_layouts[5]
BLANK = prs.slide_layouts[6]
counter = {"n": 0}


def bg(slide, color):
    f = slide.background.fill
    f.solid()
    f.fore_color.rgb = color


def text(slide, x, y, w, h, runs, size=16, color=INK, bold=False, font=BODY,
         align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, italic=False, space_after=6, name=None):
    """runs: str | list of paragraphs; each paragraph str or list of (text, opts)."""
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    if name:
        tb.name = name
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    for m in ("margin_left", "margin_right", "margin_top", "margin_bottom"):
        setattr(tf, m, 0)
    paras = [runs] if isinstance(runs, str) else runs
    for i, para in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.space_after = Pt(space_after)
        parts = [(para, {})] if isinstance(para, str) else para
        for t, o in parts:
            r = p.add_run()
            r.text = t
            f = r.font
            f.name = o.get("font", font)
            f.size = Pt(o.get("size", size))
            f.bold = o.get("bold", bold)
            f.italic = o.get("italic", italic)
            f.color.rgb = o.get("color", color)
    return tb


def box(slide, x, y, w, h, fill=TINT, line=None, shape=MSO_SHAPE.ROUNDED_RECTANGLE, name=None):
    s = slide.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    if name:
        s.name = name
    s.fill.solid()
    s.fill.fore_color.rgb = fill
    if line is None:
        s.line.fill.background()
    else:
        s.line.color.rgb = line
        s.line.width = Pt(1.25)
    s.shadow.inherit = False
    if shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        s.adjustments[0] = 0.08
    return s


def image(slide, key, x, y, w, h, align="center", alt=""):
    """Fit image inside box (x,y,w,h) keeping aspect ratio."""
    p = FIG[key]
    iw, ih = Image.open(p).size
    r = iw / ih
    if w / h > r:
        nh, nw = h, h * r
    else:
        nw, nh = w, w / r
    nx = x + (w - nw) / 2 if align == "center" else (x if align == "left" else x + w - nw)
    ny = y + (h - nh) / 2
    pic = slide.shapes.add_picture(str(p), Inches(nx), Inches(ny), Inches(nw), Inches(nh))
    pic.name = f"Figura {key}"
    if alt:
        pic._element.nvPicPr.cNvPr.set("descr", alt)
    return nx, ny, nw, nh


def stat(slide, x, y, w, h, big, label, color=TEAL, big_size=34, fill=TINT):
    box(slide, x, y, w, h, fill=fill)
    text(slide, x + 0.2, y + 0.15, w - 0.4, h * 0.55, big, size=big_size, bold=True,
         color=color, font=HEAD, anchor=MSO_ANCHOR.BOTTOM)
    text(slide, x + 0.2, y + 0.15 + h * 0.55 + 0.05, w - 0.4, h * 0.45 - 0.3, label,
         size=13, color=GRAY)


def caption(slide, s, y=6.75):
    text(slide, 0.6, y, 9.5, 0.3, s, size=11, color=GRAY, italic=True)


def footer(slide, dark=False):
    c = SKY if dark else GRAY
    text(slide, 0.6, 7.05, 8, 0.3, "Defesa de mestrado · Hanna Viana · 15/12/2026", size=10, color=c)
    text(slide, 11.7, 7.05, 1.03, 0.3, str(counter["n"]), size=10, color=c, align=PP_ALIGN.RIGHT)


def new_slide(title, dark=False, extra=False, sec=None):
    counter["n"] += 1
    s = prs.slides.add_slide(TITLE_ONLY)
    bg(s, NAVY if dark else WHITE)
    t = s.shapes.title
    t.left, t.top, t.width, t.height = Inches(0.6), Inches(0.35), Inches(12.1), Inches(0.95)
    tf = t.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    for m in ("margin_left", "margin_right", "margin_top", "margin_bottom"):
        setattr(tf, m, 0)
    tf.text = title
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.LEFT
    f = p.runs[0].font
    f.name, f.size, f.bold = HEAD, Pt(32), True
    f.color.rgb = WHITE if dark else NAVY
    if extra:
        text(s, 10.6, 0.1, 2.13, 0.3, "SLIDE EXTRA · arguição", size=11, bold=True,
             color=ORANGE, align=PP_ALIGN.RIGHT)
    if sec:
        text(s, 0.6, 0.12, 8, 0.28, sec.upper(), size=11, bold=True, color=ORANGE)
    footer(s, dark)
    return s


def table(slide, rows, x, y, w, h, size=14, first_col_left=False, highlight_rows=(), col_widths=None):
    t = slide.shapes.add_table(len(rows), len(rows[0]), Inches(x), Inches(y), Inches(w), Inches(h)).table
    if col_widths:
        for i, cw in enumerate(col_widths):
            t.columns[i].width = Inches(cw)
    for r_i, row in enumerate(rows):
        for c_i, val in enumerate(row):
            cell = t.cell(r_i, c_i)
            cell.text = val
            cell.margin_left = cell.margin_right = Inches(0.06)
            cell.margin_top = cell.margin_bottom = Inches(0.03)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            p = cell.text_frame.paragraphs[0]
            p.alignment = PP_ALIGN.LEFT if (first_col_left and c_i == 0) else PP_ALIGN.CENTER
            hi = r_i in highlight_rows
            cell.fill.solid()
            cell.fill.fore_color.rgb = NAVY if r_i == 0 else (TINT if hi else WHITE)
            if not p.runs:
                continue
            f = p.runs[0].font
            f.name, f.size = BODY, Pt(size)
            hi = r_i in highlight_rows
            f.bold = r_i == 0 or hi
            f.color.rgb = WHITE if r_i == 0 else INK
            cell.fill.solid()
            cell.fill.fore_color.rgb = NAVY if r_i == 0 else (TINT if hi else WHITE)
    return t


def notes(slide, tempo, chave, fala, analisar=None, perguntas=None, atencao=None):
    parts = [f"⏱ {tempo}", "", "FRASE-CHAVE (decore esta):", chave, "", "O QUE FALAR:", fala.strip()]
    if analisar:
        parts += ["", "O QUE ANALISAR / COMO LER O QUE ESTÁ NA TELA:", analisar.strip()]
    if perguntas:
        parts += ["", "SE PERGUNTAREM (arguição):", perguntas.strip()]
    if atencao:
        parts += ["", "ATENÇÃO:", atencao.strip()]
    slide.notes_slide.notes_text_frame.text = "\n".join(parts)


def style_chart(chart, legend=True):
    chart.font.name = BODY
    chart.font.size = Pt(13)
    chart.font.color.rgb = INK
    chart.has_legend = legend
    if legend:
        chart.legend.position = XL_LEGEND_POSITION.BOTTOM
        chart.legend.include_in_layout = False


# =========================== SLIDES ===========================

# 1 Capa
counter["n"] += 1
s = prs.slides.add_slide(BLANK)
bg(s, NAVY)
text(s, 0.9, 1.2, 11, 0.4, "DEFESA DE MESTRADO", size=16, bold=True, color=SKY)
text(s, 0.9, 1.8, 11.2, 2.4,
     "Limiares de precipitação para alerta precoce de alagamentos urbanos no Rio de Janeiro",
     size=40, bold=True, color=WHITE, font=HEAD, anchor=MSO_ANCHOR.TOP)
text(s, 0.9, 4.45, 11, 0.5, "Chuva do Alerta Rio × alagamentos do COR-Rio, por pluviômetro e por sub-bacia",
     size=20, color=SKY, italic=True)
text(s, 0.9, 5.5, 8, 1.2, [[("Hanna Viana", {"bold": True, "size": 20, "color": WHITE})],
                            [("Orientador: Prof. Fabricio", {"size": 16, "color": SKY})],
                            [("15 de dezembro de 2026", {"size": 16, "color": SKY})]], space_after=4)
notes(s, "1 min · relógio 1:00",
      "Eu junto a chuva medida pelo Alerta Rio com os alagamentos registrados pelo COR-Rio para descobrir quanta chuva basta para alagar cada parte da cidade.",
      """Bom dia a todos. Agradeço aos membros da banca pela presença e pela leitura do trabalho, e ao meu orientador, professor Fabricio. Vou apresentar a dissertação "Limiares de precipitação para alerta precoce de alagamentos urbanos no Rio de Janeiro". Em uma frase: eu junto a chuva medida pelo Alerta Rio com os alagamentos registrados pelo COR-Rio para descobrir quanta chuva basta para alagar cada parte da cidade.""",
      analisar="Antes de começar, complete na capa o nome completo do orientador e o programa/instituição, se quiser que apareçam.")

# 1b Sumário
s = new_slide("Sumário")
itens = [("1", "Introdução", "problema, pergunta, hipóteses e objetivos", "3–7"),
         ("2", "Área, dados e método", "Alerta Rio, COR-Rio e fluxograma", "8–10"),
         ("3", "Caracterização", "tipos, duração, quando, onde, rede e topografia", "11–19"),
         ("4", "Pareamento e limiares API", "polígonos de Thiessen, três zonas, curva API, pluviômetros", "20–23"),
         ("5", "Limiares por sub-bacia", "média ponderada, K, desempenho, sazonalidade", "24–34"),
         ("6", "Hipóteses e conclusões", "", "35–36")]
for i, (n, h, b, sl) in enumerate(itens):
    col, row = i // 3, i % 3
    x, y = 0.6 + col * 6.2, 1.5 + row * 1.75
    box(s, x, y, 5.9, 1.5)
    c = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x + 0.25), Inches(y + 0.3), Inches(0.9), Inches(0.9))
    c.fill.solid(); c.fill.fore_color.rgb = NAVY if i < 3 else TEAL; c.line.fill.background(); c.shadow.inherit = False
    text(s, x + 0.25, y + 0.3, 0.9, 0.9, n, size=24, bold=True, color=WHITE, font=HEAD, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    text(s, x + 1.4, y + 0.22, 4.3, 0.5, h, size=19, bold=True, color=NAVY, font=HEAD)
    if b:
        text(s, x + 1.4, y + 0.75, 4.3, 0.65, b, size=13, color=GRAY)
    text(s, x + 4.6, y + 1.12, 1.15, 0.3, "slides " + sl, size=11, color=GRAY, align=PP_ALIGN.RIGHT)
notes(s, "0,5 min · relógio 1:30",
      "Primeiro a caracterização dos alagamentos, depois o método de limiares com Thiessen e API, e por fim a extensão por sub-bacia.",
      """A apresentação segue a ordem da dissertação. Depois da introdução e dos dados, mostro a caracterização das ocorrências: o que acontece, quando e onde. Em seguida, o método de pareamento por Thiessen e os limiares com o índice de chuva antecedente, com os resultados por pluviômetro. Depois, a extensão por sub-bacia, que é a contribuição própria da dissertação. E fecho com as hipóteses e as conclusões.""",
      analisar="Não leia os seis itens. Diga a frase-chave e passe. Os números à direita de cada bloco são os slides de cada parte.")

# 2 O problema
s = new_slide("Alagamentos param a cidade, e faltam limiares locais")
cards = [("Relevo", "Maciços íngremes escoam a água rápido para as baixadas, onde está a maior parte da cidade"),
         ("Ocupação", "Solo muito impermeabilizado; a drenagem nem sempre acompanhou o crescimento"),
         ("Chuva", "No verão, tempestades convectivas curtas e intensas sobrecarregam a drenagem em minutos")]
for i, (h, b) in enumerate(cards):
    x = 0.6 + i * 4.1
    box(s, x, 1.6, 3.8, 2.7)
    text(s, x + 0.3, 1.8, 0.8, 0.6, str(i + 1), size=36, bold=True, color=ORANGE, font=HEAD)
    text(s, x + 0.3, 2.45, 3.2, 0.5, h, size=22, bold=True, color=NAVY, font=HEAD)
    text(s, x + 0.3, 3.0, 3.2, 1.3, b, size=15)
box(s, 0.6, 4.7, 12.1, 1.7, fill=NAVY)
text(s, 1.0, 4.85, 11.3, 1.4,
     [[("A lacuna: ", {"bold": True, "color": ORANGE}),
       ("faltam limiares de chuva locais, calibrados com os impactos que de fato aconteceram. Chuva e impacto costumam ser estudados separadamente; este trabalho junta os dois.", {"color": WHITE})]],
     size=20, anchor=MSO_ANCHOR.MIDDLE)
notes(s, "1,5 min · relógio 3:00",
      "A lacuna é que faltam limiares de chuva locais, calibrados com os impactos que de fato aconteceram.",
      """Alagamentos param a cidade: afetam a mobilidade, a saúde e as operações da prefeitura. No Rio, três fatores se somam. O relevo: maciços íngremes escoam a água rapidamente para as baixadas, onde está a maior parte da cidade. A ocupação: o solo é muito impermeabilizado e a drenagem nem sempre acompanhou o crescimento. E a chuva: no verão, tempestades convectivas curtas e intensas sobrecarregam a drenagem em minutos.

A lacuna é que faltam limiares de chuva locais, calibrados com os impactos que de fato aconteceram. Em geral, chuva e impacto são estudados separadamente. Este trabalho junta as duas coisas.""",
      analisar="Aponte os três cartões em ordem (1, 2, 3) e termine no bloco escuro da lacuna. Ele é a ponte para a pergunta de pesquisa.")

# 3 Pergunta
counter["n"] += 1
s = prs.slides.add_slide(TITLE_ONLY)
bg(s, NAVY)
t = s.shapes.title
t.left, t.top, t.width, t.height = Inches(0.9), Inches(0.6), Inches(11.5), Inches(0.6)
t.text_frame.text = "Pergunta de pesquisa"
r = t.text_frame.paragraphs[0].runs[0].font
r.name, r.size, r.bold, r.color.rgb = HEAD, Pt(20), True, SKY
t.text_frame.paragraphs[0].alignment = PP_ALIGN.LEFT
text(s, 0.9, 1.6, 11.5, 2.6,
     "Quanta chuva, em quanto tempo e sobre que condição antecedente basta para gerar alagamento em cada parte da cidade?",
     size=36, bold=True, color=WHITE, font=HEAD, anchor=MSO_ANCHOR.MIDDLE)
for i, (h, b) in enumerate([("Intensidade e duração", "quanta chuva, em quanto tempo"),
                            ("Condição antecedente", "a chuva dos dias anteriores"),
                            ("Dimensão espacial", "em cada parte da cidade")]):
    x = 0.9 + i * 3.9
    box(s, x, 4.7, 3.6, 1.5, fill=TEAL)
    text(s, x + 0.25, 4.85, 3.1, 0.5, h, size=19, bold=True, color=WHITE)
    text(s, x + 0.25, 5.4, 3.1, 0.6, b, size=15, color=TINT)
footer(s, dark=True)
notes(s, "0,5 min · relógio 3:30",
      "Quanta chuva, em quanto tempo e sobre que condição antecedente basta para gerar alagamento em cada parte da cidade?",
      """A pergunta que guia o trabalho é: quanta chuva, em quanto tempo e sobre que condição antecedente basta para gerar alagamento em cada parte da cidade? Ela tem três partes: intensidade e duração, chuva dos dias anteriores, e a dimensão espacial.""",
      analisar="Leia a pergunta devagar e faça uma pausa depois. É o slide mais curto e o que dá o tom do resto. Os três blocos de baixo mostram as três partes da pergunta.")

# 4 Hipóteses
s = new_slide("Três hipóteses")
hyp = [("H1", "Condição antecedente", "Se o sistema já está carregado pela chuva dos dias anteriores, basta menos intensidade para alagar."),
       ("H2", "Memória heterogênea", "A velocidade com que essa memória se perde (o coeficiente K do API) varia entre as sub-bacias."),
       ("H3", "Sazonalidade", "Limiares por estação do ano reduzem os alarmes falsos no período seco sem perder detecção.")]
for i, (code, h, b) in enumerate(hyp):
    y = 1.55 + i * 1.75
    box(s, 0.6, y, 12.1, 1.5)
    c = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(0.9), Inches(y + 0.25), Inches(1.0), Inches(1.0))
    c.fill.solid(); c.fill.fore_color.rgb = TEAL; c.line.fill.background(); c.shadow.inherit = False
    text(s, 0.9, y + 0.25, 1.0, 1.0, code, size=24, bold=True, color=WHITE, font=HEAD,
         align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    text(s, 2.25, y + 0.2, 10.2, 0.45, h, size=21, bold=True, color=NAVY, font=HEAD)
    text(s, 2.25, y + 0.7, 10.2, 0.7, b, size=17)
notes(s, "1,5 min · relógio 5:00",
      "H1: menos intensidade basta se já choveu antes. H2: K varia entre sub-bacias. H3: limiares sazonais reduzem alarmes falsos sem perder detecção.",
      """Formulei três hipóteses.

H1, condição antecedente: se o sistema já está carregado pela chuva dos dias anteriores, basta menos intensidade para alagar.

H2, memória heterogênea: a velocidade com que essa memória se perde, representada pelo coeficiente K do índice de precipitação antecedente, o API, varia entre as sub-bacias.

H3, sazonalidade: limiares separados por estação do ano reduzem os alarmes falsos no período seco sem perder detecção.

Volto às três no final.""",
      analisar="Guarde a expressão \"sem perder detecção\" da H3: no slide 35 é exatamente ela que faz a H3 não ser confirmada (o POD cai no inverno).")

# 5 Objetivos
s = new_slide("Objetivos")
box(s, 0.6, 1.5, 12.1, 1.35, fill=NAVY)
text(s, 0.95, 1.6, 11.4, 1.15,
     [[("Geral: ", {"bold": True, "color": ORANGE}),
       ("investigar a relação entre a chuva do Alerta Rio e os alagamentos do COR-Rio e estabelecer limiares que possam apoiar o alerta precoce.", {"color": WHITE})]],
     size=19, anchor=MSO_ANCHOR.MIDDLE)
steps = [("Caracterizar", "onde, quando e por quanto tempo os alagamentos acontecem"),
         ("Parear", "ligar cada ocorrência à chuva que a provocou"),
         ("Estabelecer limiares", "por pluviômetro e por sub-bacia, condicionados à chuva antecedente")]
for i, (h, b) in enumerate(steps):
    x = 0.6 + i * 4.15
    box(s, x, 3.3, 3.7, 2.9)
    text(s, x + 0.3, 3.45, 3.1, 0.6, f"0{i + 1}", size=30, bold=True, color=ORANGE, font=HEAD)
    text(s, x + 0.3, 4.1, 3.1, 0.5, h, size=21, bold=True, color=NAVY, font=HEAD)
    text(s, x + 0.3, 4.65, 3.1, 1.4, b, size=16)
    if i < 2:
        a = s.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, Inches(x + 3.75), Inches(4.5), Inches(0.35), Inches(0.45))
        a.fill.solid(); a.fill.fore_color.rgb = SKY; a.line.fill.background(); a.shadow.inherit = False
notes(s, "1 min · relógio 6:00",
      "Primeiro caracterizar onde, quando e por quanto tempo; depois ligar cada ocorrência à chuva; por fim, estabelecer os limiares.",
      """O objetivo geral é investigar a relação entre a chuva do Alerta Rio e os alagamentos do COR-Rio e estabelecer limiares que possam apoiar o alerta precoce. Os três objetivos específicos seguem a ordem dos resultados: primeiro caracterizar onde, quando e por quanto tempo os alagamentos acontecem; depois ligar cada ocorrência à chuva; e, por fim, estabelecer os limiares, por pluviômetro e por sub-bacia, condicionados à chuva antecedente.""",
      analisar="Os três blocos numerados são a ordem dos resultados. Use-os como mapa da apresentação: 01 = slides 11 a 19, 02 = slide 20, 03 = slides 21 a 34.")

# 6 Artigo publicado
s = new_slide("Parte do trabalho já está publicada")
box(s, 0.6, 1.5, 12.1, 1.3, fill=NAVY)
text(s, 0.95, 1.6, 11.4, 1.1,
     [[("Urban Climate", {"bold": True, "italic": True, "color": WHITE}),
       (", v. 68, 2026  ·  primeira página no Apêndice A", {"color": SKY})]],
     size=24, anchor=MSO_ANCHOR.MIDDLE)
box(s, 0.6, 3.15, 5.85, 3.3)
text(s, 0.95, 3.35, 5.2, 0.5, "No artigo (Seções 4.1 a 4.4)", size=21, bold=True, color=NAVY, font=HEAD)
text(s, 0.95, 3.95, 5.2, 2.4, ["Caracterização: tipos, duração, quando e onde",
                               "Rede de pluviômetros e topografia",
                               "Limiares por pluviômetro (13 estações)"], size=17, space_after=10)
box(s, 6.85, 3.15, 5.85, 3.3, fill=TEAL)
text(s, 7.2, 3.35, 5.2, 0.5, "Novo na dissertação", size=21, bold=True, color=WHITE, font=HEAD)
text(s, 7.2, 3.95, 5.2, 2.4, ["Extensão para as 51 sub-bacias",
                              "Otimização do coeficiente K",
                              "Limiares por estação do ano"], size=17, color=WHITE, space_after=10)
notes(s, "0,5 min · relógio 6:30",
      "O que vem depois — sub-bacias, otimização de K e sazonalidade — é contribuição própria da dissertação.",
      """Uma parte deste trabalho já foi publicada na Urban Climate, volume 68, em 2026. Corresponde às seções 4.1 a 4.4 da dissertação, e a primeira página está no Apêndice A. O que vem depois, a extensão por sub-bacia, a otimização de K e a análise sazonal, é contribuição própria da dissertação.""",
      analisar="Este slide é importante: mostra à banca, logo no início, o que é novo em relação ao artigo. Aponte o bloco da direita ao dizer \"contribuição própria\".")

# 7 Área de estudo
s = new_slide("Área de estudo: o município do Rio de Janeiro")
image(s, "f2", 0.6, 1.45, 8.6, 5.3, align="left", alt="Figura 2: localização e topografia do município do Rio de Janeiro com os 33 pluviômetros")
stat(s, 9.6, 1.6, 3.1, 1.55, "33", "pluviômetros do Alerta Rio (pontos laranja)")
stat(s, 9.6, 3.35, 3.1, 1.55, "51", "sub-bacias hidrográficas do Data.Rio")
box(s, 9.6, 5.1, 3.1, 1.55)
text(s, 9.8, 5.2, 2.7, 1.35, "Maciços: Tijuca, Pedra Branca e Gericinó-Mendanha, separados por baixadas",
     size=14, color=INK, anchor=MSO_ANCHOR.MIDDLE)
caption(s, "Figura 2 da dissertação (p. 30)")
notes(s, "1 min · relógio 7:30",
      "33 pluviômetros do Alerta Rio e 51 sub-bacias do Data.Rio.",
      """A área de estudo é o município do Rio de Janeiro. No mapa da direita, a topografia mostra os três maciços: Tijuca, Pedra Branca e Gericinó-Mendanha, separados por baixadas onde está a maior parte da ocupação. Os pontos laranja são os 33 pluviômetros do Alerta Rio. Na análise por sub-bacia, usei as 51 sub-bacias hidrográficas do Data.Rio.""",
      analisar="""Três mapas encaixados: (a) América do Sul; (b) estado do RJ com o município em laranja; (c) topografia do município, de bege (0 m) a marrom (~1.000 m), com os 33 pluviômetros numerados.
- Aponte os três maciços no mapa: Gericinó-Mendanha a noroeste, Pedra Branca a oeste-centro, Tijuca no leste. Isso prepara a discussão de topografia do slide 19.
- A rede é bem mais densa no leste (Centro, Zona Sul, Zona Norte) que no oeste. Isso afeta o tamanho dos polígonos de Thiessen (slide 20).
- Mensagem: o relevo cria contrastes em poucos quilômetros; encostas escoam rápido, baixadas acumulam.""",
      atencao="Os rótulos desta figura estão em inglês (\"South America\", \"Elevation\") porque ela veio do artigo. Se notarem: \"é a mesma figura do artigo publicado\".")

# 8 Dados
s = new_slide("Dados: duas bases operacionais (2015–2024)")
box(s, 0.6, 1.5, 5.6, 2.2)
text(s, 0.9, 1.65, 5.0, 0.5, "Chuva · Alerta Rio", size=21, bold=True, color=NAVY, font=HEAD)
text(s, 0.9, 2.2, 5.0, 1.4, ["33 pluviômetros", "Registro a cada 15 minutos", "10/04/2015 a 26/03/2024"], size=16, space_after=4)
box(s, 0.6, 3.95, 5.6, 2.7)
text(s, 0.9, 4.1, 5.0, 0.5, "Impacto · COR-Rio", size=21, bold=True, color=NAVY, font=HEAD)
text(s, 0.9, 4.65, 5.0, 1.9, [[("Tipo I", {"bold": True}), (" · lâmina d'água · 0–15 cm", {})],
                              [("Tipo II", {"bold": True}), (" · bolsão d'água · 15–30 cm", {})],
                              [("Tipo III", {"bold": True}), (" · alagamento · 30–50 cm", {})]], size=16, space_after=8)
funnel = [("87.620", "registros brutos do COR-Rio", 6.0, SKY),
          ("4.868", "acúmulo de água em via · banco descritivo", 5.3, TEAL),
          ("4.532", "com coordenadas válidas · análises espaciais", 4.6, TEAL),
          ("4.350", "Tipos II e III com coordenadas · EA/ESA por sub-bacia", 3.9, NAVY)]
for i, (n, lab, w, col) in enumerate(funnel):
    y = 1.5 + i * 1.3
    x = 6.7 + (6.0 - w) / 2
    box(s, x, y, w, 1.1, fill=col)
    text(s, x + 0.2, y + 0.05, w - 0.4, 0.55, n, size=26, bold=True, color=WHITE, font=HEAD, align=PP_ALIGN.CENTER)
    text(s, x + 0.1, y + 0.6, w - 0.2, 0.45, lab, size=12, color=WHITE, align=PP_ALIGN.CENTER)
notes(s, "1,5 min · relógio 9:00",
      "Dos 87.620 registros brutos, selecionei os 4.868 de acúmulo de água em via.",
      """São duas bases operacionais, de abril de 2015 a março de 2024. A chuva vem do Alerta Rio: 33 pluviômetros com registro a cada 15 minutos. O impacto vem do COR-Rio: dos 87.620 registros brutos, selecionei os 4.868 de acúmulo de água em via. Eles foram agrupados em três classes de severidade pela altura da lâmina: Tipo I, lâmina d'água, de 0 a 15 centímetros; Tipo II, bolsão d'água, de 15 a 30; e Tipo III, alagamento, de 30 a 50. Dos 4.868, 4.532 têm coordenadas válidas e entram nas análises espaciais.""",
      analisar="""O funil à direita são os três N que você precisa saber:
- 4.868 = banco descritivo (Tipos I, II e III): tipo, duração, padrões temporais.
- 4.532 = os 4.868 com coordenadas válidas: mapas, densidade, distância ao pluviômetro.
- 4.350 = Tipos II e III com coordenadas: análise EA/ESA por sub-bacia.""",
      perguntas="\"Por que 4.346 no fluxograma e não 4.350?\" Dos 4.350 georreferenciados, 4 registros Tipo II ficaram fora dos polígonos de Thiessen (Seção 3.2.3).")

# 9 Fluxograma
s = new_slide("Método em quatro etapas")
image(s, "f1", 0.6, 1.35, 5.0, 5.4, align="left", alt="Figura 1: fluxograma metodológico")
etapas = [("1  Dados", "Alerta Rio e COR-Rio"),
          ("2  Pré-processamento", "Limpeza; eventos de chuva separados por ≥ 6 h secas; pareamento ocorrência → pluviômetro por Thiessen"),
          ("3  Classificação", "Dias com (EA) e sem (ESA) alagamento, em pluviômetro e sub-bacia; cálculo do API"),
          ("4  Limiares e avaliação", "Três zonas, busca em grade e métricas")]
for i, (h, b) in enumerate(etapas):
    y = 1.45 + i * 1.33
    box(s, 6.2, y, 6.5, 1.18)
    text(s, 6.45, y + 0.1, 6.0, 0.4, h, size=19, bold=True, color=NAVY, font=HEAD)
    text(s, 6.45, y + 0.52, 6.0, 0.62, b, size=14)
caption(s, "Figura 1 da dissertação (p. 28)")
notes(s, "1,5 min · relógio 10:30",
      "Quatro etapas: dados, pré-processamento e pareamento, classificação EA/ESA com API, limiares e avaliação.",
      """O método tem quatro etapas. Etapa 1: as duas bases. Etapa 2: a limpeza, a definição dos eventos de chuva, separados por pelo menos 6 horas secas, e o pareamento de cada ocorrência com um pluviômetro, pelos polígonos de Thiessen. Etapa 3: os dias são classificados em com alagamento, EA, e sem alagamento, ESA, em duas escalas, pluviômetro e sub-bacia, e calcula-se o API. Etapa 4: os limiares de três zonas e a avaliação. As caixas lilás, à direita, são as análises descritivas e topográficas. Vou seguir a ordem da dissertação: primeiro a caracterização das ocorrências, depois o pareamento e os limiares com o API, e por fim a extensão por sub-bacia.""",
      analisar="""Não leia todas as caixas. Percorra as quatro faixas de cima para baixo com o ponteiro.
Cores das caixas: azul = dados de entrada; verde = processamento; laranja = limiares; lilás = análises descritivas e estatísticas; verde-água = avaliação.
- Faixa 3: dois ramos laranja — por estação (13 estações; EA ≥ 4) e por sub-bacia (51 sub-bacias; 148 pares; EA ≥ 1 e EA ≥ 4) — que convergem no API (janelas de 1 a 10 dias).
- Faixa 4: três zonas (P99 ESA, P5 EA, curva exponencial) → busca em grade; K = 0,85 na estação e K de 0,60 a 0,95 na sub-bacia (empates → 0,85); limiares anuais e sazonais (mín. 10 dias, com ≥ 3 EA e ≥ 3 ESA).
- Caixas lilás: caracterização espaço-temporal (4.868) e controles topográficos (3.918 Tipo II × 428 Tipo III).""",
      perguntas="\"Por que o subconjunto tem 4.346 e não 4.350?\" Dos 4.350 georreferenciados, 4 Tipo II ficaram fora dos polígonos de Thiessen (Seção 3.2.3).")

# 13 Tipos
s = new_slide("O que acontece: predominam os bolsões d'água", sec="4.1 · Caracterização")
image(s, "f4", 0.6, 1.4, 7.6, 5.3, align="left", alt="Figura 4: distribuição dos tipos de ocorrência")
stat(s, 8.6, 1.5, 4.1, 1.6, "86,6%", "Tipo II · bolsão d'água · 4.217 registros", color=TEAL, big_size=38)
stat(s, 8.6, 3.3, 4.1, 1.6, "9,6%", "Tipo III · alagamento · 466 registros", color=RED, big_size=38)
stat(s, 8.6, 5.1, 4.1, 1.6, "3,8%", "Tipo I · lâmina d'água · 185 registros", color=GRAY, big_size=38)
caption(s, "Figura 4 da dissertação (p. 49) · N = 4.868")
notes(s, "1 min · relógio 11:30",
      "A grande maioria dos registros é de bolsão d'água, o Tipo II, com 86,6%.",
      """Começando os resultados. A grande maioria dos registros é de bolsão d'água, o Tipo II, com 86,6%. Alagamento, o mais severo, é 9,6%, e lâmina d'água, 3,8%. O problema mais recorrente que o COR-Rio monitora é o acúmulo de menor escala, que afeta a mobilidade, mas não é inundação de grande porte.""",
      analisar="""Barras horizontais com o número de registros por tipo (N = 4.868): I = 185 (3,8%); II = 4.217 (86,6%); III = 466 (9,6%).
Mensagem: o banco é dominado por acúmulos frequentes de menor escala. A predominância do Tipo II sugere limitações locais de drenagem. Mas vários pontos críticos de Tipo II ficam perto de corpos d'água e da costa, onde maré e depressões também contribuem: o Tipo II expressa chuva, drenagem, topografia e condições de contorno juntas.
Protocolo do COR-Rio: o bolsão deve escoar pela drenagem; a Comlurb é acionada quando isso não ocorre.""",
      perguntas="\"A menor proporção de Tipo III quer dizer que ele é pouco importante?\" Não. É menos frequente, mas é o que impede totalmente a circulação de veículos leves. Por isso tratei os impactos por classe de severidade.")

# 14 Persistência
s = new_slide("Severidade também é persistência", sec="4.1.1 · Duração")
image(s, "f5", 0.6, 1.3, 8.4, 2.7, align="left", alt="Figura 5: duração dos Tipos I e II")
image(s, "f6", 0.6, 4.05, 8.4, 2.7, align="left", alt="Figura 6: duração do Tipo III")
stat(s, 9.4, 1.4, 3.3, 2.45, "1,95 h", "mediana · Tipos I e II\nP90 5,71 h (todos: 6,77 h)", color=TEAL)
stat(s, 9.4, 4.15, 3.3, 2.45, "2,99 h", "mediana · Tipo III\nP90 8,36 h (todos: 22,72 h)", color=RED)
caption(s, "Figuras 5 e 6 da dissertação (p. 50 e 51) · gráficos cortados em 12 h")
notes(s, "1 min · relógio 12:30",
      "Severidade também é persistência.",
      """A duração mostra outro lado da severidade. Nos Tipos I e II, a mediana é de 1,95 hora. No Tipo III, de 2,99 horas, e a cauda é muito mais longa: considerando todas as durações, o P90 do Tipo III chega a quase 23 horas. Severidade também é persistência. Para o alerta, isso sugere que os eventos mais disruptivos dependem também da persistência da chuva, e não só do pico curto. Uma ressalva: parte da cauda longa do Tipo III pode refletir a forma como os registros são encerrados, e não só a hidrologia.""",
      analisar="""Cada figura tem dois painéis: (a) histograma da duração; (b) curva acumulada. Linhas: média (vermelho), mediana (verde), P90 (laranja pontilhado).
- Figura 5 (Tipos I e II): abaixo de 12 h, N = 4.260 de 4.400 com duração válida; média 2,61 h, mediana 1,95 h, P90 5,71 h. Todos os dados: média 3,29 h, mediana 2,03 h, P90 6,77 h. A mediana quase não muda; média e P90 sim, por causa da cauda.
- Figura 6 (Tipo III): abaixo de 12 h, N = 369; mediana 2,99 h, média 3,88 h, P90 8,36 h. Todos (456): mediana 4,12 h, média 8,62 h, P90 22,72 h.
Por que I e II juntos: o Tipo I é pequeno e operacionalmente mais próximo do II.
Duas explicações não excludentes: física (baixadas, saídas restritas, represamento de maré, não testado) e operacional (encerramento tardio do registro).
Implicação: um limiar calibrado na população dominante (I e II) pode representar mal os impactos persistentes do Tipo III.""",
      perguntas="\"Como você sabe que a duração é real?\" Não sei com certeza. A duração vem dos horários de abertura e fechamento do registro. Por isso apresento as duas interpretações e não testei a maré diretamente.",
      atencao="Totais: a Fig. 6 usa 456 (não 466) e a Fig. 5 usa 4.400 (não 4.402). Resposta: \"São os registros com duração válida, com horário de início e de fim consistentes.\" (Confira no script antes de afirmar com certeza.)")

# 15 Quando: mês e estação (Fig 7 e 8)
s = new_slide("Quando: concentração no verão, pico em fevereiro", sec="4.2 · Distribuição temporal")
image(s, "f7", 0.6, 1.3, 8.4, 2.65, align="left", alt="Figura 7: média mensal e totais sazonais")
image(s, "f8", 0.6, 4.05, 8.4, 2.65, align="left", alt="Figura 8: distribuição sazonal por tipo")
stat(s, 9.4, 1.4, 3.3, 1.6, "47,9%", "no verão (2.330) · outono 31,5% · primavera 14,3% · inverno 6,3%", big_size=30)
stat(s, 9.4, 3.15, 3.3, 1.6, "107,7", "média de registros em fevereiro (969 no período)", big_size=30)
box(s, 9.4, 4.9, 3.3, 1.8)
text(s, 9.6, 5.0, 2.9, 1.6, [[("Tipo III: ", {"bold": True, "color": RED}), ("235 no outono > 197 no verão; pico em março", {})]],
     size=14, anchor=MSO_ANCHOR.MIDDLE)
caption(s, "Figuras 7 e 8 da dissertação (p. 51 e 53)")
notes(s, "1 min · relógio 13:30",
      "Quase metade dos registros está no verão, 47,9%, com pico em fevereiro: média de 107,7 por mês.",
      """No tempo, o padrão acompanha o regime de chuva da cidade. Quase metade dos registros está no verão, 47,9%; depois vêm outono, com 31,5%, primavera, com 14,3%, e inverno, com 6,3%. O pico mensal é fevereiro, com média de 107,7 registros por mês, 969 no período. Mesmo assim, há 307 registros no inverno, o que mostra que fatores locais, como drenagem e microtopografia, também importam.

Separando por tipo, o Tipo II define o formato da curva. O Tipo III acompanha o mesmo padrão sazonal: 42% dele está no verão. O mesmo regime de chuva que causa bolsões causa alagamentos.""",
      analisar="""Figura 7 (em cima): (a) média mensal com IC 95% (faixa azul); (b) totais por estação.
- Faixa larga no verão (dezembro vai de quase 0 a ~170): grande variabilidade entre anos; alguns verões tiveram poucos episódios de chuva muito impactantes. No inverno a faixa é estreita: linha de base estável.
Figura 8 (embaixo): mesma coisa por tipo (I azul claro, II azul escuro, III vermelho).
Totais por estação: Verão I 79 · II 2.054 · III 197 | Outono 42 · 1.257 · 235 | Inverno 19 · 282 · 6 | Primavera 45 · 624 · 28.
- 2.054 dos 4.217 Tipo II (48,7%) e 197 dos 466 Tipo III (42,3%) estão no verão.
- O Tipo III tem pico em março e é MAIOR NO OUTONO (235) do que no verão (197). O texto comenta pouco isso: saiba explicar.
Mensagem: convecção de verão e ZCAS; reforço de monitoramento no verão.""",
      perguntas="\"Por que o Tipo III é maior no outono?\" O outono começa em março, ainda chuvoso, com solo e canais carregados após o verão. É compatível com a memória antecedente da H1, mas não foi testado: apresente como hipótese.",
      atencao="""Julho: o texto diz \"cerca de 30 registros acumulados no período\", mas os dados dão média de 14,0/mês em 6 anos com registro (84 no total). Resposta: \"Julho tem média de cerca de 14 registros por mês, 84 no período. O 'cerca de 30' é um erro de digitação que vou corrigir na versão final. A média considera só os anos com registro naquele mês, o que superestima um pouco os meses secos. O padrão sazonal não muda.\"
Médias por mês (anos com registro / total / média): jun 5/114/22,8 · jul 6/84/14,0 · ago 7/109/15,6 · dez 8/697/87,1 · fev 9/969/107,7.""")

# 16 Quando: hora (Fig 9)
s = new_slide("Quando: fim da tarde e noite nas estações quentes", sec="4.2 · Distribuição horária")
image(s, "f9", 0.6, 1.3, 8.4, 5.45, align="left", alt="Figura 9: distribuição horária dos registros por estação")
for i, (h, b) in enumerate([("Verão", "bloco contínuo de 17h a 20h"),
                            ("Outono", "19h a 22h, reforço às 6h–8h"),
                            ("Inverno", "picos isolados (6h, 16h, 23h)"),
                            ("Primavera", "manhã (8h–10h) e picos isolados")]):
    y = 1.4 + i * 1.33
    box(s, 9.4, y, 3.3, 1.18)
    text(s, 9.6, y + 0.1, 2.9, 0.4, h, size=17, bold=True, color=NAVY)
    text(s, 9.6, y + 0.52, 2.9, 0.6, b, size=14)
caption(s, "Figura 9 da dissertação (p. 54)")
notes(s, "1 min · relógio 14:30",
      "Nas estações quentes, as ocorrências se concentram no fim da tarde e à noite, coerente com as tempestades convectivas.",
      """Ao longo do dia, nas estações quentes, as ocorrências se concentram no fim da tarde e à noite. No verão há um bloco contínuo de horas de pico, das 17 às 20 horas; no outono, das 19 às 22. É o padrão das tempestades convectivas, formadas pelo aquecimento da superfície e pela brisa marítima. No inverno e na primavera, os picos são isolados e a amostra é pequena. Essa janela orienta o reforço do monitoramento.""",
      analisar="""Quatro histogramas, um por estação, com registros por hora (0h a 23h).
- Tracejada cinza = média horária; pontilhada vermelha = média + 1 desvio-padrão; barras em vinho = horas acima de média + 1σ.
- Verão: N 2.330, média 97,1/h, limite 165,3. Outono: 1.534, 63,9, 87,7. Inverno: 307, 12,8, 18,9. Primavera: 697, 29,0, 40,2.""",
      perguntas="\"Esses horários estão em hora local?\" O banco marca UTC. Se forem de fato UTC, o pico local fica cerca de 3 h antes, por volta das 15h às 17h no verão. Não pude confirmar o fuso com o COR-Rio.",
      atencao="O quadro \"Pico: …\" no canto de cada painel fica sobreposto à legenda e pouco legível. Se notarem, reconheça e diga que vai corrigir na versão final.")

# 17 Onde: pontos e bairros (Fig 10 e 11)
s = new_slide("Onde: corredores urbanos, não pontos aleatórios", sec="4.3 · Distribuição espacial")
image(s, "f10", 0.6, 1.3, 6.0, 3.9, alt="Figura 10: mapa de pontos de acúmulo d'água, tamanho = duração")
image(s, "f11", 6.7, 1.3, 6.0, 3.9, alt="Figura 11: ocorrências por bairro")
for i, (h, b) in enumerate([("Concentração", "eixos da Zona Norte, Centro, Zona Sul e Barra da Tijuca"),
                            ("Barra da Tijuca", "maior número de ocorrências; depois Lagoa, Copacabana e Madureira"),
                            ("Zona Oeste heterogênea", "Santa Cruz e Campo Grande com poucos registros")]):
    x = 0.6 + i * 4.1
    box(s, x, 5.35, 3.85, 1.3)
    text(s, x + 0.2, 5.43, 3.45, 0.4, h, size=15, bold=True, color=NAVY)
    text(s, x + 0.2, 5.82, 3.45, 0.8, b, size=13)
caption(s, "Figuras 10 e 11 da dissertação (p. 55 e 56)", y=6.78)
notes(s, "1 min · relógio 15:30",
      "Os registros formam pontos críticos que se repetem, concentrados em corredores urbanos.",
      """No espaço, os registros não são aleatórios: concentram-se em corredores urbanos. À esquerda, cada registro é uma bolha; há alta densidade em eixos viários da Zona Norte, no Centro, na Zona Sul e na Barra da Tijuca. À direita, por bairro: a Barra da Tijuca tem o maior número do município, seguida pela Lagoa, Copacabana e bairros da região de Madureira. A Zona Oeste é heterogênea: a Barra concentra registros, e Santa Cruz e Campo Grande têm poucos.

Um cuidado: o registro depende de exposição. Só se registra onde há via e gente passando. E a concentração não se explica só pela chuva: combina baixada, ocupação densa e impermeabilização, hipótese que não testei diretamente.""",
      analisar="""Figura 10 (esquerda): cor = tipo (azul claro = lâmina; azul = bolsão; laranja = alagamentos e enchentes). TAMANHO DA BOLHA = DURAÇÃO do evento (título interno: \"Mapa de Bolhas: Duração de Eventos por Tipo\"). No extremo oeste os pontos são esparsos, mas vários são laranja e grandes, ou seja, alagamentos longos.
Figura 11 (direita): coroplético por bairro, de amarelo-claro (poucas) a vinho (~390). Bangu e Jacarepaguá ficam em posição intermediária.""",
      perguntas="\"A Barra não lidera só porque é um bairro enorme?\" Em parte, sim. Contagem por bairro mistura suscetibilidade com área e exposição. Por isso uso também a densidade de kernel (próximo slide), que não depende do limite dos bairros.",
      atencao="Figura 10: o rótulo \"Bangu\" aparece duas vezes (uma perto de Realengo, ao norte). Duque de Caxias e Nova Iguaçu aparecem como referência, fora do município. Se notarem, reconheça e diga que vai corrigir.")

# 18 Onde: densidade por tipo (Fig 12)
s = new_slide("Onde: densidade por tipo de ocorrência", sec="4.3.1 · Densidade espacial")
image(s, "f12", 0.6, 1.3, 6.3, 5.45, align="left", alt="Figura 12: densidade de kernel por tipo de ocorrência")
pts = [("(a) Todos os tipos", "núcleo dominante no centro e no leste; manchas médias na Zona Norte e na Zona Oeste"),
       ("(b) Tipo I", "localizado no corredor costeiro"),
       ("(c) Tipo II", "reproduz o mapa geral; núcleos na Lagoa, Baía de Guanabara e Canal do Mangue"),
       ("(d) Tipo III", "mais difuso, manchas maiores e menos núcleos definidos")]
for i, (h, b) in enumerate(pts):
    y = 1.4 + i * 1.35
    box(s, 7.3, y, 5.4, 1.2)
    text(s, 7.55, y + 0.1, 5.0, 0.4, h, size=16, bold=True, color=NAVY)
    text(s, 7.55, y + 0.5, 5.0, 0.68, b, size=13)
caption(s, "Figura 12 da dissertação (p. 57) · classes em quantis por mapa")
notes(s, "1 min · relógio 16:30",
      "O Tipo II reproduz o mapa geral; o Tipo III é mais difuso e não é uma versão em escala do padrão dominante.",
      """A densidade de kernel mostra os pontos críticos sem depender dos limites dos bairros. No mapa geral, a maior densidade está no centro e no leste, com manchas na Zona Norte e em partes da Zona Oeste. O Tipo I é mais localizado no corredor costeiro. O Tipo II reproduz o mapa geral, com núcleos perto da Lagoa Rodrigo de Freitas, da Baía de Guanabara e do Canal do Mangue. O Tipo III é mais difuso, com manchas maiores e menos núcleos definidos.""",
      analisar="""Cinco classes, de Muito Baixa (branco) a Muito Alta. As classes são QUANTIS CALCULADOS EM CADA MAPA: mostram onde cada tipo se concentra em relação a ele mesmo; não dá para comparar intensidade absoluta entre mapas.
Nos núcleos de Tipo II perto da Lagoa, da Baía e do Canal do Mangue, além da drenagem, podem atuar depressão topográfica e condições costeiras ou fluviais. Sem dados de maré ou hidráulicos, são fatores plausíveis, não testados.""",
      perguntas="\"O Tipo III ser difuso não é só efeito da amostra pequena?\" Pode ser em parte, porque o kernel suaviza mais com poucos pontos. A dissertação reconhece isso. Mas o contraste com o Tipo II sugere que o Tipo III não é uma versão em escala do padrão dominante.")

# 19 Densidade sazonal (Fig 13)
s = new_slide("Onde e quando: a área afetada muda com a estação", sec="4.3.1 · Densidade sazonal")
image(s, "f13", 0.6, 1.3, 6.15, 5.45, align="left", alt="Figura 13: densidade espacial sazonal")
for i, (h, b, col) in enumerate([("Verão", "pontos críticos mais extensos, boa parte da área urbanizada", RED),
                                 ("Outono", "padrão claro, mais focado no leste e no centro", ORANGE),
                                 ("Inverno", "campo se contrai: poucas manchas na costa leste e na Barra", TEAL),
                                 ("Primavera", "volta a se expandir, sem chegar ao verão", GREEN)]):
    y = 1.4 + i * 1.35
    box(s, 7.15, y, 5.55, 1.2)
    text(s, 7.4, y + 0.1, 5.1, 0.4, h, size=16, bold=True, color=col)
    text(s, 7.4, y + 0.5, 5.1, 0.68, b, size=14)
caption(s, "Figura 13 da dissertação (p. 58)")
notes(s, "0,5 min · relógio 17:00 (se estiver atrasada, resuma em uma frase ou pule)",
      "A estação muda não só quantos registros há, mas também o tamanho da área afetada.",
      """Separando a densidade por estação: no verão, os pontos críticos são os mais extensos; no outono, o padrão continua claro, mais focado no leste e no centro; no inverno, o campo se contrai em poucas manchas, sobretudo na costa leste; e na primavera volta a se expandir. A estação muda não só quantos registros há, mas também o tamanho da área afetada.""",
      analisar="Mesma regra da Figura 12: classes em quantis por mapa, então a comparação é de padrão espacial, não de magnitude. (a) verão, (b) outono, (c) inverno, (d) primavera.")

# 20 Rede de pluviômetros (Fig 14 e 15)
s = new_slide("Acoplamento entre ocorrências e a rede de pluviômetros", sec="4.3.2 · Rede pluviométrica")
image(s, "f14", 0.6, 1.3, 6.3, 4.1, align="left", alt="Figura 14: polígonos de Thiessen com contagem de ocorrências")
image(s, "f15", 7.1, 1.3, 5.6, 2.55, align="right", alt="Figura 15: distância ao pluviômetro mais próximo")
stat(s, 7.1, 4.05, 2.7, 1.55, "1,81 km", "mediana da distância (média 1,98)")
stat(s, 10.0, 4.05, 2.7, 1.55, "3,59 km", "P90: 90% das ocorrências a menos de")
text(s, 0.6, 5.6, 6.3, 1.0, "Contagens por polígono de 2–27 (mais claro) a 287–492 registros (mais escuro): mais no leste e no centro, menos nos polígonos grandes do oeste.",
     size=14, color=INK)
box(s, 7.1, 5.8, 5.6, 0.85, fill=NAVY)
text(s, 7.3, 5.8, 5.2, 0.85, "Proximidade é condição necessária, não suficiente", size=15, bold=True, color=WHITE, anchor=MSO_ANCHOR.MIDDLE)
caption(s, "Figuras 14 e 15 da dissertação (p. 59 e 60)", y=6.78)
notes(s, "1 min · relógio 18:00",
      "Metade das ocorrências está a menos de 1,81 km de um pluviômetro, e 90% a menos de 3,59 km.",
      """À esquerda, os polígonos de Thiessen, que vou detalhar no método: cada polígono é a área mais próxima de um pluviômetro. Aqui estão pintados pelo número de registros: os do leste e do centro têm mais registros, e vários polígonos grandes do oeste têm poucos. A contagem mistura duas coisas: quantos registros há e o tamanho do polígono, que depende da densidade da rede.

À direita, a distância de cada uma das 4.532 ocorrências ao pluviômetro mais próximo: metade está a menos de 1,81 quilômetro, e 90% a menos de 3,59. Isso sustenta o pareamento por Thiessen, mas proximidade não garante representatividade em chuva convectiva, que pode mudar muito em poucos quilômetros.""",
      analisar="""Figura 14: os mesmos 33 polígonos da Figura 3; triângulos vermelhos = pluviômetros; cinco classes de 2–27 a 287–492 registros. Mais escuros: 32 (Centro), 16 (Zona Sul), 17 (Barra). Mais claros: 20, 25, 27 (oeste). É a base da escolha das 13 estações com amostra suficiente.
Figura 15: (a) histograma, média 1,98 km, mediana 1,81, P90 3,59; (b) acumulada cruza 50% em 1,81 e 90% em 3,59. Cauda até ~12 km, provavelmente no oeste.""",
      perguntas="\"1,8 km é perto o bastante?\" Para chuva estratiforme, sim. Para uma célula convectiva, não necessariamente. A validação com radar não foi feita por falta de dados com cobertura temporal consistente, então a incerteza de classificação EA/ESA não pôde ser quantificada.")

# 21 Topografia (Fig 16 e 17)
s = new_slide("Topografia: a relação com a severidade depende da escala", sec="4.3.3 · Controles topográficos")
image(s, "f16", 0.6, 1.3, 7.4, 2.6, align="left", alt="Figura 16: elevação, declividade e distância à drenagem, Tipo II vs Tipo III")
table(s, [["Variável", "p (Mann-Whitney)", "δ de Cliff", "Leitura"],
          ["Elevação", "0,621", "−0,015", "não difere"],
          ["Declividade", "< 0,001", "−0,167", "III mais plano"],
          ["Distância à drenagem", "0,341", "−0,028", "não difere"]],
      0.6, 4.05, 7.4, 1.65, size=13, highlight_rows=[2])
text(s, 0.6, 5.85, 7.4, 0.8, [[("Ponto a ponto: ", {"bold": True}), ("regressão logística com as três variáveis, AUC ≈ 0,58 (acaso = 0,5)", {})]],
     size=15)
image(s, "f17", 8.3, 1.3, 4.4, 3.3, align="right", alt="Figura 17: declividade do polígono versus fração de Tipo III")
stat(s, 8.3, 4.8, 4.4, 1.85, "ρ = −0,711", "por polígono (n = 33): mais plano, maior fração de Tipo III", color=RED, big_size=30)
caption(s, "Figuras 16 e 17 da dissertação (p. 61 e 62)", y=6.78)
notes(s, "1,5 min · relógio 19:30 (marco: fim da caracterização; você deve estar perto de 19 min)",
      "Ponto a ponto, o relevo não separa bolsão de alagamento; agregando por polígono, áreas mais planas têm mais Tipo III (ρ = −0,711).",
      """Comparei elevação, declividade e distância à drenagem entre os registros Tipo II e Tipo III. Elevação e distância à drenagem não diferem. A declividade é menor no Tipo III, com diferença significativa, mas efeito pequeno: as distribuições se sobrepõem quase inteiras. A regressão logística com as três variáveis tem AUC de 0,58, pouco melhor que o acaso. Ou seja, no nível da ocorrência, o relevo não separa bolsão de alagamento.

Mas, agregando por polígono, áreas mais planas têm maior fração de Tipo III, com correlação de Spearman de −0,711. A relação entre relevo e severidade depende da escala: ponto a ponto dominam fatores locais, como boca de lobo, geometria da rua e depressões; na agregação aparece a associação com o relevo plano. A topografia sozinha não determina a severidade.""",
      analisar="""Figura 16: boxplots de 3.918 Tipo II (amarelo) × 428 Tipo III (verde). Caixa = 1º a 3º quartil; linha = mediana; círculos = extremos. No canto: p do Mann-Whitney e δ de Cliff.
Figura 17: um ponto por estação (n = 33); x = declividade mediana do polígono; y = fração de Tipo III entre II + III. Tracejada laranja = só guia visual, não regressão.
- Estações 6 (~0,46) e 2 (~0,33): maiores frações, terreno muito plano.
- Exceção: estação 26, ~28° (o polígono inclui o maciço) e fração ~0,11; o Spearman, por postos, é pouco sensível a esse ponto.
δ de Cliff: probabilidade de um valor de Tipo III ser maior que um de Tipo II menos a do contrário; vai de −1 a 1. |δ| < 0,147 desprezível; até 0,33 pequeno. AUC em validação cruzada de 5 partições.""",
      perguntas="\"Com p < 0,001, por que você diz que o efeito é pequeno?\" Com milhares de pontos, qualquer diferença mínima fica significativa. O δ de Cliff mostra que ela é pequena na prática.")

# 10 Pareamento
s = new_slide("Pareamento chuva–impacto por polígonos de Thiessen", sec="Método · Pareamento")
image(s, "f3", 0.6, 1.4, 7.6, 5.3, align="left", alt="Figura 3: os 33 polígonos de Thiessen do município")
rules = [("Espaço", "cada ocorrência vai para o pluviômetro cujo polígono a contém"),
         ("Tempo", "e para o dia em que começou"),
         ("Unidade", "dia com ≥ 10 mm de chuva"),
         ("EA", "pluviômetro: ≥ 4 ocorrências no dia · sub-bacia: ≥ 1 e ≥ 4"),
         ("Intensidade", "pico em 10 durações, de 15 min a 24 h")]
for i, (h, b) in enumerate(rules):
    y = 1.45 + i * 1.03
    box(s, 8.6, y, 4.1, 0.9)
    text(s, 8.8, y + 0.08, 3.8, 0.78, [[(h + ": ", {"bold": True, "color": TEAL}), (b, {})]],
         size=14, anchor=MSO_ANCHOR.MIDDLE)
caption(s, "Figura 3 da dissertação (p. 35)")
notes(s, "1,5 min · relógio 21:00",
      "Cada ocorrência é atribuída ao pluviômetro cujo polígono de Thiessen a contém, e ao dia em que começou.",
      """Para ligar chuva e impacto, cada ocorrência é atribuída ao pluviômetro cujo polígono de Thiessen a contém, e ao dia em que começou. A unidade de análise é o dia com pelo menos 10 milímetros. Na escala do pluviômetro, o dia é EA quando há pelo menos quatro ocorrências no polígono. Na sub-bacia, testei dois critérios: pelo menos uma e pelo menos quatro. Para cada dia, calculo a intensidade de pico em dez durações, de 15 minutos a 24 horas.

Uma limitação conhecida: Thiessen não considera barreiras topográficas, e não pude validar com radar.""",
      analisar="""Cada cor é um polígono; o número é o identificador da estação. Cada polígono é a área mais próxima daquele pluviômetro do que de qualquer outro (Voronoi), recortada pelo limite municipal.
- Polígonos pequenos no leste, onde a rede é densa (estações 1 a 7, 15, 16, 31, 32, 33).
- Polígonos enormes no oeste (22, 26, 27, 20, 25): um único pluviômetro representa dezenas de km².""",
      perguntas="""- Por que 10 mm? Segue Ramos Filho et al. (2021). Elimina dias de chuva fraca que quase nunca causam alagamento e que inflariam os ESA.
- Por que EA ≥ 4 no pluviômetro? A unidade diária é grosseira, e um único registro num dia pode não ter relação com a chuva medida. Exigir quatro dá mais confiança de que o alagamento foi pluvial.
- Por que Thiessen e não IDW ou krigagem? É simples, reprodutível e determinístico: cada ocorrência fica com um único pluviômetro. A sub-bacia, com média ponderada, reduz essa dependência.
- Um polígono que cruza um maciço não mistura chuvas diferentes? Sim. É a limitação de Thiessen. A agregação por sub-bacia reduz parte dessa dependência; validação com radar fica como trabalho futuro.""")

# 11 Três zonas
s = new_slide("Limiares de três zonas: intensidade e duração", sec="Método · Limiares")
image(s, "f18", 0.6, 1.3, 12.1, 3.9, alt="Figura 18: dispersão intensidade-duração da estação 24, sem e com tolerância")
for i, (h, b, col) in enumerate([("Acima do limiar superior", "P99 dos dias SEM alagamento: quase todo dia alaga", RED),
                                 ("Zona de incerteza", "a intensidade sozinha não decide: entra a chuva antecedente →", GRAY),
                                 ("Abaixo do limiar inferior", "P5 dos dias COM alagamento: quase nenhum alaga", TEAL)]):
    x = 0.6 + i * 4.1
    box(s, x, 5.35, 3.85, 1.3, fill=col)
    text(s, x + 0.2, 5.43, 3.45, 0.4, h, size=16, bold=True, color=WHITE)
    text(s, x + 0.2, 5.85, 3.45, 0.75, b, size=13, color=WHITE)
caption(s, "Figura 18 da dissertação (p. 63) · estação 24 (33 EA e 304 ESA)", y=6.78)
notes(s, "2 min · relógio 23:00",
      "Acima do limiar superior quase todo dia alaga; abaixo do inferior quase nenhum alaga. No meio, a intensidade sozinha não decide.",
      """Este é o slide mais importante do método. Fale devagar.

Seguindo Ramos Filho et al. (2021), defini três zonas. No gráfico, o eixo horizontal são as dez durações, e o vertical, a intensidade de pico, em escala logarítmica. Os círculos vermelhos são os dias com alagamento; os quadrados cinza, os dias sem. Em todas as durações, os dias com alagamento ficam mais altos, mas as duas nuvens se sobrepõem.

Acima do limiar superior, que é o percentil 99 das intensidades dos dias sem alagamento, quase todo dia alaga. Abaixo do limiar inferior, o percentil 5 dos dias com alagamento, quase nenhum alaga. Entre os dois fica a zona de incerteza, onde a intensidade sozinha não decide.

À esquerda, sem tolerância, os limiares são o máximo e o mínimo, e um único dia estranho alarga muito a zona do meio. À direita, com os percentis, a zona do meio estreita. É nela que entra a chuva antecedente, no próximo slide.""",
      analisar="""Figura 18: estação 24, a com mais dias EA (33 EA e 304 ESA).
- Eixo x: as dez durações (15 min a 24 h). Eixo y: intensidade máxima em mm/h, escala log (os valores vão de < 1 a > 100).
- Quadrados cinza = dias ESA; círculos vermelhos = dias EA (deslocados um pouco à direita).
- (a) Sem tolerância: superior = MÁXIMO ESA, inferior = MÍNIMO EA. Um único dia ESA muito intenso empurra o superior para cima; um único EA fraco puxa o inferior para baixo.
- (b) Com tolerância: superior = P99 ESA, inferior = P5 EA. Descarta os extremos e estreita a zona de incerteza.
- As intensidades caem com a duração (a média numa janela longa é menor que o pico em 15 min).""",
      perguntas="\"Por que P99 e P5, e não P95 e P10?\" Segue Ramos Filho et al. (2021). A ideia é descartar só os casos realmente extremos, mantendo zonas \"incondicionais\" quase sem erro. Outros percentis mudariam a largura da zona intermediária. Uma análise de sensibilidade a essa escolha é um bom trabalho futuro.")

# 11b Curva API (esquema)
s = new_slide("Na zona de incerteza, decide a chuva antecedente", sec="Método · Curva API")
image(s, "esq", 0.6, 1.3, 7.4, 5.4, align="left", alt="Esquema ilustrativo: zonas de alerta em função do API, com dois dias de mesma intensidade")
box(s, 8.3, 1.4, 4.4, 1.35, fill=NAVY)
text(s, 8.5, 1.45, 4.0, 1.25, [[("I = a·e", {"color": WHITE}), ("b·API", {"color": WHITE, "size": 12}), (" + c", {"color": WHITE})],
                              [("APIₙ(t) = Σ Kⁱ · P(t − i)", {"color": SKY, "size": 15})]],
     size=20, anchor=MSO_ANCHOR.MIDDLE)
box(s, 8.3, 2.95, 4.4, 1.6)
text(s, 8.5, 3.03, 4.0, 1.45, [[("Mesma chuva, alerta diferente", {"bold": True, "color": NAVY, "size": 16})],
                              [("Dia A: ", {"bold": True, "color": RGBColor(0xA6, 0x7C, 0x00)}), ("dias anteriores secos → amarelo", {})],
                              [("Dia B: ", {"bold": True, "color": ORANGE}), ("dias anteriores chuvosos → laranja", {})]],
     size=14, space_after=4)
box(s, 8.3, 4.75, 4.4, 1.9)
text(s, 8.5, 4.83, 4.0, 1.75, [[("Busca em grade: ", {"bold": True, "color": TEAL}), ("janela de 1 a 10 dias (e K, nas sub-bacias)", {})],
                              [("Score = POD × PPV × (1 − FAR)", {"bold": True})],
                              [("FAR = FP / (FP + VN)", {"color": GRAY, "size": 13})]],
     size=14, space_after=5)
caption(s, "Esquema ilustrativo (valores fictícios) · as figuras reais estão nas sub-bacias", y=6.78)
notes(s, "1,5 min · relógio 24:30",
      "Com mais chuva antecedente, basta menos intensidade: a mesma chuva pode gerar alerta laranja ou amarelo.",
      """Na zona de incerteza, quem decide é a chuva dos dias anteriores, resumida pelo índice de precipitação antecedente, o API. Este esquema mostra uma única duração: no eixo horizontal, o API; no vertical, a intensidade. As duas linhas tracejadas são os limiares do slide anterior. A curva preta é a curva API, uma exponencial decrescente: com mais chuva antecedente, basta menos intensidade para alagar.

Isso gera as quatro cores do alerta: vermelho acima do limiar superior, laranja acima da curva, amarelo abaixo da curva e azul abaixo do limiar inferior.

Os dois pontos têm a mesma intensidade. O dia A veio depois de dias secos e fica no amarelo; o dia B veio depois de dias chuvosos e fica no laranja. Mesma chuva, alerta diferente.

A janela antecedente, e nas sub-bacias também o K, são escolhidos por busca em grade, maximizando o score, POD vezes PPV vezes um menos FAR. A FAR é calculada só sobre os dias sem alagamento, por isso não depende do desbalanceamento entre dias com e sem alagamento. Quem depende é o PPV.""",
      analisar="""ESTE É UM ESQUEMA, COM VALORES FICTÍCIOS. Diga isso ao mostrar: \"este é um esquema para explicar a lógica; os resultados reais vêm a seguir\".
- Linhas tracejadas: limiar superior (P99 ESA) e inferior (P5 EA), horizontais porque são fixas para aquela duração.
- Curva preta: I = a·e^(b·API) + c, com b < 0. Ela é cortada entre os dois limiares.
- Dias A e B: mesma intensidade, API diferente.
Métricas, de cor:
- POD = VP/(VP+FN): dos dias que alagaram, quantos foram alertados.
- FAR = FP/(FP+VN): dos dias que NÃO alagaram, em quantos haveria alerta (é a POFD).
- PPV = VP/(VP+FP): dos alertas emitidos, quantos acertaram.
- Score = POD × PPV × (1 − FAR). As três juntas porque nenhuma basta: alertar todo dia dá POD = 1, mas FAR e PPV péssimos.
O peso da chuva de i dias atrás é Kⁱ (K = 0,85 na escala do pluviômetro).""",
      perguntas="""- \"Por que exponencial?\" Segue Ramos Filho et al. (2021). A forma capta um efeito da chuva antecedente forte no começo, que depois se estabiliza perto do limiar inferior.
- \"Como a, b e c são obtidos?\" Confira na Seção 3 antes da defesa se entram na busca em grade ou são ajustados aos dados.""")

# 22 Limiares por pluviômetro
s = new_slide("Limiares por pluviômetro: um limiar único não serve", sec="4.4 · Limiares por estação")
stat(s, 0.6, 1.5, 3.8, 1.7, "13", "estações · 129 dias EA e 4.291 ESA (≈ 1 : 33)")
stat(s, 4.75, 1.5, 3.8, 1.7, "0,75–0,94", "POD do limiar inferior (1 h)", big_size=30)
stat(s, 8.9, 1.5, 3.8, 1.7, "0,12–0,73", "FAR do limiar inferior (1 h)", color=RED, big_size=30)
box(s, 0.6, 3.45, 6.3, 3.2)
text(s, 0.9, 3.6, 5.8, 0.5, "Limiar inferior de 1 h (12 estações com ajuste)", size=17, bold=True, color=NAVY)
box(s, 0.9, 4.55, 5.7, 0.5, fill=SKY)
lo = 0.9 + 5.7 * 5.91 / 30
hi = 0.9 + 5.7 * 25.11 / 30
box(s, lo, 4.55, hi - lo, 0.5, fill=TEAL)
text(s, lo - 0.6, 5.15, 1.4, 0.4, "5,91", size=20, bold=True, color=TEAL, align=PP_ALIGN.CENTER)
text(s, hi - 0.7, 5.15, 1.4, 0.4, "25,11", size=20, bold=True, color=TEAL, align=PP_ALIGN.CENTER)
text(s, 0.9, 5.7, 5.8, 0.8, "mm/h · mais de 4 vezes de diferença entre estações", size=14, color=GRAY)
box(s, 7.2, 3.45, 5.5, 1.85, fill=NAVY)
text(s, 7.5, 3.55, 5.0, 0.4, "Com a curva API (1 h)", size=16, bold=True, color=SKY)
text(s, 7.5, 3.98, 5.0, 1.25, [[("Estação 27: ", {"bold": True, "color": WHITE}), ("FAR 0,02 · POD 0,75 · 9 dias", {"color": WHITE})],
                               [("Estação 25: ", {"bold": True, "color": WHITE}), ("FAR 0,02 · POD 0,67 · 5 dias", {"color": WHITE})]],
     size=16, space_after=6)
box(s, 7.2, 5.5, 5.5, 1.15)
text(s, 7.45, 5.55, 5.0, 1.05, [[("Só Tipo III: ", {"bold": True, "color": RED}), ("nenhuma estação chegou a 20 dias EA; só a 31 e a 32 passaram de 10 (≥ 1 Tipo III/dia)", {})]],
     size=14, anchor=MSO_ANCHOR.MIDDLE)
notes(s, "2 min · relógio 26:30 (marco: fim do método e dos limiares por pluviômetro; você deve estar perto de 26 min)",
      "Os limiares inferiores de 1 hora variam de 5,91 a 25,11 mm/h entre as estações. Um limiar único para a cidade não serve.",
      """Na escala do pluviômetro, 13 estações tiveram amostra suficiente, com 129 dias EA e 4.291 ESA. Na duração de 1 hora, os limiares inferiores variam de 5,91 a 25,11 mm/h entre as 12 estações com ajuste válido. Ou seja, um limiar único para a cidade não serve.

O POD do limiar inferior é alto, de 0,75 a 0,94, mas a FAR também pode ser alta, de 0,12 a 0,73. Onde o sinal é claro, a curva API derruba a FAR: na estação 27, para 0,02, com POD de 0,75 e janela de 9 dias; na estação 25, também 0,02, com POD de 0,67 e janela de 5 dias.

Os alarmes falsos que sobram têm duas causas: o polígono de Thiessen junta locais com suscetibilidade diferente, e todos os tipos entram numa única classe. Limiares só para o Tipo III não foram possíveis: nenhuma estação chegou a 20 dias EA só com Tipo III. A primeira restrição é o que motiva a análise por sub-bacia.

Esses são os resultados do artigo. Daqui em diante, é tudo novo.""",
      analisar="""A barra mostra a faixa do limiar inferior de 1 h (escala de 0 a 30 mm/h). Atenção: são 13 estações na análise, mas 12 com ajuste válido em 1 h (a estação 33 não produziu ajuste válido nessa duração).
EA aqui = dia com ≥ 4 ocorrências no polígono (critério mais rígido que o do pareamento por evento, adequado à unidade diária).
Desbalanceamento ESA:EA ≈ 33:1. Não afeta a FAR (calculada só sobre os dias sem alagamento), mas reduz o PPV.""",
      perguntas="\"Por que não limiares por severidade?\" Teste de suficiência: nenhuma estação atingiu 20 dias EA só com Tipo III, considerado o mínimo robusto. Sob o critério mais permissivo (≥ 1 Tipo III por dia), só as estações 31 e 32 passaram de 10 dias. O registro sustenta limiares para EA combinados, não por severidade.")

# 12a Thiessen na sub-bacia (esquema)
s = new_slide("Chuva da sub-bacia: média ponderada por Thiessen", sec="Método · Sub-bacias")
image(s, "esqT", 0.6, 1.3, 12.1, 4.0, alt="Esquema ilustrativo: polígonos de Thiessen e interseção com uma sub-bacia, com os pesos de cada pluviômetro")
box(s, 0.6, 5.45, 6.6, 1.2, fill=NAVY)
text(s, 0.85, 5.5, 6.1, 1.1, [[("P", {"color": WHITE}), ("sub-bacia", {"color": WHITE, "size": 12}), (" = Σ (A", {"color": WHITE}), ("i", {"color": WHITE, "size": 12}),
                              (" / A", {"color": WHITE}), ("sub-bacia", {"color": WHITE, "size": 12}), (") · P", {"color": WHITE}), ("i", {"color": WHITE, "size": 12})],
                             [("No esquema: 0,07·P1 + 0,27·P2 + 0,15·P3 + 0,29·P4 + 0,22·P5", {"color": SKY, "size": 14})]],
     size=20, anchor=MSO_ANCHOR.MIDDLE)
stat(s, 7.45, 5.45, 2.5, 1.2, "148", "pares pluviômetro–sub-bacia", big_size=24)
stat(s, 10.2, 5.45, 2.5, 1.2, "51", "sub-bacias", big_size=24)
caption(s, "Esquema ilustrativo (geometria fictícia)", y=6.78)
notes(s, "1,5 min · relógio 28:00",
      "A chuva de cada sub-bacia é a média dos pluviômetros, com peso igual à fração da sub-bacia que cai no polígono de Thiessen de cada um.",
      """Para levar a análise à sub-bacia, preciso de uma chuva para cada sub-bacia. À esquerda, cada pluviômetro tem o seu polígono de Thiessen, a área mais próxima dele do que de qualquer outro. A linha tracejada é uma sub-bacia, que cruza vários polígonos.

À direita, recorto a sub-bacia pelos polígonos. A fração da área da sub-bacia que cai em cada polígono é o peso daquele pluviômetro. Neste exemplo, o P4 cobre 29% da sub-bacia, o P2, 27%, e assim por diante. A chuva da sub-bacia, a cada 15 minutos, é a média ponderada da chuva desses pluviômetros.

No Rio, isso dá 148 pares pluviômetro–sub-bacia nas 51 sub-bacias. Uma vantagem em relação ao pareamento por estação: a sub-bacia não depende de um único pluviômetro, então reduz a dependência de Thiessen.""",
      analisar="""ESTE É UM ESQUEMA, COM GEOMETRIA FICTÍCIA. Diga isso ao mostrar.
- Painel 1: triângulos = pluviômetros; linhas cinza = limites dos polígonos de Thiessen; tracejado = sub-bacia.
- Painel 2: cada cor é o pedaço da sub-bacia dentro de um polígono; o % é o peso (soma 100%).
- Os pesos são calculados uma vez, pela geometria, e aplicados a toda a série de chuva.
Exemplo real da dissertação, se pedirem: a Micro Bacia do Galeão é atendida por duas estações, com pesos de 80,5% e 19,5%.""",
      perguntas="""- \"Por que não krigagem ou IDW?\" Thiessen é simples, reprodutível e determinístico; na sub-bacia, a média ponderada já combina vários pluviômetros. Interpolações mais sofisticadas e o radar ficam como trabalho futuro.
- \"E os pluviômetros fora da sub-bacia?\" Entram se o seu polígono cobre parte da sub-bacia, como o P5 no esquema.""",
      atencao="Veja a nota sobre a numeração dos polígonos de Thiessen (diagnostico_numeracao_thiessen.csv) antes da defesa: ela afeta quais pluviômetros entraram de fato em cada sub-bacia.")

# 12 Extensão por sub-bacia
s = new_slide("Extensão própria: 51 sub-bacias e K como parâmetro", sec="Método · Sub-bacias")
facts = [("148", "pares pluviômetro–sub-bacia; chuva = média ponderada pela área de interseção com Thiessen"),
         ("70", "combinações por sub-bacia e duração: 7 valores de K × janelas de 1 a 10 dias"),
         ("0,85", "valor de referência de K (Ramos Filho); empates vão para ele")]
for i, (n, lab) in enumerate(facts):
    y = 1.5 + i * 1.75
    box(s, 0.6, y, 5.2, 1.55)
    text(s, 0.85, y + 0.15, 1.7, 1.25, n, size=32, bold=True, color=TEAL, font=HEAD, anchor=MSO_ANCHOR.MIDDLE)
    text(s, 2.6, y + 0.15, 3.0, 1.25, lab, size=14, anchor=MSO_ANCHOR.MIDDLE)
Ks = [0.60, 0.70, 0.75, 0.80, 0.85, 0.90, 0.95]
import math
rows = [["K", "Peso 1 dia antes", "Peso 5 dias antes", "Peso 10 dias antes", "Meia-vida (dias)"]]
for k in Ks:
    rows.append([f"{k:.2f}".replace(".", ","),
                 f"{k:.2f}".replace(".", ","),
                 f"{k ** 5:.3f}".replace(".", ","),
                 f"{k ** 10:.3f}".replace(".", ","),
                 f"{math.log(0.5) / math.log(k):.1f}".replace(".", ",")])
tshape = s.shapes.add_table(len(rows), 5, Inches(6.2), Inches(1.5), Inches(6.5), Inches(4.0))
tbl = tshape.table
for r_i, row in enumerate(rows):
    for c_i, val in enumerate(row):
        cell = tbl.cell(r_i, c_i)
        cell.text = val
        p = cell.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        f = p.runs[0].font
        f.name, f.size = BODY, Pt(14 if r_i else 13)
        hi = val in ("0,60", "0,95") and c_i == 0
        f.bold = r_i == 0 or row[0] in ("0,60", "0,95")
        f.color.rgb = WHITE if r_i == 0 else INK
        cell.fill.solid()
        cell.fill.fore_color.rgb = NAVY if r_i == 0 else (TINT if row[0] in ("0,60", "0,95") else WHITE)
text(s, 6.2, 5.7, 6.5, 0.9, [[("API", {"bold": True}), ("ₙ(t) = Σ Kⁱ · P(t − i), i = 1…n   ·   meia-vida = ln 0,5 / ln K", {})]],
     size=14, color=GRAY)
notes(s, "2 min · relógio 30:00",
      "A chuva de cada sub-bacia é a média dos pluviômetros, ponderada pela área de interseção com os polígonos de Thiessen.",
      """Com a chuva de cada sub-bacia calculada, a outra novidade é o coeficiente K.

O K, que Ramos Filho fixa em 0,85, aqui vira parâmetro de busca, de 0,60 a 0,95, com janelas de 1 a 10 dias: são 70 combinações por sub-bacia e duração. Os empates vão para o valor de referência, 0,85.

A tabela mostra o que K significa. Com K = 0,60, a chuva de dez dias antes praticamente não conta, com peso de 0,006. Com 0,95, ela ainda pesa 60%. A meia-vida vai de 1,4 dia a 13,5 dias.

Além do ajuste anual, ajustei os limiares separadamente por estação do ano.""",
      analisar="""Na tabela, aponte só as duas linhas destacadas (0,60 e 0,95): coluna \"10 dias antes\" (0,006 vs 0,599) e meia-vida (1,4 vs 13,5 dias).
Os 7 valores testados: 0,60; 0,70; 0,75; 0,80; 0,85; 0,90; 0,95.
Fórmula do API, se pedirem: APIₙ(t) = Σ Kⁱ · P(t − i), com i de 1 a n dias. O peso da chuva de i dias atrás é Kⁱ. A meia-vida é ln(0,5)/ln(K).""")

# 23 Sub-bacias: amostra (Tabela 3)
s = new_slide("Sub-bacias: do banco do COR-Rio aos dias analisados", sec="4.5.1 · Cobertura e amostra")
table(s, [["Etapa", "N"],
          ["Banco bruto COR-Rio", "87.620"],
          ["Bolsão, alagamento, enchente e combinados", "4.683"],
          ["   … com coordenadas válidas", "4.350"],
          ["   … dentro de sub-bacias com cobertura pluviométrica", "4.329"],
          ["   … em sub-bacia-dias com chuva ≥ 10 mm (incluídas)", "3.195"],
          ["   … com chuva < 10 mm ou sem dado (não incluídas)", "1.134"],
          ["Sub-bacia-dias com chuva ≥ 10 mm", "16.322"],
          ["   … EA pelo critério ≥ 1 ocorrência", "1.395"],
          ["   … EA pelo critério ≥ 4 ocorrências", "235"]],
      0.6, 1.4, 7.6, 5.0, size=14, first_col_left=True, highlight_rows=[5, 8])
stat(s, 8.6, 1.4, 4.1, 1.75, "26,2%", "das ocorrências caíram em dias com chuva média < 10 mm: nem acerto, nem alarme perdido", color=ORANGE, big_size=32)
stat(s, 8.6, 3.35, 4.1, 1.5, "51", "sub-bacias com ao menos um dia avaliado", big_size=32)
box(s, 8.6, 5.05, 4.1, 1.6)
text(s, 8.85, 5.12, 3.6, 1.45, [[("Ponderação: ", {"bold": True, "color": TEAL}), ("Micro Bacia do Galeão = estação 18 (80,5%) + estação 21 (19,5%)", {})]],
     size=14, anchor=MSO_ANCHOR.MIDDLE)
caption(s, "Tabela 3 da dissertação (p. 65)", y=6.55)
notes(s, "1 min · relógio 31:00 (se estiver atrasada, fale só do 26,2% e do 1.395)",
      "Das ocorrências com cobertura, 3.195 entraram na análise; 26,2% caíram em dias com chuva média abaixo de 10 mm.",
      """Começando a parte nova: como os registros chegam à análise por sub-bacia. Dos 4.683 registros de bolsão, alagamento e enchente, os mesmos do artigo, 4.350 têm coordenadas e 4.329 ficam em sub-bacias com cobertura pluviométrica. Desses, 3.195, ou 73,8%, caíram em dias com chuva média de pelo menos 10 milímetros e entraram na análise.

Os outros 26,2% caíram em dias com chuva média abaixo de 10 milímetros. Eles não aparecem nem como acerto nem como alarme perdido, e sugerem que parte dos alagamentos vem de chuvas muito localizadas, que a média da área não capta, ou de fatores não pluviométricos, como drenagem obstruída e maré.

No total, são 16.322 sub-bacia-dias com chuva, dos quais 1.395 são EA pelo critério de pelo menos uma ocorrência, e 235 pelo de pelo menos quatro.""",
      analisar="""Linhas destacadas: as 3.195 incluídas e os 1.395 dias EA (critério de referência).
Exemplo de ponderação para explicar a média areal: Galeão = 80,5% da estação 18 e 19,5% da 21.
Sub-bacias insulares ou de orla com poucos registros, como a Ilha de Paquetá, não atingiram a amostra mínima.""",
      perguntas="\"Esses 26,2% não são alagamentos que o sistema perderia?\" Sim, é uma limitação real: com limiar diário de 10 mm de chuva média, eles ficam fora da avaliação. Por isso as métricas valem para os dias com chuva relevante, e o radar (chuva mais localizada) está nos próximos passos.")

# 24 Sub-bacias: desempenho (Tabela 4)
s = new_slide("Sub-bacias: o sistema completo derruba os alarmes falsos", sec="4.5.2 · Desempenho (EA ≥ 1)")
stat(s, 0.6, 1.35, 2.9, 1.35, "0,731", "FAR média, só limiar inferior", color=RED, big_size=28)
stat(s, 3.65, 1.35, 2.9, 1.35, "17%", "das combinações com FAR < 0,60", color=ORANGE, big_size=28)
stat(s, 6.7, 1.35, 2.9, 1.35, "0,010–0,460", "FAR do sistema completo", color=GREEN, big_size=26)
stat(s, 9.75, 1.35, 2.95, 1.35, "39 / 37", "sub-bacias com limiares / com curva API", big_size=28)
rows = [["Sub-bacia", "Duração", "Janela (d)", "K", "POD", "FAR", "PPV", "Score", "EA", "ESA"],
        ["Micro Bacia do Centro", "2 h", "10", "0,95", "0,675", "0,162", "0,714", "0,404", "128", "220"],
        ["Rios Acari/Pavuna/Meriti", "15 min", "10", "0,95", "0,568", "0,176", "0,701", "0,328", "135", "192"],
        ["Canal do Mangue", "6 h", "10", "0,90", "0,600", "0,181", "0,627", "0,308", "117", "236"],
        ["Canal do Cunha", "1 h", "10", "0,80", "0,585", "0,189", "0,637", "0,303", "126", "226"],
        ["Arroio Fundo/Rio Grande", "6 h", "10", "0,95", "0,615", "0,143", "0,563", "0,297", "66", "226"],
        ["Restinga da Barra", "24 h", "1", "0,85", "0,670", "0,269", "0,580", "0,284", "97", "175"],
        ["Lagoa Rodrigo de Freitas", "24 h", "1", "0,85", "0,565", "0,247", "0,500", "0,213", "108", "247"],
        ["Botafogo", "6 h", "7", "0,85", "0,421", "0,091", "0,533", "0,204", "59", "238"],
        ["Copacabana", "3 h", "6", "0,85", "0,625", "0,128", "0,361", "0,197", "50", "422"],
        ["Rio das Pedras", "8 h", "7", "0,85", "0,559", "0,137", "0,352", "0,170", "34", "265"],
        ["Rio Irajá/Canal da Penha", "1 h", "1", "0,75", "0,571", "0,105", "0,320", "0,164", "28", "324"],
        ["Rio da Cachoeira", "24 h", "8", "0,70", "0,558", "0,184", "0,353", "0,161", "44", "250"]]
table(s, rows, 0.6, 2.9, 12.1, 3.75, size=12, first_col_left=True, highlight_rows=[1, 2, 3, 4, 5],
      col_widths=[4.1, 0.95, 1.0, 0.8, 0.9, 0.9, 0.9, 0.95, 0.8, 0.8])
caption(s, "Tabela 4 da dissertação (p. 66) · sistema completo, melhor duração de cada sub-bacia", y=6.78)
notes(s, "2 min · relógio 33:00",
      "Só com o limiar inferior, a FAR média é 0,731. Com o sistema completo, cai para entre 0,010 e 0,460.",
      """Na escala da sub-bacia, com o critério EA ≥ 1, os limiares foram definidos para 39 sub-bacias e a curva API para 37. Só com o limiar inferior, a FAR média é 0,731: haveria alerta em quase três de cada quatro dias sem alagamento, e só 17% das combinações ficam com FAR abaixo de 0,60. O POD é alto, 0,888, e o PPV, baixo, 0,123.

Com o sistema completo, limiares mais a curva API, a FAR cai para entre 0,010 e 0,460.

A tabela mostra a melhor duração de cada sub-bacia. As melhores ficam na área central e na bacia da Baía de Guanabara: Micro Bacia do Centro, com score de 0,404, Acari/Pavuna/Meriti, Canal do Mangue, Canal do Cunha e Arroio Fundo. Todas as cinco usaram janela de 10 dias, e quatro delas K de 0,90 ou 0,95.""",
      analisar="""As cinco primeiras linhas (destacadas) são as melhores. Aponte as colunas Janela (todas 10) e K (0,95 / 0,95 / 0,90 / 0,80 / 0,95).
Intervalos do sistema completo entre as combinações: POD 0,053 a 0,889 · FAR 0,010 a 0,460 · PPV 0,015 a 0,769.
FAR = FP/(FP + VN).""",
      perguntas="\"Por que o PPV é tão baixo (0,123 no limiar inferior)?\" Há cerca de 11 dias ESA para cada dia EA. Mesmo uma FAR moderada gera mais alertas falsos do que verdadeiros. A FAR não depende dessa proporção; o PPV, sim.")

# 25 Micro Bacia do Centro: zonas de alerta (Fig 19)
s = new_slide("Micro Bacia do Centro: as quatro zonas de alerta", sec="4.5.2 · Exemplo")
image(s, "f19", 0.6, 1.3, 4.6, 5.45, align="left", alt="Figura 19: zonas de alerta API nas dez durações, Micro Bacia do Centro")
table(s, [["Duração", "Janela", "K"], ["15 min", "1 d", "0,85"], ["30 min", "2 d", "0,90"], ["1 h", "10 d", "0,85"],
          ["2 h", "10 d", "0,95"], ["3 h", "10 d", "0,85"], ["6 h", "9 d", "0,90"], ["8 h", "8 d", "0,60"],
          ["10 h", "10 d", "0,85"], ["12 h", "9 d", "0,60"], ["24 h", "9 d", "0,90"]],
      5.5, 1.4, 3.3, 4.6, size=14, highlight_rows=[4])
text(s, 5.5, 6.15, 3.3, 0.5, "2 h: melhor score (0,404)", size=14, bold=True, color=TEAL)
zones = [("Vermelho", "acima do limiar superior", RED), ("Laranja", "acima da curva API", ORANGE),
         ("Amarelo", "abaixo da curva API", RGBColor(0xC9, 0xA2, 0x27)), ("Azul", "abaixo do limiar inferior", TEAL)]
for i, (h, b, col) in enumerate(zones):
    y = 1.4 + i * 1.08
    box(s, 9.2, y, 3.5, 0.95, fill=col)
    text(s, 9.4, y + 0.08, 3.1, 0.4, h, size=15, bold=True, color=WHITE)
    text(s, 9.4, y + 0.48, 3.1, 0.42, b, size=13, color=WHITE)
text(s, 9.2, 5.8, 3.5, 0.9, "x = API (mm) · y = intensidade (mm/h) · círculos EA, quadrados ESA", size=12, color=GRAY)
caption(s, "Figura 19 da dissertação (p. 67)", y=6.78)
notes(s, "1,5 min · relógio 34:30",
      "Com mais chuva antecedente, basta menos intensidade: a curva API é decrescente e divide a zona do meio em laranja e amarelo.",
      """Este é o sistema completo de alerta na sub-bacia de melhor desempenho, a Micro Bacia do Centro. Cada painel é uma duração. O eixo horizontal é a chuva antecedente, o API; o vertical, a intensidade. As linhas tracejadas são os limiares superior e inferior, e a linha preta é a curva API, que divide a zona do meio em laranja e amarelo.

A curva começa alta quando não choveu antes, e cai rapidamente: com chuva antecedente, basta menos intensidade para alagar. Os dias com alagamento ocupam sobretudo o laranja e o vermelho; os sem, o amarelo e o azul.

Na maioria das durações, a janela escolhida é longa, de 8 a 10 dias. O melhor caso é 2 horas, com janela de 10 dias e K = 0,95.""",
      analisar="""Como ler cada painel:
- x = API em mm; y = intensidade de pico em mm/h.
- Tracejada vermelha = limiar superior (P99 ESA); tracejada azul = limiar inferior (P5 EA).
- Linha preta = curva API, I = a·e^(b·API) + c, decrescente porque b < 0.
- Fundo: as quatro zonas. Círculos = EA; quadrados cinza = ESA. Título: duração · janela · K.
As figuras equivalentes de todas as sub-bacias estão no Apêndice A.""",
      perguntas="""- Eixos cortados: x até no máximo 100 mm (~1,15 × P99 do API); y até 1,5 × o limiar superior. Alguns dias extremos ficam fora da área desenhada, mas entram em todas as métricas.
- K = 0,85 em várias durações: pode ser K ótimo ou empate. A regra de desempate escolhe 0,85.""")

# 26 Micro Bacia do Centro: limiares I-D (Fig 20)
s = new_slide("Micro Bacia do Centro: o melhor desempenho", sec="4.5.2 · Exemplo")
image(s, "f20", 0.6, 1.3, 8.0, 4.3, align="left", alt="Figura 20: limiares intensidade-duração da Micro Bacia do Centro")
text(s, 0.6, 5.75, 8.0, 0.9, [[("2 h · K = 0,95 · janela de 10 dias", {"bold": True, "color": NAVY}),
                              ("   ·   128 dias EA e 220 ESA (≈ 1 : 1,7)", {"color": GRAY})]], size=16)
for i, (big, lab, col) in enumerate([("0,675", "POD · ~2/3 dos dias detectados", TEAL),
                                     ("0,162", "FAR", GREEN),
                                     ("0,714", "PPV · acerta 71% dos alertas", TEAL),
                                     ("0,404", "score", NAVY)]):
    stat(s, 9.0, 1.3 + i * 1.33, 3.7, 1.2, big, lab, color=col, big_size=26)
caption(s, "Figura 20 da dissertação (p. 68)", y=6.78)
notes(s, "1,5 min · relógio 36:00",
      "O sistema completo detecta cerca de dois terços dos dias com alagamento, com FAR de 0,162; e, quando alerta, acerta em 71% das vezes.",
      """Os limiares de intensidade-duração da mesma sub-bacia, sem tolerância, à esquerda, e com tolerância, à direita. Com tolerância, a zona intermediária fica mais estreita, e é nela que a curva API trabalha.

Na duração de 2 horas, com K = 0,95 e janela de 10 dias, o sistema completo detecta cerca de dois terços dos dias com alagamento, POD de 0,675, com FAR de 0,162; e, quando alerta, acerta em 71% das vezes. O score é 0,404.""",
      analisar="""Mesma lógica da Figura 18, com a chuva média ponderada da sub-bacia.
- (a) Sem tolerância: máximo ESA e mínimo EA. (b) Com tolerância: P99 ESA e P5 EA. Vermelha = superior; tracejada azul = inferior.
- Com tolerância, o superior baixa (em 15 min, de ~97 para ~65 mm/h) e o inferior sobe (de ~4 para ~9 mm/h).
- A proporção EA:ESA no Centro é ~1:1,7, muito mais equilibrada que a média de ~1:11. Isso ajuda a explicar o melhor desempenho (e o PPV alto).""",
      perguntas="""\"Por que o Centro é a melhor sub-bacia?\" Três razões:
1. Tem muitos dias EA, então a amostra é robusta.
2. A rede de pluviômetros é densa ali.
3. Drena para canais que desembocam na Baía de Guanabara, onde o nível alto após dias chuvosos pode reduzir a vazão. É coerente com a janela de 10 dias e o K alto, mas não foi testado sem dados de nível e maré.""")

# 27 O papel de K
s = new_slide("O papel de K: diagnóstico, não ganho operacional", sec="4.5.2 · Coeficiente K")
cd = CategoryChartData()
cd.categories = ["K único (202)", "Empate parcial (112)", "K indiferente (56)"]
cd.add_series("Combinações com curva API (n = 370)", (0.55, 0.30, 0.15))
gf = s.shapes.add_chart(XL_CHART_TYPE.DOUGHNUT, Inches(0.6), Inches(1.35), Inches(4.6), Inches(5.3), cd)
ch = gf.chart
style_chart(ch, legend=True)
ch.has_title = True
ch.chart_title.text_frame.text = "370 combinações com curva API"
tf_ = ch.chart_title.text_frame.paragraphs[0].runs[0].font
tf_.size, tf_.bold, tf_.name, tf_.color.rgb = Pt(15), True, BODY, NAVY
ch.legend.font.size = Pt(12)
plot = ch.plots[0]
plot.has_data_labels = True
dl = plot.data_labels
dl.number_format = "0%"
dl.number_format_is_linked = False
dl.font.size = Pt(16)
dl.font.bold = True
dl.font.color.rgb = WHITE
dl.show_value = True
for idx, col in enumerate([TEAL, SKY, GRAY]):
    pt = plot.series[0].points[idx]
    pt.format.fill.solid()
    pt.format.fill.fore_color.rgb = col
text(s, 5.5, 1.35, 7.2, 0.35, "Nos casos de K único:", size=14, bold=True, color=GRAY)
for i, (big, lab, col) in enumerate([("36%", "K = 0,95", RED), ("50%", "K ≥ 0,90", RED), ("33%", "K ≤ 0,75", TEAL), ("6,9 d", "janela média", NAVY)]):
    stat(s, 5.5 + i * 1.83, 1.75, 1.68, 1.3, big, lab, color=col, big_size=24)
box(s, 5.5, 3.25, 3.75, 1.95)
text(s, 5.72, 3.33, 3.35, 0.35, "Ganho de otimizar K (score)", size=14, bold=True, color=NAVY)
text(s, 5.72, 3.7, 3.35, 1.45, ["Galeão +0,041", "Prata do Mendanha +0,039", "Cocotá/Pitangueiras +0,025",
                                "Rio Ramos +0,023 · Cunha +0,022"], size=13, space_after=2)
stat(s, 9.45, 3.25, 3.25, 1.95, "0,399 → 0,404", "Centro: K = 0,85 vs K = 0,95", color=NAVY, big_size=24)
box(s, 5.5, 5.4, 7.2, 1.25, fill=NAVY)
text(s, 5.8, 5.45, 6.6, 1.15, [[("K = 0,85 serve para operar; ", {"bold": True, "color": WHITE}),
                              ("otimizar K serve para diagnosticar onde a memória é longa.", {"color": SKY})]],
     size=18, anchor=MSO_ANCHOR.MIDDLE)
notes(s, "2 min · relógio 38:00",
      "K = 0,85 serve para operar; otimizar K serve para diagnosticar onde a memória é longa.",
      """O que aprendemos sobre K. Das 370 combinações com curva API: em 55% há um único K ótimo; em 30%, empate parcial; e em 15% K é indiferente: os sete valores dão exatamente o mesmo score, ou seja, os dados não identificam a memória.

Nos casos de K único, predominam valores altos: K = 0,95 em 36% e K ≥ 0,90 em metade. Valores baixos, até 0,75, em um terço, e o valor de referência, 0,85, em só 11%. A janela média é de quase 7 dias. Nas melhores sub-bacias, o limiar é modulado pela chuva de cerca de dez dias, não só pela da véspera.

E o ganho de otimizar K é pequeno: no máximo 0,04 de score, no Galeão. No Centro, de 0,399 para 0,404. Conclusão prática: K = 0,85 serve para operar; otimizar K serve para diagnosticar onde a memória é longa.

Uma interpretação alternativa para K alto: ele pode capturar a persistência de regimes chuvosos, como episódios de ZCAS, mais do que água armazenada.""",
      analisar="""O anel: 202 combinações com K único (55%), 112 com empate parcial (30%), 56 com K indiferente (15%).
Ganhos: em 30 sub-bacias o melhor score com K ótimo superou o de K = 0,85 em mais de 0,005, mas os maiores ganhos ficaram entre +0,02 e +0,04 (Galeão +0,041; Prata do Mendanha +0,039; Cocotá/Pitangueiras +0,025; Rio Ramos +0,023; Canal do Cunha +0,022).
\"K indiferente\" não quer dizer memória curta, e sim que os dados não a identificam.
Mecanismo provável para K alto nas sub-bacias da Baía de Guanabara: nível elevado de canais e da baía após períodos chuvosos reduz o escoamento por vários dias. Sem dados de nível e maré, é hipótese.""")

# 28 Critério EA ≥ 4 (Tabela 5)
s = new_slide("Critério EA ≥ 4: menos alarmes falsos, menos cobertura", sec="4.5.2 · Sensibilidade ao critério")
table(s, [["Critério", "Dias EA", "Sub-bacias com limiares", "Sub-bacias com curva API", "POD (lim. inferior)", "FAR (lim. inferior)", "Sub-bacias no inverno"],
          ["EA ≥ 1", "1.395", "39", "37", "0,888", "0,731", "11"],
          ["EA ≥ 4", "235", "15", "11", "0,789", "0,600", "0"]],
      0.6, 1.45, 12.1, 1.75, size=14, highlight_rows=[1])
stat(s, 0.6, 3.5, 2.85, 1.6, "0,064", "PPV do limiar inferior com EA ≥ 4", color=RED, big_size=30)
stat(s, 3.65, 3.5, 2.85, 1.6, "0,009–0,239", "FAR do sistema completo", color=GREEN, big_size=24)
stat(s, 6.7, 3.5, 2.85, 1.6, "53%", "das combinações com FAR < 0,60 (vs 17%)", big_size=30)
stat(s, 9.75, 3.5, 2.95, 1.6, "60%", "K ≥ 0,90 nos casos de K único", big_size=30)
box(s, 0.6, 5.3, 6.0, 1.35)
text(s, 0.85, 5.38, 5.5, 1.2, [[("Mesmas melhores: ", {"bold": True, "color": TEAL}), ("Canal do Cunha 0,240 · Canal do Mangue 0,206 · Acari/Pavuna/Meriti 0,203 · Centro 0,147", {})]],
     size=14, anchor=MSO_ANCHOR.MIDDLE)
box(s, 6.85, 5.3, 5.85, 1.35, fill=NAVY)
text(s, 7.1, 5.35, 5.35, 1.25, [[("EA ≥ 1 foi adotado como referência: ", {"bold": True, "color": WHITE}),
                                 ("o critério rígido sacrifica a cobertura espacial.", {"color": SKY})]],
     size=15, anchor=MSO_ANCHOR.MIDDLE)
caption(s, "Tabela 5 da dissertação (p. 70)", y=6.78)
notes(s, "1 min · relógio 39:00 (se estiver atrasada, fale só a conclusão)",
      "O critério mais rígido identifica eventos mais severos com menos alarmes falsos, mas sacrifica a cobertura espacial; por isso EA ≥ 1 é a referência.",
      """Testei também o critério mais rígido, de pelo menos quatro ocorrências no dia, o mesmo da análise por estação. A amostra cai para 235 dias EA, e os limiares só puderam ser definidos para 15 sub-bacias, e a curva API para 11; nenhuma no inverno.

O limiar inferior fica com FAR menor, 0,600, e POD um pouco menor, 0,789. O PPV cai para 0,064, porque dias com alagamento múltiplo são raros. No sistema completo, a FAR fica entre 0,009 e 0,239. As melhores sub-bacias são as mesmas do outro critério, e K alto volta a predominar.

O critério rígido pega eventos mais severos com menos alarmes falsos, mas perde cobertura espacial. Por isso adotei EA ≥ 1 como referência.""",
      analisar="""A linha destacada (EA ≥ 1) é a referência usada no resto da apresentação.
Sistema completo com EA ≥ 4: FAR 0,009 a 0,239; POD 0,121 a 0,833.
O fato de as mesmas sub-bacias liderarem nos dois critérios é um argumento de robustez: diga isso se perguntarem sobre a escolha do critério.""",
      perguntas="\"Por que EA ≥ 4 na estação e EA ≥ 1 na sub-bacia?\" Na estação, a unidade é grosseira e exigir quatro dá mais confiança de que o alagamento foi pluvial. Na sub-bacia, a média areal já reduz o ruído, e EA ≥ 4 deixaria só 15 sub-bacias e nenhuma no inverno. Testei os dois e as melhores sub-bacias coincidem.")

# 29 Sazonalidade: desempenho (Tabela 6)
s = new_slide("Sazonalidade: menos alarmes falsos, menos detecção", sec="4.5.3 · Análise sazonal")
table(s, [["Estação", "Sub-bacias", "Dias EA", "POD", "FAR", "PPV", "Score", "FAR < 0,60", "Limiar > anual", "K indif.", "Janela (d)"],
          ["Verão", "34", "655", "0,882", "0,752", "0,177", "0,037", "14%", "77%", "19%", "4,9"],
          ["Outono", "30", "444", "0,845", "0,747", "0,180", "0,030", "20%", "73%", "29%", "4,4"],
          ["Inverno", "11", "72", "0,789", "0,593", "0,230", "0,098", "51%", "75%", "73%", "2,6"],
          ["Primavera", "20", "224", "0,816", "0,696", "0,150", "0,036", "30%", "60%", "50%", "2,6"],
          ["Anual (ref.)", "39", "1.395", "0,888", "0,731", "0,123", "0,023", "17%", "—", "15%", "4,9"]],
      0.6, 1.4, 12.1, 2.75, size=13, first_col_left=True, highlight_rows=[3])
stat(s, 0.6, 4.4, 2.9, 1.55, "0,731 → 0,593", "FAR · anual → inverno", color=GREEN, big_size=22)
stat(s, 3.65, 4.4, 2.9, 1.55, "0,888 → 0,789", "POD · anual → inverno", color=RED, big_size=22)
stat(s, 6.7, 4.4, 2.9, 1.55, "0,023 → 0,098", "score · anual → inverno", color=TEAL, big_size=22)
stat(s, 9.75, 4.4, 2.95, 1.55, "17% → 51%", "combinações com FAR < 0,60", color=NAVY, big_size=22)
text(s, 0.6, 6.1, 12.1, 0.5, "949 de 2.040 combinações sub-bacia × estação × duração (47%) com amostra mínima · EA: verão 655, outono 444, primavera 224, inverno 72",
     size=12, color=GRAY)
caption(s, "Tabela 6 da dissertação (p. 70) · limiar inferior, EA ≥ 1, média sobre sub-bacias e durações", y=6.78)
notes(s, "2 min · relógio 41:00 (marco: início da sazonalidade; você deve estar perto de 41 min)",
      "O inverno é onde a especificidade mais melhora, mas o POD também cai, de 0,888 para 0,789.",
      """Separando por estação do ano. Só 47% das combinações de sub-bacia, estação e duração tiveram amostra suficiente. Os dias com alagamento se distribuem como as ocorrências: 655 no verão e só 72 no inverno.

O inverno é onde a especificidade mais melhora: a FAR média do limiar inferior cai de 0,731 para 0,593, metade das combinações fica com FAR abaixo de 0,60, contra 17% no anual, e o score sobe de 0,023 para 0,098. Mas o POD também cai, de 0,888 para 0,789. E só 11 sub-bacias têm amostra suficiente no inverno, contra 39 no ano todo. Para as demais, o limiar anual continua sendo a alternativa operacional.

Ou seja: a separação sazonal melhora a precisão no período seco, mas não sem perder sensibilidade.""",
      analisar="""Linha destacada: inverno. Leia a tabela coluna a coluna só no inverno vs anual.
\"Limiar > anual\" = % das combinações em que o limiar inferior sazonal ficou acima do anual.
\"K indif.\" cresce quando a amostra diminui (19% verão → 73% inverno).
Distribuição dos 1.395 dias EA: verão 655 (47,0%), outono 444 (31,8%), primavera 224 (16,1%), inverno 72 (5,2%).""",
      atencao="""Score da Figura 21a vs. Tabela 6: no gráfico (próximo slide), o inverno parece ~0,07 e o anual ~0,03; na tabela, 0,098 e 0,023. São duas médias diferentes: a figura calcula POD × PPV × (1 − FAR) com as métricas médias (anual 0,029 · verão 0,039 · outono 0,038 · inverno 0,074 · primavera 0,037); a tabela tira a média dos scores de cada combinação.
Resposta pronta: \"São duas formas de resumir. A tabela traz a média dos scores; o gráfico, o score das métricas médias. Pelas duas, o inverno tem o maior score, de duas a quatro vezes o anual. A conclusão não muda.\"""")

# 30 Sazonalidade: limiares e K (Fig 21)
s = new_slide("Sazonalidade: limiares mais altos e K menos identificável", sec="4.5.3 · Análise sazonal")
image(s, "f21", 0.6, 1.3, 5.6, 5.45, align="left", alt="Figura 21: resumo sazonal dos limiares API")
box(s, 6.5, 1.4, 6.2, 2.05)
text(s, 6.75, 1.48, 5.8, 0.4, "Maiores reduções de FAR no inverno", size=15, bold=True, color=NAVY)
text(s, 6.75, 1.9, 5.8, 1.5, [[("Rio das Pedras ", {"bold": True}), ("0,761 → 0,077", {})],
                              [("Micro Bacia do Centro ", {"bold": True}), ("0,746 → 0,442", {})],
                              [("Canal do Cunha ", {"bold": True}), ("0,852 → 0,581 · ", {}), ("Lagoa ", {"bold": True}), ("0,930 → 0,684", {})]],
     size=14, space_after=3)
table(s, [["", "Verão", "Outono", "Inverno", "Primavera"],
          ["Limiar sazonal > anual", "77%", "73%", "75%", "60%"],
          ["K indiferente", "19%", "29%", "73%", "50%"],
          ["K ≥ 0,90 (K único)", "59%", "68%", "—", "72%"]],
      6.5, 3.65, 6.2, 1.6, size=13, first_col_left=True)
box(s, 6.5, 5.45, 6.2, 1.2, fill=NAVY)
text(s, 6.75, 5.5, 5.7, 1.1, [[("Quanto menor a amostra, mais K fica indiferente. ", {"bold": True, "color": WHITE}),
                              ("No inverno, os dados não identificam a memória — não quer dizer que ela seja curta.", {"color": SKY})]],
     size=14, anchor=MSO_ANCHOR.MIDDLE)
caption(s, "Figura 21 da dissertação (p. 71)", y=6.78)
notes(s, "1,5 min · relógio 42:30",
      "O limiar sazonal fica acima do anual na maioria dos casos, e no inverno K fica indiferente em 73% dos casos.",
      """As maiores reduções de FAR no inverno foram no Rio das Pedras, de 0,761 para 0,077, na Micro Bacia do Centro, no Canal do Cunha e na Lagoa.

Na maioria das combinações, o limiar inferior sazonal ficou acima do anual. Isso acontece porque o limiar anual é o percentil 5 de todos os dias com alagamento do ano, e é puxado para baixo pelos eventos mais fracos de qualquer estação. Separando, cada limiar se ajusta aos seus próprios dias.

E a identificação de K piora quando a amostra diminui: K é indiferente em 19% dos casos no verão e em 73% no inverno. Não dá para dizer que a memória seja curta no inverno; os dados simplesmente não permitem identificá-la. Onde K pôde ser identificado, voltam a predominar valores altos.""",
      analisar="""Figura 21:
(a) Desempenho do limiar inferior: POD (azul), FAR (vermelho, com valor) e score (verde-água) por estação; tracejadas = média anual. FAR ~0,75 no verão e outono, 0,59 no inverno.
(b) Boxplots em log do limiar inferior por duração e estação (verão vermelho, outono laranja, inverno azul, primavera verde); traço preto = média anual. O limiar cai com a duração; a primavera tende a ficar abaixo nas durações curtas.
(c) Identificação de K: barras empilhadas (cinza = indiferente; hachurado = empate parcial; azul→vermelho = K único de 0,60 a 0,95). n: verão 340, outono 300, inverno 99, primavera 190, anual 370.
No inverno: 72 dias EA em 11 sub-bacias, janela média de 2,6 dias. Nas outras estações, janelas médias de 5 a 7 dias nos casos de K único.""")

# 31 Sazonalidade no Centro (Fig 22 e 23)
s = new_slide("Sazonalidade na Micro Bacia do Centro", sec="4.5.3 · Exemplo")
image(s, "f22", 0.6, 1.3, 6.3, 4.85, align="left", alt="Figura 22: limiares I-D sazonais da Micro Bacia do Centro")
image(s, "f23", 7.1, 1.3, 5.6, 4.85, align="right", alt="Figura 23: zonas de alerta API sazonais da Micro Bacia do Centro")
box(s, 0.6, 6.2, 12.1, 0.5, fill=TINT)
text(s, 0.8, 6.2, 11.7, 0.5, [[("Verão: ", {"bold": True, "color": RED}), ("janelas de 8–10 d, K 0,80–0,90   ·   ", {}),
                              ("Inverno: ", {"bold": True, "color": TEAL}), ("7 dias EA, K indiferente, janela de 1 d   ·   ", {}),
                              ("Primavera: ", {"bold": True, "color": GREEN}), ("limiar abaixo do anual", {})]],
     size=13, anchor=MSO_ANCHOR.MIDDLE)
caption(s, "Figuras 22 e 23 da dissertação (p. 73 e 74)", y=6.78)
notes(s, "1,5 min · relógio 44:00 (se estiver atrasada, pule)",
      "A memória longa é mais evidente no verão, a estação com mais amostra; no inverno, com só 7 dias EA, não há como identificá-la.",
      """No exemplo do Centro. À esquerda, os limiares de intensidade-duração por estação: o limiar inferior sazonal fica acima do anual no verão e no inverno, e abaixo na primavera. À direita, as zonas de alerta por estação: no verão, janelas de 8 a 10 dias, com K entre 0,80 e 0,90; no inverno, com só 7 dias EA, K indiferente e janela de 1 dia em todas as durações. A memória longa aparece com clareza onde há amostra.""",
      analisar="""Figura 22 (esquerda): quatro painéis por estação; contínua colorida = superior sazonal; tracejada colorida = inferior sazonal; pontilhada cinza = inferior ANUAL. EA/ESA: verão 52/67, outono 42/53, inverno 7/41, primavera 27/59 (total 128/220). Outono: praticamente igual ao anual.
Figura 23 (direita): quatro durações (linhas: 15 min, 1 h, 6 h, 24 h) × quatro estações (colunas). Título = janela · K.
15 min: 9 d·0,90 | 2 d·0,80 | 1 d·indif. | 2 d·0,75
1 h: 10 d·0,80 | 2 d·0,85 | 1 d·indif. | 2 d·0,90
6 h: 9 d·0,90 | 9 d·0,60 | 1 d·indif. | 1 d·0,95
24 h: 8 d·0,85 | 10 d·0,95 | 1 d·indif. | 2 d·0,90
Detalhe no inverno, 1 h: a curva cai abaixo do limiar inferior; ali o alerta fica limitado pelos próprios limiares, porque a curva é cortada entre o inferior e o superior.""",
      atencao="Eixos cortados como na Figura 19: x até no máximo 100 mm; y até 1,5 × o limiar superior. Dias extremos fora do desenho entram em todas as métricas.")

# 32 Hipóteses revisitadas
s = new_slide("Hipóteses revisitadas", sec="Fechamento")
verdicts = [("H1", "Confirmada em parte", ORANGE,
             "O API reduz os alarmes falsos onde o sinal é claro; nas melhores sub-bacias, a chuva de ~10 dias antes modula o limiar."),
            ("H2", "Confirmada em parte", ORANGE,
             "A memória varia: K alto em metade dos casos de K único, K baixo em um terço. Mas em 15% os dados não distinguem K, e a ligação entre K e tipo de bacia não foi testada."),
            ("H3", "Não confirmada", RED,
             "A hipótese dizia \"sem perder detecção\", e o POD caiu no inverno (0,888 → 0,789). O teste foi feito e a resposta foi negativa.")]
for i, (code, v, col, b) in enumerate(verdicts):
    y = 1.5 + i * 1.75
    box(s, 0.6, y, 12.1, 1.55)
    c = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(0.9), Inches(y + 0.27), Inches(1.0), Inches(1.0))
    c.fill.solid(); c.fill.fore_color.rgb = NAVY; c.line.fill.background(); c.shadow.inherit = False
    text(s, 0.9, y + 0.27, 1.0, 1.0, code, size=24, bold=True, color=WHITE, font=HEAD,
         align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    box(s, 2.2, y + 0.22, 2.9, 0.48, fill=col)
    text(s, 2.2, y + 0.22, 2.9, 0.48, v, size=15, bold=True, color=WHITE, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    text(s, 2.2, y + 0.8, 10.3, 0.7, b, size=15)
notes(s, "1,5 min · relógio 45:30",
      "H3 não confirmada: prefiro apresentar isso como resultado — o teste foi feito e a resposta foi negativa.",
      """Voltando às hipóteses.

H1, confirmada em parte: o API reduz os alarmes falsos onde o sinal é claro; nas melhores sub-bacias, a chuva de cerca de dez dias antes modula o limiar.

H2, confirmada em parte: a memória varia entre sub-bacias, com K alto em metade dos casos de K único e K baixo em um terço, mas em 15% os dados não distinguem K. E a ligação entre K e o tipo de bacia não foi testada diretamente.

H3, não confirmada: a hipótese dizia "sem perder detecção", e o POD caiu no inverno. Prefiro apresentar isso como resultado: o teste foi feito e a resposta foi negativa.""",
      analisar="Diga a última frase com segurança. Uma hipótese rejeitada não é defeito do trabalho.")

# 33 Conclusões
s = new_slide("Conclusões", sec="Fechamento")
cols = [("Contribuições", TEAL, ["Pareamento chuva–impacto reprodutível com dados operacionais",
                                 "Limiares locais por pluviômetro e por sub-bacia",
                                 "Validação de K = 0,85 como escolha operacional"]),
        ("Limitações", GRAY, ["Avaliação só dentro da amostra",
                              "Thiessen sem validação por radar",
                              "Registros do COR-Rio são humanos",
                              "Sem dados de maré"]),
        ("Próximos passos", NAVY, ["Validação com anos fora da amostra",
                                   "Chuva por radar",
                                   "Inclusão da maré",
                                   "Teste operacional com o COR-Rio"])]
from pptx.oxml.ns import qn
for i, (h, col, items) in enumerate(cols):
    x = 0.6 + i * 4.1
    box(s, x, 1.5, 3.8, 0.75, fill=col)
    text(s, x + 0.25, 1.5, 3.3, 0.75, h, size=20, bold=True, color=WHITE, font=HEAD, anchor=MSO_ANCHOR.MIDDLE)
    box(s, x, 2.4, 3.8, 4.25)
    tb = text(s, x + 0.25, 2.6, 3.3, 3.9, items, size=16, space_after=12)
    for p in tb.text_frame.paragraphs:
        pPr = p._p.get_or_add_pPr()
        pPr.set("marL", "228600"); pPr.set("indent", "-228600")
        pPr.append(pPr.makeelement(qn("a:buChar"), {"char": "•"}))
notes(s, "1 min · relógio 46:30",
      "Contribuições, limitações e próximos passos — e os próximos passos atacam as limitações.",
      """Para fechar. As contribuições: um pareamento chuva–impacto reprodutível com dados operacionais, limiares locais por pluviômetro e por sub-bacia, e a validação de K = 0,85 como escolha operacional.

As limitações: avaliei só dentro da amostra; Thiessen não foi validado com radar; os registros do COR-Rio são humanos; e não usei dados de maré.

Os próximos passos atacam essas limitações: validação com anos fora da amostra, chuva por radar, inclusão da maré e um teste operacional com o COR-Rio.""",
      analisar="Leia as três colunas da esquerda para a direita. Ao chegar à terceira, mostre que cada próximo passo corresponde a uma limitação da coluna do meio.")

# 34 Obrigada
counter["n"] += 1
s = prs.slides.add_slide(BLANK)
bg(s, NAVY)
text(s, 0.9, 2.3, 11.5, 1.4, "Obrigada", size=60, bold=True, color=WHITE, font=HEAD)
text(s, 0.9, 3.8, 11.5, 0.6, "Fico à disposição para as perguntas da banca.", size=22, color=SKY)
text(s, 0.9, 5.4, 11.5, 0.5, "Hanna Viana · Defesa de mestrado · 15 de dezembro de 2026", size=16, color=SKY)
notes(s, "0,5 min · relógio 47:00",
      "Agradeço a atenção da banca e fico à disposição para as perguntas.",
      """Agradeço a atenção da banca e fico à disposição para as perguntas.""",
      analisar="Pare de falar e espere. Não preencha o silêncio.")

prs.core_properties.title = "Defesa de mestrado — slides com roteiro"
prs.core_properties.author = "Hanna Viana"
prs.save(OUT)
print("saved", OUT, "slides:", len(prs.slides))
