"""Figure 2 - Methodology flowchart (Materiais e Métodos)."""
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

OUT = Path(__file__).resolve().parents[3] / "artigo" / "figures" / "Figure_02_methodology_flowchart.png"

C_DATA = "#dbe9f6"
C_PROC = "#e8f1e1"
C_THR = "#fdebd0"
C_STAT = "#ece0f3"
EDGE = "#34495e"

fig, ax = plt.subplots(figsize=(11, 13))
ax.set_xlim(0, 100)
ax.set_ylim(0, 134)
ax.axis("off")


def box(cx, cy, w, h, text, color, bold=False, fs=9):
    ax.add_patch(FancyBboxPatch((cx - w / 2, cy - h / 2), w, h,
                                boxstyle="round,pad=0.3,rounding_size=1.2",
                                fc=color, ec=EDGE, lw=1.2))
    ax.text(cx, cy, text, ha="center", va="center", fontsize=fs,
            fontweight="bold" if bold else "normal", linespacing=1.3)


def arrow(p1, p2, **kw):
    ax.add_patch(FancyArrowPatch(p1, p2, arrowstyle="-|>", mutation_scale=14,
                                 lw=1.3, color=EDGE, shrinkA=0, shrinkB=0, **kw))


def header(y, text):
    ax.text(2, y, text, fontsize=10, fontweight="bold", color=EDGE, va="center")
    ax.plot([2, 79], [y - 1.6, y - 1.6], color=EDGE, lw=0.6, alpha=0.5)


# --- 1. Dados -------------------------------------------------------------
header(126, "1. Dados")
box(25, 117, 40, 8, "Chuva – Alerta Rio (Geo-Rio)\n33 pluviômetros, 15 min\n(13 estações na análise por API)", C_DATA)
box(75, 117, 40, 8, "Ocorrências – COR Rio\n87.620 registros (2015–2024)\nTipos I, II e III", C_DATA)

# --- 2. Pré-processamento -------------------------------------------------
header(108, "2. Pré-processamento")
box(25, 99, 40, 8, "Eventos de chuva\nintervalo seco ≥ 6 h\nD (duração) e I (intensidade máx. 1 h)", C_PROC)
box(75, 99, 40, 8, "Depuração das ocorrências\nduplicatas e sem coordenadas removidas\nduração e classificação por tipo", C_PROC)
box(50, 87, 50, 8, "Polígonos de Thiessen\nassociação espacial (ocorrência → pluviômetro)\ne temporal (início dentro do evento)", C_PROC)
arrow((25, 113), (25, 103))
arrow((75, 113), (75, 103))
arrow((25, 95), (40, 91))
arrow((75, 95), (60, 91))

# --- 3. Classificação -----------------------------------------------------
header(79, "3. Classificação e agregação")
box(25, 69, 40, 9, "Por estação (13 estações)\nestação-dia ≥ 10 mm\nEA: ≥ 4 ocorrências | ESA: demais\nintensidade de pico em 10 durações", C_THR)
box(75, 69, 40, 9, "Por sub-bacia (55 sub-bacias)\nprecipitação ponderada pela área\nEA: ≥ 1 registro | ESA: demais\nintensidade de pico em 10 durações", C_THR)
arrow((43, 83), (28, 73.5))
arrow((57, 83), (72, 73.5))
box(50, 56, 50, 7, "Índice de Precipitação Antecedente\nAPI_n(t) = Σ Kⁱ · P(t − i), n = 1 a 10 dias", C_THR)
arrow((25, 64.5), (40, 59.5))
arrow((75, 64.5), (60, 59.5))

# --- 4. Limiares ----------------------------------------------------------
header(48, "4. Derivação dos limiares")
box(50, 40, 56, 8, "Limiares de três zonas\nsuperior: P99 das intensidades ESA | inferior: P5 das intensidades EA\ncurva intermediária I = a·e^(b·API) + c", C_THR)
arrow((50, 52.5), (50, 44))
box(50, 28, 56, 8, "Busca em grade\nK ∈ {0,60 … 0,95} × janelas de 1 a 10 dias × (a, b, c)\nmáx. score = POD × PPV × (1 − FAR)", C_THR)
arrow((50, 36), (50, 32))
box(22, 15, 36, 8, "Limiares anuais\npor estação e por sub-bacia", C_THR)
box(62, 15, 40, 8, "Limiares sazonais\nDJF, MAM, JJA, SON\n(mín. 3 EA e 3 ESA)", C_THR)
arrow((42, 24), (26, 19))
arrow((58, 24), (60, 19))

# --- 5. Estatística (ramo lateral) ---------------------------------------
box(90, 40, 17, 28,
    "Controles\ntopográficos e\nde drenagem\n\nTipo II × Tipo III\nMann-Whitney\ndelta de Cliff\nregressão logística\nSpearman", C_STAT, fs=8)
arrow((75, 86), (90, 54), connectionstyle="arc3,rad=-0.15")

# --- Verificação ----------------------------------------------------------
box(50, 3.5, 80, 5, "Avaliação: POD, FAR, PPV e score — anual × sazonal", C_PROC, bold=True)
arrow((22, 11), (35, 6.5))
arrow((62, 11), (62, 6.5))

# legenda
for i, (c, t) in enumerate([(C_DATA, "Dados"), (C_PROC, "Processamento"),
                            (C_THR, "Limiares"), (C_STAT, "Estatística")]):
    x = 2 + i * 14 + 0
    ax.add_patch(FancyBboxPatch((x, 131.2), 2.2, 1.6, boxstyle="round,pad=0.1", fc=c, ec=EDGE, lw=0.8))
    ax.text(x + 3, 132, t, fontsize=7.5, va="center")

fig.tight_layout()
fig.savefig(OUT, dpi=300, bbox_inches="tight", facecolor="white")
print(OUT)
