"""
Tradução para português de figuras matplotlib já montadas.

Só textos são alterados (títulos, rótulos, legendas, anotações e rótulos de
ticks); dados, escalas, cores e posições ficam intactos. O título geral
(suptitle) é removido, como nas figuras do artigo. Números passam ao padrão
brasileiro (4.868 / 2,61), inclusive nos ticks numéricos.
"""

import io
import re

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.legend import Legend
from matplotlib.text import Text
from matplotlib.ticker import ScalarFormatter
from PIL import Image

TITULOS_GERAIS = (
    # Artigo
    'Distribution of Urban Flood Event Types',
    'Temporal Patterns of Urban Flood Events',
    'Duration Distribution for',
    'Hourly Distribution of Urban Flood Events',
    'Spatial Coverage: Distance to Nearest Rain Gauge Station',
    'Rainfall Peak Intensity vs Duration Thresholds',
    # Capítulo de sub-bacia
    'Peak Rainfall Intensity vs API',
    'Seasonal API Rainfall Thresholds',
    'I-D Thresholds by Season',
    'API Alert Zones by Season',
)

EXATOS = {
    # Tipos de ocorrência
    'Flood Type I': 'Tipo I',
    'Flood Type II': 'Tipo II',
    'Flood Type III': 'Tipo III',
    "Type I (Lâmina d'água, 0–15 cm)": "Tipo I (Lâmina d'água, 0–15 cm)",
    "Type II (Bolsão d'água, 15–30 cm)": "Tipo II (Bolsão d'água, 15–30 cm)",
    "Type III (Alagamento, 30–50 cm)": "Tipo III (Alagamento, 30–50 cm)",
    # Eixos
    'Number of Events': 'Número de eventos',
    'Average Number of Events': 'Número médio de eventos',
    'Mean monthly events': 'Média mensal de eventos',
    'Total events': 'Total de eventos',
    'Month': 'Mês',
    'Season': 'Estação do ano',
    'Frequency': 'Frequência',
    'Duration (hours)': 'Duração (horas)',
    'Duration': 'Duração',
    'Cumulative Percentage (%)': 'Percentual acumulado (%)',
    'Distance to Nearest Station (km)': 'Distância à estação mais próxima (km)',
    'Hour of Day': 'Hora do dia',
    'Maximum rainfall intensity (mm h$^{-1}$)': 'Intensidade máxima de chuva (mm h$^{-1}$)',
    'Intensity (mm h$^{-1}$)': 'Intensidade (mm h$^{-1}$)',
    'Value': 'Valor',
    'Lower threshold (mm h⁻¹)': 'Limiar inferior (mm h⁻¹)',
    '% of time-steps': '% das durações',
    # Títulos de painel
    'Monthly Distribution': 'Distribuição mensal',
    'Seasonal Distribution': 'Distribuição sazonal',
    'Duration Distribution': 'Distribuição da duração',
    'Cumulative Distribution': 'Distribuição acumulada',
    'Distribution': 'Distribuição',
    'Monthly distribution by flood severity type': 'Distribuição mensal por tipo de severidade',
    'Seasonal totals by flood severity type': 'Totais sazonais por tipo de severidade',
    '(a) Without tolerance levels': '(a) Sem níveis de tolerância',
    '(b) With tolerance levels': '(b) Com níveis de tolerância',
    '(a) Performance metrics by season': '(a) Métricas de desempenho por estação',
    '(b) Lower threshold by season and duration': '(b) Limiar inferior por estação e duração',
    '(c) Optimal K distribution by season': '(c) Distribuição do K ótimo por estação',
    # Legendas
    'Mean': 'Média',
    '95% CI': 'IC 95%',
    'Upper threshold': 'Limiar superior',
    'Lower threshold': 'Limiar inferior',
    'Upper tol.': 'Tol. superior',
    'Lower tol.': 'Tol. inferior',
    'Red alert': 'Alerta vermelho',
    'Orange alert': 'Alerta laranja',
    'Yellow alert': 'Alerta amarelo',
    'Blue alert': 'Alerta azul',
    'Annual mean': 'Média anual',
    'Dashed = annual ref.': 'Tracejado = ref. anual',
    'Optimal K': 'K ótimo',
    # Avisos em painéis vazios
    'No data': 'Sem dados',
    'Insufficient data': 'Dados insuficientes',
    # Meses
    'Jan': 'Jan', 'Feb': 'Fev', 'Mar': 'Mar', 'Apr': 'Abr', 'May': 'Mai', 'Jun': 'Jun',
    'Jul': 'Jul', 'Aug': 'Ago', 'Sep': 'Set', 'Oct': 'Out', 'Nov': 'Nov', 'Dec': 'Dez',
    # Estações (as siglas DJF/MAM/JJA/SON valem também em português)
    'Summer': 'Verão', 'Autumn': 'Outono', 'Winter': 'Inverno', 'Spring': 'Primavera',
    'Summer\n(DJF)': 'Verão\n(DJF)', 'Autumn\n(MAM)': 'Outono\n(MAM)',
    'Winter\n(JJA)': 'Inverno\n(JJA)', 'Spring\n(SON)': 'Primavera\n(SON)',
    'Summer (DJF)': 'Verão (DJF)', 'Autumn (MAM)': 'Outono (MAM)',
    'Winter (JJA)': 'Inverno (JJA)', 'Spring (SON)': 'Primavera (SON)',
}

# Aplicadas em ordem (por linha) a textos que não estão em EXATOS
SUBSTITUICOES = [
    (r'^All data:', 'Todos os dados:'),
    (r'\bMean \+ 1σ:', 'Média + 1σ:'),
    (r'\bMean:', 'Média:'),
    (r'\bMedian:', 'Mediana:'),
    (r'\b90th percentile:', 'Percentil 90:'),
    (r'\b90th pct:', 'Percentil 90:'),
    (r'\bPeak:', 'Pico:'),
    (r'% within ', '% até '),
    (r'^Summer \(', 'Verão ('),
    (r'^Autumn \(', 'Outono ('),
    (r'^Winter \(', 'Inverno ('),
    (r'^Spring \(', 'Primavera ('),
    (r'^Occurrence \(EA,', 'Com alagamento (EA,'),
    (r'^Non-occurrence \(ESA,', 'Sem alagamento (ESA,'),
    (r'^\(no threshold\)$', '(sem limiar)'),
    (r'^1 hour\b', '1 hora'),
    (r'^(\d+) hours\b', r'\1 horas'),
    (r'× 1d\b', '× 1 dia'),
    (r'× (\d+)d\b', r'× \1 dias'),
    (r'^days=', 'dias='),
    (r'(\d\.\d+)h\b', r'\1 h'),     # durações: 2.61h -> 2,61 h
    (r'\(< 12h\)', '(< 12 h)'),
]

# Números no padrão inglês (4,868 / 2.61 / 4,217.5) -> padrão brasileiro
NUMERO_EN = re.compile(r'\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+\.\d+')


def _numero_pt(match):
    return match.group(0).translate(str.maketrans({',': '.', '.': ','}))


def _numeros_pt(texto):
    """Converte números; dentro de mathtext ($...$) usa {,} para não gerar espaço."""
    partes = texto.split('$')
    for i, parte in enumerate(partes):
        if i % 2:
            partes[i] = re.sub(r'(\d)\.(\d)', r'\1{,}\2', parte)
        else:
            partes[i] = NUMERO_EN.sub(_numero_pt, parte)
    return '$'.join(partes)


def traduzir_texto(texto):
    if not texto or texto.startswith('$'):
        return texto
    if texto in EXATOS:
        return EXATOS[texto]
    for padrao, novo in SUBSTITUICOES:
        texto = re.sub(padrao, novo, texto, flags=re.MULTILINE)
    return _numeros_pt(texto)


class FormatadorVirgula(ScalarFormatter):
    """ScalarFormatter com vírgula decimal."""

    def __call__(self, x, pos=None):
        rotulo = super().__call__(x, pos)
        return rotulo.replace('.', '{,}') if rotulo.startswith('$') else rotulo.replace('.', ',')


def traduzir_figura(fig):
    """Traduz todos os textos de uma figura já montada, sem tocar nos dados."""
    fig.canvas.draw()  # materializa rótulos de ticks categóricos

    for ax in fig.axes:
        for eixo in (ax.xaxis, ax.yaxis):
            formatador = eixo.get_major_formatter()
            if type(formatador) is ScalarFormatter:
                eixo.set_major_formatter(FormatadorVirgula(
                    useOffset=formatador.get_useOffset(),
                    useMathText=formatador.get_useMathText()))
                continue
            # Rótulos textuais (meses, estações, tipos): só traduções exatas,
            # então rótulos de duração (15min, 1h...) ficam intactos.
            rotulos = eixo.get_ticklabels()
            if not rotulos:
                continue
            antigos = [t.get_text() for t in rotulos]
            novos = [EXATOS.get(t, t) for t in antigos]
            if novos != antigos:
                ref = rotulos[0]
                eixo.set_ticks(eixo.get_majorticklocs(), novos,
                               fontsize=ref.get_fontsize(), rotation=ref.get_rotation())

    for texto in fig.findobj(Text):
        conteudo = texto.get_text()
        if conteudo.startswith(TITULOS_GERAIS):
            texto.set_text('')
        else:
            texto.set_text(traduzir_texto(conteudo))
    return fig


# ---------------------------------------------------------------------------
# Validação
# ---------------------------------------------------------------------------

def renderizar(fig, dpi, ocultar_textos=False):
    if ocultar_textos:
        for artista in fig.findobj(lambda a: isinstance(a, (Text, Legend))):
            artista.set_visible(False)
    buffer = io.BytesIO()
    fig.savefig(buffer, dpi=dpi, bbox_inches='tight', format='png')
    plt.close(fig)
    buffer.seek(0)
    return np.asarray(Image.open(buffer).convert('RGB'))


def comparar(a, b):
    if a.shape != b.shape:
        return f'TAMANHO DIFERENTE {a.shape[:2]} x {b.shape[:2]}'
    n = int((a != b).any(axis=2).sum())
    return 'IDÊNTICA' if n == 0 else f'{n} pixels diferentes ({100 * n / a[..., 0].size:.3f}%)'


def validar(figuras, dir_referencia):
    """figuras: lista de (construtor, arquivo de referência, nome de saída, dpi)."""
    print(f'{"Figura":<44} {"EN vs referência":<18} {"EN vs PT sem texto"}')
    for construir, ref, saida, dpi in figuras:
        en = renderizar(construir(), dpi)
        referencia = np.asarray(Image.open(f'{dir_referencia}/{ref}').convert('RGB'))
        en_mascara = renderizar(construir(), dpi, ocultar_textos=True)
        pt_mascara = renderizar(traduzir_figura(construir()), dpi, ocultar_textos=True)
        print(f'{saida:<44} {comparar(en, referencia):<18} {comparar(en_mascara, pt_mascara)}')


def gerar(figuras, dir_saida):
    import os
    os.makedirs(dir_saida, exist_ok=True)
    for construir, _, saida, dpi in figuras:
        fig = traduzir_figura(construir())
        textos = sorted({t.get_text() for t in fig.findobj(Text)
                         if t.get_text().strip() and t.get_visible()})
        fig.savefig(os.path.join(dir_saida, saida), dpi=dpi, bbox_inches='tight')
        plt.close(fig)
        print(f'{saida}\n  textos: {textos}\n')
