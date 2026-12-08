"""
Tabela: Comparação dos critérios de evento de alagamento (EA ≥ 1 vs EA ≥ 4).

Renderiza a tabela como figura em alta resolução (PNG 600 dpi + PDF vetorial)
para a dissertação, no mesmo estilo de tabela_significado_hidrologico_K.py.
"""

import os

import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
OUTPUT_DIR = os.path.join(ROOT, "results", "charts", "v1_pt")

COLUMNS = [
    "Critério",
    "Dias EA",
    "Sub-bacias\ncom limiares",
    "Sub-bacias com\ncurva API",
    "POD\n(limiar inferior)",
    "FAR\n(limiar inferior)",
    "Sub-bacias com\najuste no inverno",
]

ROWS = [
    ["EA ≥ 1", "1.395", "39", "37", "0,888", "0,731", "11"],
    ["EA ≥ 4", "235", "15", "11", "0,789", "0,600", "0"],
]

COL_W = [0.11, 0.10, 0.14, 0.15, 0.15, 0.15, 0.20]

HEADER_BG = "#2f3e4e"
STRIPE_BG = "#f3f5f7"
LINE = "#2f3e4e"
FONT = 10.5


def main():
    plt.rcParams["font.family"] = "DejaVu Sans"

    header_h = 2.2
    row_h = 1.35
    total_h = header_h + row_h * len(ROWS)

    fig, ax = plt.subplots(figsize=(11.0, total_h * 0.27 + 0.2))
    ax.set_xlim(0, 1)
    ax.set_ylim(total_h, 0)
    ax.axis("off")

    x_edges = [0]
    for w in COL_W:
        x_edges.append(x_edges[-1] + w)
    pad = 0.015

    def cell_x(j):
        return (x_edges[j] + pad, "left") if j == 0 else ((x_edges[j] + x_edges[j + 1]) / 2, "center")

    # Header
    ax.add_patch(Rectangle((0, 0), 1, header_h, color=HEADER_BG, lw=0))
    for j, col in enumerate(COLUMNS):
        x, ha = cell_x(j)
        ax.text(x, header_h / 2, col, ha=ha, va="center", color="white",
                fontsize=FONT, fontweight="bold", linespacing=1.2)

    # Body
    y = header_h
    for i, row in enumerate(ROWS):
        if i % 2 == 1:
            ax.add_patch(Rectangle((0, y), 1, row_h, color=STRIPE_BG, lw=0))
        for j, txt in enumerate(row):
            x, ha = cell_x(j)
            ax.text(x, y + row_h / 2, txt, ha=ha, va="center", fontsize=FONT,
                    color="#1a1a1a", fontweight="bold" if j == 0 else "normal")
        if i > 0:
            ax.plot([0, 1], [y, y], color="#d0d5db", lw=0.6)
        y += row_h

    # Booktabs-style rules
    ax.plot([0, 1], [0, 0], color=LINE, lw=1.6)
    ax.plot([0, 1], [header_h, header_h], color=LINE, lw=1.0)
    ax.plot([0, 1], [total_h, total_h], color=LINE, lw=1.6)

    fig.subplots_adjust(left=0.01, right=0.99, top=0.99, bottom=0.01)

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    base = os.path.join(OUTPUT_DIR, "tabela_comparacao_criterios_EA")
    fig.savefig(base + ".png", dpi=600, bbox_inches="tight", pad_inches=0.05, facecolor="white")
    fig.savefig(base + ".pdf", bbox_inches="tight", pad_inches=0.05, facecolor="white")
    plt.close(fig)
    print(f"Saved: {base}.png / .pdf")


if __name__ == "__main__":
    main()
