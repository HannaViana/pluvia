"""
Tabela X: Significado hidrológico dos valores de K testados.

Renderiza a tabela como figura em alta resolução (PNG 600 dpi + PDF vetorial)
para a dissertação. Linha de K = 0,85 (valor de referência) destacada.
"""

import os
import textwrap

import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
OUTPUT_DIR = os.path.join(ROOT, "results", "charts", "v1_pt")

COLUMNS = [
    "K",
    "Peso de 1 dia\nantes (K¹)",
    "Peso de 5 dias\nantes (K⁵)",
    "Peso de 10 dias\nantes (K¹⁰)",
    "Meia-vida\nda memória",
    "Interpretação",
]

ROWS = [
    ["0,60", "0,60", "0,08", "0,006", "1,4 dia", "Memória muito curta: só a chuva de 1 a 2 dias antes importa"],
    ["0,70", "0,70", "0,17", "0,03", "1,9 dia", "Memória curta"],
    ["0,75", "0,75", "0,24", "0,06", "2,4 dias", "Memória curta a intermediária"],
    ["0,80", "0,80", "0,33", "0,11", "3,1 dias", "Memória intermediária"],
    ["0,85", "0,85", "0,44", "0,20", "4,3 dias", "Valor de referência (RAMOS FILHO et al., 2021)"],
    ["0,90", "0,90", "0,59", "0,35", "6,6 dias", "Memória longa"],
    ["0,95", "0,95", "0,77", "0,60", "13,5 dias", "Memória muito longa: o API se aproxima da chuva acumulada na janela"],
]

HIGHLIGHT_ROW = 4  # K = 0,85

# Relative column widths (sum = 1)
COL_W = [0.07, 0.13, 0.13, 0.13, 0.12, 0.42]
WRAP_CHARS = 56  # wrap width for the interpretation column

HEADER_BG = "#2f3e4e"
STRIPE_BG = "#f3f5f7"
HIGHLIGHT_BG = "#fde9c4"
LINE = "#2f3e4e"
FONT = 10.5


def main():
    plt.rcParams["font.family"] = "DejaVu Sans"

    wrapped = [textwrap.fill(r[-1], WRAP_CHARS) for r in ROWS]
    n_lines = [w.count("\n") + 1 for w in wrapped]

    header_h = 2.0
    row_h = [0.75 + 0.8 * n for n in n_lines]
    total_h = header_h + sum(row_h)

    fig_w = 11.0
    fig, ax = plt.subplots(figsize=(fig_w, total_h * 0.27 + 0.2))
    ax.set_xlim(0, 1)
    ax.set_ylim(total_h, 0)
    ax.axis("off")

    x_edges = [0]
    for w in COL_W:
        x_edges.append(x_edges[-1] + w)
    pad = 0.012

    # Header
    ax.add_patch(Rectangle((0, 0), 1, header_h, color=HEADER_BG, lw=0))
    for j, col in enumerate(COLUMNS):
        left = j == len(COLUMNS) - 1
        x = x_edges[j] + pad if left else (x_edges[j] + x_edges[j + 1]) / 2
        ax.text(x, header_h / 2, col, ha="left" if left else "center", va="center",
                color="white", fontsize=FONT, fontweight="bold", linespacing=1.25)

    # Body
    y = header_h
    for i, (row, h) in enumerate(zip(ROWS, row_h)):
        if i == HIGHLIGHT_ROW:
            bg = HIGHLIGHT_BG
        elif i % 2 == 1:
            bg = STRIPE_BG
        else:
            bg = None
        if bg:
            ax.add_patch(Rectangle((0, y), 1, h, color=bg, lw=0))
        bold = i == HIGHLIGHT_ROW
        cells = row[:-1] + [wrapped[i]]
        for j, txt in enumerate(cells):
            left = j == len(cells) - 1
            x = x_edges[j] + pad if left else (x_edges[j] + x_edges[j + 1]) / 2
            ax.text(x, y + h / 2, txt, ha="left" if left else "center", va="center",
                    fontsize=FONT, color="#1a1a1a", linespacing=1.3,
                    fontweight="bold" if (bold or j == 0) else "normal")
        y += h
        if i < len(ROWS) - 1:
            ax.plot([0, 1], [y, y], color="#d0d5db", lw=0.6)

    # Booktabs-style rules
    ax.plot([0, 1], [0, 0], color=LINE, lw=1.6)
    ax.plot([0, 1], [header_h, header_h], color=LINE, lw=1.0)
    ax.plot([0, 1], [total_h, total_h], color=LINE, lw=1.6)

    fig.subplots_adjust(left=0.01, right=0.99, top=0.99, bottom=0.01)

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    base = os.path.join(OUTPUT_DIR, "tabela_significado_hidrologico_K")
    fig.savefig(base + ".png", dpi=600, bbox_inches="tight", pad_inches=0.05, facecolor="white")
    fig.savefig(base + ".pdf", bbox_inches="tight", pad_inches=0.05, facecolor="white")
    plt.close(fig)
    print(f"Saved: {base}.png / .pdf")


if __name__ == "__main__":
    main()
