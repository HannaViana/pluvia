"""
Tabela: Desempenho sazonal dos limiares API (critério EA ≥ 1), com linha anual de referência.

Renderiza a tabela como figura em alta resolução (PNG 600 dpi + PDF vetorial)
para a dissertação, no mesmo estilo de tabela_significado_hidrologico_K.py.
"""

import os

import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
OUTPUT_DIR = os.path.join(ROOT, "results", "charts", "v1_pt")

COLUMNS = [
    "Estação",
    "Sub-\nbacias",
    "Dias\nEA",
    "POD",
    "FAR",
    "PPV",
    "Score",
    "FAR <\n0,60",
    "Limiar\nacima do\nanual",
    "K\nindiferente",
    "Janela\nmédia\n(dias)",
]

ROWS = [
    ["Verão", "34", "655", "0,882", "0,752", "0,177", "0,037", "14%", "77%", "19%", "4,9"],
    ["Outono", "30", "444", "0,845", "0,747", "0,180", "0,030", "20%", "73%", "29%", "4,4"],
    ["Inverno", "11", "72", "0,789", "0,593", "0,230", "0,098", "51%", "75%", "73%", "2,6"],
    ["Primavera", "20", "224", "0,816", "0,696", "0,150", "0,036", "30%", "60%", "50%", "2,6"],
    ["Anual (ref.)", "39", "1.395", "0,888", "0,731", "0,123", "0,023", "17%", "—", "15%", "4,9"],
]

REF_ROW = len(ROWS) - 1  # annual reference row

COL_W = [0.13, 0.075, 0.075, 0.08, 0.08, 0.08, 0.08, 0.08, 0.095, 0.11, 0.085]
COL_W = [w / sum(COL_W) for w in COL_W]

HEADER_BG = "#2f3e4e"
STRIPE_BG = "#f3f5f7"
REF_BG = "#e3e7ec"
LINE = "#2f3e4e"
FONT = 10.5


def main():
    plt.rcParams["font.family"] = "DejaVu Sans"

    header_h = 2.9
    row_h = 1.35
    total_h = header_h + row_h * len(ROWS)

    fig, ax = plt.subplots(figsize=(11.5, total_h * 0.27 + 0.2))
    ax.set_xlim(0, 1)
    ax.set_ylim(total_h, 0)
    ax.axis("off")

    x_edges = [0]
    for w in COL_W:
        x_edges.append(x_edges[-1] + w)
    pad = 0.012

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
        is_ref = i == REF_ROW
        if is_ref:
            ax.add_patch(Rectangle((0, y), 1, row_h, color=REF_BG, lw=0))
        elif i % 2 == 1:
            ax.add_patch(Rectangle((0, y), 1, row_h, color=STRIPE_BG, lw=0))
        for j, txt in enumerate(row):
            x, ha = cell_x(j)
            ax.text(x, y + row_h / 2, txt, ha=ha, va="center", fontsize=FONT,
                    color="#1a1a1a", fontweight="bold" if (j == 0 or is_ref) else "normal")
        if is_ref:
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
    base = os.path.join(OUTPUT_DIR, "tabela_desempenho_sazonal_EA1")
    fig.savefig(base + ".png", dpi=600, bbox_inches="tight", pad_inches=0.05, facecolor="white")
    fig.savefig(base + ".pdf", bbox_inches="tight", pad_inches=0.05, facecolor="white")
    plt.close(fig)
    print(f"Saved: {base}.png / .pdf")


if __name__ == "__main__":
    main()
