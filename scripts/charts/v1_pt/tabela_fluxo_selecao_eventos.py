"""
Tabela: Etapas de seleção das ocorrências e dos sub-bacia-dias.

Renderiza a tabela como figura em alta resolução (PNG 600 dpi + PDF vetorial)
para a dissertação, no mesmo estilo de tabela_significado_hidrologico_K.py.
Linhas iniciadas por "…" são subetapas (recuadas); as demais ficam em negrito.
"""

import os

import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
OUTPUT_DIR = os.path.join(ROOT, "results", "charts", "v1_pt")

COLUMNS = ["Etapa", "N"]

ROWS = [
    ("Banco bruto COR-Rio", "87.620"),
    ("Bolsão d'água, alagamento, enchente e combinados", "4.683"),
    ("… com coordenadas válidas", "4.350"),
    ("… dentro de sub-bacias com cobertura pluviométrica", "4.329"),
    ("… em sub-bacia-dias com chuva ≥ 10 mm (incluídas)", "3.195"),
    ("… em sub-bacia-dias com chuva < 10 mm ou sem dado (não incluídas)", "1.134"),
    ("Sub-bacia-dias com chuva ≥ 10 mm", "16.322"),
    ("… EA pelo critério ≥ 1 ocorrência", "1.395"),
    ("… EA pelo critério ≥ 4 ocorrências", "235"),
]

GROUP_BREAK = 6  # thicker rule before this row (start of sub-bacia-dias block)

COL_W = [0.84, 0.16]
INDENT = 0.035

HEADER_BG = "#2f3e4e"
STRIPE_BG = "#f3f5f7"
LINE = "#2f3e4e"
FONT = 10.5


def main():
    plt.rcParams["font.family"] = "DejaVu Sans"

    header_h = 1.4
    row_h = 1.25
    total_h = header_h + row_h * len(ROWS)

    fig, ax = plt.subplots(figsize=(8.0, total_h * 0.27 + 0.2))
    ax.set_xlim(0, 1)
    ax.set_ylim(total_h, 0)
    ax.axis("off")

    x_split = COL_W[0]
    pad = 0.015

    # Header
    ax.add_patch(Rectangle((0, 0), 1, header_h, color=HEADER_BG, lw=0))
    ax.text(pad, header_h / 2, COLUMNS[0], ha="left", va="center",
            color="white", fontsize=FONT, fontweight="bold")
    ax.text(1 - pad, header_h / 2, COLUMNS[1], ha="right", va="center",
            color="white", fontsize=FONT, fontweight="bold")

    # Body
    y = header_h
    for i, (label, n) in enumerate(ROWS):
        sub = label.startswith("…")
        if i % 2 == 1:
            ax.add_patch(Rectangle((0, y), 1, row_h, color=STRIPE_BG, lw=0))
        weight = "normal" if sub else "bold"
        x = pad + (INDENT if sub else 0)
        ax.text(x, y + row_h / 2, label, ha="left", va="center",
                fontsize=FONT, color="#1a1a1a", fontweight=weight)
        ax.text(1 - pad, y + row_h / 2, n, ha="right", va="center",
                fontsize=FONT, color="#1a1a1a", fontweight=weight)
        if i == GROUP_BREAK:
            ax.plot([0, 1], [y, y], color=LINE, lw=1.0)
        elif i > 0:
            ax.plot([0, 1], [y, y], color="#d0d5db", lw=0.6)
        y += row_h

    # Booktabs-style rules
    ax.plot([0, 1], [0, 0], color=LINE, lw=1.6)
    ax.plot([0, 1], [header_h, header_h], color=LINE, lw=1.0)
    ax.plot([0, 1], [total_h, total_h], color=LINE, lw=1.6)

    fig.subplots_adjust(left=0.01, right=0.99, top=0.99, bottom=0.01)

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    base = os.path.join(OUTPUT_DIR, "tabela_fluxo_selecao_eventos")
    fig.savefig(base + ".png", dpi=600, bbox_inches="tight", pad_inches=0.05, facecolor="white")
    fig.savefig(base + ".pdf", bbox_inches="tight", pad_inches=0.05, facecolor="white")
    plt.close(fig)
    print(f"Saved: {base}.png / .pdf")


if __name__ == "__main__":
    main()
