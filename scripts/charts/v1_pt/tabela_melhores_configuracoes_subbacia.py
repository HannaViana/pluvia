"""
Tabela: Melhor configuração (duração, janela, K) por sub-bacia, ordenada por Score.

Renderiza a tabela como figura em alta resolução (PNG 600 dpi + PDF vetorial)
para a dissertação, no mesmo estilo de tabela_significado_hidrologico_K.py.
"""

import os

import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
OUTPUT_DIR = os.path.join(ROOT, "results", "charts", "v1_pt")

COLUMNS = ["Sub-bacia", "Duração", "Janela\n(dias)", "K", "POD", "FAR", "PPV", "Score", "EA", "ESA"]

ROWS = [
    ["Micro bacia do Centro", "2 h", "10", "0,95", "0,675", "0,162", "0,714", "0,404", "128", "220"],
    ["Rios Acari/Pavuna/Meriti", "15 min", "10", "0,95", "0,568", "0,176", "0,701", "0,328", "135", "192"],
    ["Canal do Mangue", "6 h", "10", "0,90", "0,600", "0,181", "0,627", "0,308", "117", "236"],
    ["Canal do Cunha", "1 h", "10", "0,80", "0,585", "0,189", "0,637", "0,303", "126", "226"],
    ["Arroio Fundo/Rio Grande", "6 h", "10", "0,95", "0,615", "0,143", "0,563", "0,297", "66", "226"],
    ["Restinga da Barra", "24 h", "1", "0,85", "0,670", "0,269", "0,580", "0,284", "97", "175"],
    ["Lagoa Rodrigo de Freitas", "24 h", "1", "0,85", "0,565", "0,247", "0,500", "0,213", "108", "247"],
    ["Botafogo", "6 h", "7", "0,85", "0,421", "0,091", "0,533", "0,204", "59", "238"],
    ["Copacabana", "3 h", "6", "0,85", "0,625", "0,128", "0,361", "0,197", "50", "422"],
    ["Rio das Pedras", "8 h", "7", "0,85", "0,559", "0,137", "0,352", "0,170", "34", "265"],
    ["Rio Irajá/Canal da Penha", "1 h", "1", "0,75", "0,571", "0,105", "0,320", "0,164", "28", "324"],
    ["Rio da Cachoeira", "24 h", "8", "0,70", "0,558", "0,184", "0,353", "0,161", "44", "250"],
]

NOTE = ("POD, FAR e PPV do sistema completo (limiares com tolerância + curva API). "
        "FAR = FP/(FP + VN).")

SCORE_COL = 7  # bold column (ranking criterion)

COL_W = [0.25, 0.085, 0.075, 0.065, 0.075, 0.075, 0.075, 0.08, 0.06, 0.06]
COL_W = [w / sum(COL_W) for w in COL_W]

HEADER_BG = "#2f3e4e"
STRIPE_BG = "#f3f5f7"
LINE = "#2f3e4e"
FONT = 10.5


def main():
    plt.rcParams["font.family"] = "DejaVu Sans"

    header_h = 2.0
    row_h = 1.25
    note_h = 1.3
    total_h = header_h + row_h * len(ROWS) + note_h

    fig, ax = plt.subplots(figsize=(11.0, total_h * 0.27 + 0.2))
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
        if i % 2 == 1:
            ax.add_patch(Rectangle((0, y), 1, row_h, color=STRIPE_BG, lw=0))
        for j, txt in enumerate(row):
            x, ha = cell_x(j)
            ax.text(x, y + row_h / 2, txt, ha=ha, va="center", fontsize=FONT,
                    color="#1a1a1a", fontweight="bold" if j == SCORE_COL else "normal")
        if i > 0:
            ax.plot([0, 1], [y, y], color="#d0d5db", lw=0.6)
        y += row_h

    # Booktabs-style rules
    ax.plot([0, 1], [0, 0], color=LINE, lw=1.6)
    ax.plot([0, 1], [header_h, header_h], color=LINE, lw=1.0)
    ax.plot([0, 1], [y, y], color=LINE, lw=1.6)

    # Note
    ax.text(pad, y + note_h * 0.55, NOTE, ha="left", va="center",
            fontsize=FONT - 1.5, style="italic", color="#333333")

    fig.subplots_adjust(left=0.01, right=0.99, top=0.99, bottom=0.01)

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    base = os.path.join(OUTPUT_DIR, "tabela_melhores_configuracoes_subbacia")
    fig.savefig(base + ".png", dpi=600, bbox_inches="tight", pad_inches=0.05, facecolor="white")
    fig.savefig(base + ".pdf", bbox_inches="tight", pad_inches=0.05, facecolor="white")
    plt.close(fig)
    print(f"Saved: {base}.png / .pdf")


if __name__ == "__main__":
    main()
