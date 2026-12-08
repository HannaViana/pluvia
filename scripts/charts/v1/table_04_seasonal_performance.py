"""
Table 4: Seasonal Performance Summary of API Thresholds
Renders the markdown table from the dissertation (Tabela 4) as a
publication-quality image, styled consistently with the other charts.
"""

import os
import sys

import matplotlib.pyplot as plt

sys.path.insert(0, os.path.dirname(__file__))
from config import COLORS, DPI, FONT_SIZES, OUTPUT_DIR, setup_plot_style

ROWS = [
    ["Verão (DJF)", "350", "0,880", "0,748", "0,137", "0,030", "17%"],
    ["Outono (MAM)", "300", "0,863", "0,763", "0,146", "0,030", "20%"],
    ["Inverno (JJA)", "130", "0,812", "0,658", "0,122", "0,034", "43%"],
    ["Primavera (SON)", "220", "0,822", "0,745", "0,099", "0,021", "18%"],
    ["Anual (ref.)", "390", "0,895", "0,757", "—", "—", "14%"],
]

COLUMNS = ["Estação", "n ajustados", "POD", "FAR", "PPV", "Score", "FAR < 0,60"]

SEASON_ROW_COLORS = [
    COLORS["seasons"]["Summer"],
    COLORS["seasons"]["Autumn"],
    COLORS["seasons"]["Winter"],
    COLORS["seasons"]["Spring"],
    "#d9d9d9",  # Annual reference row (neutral grey)
]


def hex_to_rgba(hex_color, alpha):
    hex_color = hex_color.lstrip("#")
    r, g, b = (int(hex_color[i:i + 2], 16) / 255 for i in (0, 2, 4))
    return (r, g, b, alpha)


def main():
    setup_plot_style()

    n_rows = len(ROWS) + 1  # + header
    n_cols = len(COLUMNS)

    fig, ax = plt.subplots(figsize=(10, 0.6 * n_rows + 0.8))
    ax.axis("off")
    ax.set_title(
        "Desempenho Médio dos Limiares API por Estação\n"
        "Rio de Janeiro, 2015-2024 (média sobre sub-bacias e durações)",
        fontsize=FONT_SIZES["title"],
        fontweight="bold",
        pad=20,
    )

    table = ax.table(
        cellText=ROWS,
        colLabels=COLUMNS,
        cellLoc="center",
        loc="center",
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

    # Body styling: tinted season rows, bold annual-reference row
    for row_idx, row_color in enumerate(SEASON_ROW_COLORS, start=1):
        is_annual = row_idx == n_rows - 1
        tint = hex_to_rgba(row_color, 0.55 if is_annual else 0.18)
        for col in range(n_cols):
            cell = table[row_idx, col]
            cell.set_facecolor(tint)
            cell.set_edgecolor("white")
            if is_annual:
                cell.set_text_props(fontweight="bold")
            if col == 0:
                # Small color swatch indicator for the season name column
                cell.set_text_props(ha="left")

    # Thicker top border to set the annual row apart as a reference line
    for col in range(n_cols):
        table[n_rows - 1, col].set_linewidth(1.8)

    fig.tight_layout()

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    out_path = os.path.join(OUTPUT_DIR, "table_04_seasonal_performance.png")
    fig.savefig(out_path, dpi=DPI, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(f"Saved: {out_path}")


if __name__ == "__main__":
    main()
