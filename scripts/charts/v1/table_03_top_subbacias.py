"""
Table 3: Top-Performing Sub-basins After K Optimization
Renders the markdown table from the dissertation (Tabela 3) as a
publication-quality image, styled consistently with the other charts.
"""

import os
import sys

import matplotlib.pyplot as plt
from matplotlib import cm, colors as mcolors

sys.path.insert(0, os.path.dirname(__file__))
from config import DPI, FONT_SIZES, OUTPUT_DIR, setup_plot_style

ROWS = [
    ["Micro bacia do Centro", "6h", "10", "0,80", "0,657", "0,170", "0,613", "0,334"],
    ["Sub bacia do Canal do Mangue", "24h", "2", "0,60", "0,583", "0,174", "0,515", "0,248"],
    ["Sub bacia dos Rios Acari/Pavuna/Meriti", "1h", "5", "0,85", "0,528", "0,174", "0,541", "0,236"],
    ["Restinga da Barra", "24h", "1", "0,70", "0,522", "0,199", "0,514", "0,215"],
    ["Sub bacia da Lagoa Rodrigo de Freitas", "24h", "1", "0,60", "0,573", "0,201", "0,425", "0,195"],
    ["Sub bacia do Arroio Fundo/Rio Grande", "8h", "4", "0,75", "0,518", "0,123", "0,419", "0,190"],
    ["Sub bacia do Canal do Cunha", "10h", "10", "0,85", "0,506", "0,195", "0,464", "0,189"],
    ["Micro bacia de Copacabana", "3h", "3", "0,85", "0,574", "0,118", "0,330", "0,167"],
    ["Sub bacia de Botafogo", "12h", "10", "0,95", "0,559", "0,154", "0,349", "0,165"],
    ["Micro bacia da Urca", "30min", "1", "0,80", "0,375", "0,013", "0,375", "0,139"],
    ["Sub bacia do Rio Carioca", "30min", "1", "0,60", "0,294", "0,025", "0,476", "0,137"],
]

COLUMNS = ["Sub-bacia", "Duração", "Dias API", "K ótimo", "POD", "FAR", "PPV", "Score"]
SCORE_COL = COLUMNS.index("Score")


def main():
    setup_plot_style()

    n_rows = len(ROWS) + 1  # + header
    n_cols = len(COLUMNS)

    scores = [float(r[SCORE_COL].replace(",", ".")) for r in ROWS]
    norm = mcolors.Normalize(vmin=min(scores), vmax=max(scores))
    cmap = plt.get_cmap("Blues")

    fig, ax = plt.subplots(figsize=(13, 0.55 * n_rows + 0.9))
    ax.axis("off")
    ax.set_title(
        "Sub-bacias com Melhor Desempenho Após Otimização de K\n"
        "Rio de Janeiro, 2015-2024 (ordenadas por score)",
        fontsize=FONT_SIZES["title"],
        fontweight="bold",
        pad=20,
    )

    # Widen the first (name) column relative to the others
    col_widths = [0.30] + [0.70 / (n_cols - 1)] * (n_cols - 1)

    table = ax.table(
        cellText=ROWS,
        colLabels=COLUMNS,
        cellLoc="center",
        loc="center",
        colWidths=col_widths,
    )

    table.auto_set_font_size(False)
    table.set_fontsize(FONT_SIZES["axis_label"])
    table.scale(1, 2.2)

    # Header styling
    for col in range(n_cols):
        cell = table[0, col]
        cell.set_facecolor("#333333")
        cell.set_text_props(color="white", fontweight="bold")
        cell.set_edgecolor("white")

    # Body styling: subtle zebra banding, left-aligned names, Score column
    # shaded with a blue gradient so the ranking is visible at a glance.
    for row_idx, (row, score) in enumerate(zip(ROWS, scores), start=1):
        band_color = "#f2f2f2" if row_idx % 2 == 0 else "white"
        is_top = row_idx == 1
        for col in range(n_cols):
            cell = table[row_idx, col]
            cell.set_edgecolor("#dddddd")
            if col == SCORE_COL:
                rgba = cmap(0.25 + 0.65 * norm(score))
                cell.set_facecolor(rgba)
                cell.set_text_props(
                    fontweight="bold",
                    color="white" if norm(score) > 0.55 else "black",
                )
            else:
                cell.set_facecolor(band_color)
                if is_top:
                    cell.set_text_props(fontweight="bold")
            if col == 0:
                cell.set_text_props(ha="left")
                cell.PAD = 0.02

    fig.tight_layout()

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    out_path = os.path.join(OUTPUT_DIR, "table_03_top_subbacias.png")
    fig.savefig(out_path, dpi=DPI, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(f"Saved: {out_path}")


if __name__ == "__main__":
    main()
