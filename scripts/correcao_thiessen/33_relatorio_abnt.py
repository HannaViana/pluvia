"""Relatório técnico (ABNT NBR 10719 / NBR 14724) — correção do Thiessen e validação temporal.
Saída: results/correcao_thiessen/relatorio_abnt/Relatorio_correcao_Thiessen_validacao_temporal.docx
O script recusa sobrescrever o arquivo. O sumário é um campo do Word: atualize com F9 se aparecer vazio."""
import pathlib
import sys

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK, WD_LINE_SPACING, WD_TAB_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parents[2]
RES = ROOT / 'results/correcao_thiessen'
FIG = RES / 'relatorio_abnt/figuras'
OUT = RES / 'relatorio_abnt/Relatorio_correcao_Thiessen_validacao_temporal.docx'
if OUT.exists():
    sys.exit(f'{OUT} já existe: não sobrescrevo')

FONT = 'Arial'
TEXT_W = 16.0   # cm: 21 − 3 − 2

doc = Document()

# ---------------------------------------------------------------- estilos
def set_font(style, size, bold=False):
    style.font.name = FONT
    style.font.size = Pt(size)
    style.font.bold = bold
    style.font.color.rgb = RGBColor(0, 0, 0)
    rpr = style.element.get_or_add_rPr()
    rf = rpr.find(qn('w:rFonts'))
    if rf is None:
        rf = OxmlElement('w:rFonts'); rpr.append(rf)
    for a in ('w:ascii', 'w:hAnsi', 'w:cs', 'w:eastAsia'):
        rf.set(qn(a), FONT)
    for a in ('w:asciiTheme', 'w:hAnsiTheme', 'w:cstheme', 'w:eastAsiaTheme'):   # tema do Word sobrepõe a fonte
        if rf.get(qn(a)) is not None:
            del rf.attrib[qn(a)]

normal = doc.styles['Normal']
set_font(normal, 12)
pf = normal.paragraph_format
pf.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
pf.first_line_indent = Cm(1.25)
pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
pf.space_before = Pt(0)
pf.space_after = Pt(0)

for name in ('Heading 1', 'Heading 2'):
    st = doc.styles[name]
    set_font(st, 12, bold=True)
    st.font.italic = False
    p = st.paragraph_format
    p.first_line_indent = Cm(0)
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.space_before = Pt(18)
    p.space_after = Pt(12)
    p.keep_with_next = True
    p.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE

cap = doc.styles.add_style('Legenda ABNT', 1)
set_font(cap, 10)
cap.paragraph_format.first_line_indent = Cm(0)
cap.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
cap.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
cap.paragraph_format.space_before = Pt(12)
cap.paragraph_format.space_after = Pt(4)
cap.paragraph_format.keep_with_next = True

src = doc.styles.add_style('Fonte ABNT', 1)
set_font(src, 10)
src.paragraph_format.first_line_indent = Cm(0)
src.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
src.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
src.paragraph_format.space_before = Pt(4)
src.paragraph_format.space_after = Pt(12)

# ---------------------------------------------------------------- página
def page_setup(section):
    section.page_width, section.page_height = Cm(21), Cm(29.7)
    section.top_margin, section.left_margin = Cm(3), Cm(3)
    section.bottom_margin, section.right_margin = Cm(2), Cm(2)
    section.header_distance = Cm(2)

page_setup(doc.sections[0])


def field(par, instr):
    r = par.add_run()
    for tag, attr in (('w:fldChar', 'begin'), ('w:instrText', None), ('w:fldChar', 'separate'), ('w:fldChar', 'end')):
        el = OxmlElement(tag)
        if attr:
            el.set(qn('w:fldCharType'), attr)
        else:
            el.set(qn('xml:space'), 'preserve'); el.text = instr
        r._r.append(el)
        if attr == 'separate':
            t = OxmlElement('w:t'); t.text = ' '; r._r.append(t)


# ---------------------------------------------------------------- helpers de texto
def P(text='', bold_parts=(), indent=True, align=None, size=None, spacing=None, after=None, italic=False):
    """Parágrafo; trechos entre ** viram negrito."""
    p = doc.add_paragraph()
    if not indent:
        p.paragraph_format.first_line_indent = Cm(0)
    if align is not None:
        p.alignment = align
    if spacing == 1:
        p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
    if after is not None:
        p.paragraph_format.space_after = Pt(after)
    parts = text.split('**')
    for i, t in enumerate(parts):
        if t:
            r = p.add_run(t)
            r.bold = i % 2 == 1
            r.italic = italic
            if size:
                r.font.size = Pt(size)
    return p


def alinea(letra, text):
    p = P(f'{letra}) {text}', indent=False)
    p.paragraph_format.left_indent = Cm(1.25)
    p.paragraph_format.first_line_indent = Cm(-0.6)
    return p


def H1(t):
    doc.add_heading(t.upper(), level=1)


def H2(t):
    doc.add_heading(t, level=2)


def equacao(expr, n):
    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(0)
    p.paragraph_format.tab_stops.add_tab_stop(Cm(TEXT_W / 2), WD_TAB_ALIGNMENT.CENTER)
    p.paragraph_format.tab_stops.add_tab_stop(Cm(TEXT_W), WD_TAB_ALIGNMENT.RIGHT)
    p.add_run('\t')
    p.add_run(expr).italic = True
    p.add_run(f'\t({n})')


N = {'fig': 0, 'tab': 0}


def figura(arquivo, titulo, fonte, largura=TEXT_W):
    N['fig'] += 1
    doc.add_paragraph(f'Figura {N["fig"]} – {titulo}', style='Legenda ABNT')
    w, h = Image.open(arquivo).size
    largura = min(largura, 19.0 * w / h)   # figuras verticais: no máximo 19 cm de altura
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.first_line_indent = Cm(0)
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
    p.paragraph_format.keep_with_next = True
    p.add_run().add_picture(str(arquivo), width=Cm(largura))
    doc.add_paragraph(f'Fonte: {fonte}', style='Fonte ABNT')
    return N['fig']


def borda(cell_or_tbl_pr, lado, sz):
    el = OxmlElement(f'w:{lado}')
    el.set(qn('w:val'), 'single' if sz else 'nil')
    if sz:
        el.set(qn('w:sz'), str(sz)); el.set(qn('w:space'), '0'); el.set(qn('w:color'), '000000')
    return el


def tabela(titulo, cab, linhas, larg, fonte, nota=None):
    """Tabela no padrão IBGE adotado pela ABNT: sem traços verticais, fios no topo, sob o cabeçalho e no fim."""
    N['tab'] += 1
    doc.add_paragraph(f'Tabela {N["tab"]} – {titulo}', style='Legenda ABNT')
    t = doc.add_table(rows=1 + len(linhas), cols=len(cab))
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    tblPr = t._tbl.tblPr
    b = OxmlElement('w:tblBorders')
    for lado, sz in (('top', 12), ('left', 0), ('bottom', 12), ('right', 0), ('insideH', 0), ('insideV', 0)):
        b.append(borda(None, lado, sz))
    tblPr.append(b)
    for i, row in enumerate([cab] + linhas):
        for j, txt in enumerate(row):
            c = t.cell(i, j)
            c.width = Cm(larg[j])
            par = c.paragraphs[0]
            par.paragraph_format.first_line_indent = Cm(0)
            par.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
            par.paragraph_format.space_before = Pt(2)
            par.paragraph_format.space_after = Pt(2)
            par.alignment = WD_ALIGN_PARAGRAPH.LEFT if j == 0 else WD_ALIGN_PARAGRAPH.CENTER
            par.paragraph_format.keep_with_next = i < len(linhas)   # mantém a tabela inteira na mesma página
            parts = str(txt).split('**')
            for k, s in enumerate(parts):
                if s:
                    r = par.add_run(s)
                    r.font.size = Pt(10)
                    r.bold = (i == 0) or (k % 2 == 1)
            if i == 0:
                tcPr = c._tc.get_or_add_tcPr()
                tb = OxmlElement('w:tcBorders'); tb.append(borda(None, 'bottom', 6)); tcPr.append(tb)
                trPr = t.rows[0]._tr.get_or_add_trPr()
                if trPr.find(qn('w:tblHeader')) is None:
                    trPr.append(OxmlElement('w:tblHeader'))
    for row in t.rows:
        trPr = row._tr.get_or_add_trPr()
        trPr.append(OxmlElement('w:cantSplit'))
    if nota:
        n = doc.add_paragraph(f'Nota: {nota}', style='Fonte ABNT')
        n.alignment = WD_ALIGN_PARAGRAPH.LEFT
        n.paragraph_format.space_after = Pt(0)
    f = doc.add_paragraph(f'Fonte: {fonte}', style='Fonte ABNT')
    f.alignment = WD_ALIGN_PARAGRAPH.LEFT
    return N['tab']


PROPRIA = 'elaboração própria (2026), com dados do Sistema Alerta Rio e do COR-Rio.'

# ================================================================ CAPA
def centro(t, bold=True, before=0, after=0, size=12):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.first_line_indent = Cm(0)
    p.paragraph_format.space_before = Pt(before)
    p.paragraph_format.space_after = Pt(after)
    r = p.add_run(t); r.bold = bold; r.font.size = Pt(size)
    return p

for t in ('UNIVERSIDADE FEDERAL DO RIO DE JANEIRO', 'INSTITUTO DE GEOCIÊNCIAS',
          'PROGRAMA DE PÓS-GRADUAÇÃO EM METEOROLOGIA'):
    centro(t)
centro('HANNA SOARES VIANA', before=96)
centro('CORREÇÃO DA ASSOCIAÇÃO ENTRE PLUVIÔMETROS E POLÍGONOS DE THIESSEN E '
       'VALIDAÇÃO TEMPORAL DOS LIMIARES DE CHUVA PARA ALAGAMENTOS', before=150)
centro('Relatório técnico', bold=False, before=12)
centro('RIO DE JANEIRO', before=230)
centro('2026')

# ================================================================ PRÉ-TEXTUAIS (sem número visível)
sec = doc.add_section(WD_SECTION.NEW_PAGE); page_setup(sec)
centro('RESUMO', after=12)
P('Este relatório documenta um erro identificado em 8 de dezembro de 2026 na associação entre os pluviômetros do '
  'Sistema Alerta Rio e os polígonos de Thiessen usados na dissertação, descreve a sua correção e avalia o efeito '
  'da correção sobre os limiares de chuva para alagamentos. Os identificadores dos 33 polígonos não correspondiam ao '
  'pluviômetro contido em cada um: as ocorrências de cada polígono foram pareadas com a chuva de outro pluviômetro, '
  'situado a uma distância mediana de 20,5 km. A correção reatribuiu a cada polígono o identificador do pluviômetro '
  'que ele contém, sem alterar as geometrias. Em seguida, os limiares foram submetidos a uma validação temporal, com '
  'ajuste no período de 2015 a 2021 e teste no período de 2022 a 2024, nas versões anterior e corrigida. Nas duas '
  'versões, o sistema de limiares com o Índice de Precipitação Antecedente (API) superou, no período de teste, o '
  'limiar baseado apenas na intensidade. A versão corrigida apresentou desempenho superior e menor perda de '
  'desempenho fora do período de ajuste. A otimização do coeficiente de decaimento K não produziu ganho relevante '
  'no período de teste em nenhuma das versões.', indent=False)
P('**Palavras-chave:** limiares de chuva; alagamentos urbanos; polígonos de Thiessen; índice de precipitação '
  'antecedente; validação temporal.', indent=False, after=0).paragraph_format.space_before = Pt(12)

doc.add_page_break()
centro('SUMÁRIO', after=12)
toc = doc.add_paragraph()
toc.paragraph_format.first_line_indent = Cm(0)
field(toc, 'TOC \\o "1-2" \\h \\z \\u')

# ================================================================ TEXTO (com paginação)
sec = doc.add_section(WD_SECTION.NEW_PAGE); page_setup(sec)
hdr = sec.header
hdr.is_linked_to_previous = False
hp = hdr.paragraphs[0]
hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
hp.paragraph_format.first_line_indent = Cm(0)
field(hp, 'PAGE')
for r in hp.runs:
    r.font.size = Pt(10)

# ---------------------------------------------------------------- 1
H1('1 Introdução')
P('Os limiares de chuva apresentados nas seções 4.4 (por pluviômetro) e 4.5 (por sub-bacia) da dissertação dependem '
  'da associação entre cada ocorrência de alagamento registrada pelo Centro de Operações Rio (COR-Rio) e a chuva '
  'medida pelo pluviômetro mais próximo. Essa associação foi feita por polígonos de Thiessen (THIESSEN, 1911): cada '
  'ocorrência recebe o identificador do polígono em que cai, e esse identificador indica de qual pluviômetro a chuva '
  'é lida.')
P('Em 8 de dezembro de 2026 verificou-se que os identificadores gravados nos polígonos não correspondiam aos '
  'pluviômetros contidos neles. Este relatório tem quatro objetivos:')
alinea('a', 'descrever o erro e as evidências que o confirmam;')
alinea('b', 'apresentar o procedimento de correção e a sua verificação;')
alinea('c', 'comparar os resultados das seções 4.4 e 4.5 antes e depois da correção;')
alinea('d', 'avaliar, nas duas versões, a capacidade dos limiares de prever alagamentos em anos não usados no ajuste '
            '(validação temporal).')
P('Nenhum resultado anterior foi apagado. A versão anterior está preservada no repositório (marcação '
  '“antes-correcao-thiessen”) e em cópia de segurança; os resultados corrigidos foram gravados em pastas separadas.')

# ---------------------------------------------------------------- 2
H1('2 Erro na associação entre pluviômetros e polígonos')
H2('2.1 Origem do erro')
P('Os polígonos foram gerados a partir das coordenadas dos 33 pluviômetros com a função de diagramas de Voronoi da '
  'biblioteca GeoPandas. Essa função não garante que os polígonos de saída estejam na mesma ordem dos pontos de '
  'entrada. Como o identificador de cada pluviômetro foi atribuído aos polígonos pela posição na lista, os '
  'identificadores ficaram embaralhados: nenhum dos 33 pluviômetros está dentro do polígono que tem o seu número. '
  'As geometrias estão corretas; apenas a etiqueta de cada polígono estava trocada.')
H2('2.2 Diagnóstico')
nf = figura(FIG / 'Figura_mapa_erro_associacao.png',
            'Pluviômetro cuja chuva foi usada para cada polígono na versão anterior',
            'elaboração própria (2026). Cada seta parte do pluviômetro contido no polígono e aponta para o '
            'pluviômetro cuja chuva foi efetivamente usada.')
P(f'A Figura {nf} mostra, para cada polígono, de qual pluviômetro a chuva foi lida na versão anterior. A distância '
  'entre o pluviômetro contido no polígono e o pluviômetro efetivamente usado variou de 3,7 km a 50,4 km, com '
  'mediana de 20,5 km. Em 15 dos 33 polígonos essa distância superou 20 km. A Tabela 1 lista os dez casos de maior '
  'distância.')
diag = [('27', 'Tijuca', 'Sepetiba', '50,4'), ('1', 'Sepetiba', 'Vidigal', '49,1'),
        ('3', 'Santa Cruz', 'Rocinha', '45,9'), ('22', 'Rocinha', 'Santa Cruz', '45,9'),
        ('2', 'Guaratiba', 'Urca', '45,1'), ('5', 'Av. Brasil/Mendanha', 'Santa Teresa', '36,3'),
        ('26', 'Vidigal', 'Campo Grande', '35,1'), ('29', 'Jardim Botânico', 'Av. Brasil/Mendanha', '35,0'),
        ('4', 'Campo Grande', 'Tijuca', '35,0'), ('6', 'Grota Funda', 'Copacabana', '34,2')]
tabela('Polígonos com maior distância entre o pluviômetro contido e o pluviômetro usado',
       ['Polígono (id antigo)', 'Pluviômetro contido no polígono', 'Chuva usada de', 'Distância (km)'],
       [list(r) for r in diag], [3.2, 5.0, 5.0, 2.8], PROPRIA,
       nota='lista completa dos 33 polígonos no arquivo defesa/diagnostico_numeracao_thiessen.csv.')
nf2 = figura(FIG / 'Figura_correlacao_distancia.png',
             'Correlação da chuva diária entre pares de pluviômetros em função da distância',
             'elaboração própria (2026), com dados do Sistema Alerta Rio.')
P(f'A Figura {nf2} confirma qual numeração é a correta. A chuva de dois pluviômetros próximos tende a ser mais '
  'parecida do que a de dois pluviômetros distantes. Com a numeração dos pontos (painel a), a correlação diminui '
  'com a distância (coeficiente de Spearman de −0,64). Com a numeração dos polígonos antigos (painel b), essa '
  'relação desaparece (−0,10). Logo, as séries de chuva seguem a numeração dos pontos, e a numeração gravada nos '
  'polígonos é que estava errada. Foram usados os 528 pares de pluviômetros e os dias com mais de 1 mm em pelo '
  'menos cinco pluviômetros, entre 2015 e 2024.')

# ---------------------------------------------------------------- 3
H1('3 Correção')
H2('3.1 Procedimento')
P('Cada polígono recebeu o identificador do pluviômetro que está dentro dele, por meio de uma junção espacial '
  'ponto-em-polígono. As geometrias não foram alteradas. O procedimento verifica que cada polígono contém exatamente '
  'um pluviômetro e que os 33 identificadores aparecem uma única vez. O resultado foi gravado em um novo arquivo de '
  'polígonos, acompanhado de uma tabela de correspondência entre o identificador antigo e o correto.')
H2('3.2 Verificação')
P('Para garantir que as diferenças observadas se devem apenas à correção, o processamento foi executado também com '
  'o arquivo de polígonos antigo. Ele reproduziu o arquivo de eventos usado no artigo e na seção 4.4: os mesmos 129 '
  'eventos com alagamento (EA), com as mesmas intensidades e os mesmos valores de API. A única diferença foi um '
  'evento sem alagamento (ESA) adicional em 27/03/2024, último dia da série, um efeito de borda. Portanto, as '
  'diferenças apresentadas a seguir decorrem exclusivamente da correção dos identificadores.')

# ---------------------------------------------------------------- 4
H1('4 Efeito da correção nos resultados')
H2('4.1 Limiares por pluviômetro (seção 4.4)')
tabela('Limiares por pluviômetro antes e depois da correção (EA ≥ 4 ocorrências; K = 0,85)',
       ['Indicador', 'Dissertação', 'Corrigido (13 est.)', 'Corrigido (33 est.)'],
       [['Estação-dias EA / ESA', '129 / 4.291', '113 / 4.308', '258 / 10.496'],
        ['Estações com curva API', '19*', '7', '19'],
        ['POD médio das curvas', '0,51*', '0,58', '0,55'],
        ['FAR médio das curvas', '0,08*', '0,05', '0,04'],
        ['PPV médio das curvas', '0,21*', '0,40', '0,37']],
       [5.4, 3.4, 3.6, 3.6], PROPRIA,
       nota='(*) o ajuste por estação da versão anterior foi feito sobre as 33 estações, e não sobre as 13 do arquivo '
            'de eventos; a comparação adequada é com a última coluna.')
P('Com os identificadores corretos, os eventos com alagamento se concentram em São Cristóvão (44), Laranjeiras (25), '
  'Jardim Botânico (25), Barrinha (22), Ilha do Governador (20), Saúde (18) e Penha (15). A estação Anchieta, usada '
  'como exemplo na Figura 12 da dissertação, cai de 33 para 4 EA: as ocorrências que ela recebia pertenciam ao '
  'polígono de São Cristóvão. Sepetiba, Santa Cruz e Grota Funda passam a ter apenas 1 EA cada e deixam de ter '
  'limiar. Como as 13 estações do artigo foram selecionadas com base na numeração trocada, essa seleção precisa ser '
  'revista.')
P('No ajuste agregado com as 33 estações, o limiar inferior de 1 h passa de 6,2 mm/h para 8,9 mm/h e o superior '
  'permanece em 58 mm/h. A taxa de falso alarme (FAR) agregada cai de cerca de 0,13 para 0,09, e o valor preditivo '
  'positivo (PPV) sobe de cerca de 0,11 para 0,13.')
nf3 = figura(RES / 'figuras_ID_estacao_pt/COMPARACAO_Figura_12_atual_x_corrigido.png',
             'Gráficos intensidade-duração da Figura 12 antes e depois da correção',
             'elaboração própria (2026), com dados do Sistema Alerta Rio e do COR-Rio.', largura=13.0)
P(f'A Figura {nf3} compara a Figura 12 da dissertação (estação 24) com a sua versão corrigida e com a estação 32 '
  '(São Cristóvão). Esta última passa a apresentar o padrão intensidade-duração mais nítido, com 44 EA, e é a '
  'candidata natural para substituir a estação 24 como exemplo.')
H2('4.2 Limiares por sub-bacia (seção 4.5)')
tabela('Limiares por sub-bacia antes e depois da correção (ajuste anual, 2015–2024)',
       ['Indicador', 'Dissertação', 'Corrigido'],
       [['Ocorrências que entram na análise', '3.195', '3.705'],
        ['Sub-bacia-dias / EA ≥ 1 / EA ≥ 4', '16.322 / 1.395 / 235', '16.316 / 1.658 / 268'],
        ['EA ≥ 1: sub-bacias com limiares / com curva', '39 / 37', '41 / 38'],
        ['EA ≥ 1: limiar inferior, POD / FAR / PPV', '0,888 / 0,731 / 0,123', '0,882 / 0,622 / 0,161'],
        ['EA ≥ 1: casos com FAR < 0,60', '17%', '39%'],
        ['EA ≥ 1: melhor sub-bacia (score)', 'Centro 0,404', 'Canal do Mangue 0,461'],
        ['EA ≥ 1: K indiferente', '15%', '14%'],
        ['EA ≥ 4: limiar inferior, POD / FAR / PPV', '0,789 / 0,600 / 0,064', '0,804 / 0,369 / 0,112'],
        ['EA ≥ 4: melhor sub-bacia (score)', 'Canal do Cunha 0,240', 'Botafogo 0,438']],
       [7.0, 4.5, 4.5], PROPRIA)
P('As conclusões qualitativas do capítulo se mantêm: K = 0,85 é o valor mais escolhido quando K influencia o '
  'resultado, o inverno tem poucos EA e o critério EA ≥ 4 reduz a amostra. Os indicadores de desempenho melhoram, '
  'como esperado, porque a chuva passa a ser a do pluviômetro correto.')

# ---------------------------------------------------------------- 5
H1('5 Validação temporal dos limiares')
H2('5.1 Procedimento')
P('Na dissertação, os limiares foram ajustados e avaliados sobre o mesmo período (2015–2024). Os indicadores '
  'obtidos dessa forma medem o desempenho no ajuste, não a capacidade de prever eventos novos. Para estimar essa '
  'capacidade, o período foi dividido em duas partes:')
alinea('a', 'ajuste: de 16/04/2015 a 31/12/2021;')
alinea('b', 'teste: de 01/01/2022 a 27/03/2024.')
P('Os limiares inferior (percentil 5 das intensidades dos EA) e superior (percentil 99 das intensidades dos ESA) e a '
  'curva exponencial I = a·e^(b·API) + c (RAMOS FILHO et al., 2021; GEORGANTA et al., 2022) foram ajustados apenas '
  'com os dados do período de ajuste. Os parâmetros obtidos foram aplicados, sem alteração, aos dias do período de '
  'teste. Foram usadas as mesmas funções de ajuste da dissertação, sem modificação. A Figura 4 resume o método.')
figura(ROOT / 'defesa/figuras_slides/esquema_metodo_limiares.png',
       'Etapas de construção e avaliação dos limiares', 'elaboração própria (2026).')
P('Cada dia de cada unidade (pluviômetro ou sub-bacia) foi classificado em uma das quatro categorias da tabela de '
  'contingência: acerto (TP), alarme falso (FP), alagamento não detectado (FN) e silêncio correto (TN). A partir '
  'delas calcularam-se as métricas usadas na dissertação (WILKS, 2019):')
equacao('POD = TP / (TP + FN)', 1)
equacao('FAR = FP / (FP + TN)', 2)
equacao('PPV = TP / (TP + FP)', 3)
equacao('score = POD × PPV × (1 − FAR)', 4)
P('A métrica da Equação 2 corresponde à taxa de falso alarme (também chamada de probabilidade de detecção falsa), '
  'e não à razão de falso alarme, que é FP / (TP + FP) = 1 − PPV. A dissertação usa o nome “False Alarm Ratio” para '
  'a Equação 2; o cálculo está correto, mas o nome deve ser ajustado.')
P('Foram comparados dois modelos no período de teste: o sistema completo com a curva API e um modelo de referência '
  'que emite alerta sempre que a intensidade supera o limiar inferior, sem considerar o API. Nas sub-bacias, também '
  'foi comparada a escolha de K entre sete valores (0,60 a 0,95) com K fixo em 0,85. As métricas foram calculadas '
  'somando as categorias de todas as unidades.')

H2('5.2 Resultados')
nf5 = figura(FIG / 'Figura_validacao_temporal.png',
             'Score na duração de 1 h no ajuste e no teste, versão da dissertação e versão corrigida', PROPRIA)
tabela('Score no ajuste e no teste, versão da dissertação e versão corrigida',
       ['Análise', 'Versão', 'Ajuste (1 h)', 'Teste (1 h)', 'Só intensidade, teste (1 h)', 'Teste (média 10 durações)'],
       [['Pluviômetros, EA ≥ 4', 'Dissertação (13 est.)', '0,054', '0,018', '0,008', '0,032'],
        ['', 'Corrigida (13 est.)', '0,088', '0,054', '0,010', '0,041'],
        ['', 'Corrigida (33 est.)', '0,066', '0,052', '0,012', '0,050'],
        ['Sub-bacias, EA ≥ 1', 'Dissertação', '0,190', '0,080', '0,031', '0,071'],
        ['', 'Corrigida', '0,296', '0,158', '0,052', '0,137'],
        ['Sub-bacias, EA ≥ 4', 'Dissertação', '0,131', '0,026', '0,017', '0,036'],
        ['', 'Corrigida', '0,253', '0,102', '0,055', '0,096']],
       [3.4, 3.4, 2.0, 2.0, 2.6, 2.6], PROPRIA,
       nota='nas sub-bacias, 36 (dissertação) e 37 (corrigida) unidades com EA ≥ 1 e 11 com EA ≥ 4 tiveram limiar '
            'ajustado no período de ajuste.')
P(f'A Figura {nf5} e a Tabela 4 mostram três resultados. Primeiro, nas duas versões o sistema com a curva API '
  'superou o modelo baseado apenas na intensidade no período de teste: de duas a três vezes na versão da dissertação '
  'e de duas a cinco vezes na versão corrigida. A exceção é a versão da dissertação com EA ≥ 4 nas sub-bacias, em que '
  'a vantagem foi pequena (0,026 contra 0,017). Segundo, a versão corrigida apresentou desempenho superior em todos os '
  'casos, tanto no ajuste quanto no teste. Terceiro, a versão corrigida perdeu menos desempenho fora do período de '
  'ajuste: nos pluviômetros, o score de 1 h caiu para cerca de um terço na versão da dissertação (0,054 para 0,018) '
  'e para cerca de 60% na versão corrigida (0,088 para 0,054). Esse comportamento é compatível com o erro de '
  'associação: limiares ajustados com a chuva de um pluviômetro distante descrevem ruído, que não se repete em anos '
  'novos.')
tabela('Métricas da curva API no período de teste (duração de 1 h)',
       ['Análise', 'Versão', 'POD', 'FAR', 'PPV'],
       [['Pluviômetros, EA ≥ 4', 'Dissertação (13 est.)', '0,417', '0,177', '0,052'],
        ['', 'Corrigida (13 est.)', '0,600', '0,102', '0,100'],
        ['', 'Corrigida (33 est.)', '0,614', '0,114', '0,095'],
        ['Sub-bacias, EA ≥ 1', 'Dissertação', '0,422', '0,159', '0,226'],
        ['', 'Corrigida', '0,493', '0,117', '0,363'],
        ['Sub-bacias, EA ≥ 4', 'Dissertação', '0,310', '0,135', '0,096'],
        ['', 'Corrigida', '0,438', '0,069', '0,250']],
       [4.2, 4.4, 2.4, 2.4, 2.6], PROPRIA)
P('O modelo baseado apenas na intensidade detecta quase todos os alagamentos (POD entre 0,89 e 1,00), mas emite '
  'alerta em 60% a 65% dos dias sem alagamento. A curva API reduz essa taxa para 7% a 12% na versão corrigida, ao '
  'custo de uma detecção menor (Tabela 5).')
tabela('Ganho de score obtido com a otimização de K em relação a K = 0,85 (sub-bacias)',
       ['Versão', 'Critério', 'Ganho no ajuste', 'Ganho no teste', 'Durações em que K otimizado vence no teste'],
       [['Dissertação', 'EA ≥ 1', '+0,008', '+0,003', '9 de 10'],
        ['Corrigida', 'EA ≥ 1', '+0,010', '0,000', '5 de 10'],
        ['Dissertação', 'EA ≥ 4', '+0,010', '+0,002', '6 de 10'],
        ['Corrigida', 'EA ≥ 4', '+0,009', '0,000', '4 de 10']],
       [3.0, 2.2, 3.0, 3.0, 4.8], PROPRIA, nota='ganho médio nas 10 durações.')
P('A Tabela 6 mostra que a escolha de K entre sete valores melhora o score no período de ajuste, mas esse ganho '
  'praticamente desaparece no período de teste. Na versão da dissertação resta uma vantagem pequena e consistente '
  '(+0,003); na versão corrigida, o ganho é nulo. Assim, as diferenças de K ótimo entre sub-bacias relatadas na '
  'dissertação devem ser tratadas como hipótese a ser investigada, e não como característica física estabelecida.')
tabela('Eventos por ano nas sub-bacias (versão corrigida)',
       ['Ano', 'Sub-bacia-dias', 'EA ≥ 1', 'EA ≥ 4'],
       [['2015*', '1.041', '34', '3'], ['2016', '1.676', '84', '15'], ['2017', '1.456', '89', '8'],
        ['2018', '1.808', '167', '22'], ['2019', '2.120', '302', '50'], ['2020', '2.067', '296', '48'],
        ['2021', '1.691', '289', '61'], ['2022', '1.771', '241', '49'], ['2023', '1.695', '85', '4'],
        ['2024*', '991', '71', '8']],
       [3.0, 4.0, 3.0, 3.0], PROPRIA, nota='(*) ano incompleto: a série começa em 16/04/2015 e termina em 27/03/2024.')
P('Um fator limita a interpretação do período de teste. O número de EA cai bruscamente em 2023 e 2024, embora o '
  'número de dias com chuva se mantenha (Tabela 7). Em 2022, o desempenho no teste foi igual ou superior ao do '
  'ajuste (score de 0,259 com EA ≥ 1 e de 0,288 com EA ≥ 4, na versão corrigida); quase toda a queda se concentra '
  'em 2023 e 2024 (Tabela 8). A queda dos registros sugere uma mudança na forma de registro das ocorrências pelo '
  'COR-Rio, mas a causa não foi verificada.')
tabela('Desempenho no período de teste por ano (sub-bacias, versão corrigida, EA ≥ 1, duração de 1 h)',
       ['Ano', 'Modelo', 'POD', 'FAR', 'PPV', 'Score'],
       [['2022', 'Curva API', '0,435', '0,057', '0,632', '0,259'],
        ['', 'Só intensidade', '0,928', '0,586', '0,262', '0,101'],
        ['2023', 'Curva API', '0,611', '0,110', '0,270', '0,147'],
        ['', 'Só intensidade', '0,986', '0,695', '0,087', '0,026'],
        ['2024', 'Curva API', '0,586', '0,242', '0,198', '0,088'],
        ['', 'Só intensidade', '0,845', '0,685', '0,111', '0,030']],
       [2.0, 4.0, 2.4, 2.4, 2.4, 2.4], PROPRIA)

# ---------------------------------------------------------------- 6
H1('6 Considerações finais')
P('O erro de numeração dos polígonos de Thiessen fez com que os limiares das seções 4.4 e 4.5 fossem ajustados com '
  'a chuva de pluviômetros situados, em mediana, a 20,5 km da ocorrência. A correção, verificada pela reprodução '
  'exata dos resultados anteriores com o arquivo antigo, melhora todos os indicadores de desempenho e não altera '
  'as conclusões qualitativas da dissertação.')
P('A validação temporal, ausente na dissertação, mostra que a principal contribuição do trabalho se sustenta fora do '
  'período de ajuste: a curva API supera o limiar baseado apenas na intensidade nas duas versões, com vantagem maior '
  'na versão corrigida. Por outro lado, o ganho atribuído à otimização do coeficiente K não se repete no período de '
  'teste e deve ser apresentado como hipótese.')
P('Recomenda-se:')
alinea('a', 'redefinir o conjunto de estações da análise por pluviômetro com os identificadores corretos e substituir '
            'o exemplo da Figura 12 pela estação 32 (São Cristóvão);')
alinea('b', 'ajustar o nome da métrica FAR para taxa de falso alarme, ou reportar também a razão de falso alarme '
            '(1 − PPV);')
alinea('c', 'investigar a queda dos registros de alagamento do COR-Rio em 2023 e 2024 antes de usar esses anos em '
            'novas validações;')
alinea('d', 'repetir a validação temporal para os limiares sazonais, que não foram avaliados neste relatório.')

# ---------------------------------------------------------------- referências
ref = doc.add_heading('REFERÊNCIAS', level=1)
ref.alignment = WD_ALIGN_PARAGRAPH.CENTER
ref.paragraph_format.page_break_before = True
refs = [
    'GEORGANTA, C. et al. Critical rainfall thresholds as a tool for urban flood identification in Attica Region, '
    'Greece. **Atmosphere**, v. 13, n. 5, p. 698, 2022.',
    'RAMOS FILHO, G. M. et al. An improved rainfall-threshold approach for robust prediction and warning of flood and '
    'flash flood hazards. **Natural Hazards**, v. 105, p. 2409–2429, 2021.',
    'THIESSEN, A. H. Precipitation averages for large areas. **Monthly Weather Review**, v. 39, n. 7, '
    'p. 1082–1084, 1911.',
    'WILKS, D. S. **Statistical methods in the atmospheric sciences**. 4. ed. Amsterdam: Elsevier, 2019.',
]
for r in refs:
    p = P(r, indent=False, align=WD_ALIGN_PARAGRAPH.LEFT, spacing=1, after=12)

core = doc.core_properties
core.title = 'Correção da associação entre pluviômetros e polígonos de Thiessen e validação temporal dos limiares'
core.author = 'Hanna Soares Viana'
core.language = 'pt-BR'
OUT.parent.mkdir(parents=True, exist_ok=True)
doc.save(OUT)
print('ok ->', OUT)
