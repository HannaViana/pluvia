"""Figura 1 - Fluxograma da metodologia (Capítulo 3, dissertação).

Gera PNG (600 dpi), PDF e SVG (vetoriais) em artigo/figuras_pt/.
"""
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

OUT_DIR = Path(__file__).resolve().parents[3] / "artigo" / "figuras_pt"
OUT_DIR.mkdir(parents=True, exist_ok=True)
NAME = "Figura_fluxograma_metodologia"

plt.rcParams["font.family"] = "DejaVu Sans"

C_DATA = "#dbe9f6"
C_PROC = "#e3efd9"
C_THR = "#fde8c8"
C_STAT = "#e9dcf2"
C_EVAL = "#d5ece9"
EDGE = "#2c3e50"
TXT = "#1b2631"

fig, ax = plt.subplots(figsize=(12, 15.5))
ax.set_xlim(0, 100)
ax.set_ylim(0, 155)
ax.axis("off")

L, R, C, S = 24.5, 60.5, 42.5, 90    # centros das colunas
WL, WC, WS = 34, 52, 19              # larguras


def box(cx, cy, w, h, title, body="", color=C_PROC, fs=8.6, tfs=9.4):
    ax.add_patch(FancyBboxPatch((cx - w / 2, cy - h / 2), w, h,
                                boxstyle="round,pad=0.25,rounding_size=1.0",
                                fc=color, ec=EDGE, lw=1.1, zorder=2))
    upi = 155 / (0.77 * 15.5)                 # unidades de dados por polegada (vertical)
    tlh = tfs * 1.3 / 72 * upi                # altura de linha do título
    blh = fs * 1.4 / 72 * upi                 # altura de linha do corpo
    nt = len(title.split("\n"))
    nb = len(body.split("\n")) if body else 0
    gap = 0.5 if body else 0
    total = tlh * nt + gap + blh * nb
    top = cy + total / 2
    ax.text(cx, top, title, ha="center", va="top", fontsize=tfs, fontweight="bold",
            color=TXT, linespacing=1.3, zorder=3)
    if body:
        ax.text(cx, top - tlh * nt - gap, body, ha="center", va="top", fontsize=fs,
                color=TXT, linespacing=1.4, zorder=3)


def arrow(p1, p2, rad=0.0):
    ax.add_patch(FancyArrowPatch(p1, p2, arrowstyle="-|>", mutation_scale=13,
                                 lw=1.2, color=EDGE, shrinkA=0, shrinkB=0,
                                 connectionstyle=f"arc3,rad={rad}", zorder=1))


def header(y0, y1, text):
    """Rótulo de etapa na margem esquerda (vertical), sem cruzar as setas."""
    ax.plot([4.4, 4.4], [y0, y1], color=EDGE, lw=1.6, alpha=0.6, solid_capstyle="round")
    ax.text(2.4, (y0 + y1) / 2, text, fontsize=10, fontweight="bold", color=EDGE,
            va="center", ha="center", rotation=90)


# ---------------------------------------------------------------- legenda
for x, c, t in [(2, C_DATA, "Dados"), (14, C_PROC, "Processamento"),
                (32, C_THR, "Limiares"), (46, C_STAT, "Análises descritivas e estatísticas"),
                (81, C_EVAL, "Avaliação")]:
    ax.add_patch(FancyBboxPatch((x, 151.3), 2.4, 1.7, boxstyle="round,pad=0.1",
                                fc=c, ec=EDGE, lw=0.8))
    ax.text(x + 3.3, 152.15, t, fontsize=8.2, va="center", color=TXT)

# ---------------------------------------------------------------- 1. Dados
header(131, 143, "1. Dados")
box(L, 137, WL, 11, "Chuva – Sistema Alerta Rio",
    "33 pluviômetros, registros a cada 15 min\n10/04/2015 a 26/03/2024", C_DATA)
box(R, 137, WL, 11, "Ocorrências – COR-Rio",
    "87.620 registros operacionais\ngeorreferenciados (2015–2024)", C_DATA)

# ---------------------------------------------------------------- 2. Pré-processamento
header(95, 125, "2. Pré-processamento")
box(L, 117.5, WL, 14, "Eventos de chuva",
    "intervalo seco mínimo de 6 h\nD = duração (h)\nI = intensidade máxima em 1 h (mm/h)", C_PROC)
box(R, 117.5, WL, 14, "Depuração e classificação",
    "duplicatas e registros sem coordenadas removidos\n"
    "banco descritivo: 4.868 (Tipos I, II e III)\n"
    "subconjunto restrito: 4.346 (Tipos II e III)", C_PROC, fs=8.2)
arrow((L, 131.5), (L, 124.5))
arrow((R, 131.5), (R, 124.5))

box(C, 101, WC, 11, "Polígonos de Thiessen (33 estações)",
    "associação espacial: ocorrência → pluviômetro\n"
    "associação temporal: início da ocorrência dentro do evento", C_PROC)
arrow((L, 110.5), (C - 9, 106.5))
arrow((R, 110.5), (C + 9, 106.5))

# ---------------------------------------------------------------- 3. Classificação
header(57, 88, "3. Classificação e agregação")
box(L, 79, WL, 16, "Por estação (13 estações)",
    "estação-dia com chuva ≥ 10 mm\nEA: ≥ 4 ocorrências no dia | ESA: demais\n"
    "intensidade de pico em 10 durações\n(15 min a 24 h)", C_THR)
box(R, 79, WL, 16, "Por sub-bacia (51 sub-bacias)",
    "pesos por área (Thiessen × sub-bacia; 148 pares)\n"
    "sub-bacia-dia com média ponderada ≥ 10 mm\n"
    "EA ≥ 1 e EA ≥ 4 ocorrências | ESA: demais\n"
    "intensidade de pico em 10 durações", C_THR, fs=8.2)
arrow((C - 9, 95.5), (L, 87))
arrow((C + 9, 95.5), (R, 87))

box(C, 62, WC, 9, "Índice de Precipitação Antecedente (API)",
    "API_n(t) = Σ Kⁱ · P(t − i),   n = 1 a 10 dias", C_THR)
arrow((L, 71), (C - 9, 66.5))
arrow((R, 71), (C + 9, 66.5))

# ---------------------------------------------------------------- 4. Limiares
header(1, 50.5, "4. Limiares e avaliação")
box(C, 45, WC + 6, 10.5, "Limiares de três zonas",
    "superior: P99 das intensidades ESA | inferior: P5 das intensidades EA\n"
    "zona intermediária: curva I = a · e^(b · API) + c", C_THR)
arrow((C, 57.5), (C, 50.25))

box(C, 30.5, WC + 6, 13.5, "Busca em grade",
    "estação: K = 0,85 | sub-bacia: K ∈ {0,60; 0,70; …; 0,95}\n"
    "janelas de 1 a 10 dias × parâmetros (a, b, c)\n"
    "máx. score = POD × PPV × (1 − FAR); empates: K mais próximo de 0,85", C_THR)
arrow((C, 39.75), (C, 37.25))

box(L, 15.5, WL, 9, "Limiares anuais", "por estação e por sub-bacia", C_THR)
box(R, 15.5, WL, 11, "Limiares sazonais (sub-bacia)",
    "DJF, MAM, JJA, SON\nmín. 10 dias, com ≥ 3 EA e ≥ 3 ESA", C_THR)
arrow((C - 9, 23.75), (L, 20))
arrow((C + 9, 23.75), (R, 21))

box(C + 2, 4, 76, 6, "Avaliação: POD, FAR, PPV e score — anual × sazonal; K otimizado × K = 0,85",
    color=C_EVAL, tfs=9.2)
arrow((L, 11), (C - 14, 7))
arrow((R, 10), (C + 14, 7))

# ---------------------------------------------------------------- ramo lateral
box(S, 113, WS, 27, "Caracterização\nespaço-temporal",
    "(4.868 registros)\n\nduração por tipo\nmédia mensal (IC 95%)\ntotais sazonais\n"
    "distribuição horária\ndensidade de kernel\ndistância ao pluviômetro", C_STAT, fs=8.1)
arrow((R + WL / 2, 117.5), (S - WS / 2, 117.5))

box(S, 66, WS, 31, "Controles\ntopográficos e\nde drenagem",
    "3.918 Tipo II × 428 Tipo III\n\nelevação, declividade,\ndistância à drenagem\n\n"
    "Mann-Whitney U\ndelta de Cliff\nregressão logística\nSpearman (33 polígonos)", C_STAT, fs=8.1)
arrow((C + WC / 2, 101), (S - 2, 81.5), rad=-0.3)

fig.savefig(OUT_DIR / f"{NAME}.png", dpi=600, bbox_inches="tight", facecolor="white")
fig.savefig(OUT_DIR / f"{NAME}.pdf", bbox_inches="tight", facecolor="white")
fig.savefig(OUT_DIR / f"{NAME}.svg", bbox_inches="tight", facecolor="white")
print(OUT_DIR / f"{NAME}.png")
