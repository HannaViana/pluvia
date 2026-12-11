"""Slide-esquema (16:9) do método dos limiares: dado → limiares → verificação → escolha e validação.
Valores ilustrativos, exceto onde indicado. Saída: figuras_slides/esquema_metodo_limiares.png (arquivo novo)."""
import sys
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle

out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / "figuras_slides" / "esquema_metodo_limiares.png"
if out.exists():
    sys.exit(f"{out} já existe: não sobrescrevo")
out.parent.mkdir(parents=True, exist_ok=True)

NAVY, GREY = "#0B2545", "#5B6670"
RED, ORANGE, YELLOW, BLUE = "#B83227", "#D96C1A", "#E8C547", "#13607C"
EA_C, ESA_C = "#B83227", "#8A96A3"

plt.rcParams.update({"font.family": "Calibri", "font.size": 13})
fig = plt.figure(figsize=(13.33, 7.5), dpi=200)
fig.text(0.03, 0.94, "Como os limiares são construídos e avaliados", fontsize=26, fontweight="bold", color=NAVY)
fig.text(0.03, 0.895, "Para cada área (pluviômetro ou sub-bacia) e cada duração (15 min a 24 h)",
         fontsize=15, color=GREY)

X = [0.03, 0.275, 0.52, 0.765]
W, Y, H = 0.215, 0.10, 0.70
titles = ["1  Dados: um dia por linha", "2  Limiares e curva API", "3  Acertos e erros", "4  Escolha e validação"]
for x, t in zip(X, titles):
    fig.patches.append(FancyBboxPatch((x, Y), W, H, boxstyle="round,pad=0.004,rounding_size=0.012",
                                      transform=fig.transFigure, fc="#F4F6F8", ec="#D5DBE1", lw=1.2, zorder=-1))
    fig.text(x + 0.012, Y + H - 0.045, t, fontsize=16, fontweight="bold", color=NAVY)
for x in X[1:]:
    fig.patches.append(matplotlib.patches.FancyArrow(x - 0.027, Y + H / 2, 0.015, 0, width=0.006, head_width=0.022,
                                                     head_length=0.008, transform=fig.transFigure, color=GREY))

# ---- 1. tabela
ax = fig.add_axes([X[0] + 0.01, Y + 0.16, W - 0.02, H - 0.25]); ax.axis("off")
cols = ["dia", "I 1 h\n(mm/h)", "API\n(mm)", "classe"]
rows = [["12/01", "62", "8", "EA"], ["13/01", "18", "71", "EA"], ["20/01", "19", "4", "ESA"],
        ["02/02", "9", "30", "ESA"], ["15/02", "35", "45", "EA"], ["…", "…", "…", "…"]]
tb = ax.table(cellText=rows, colLabels=cols, loc="upper center", cellLoc="center")
tb.auto_set_font_size(False); tb.set_fontsize(12); tb.scale(1, 2.0)
for (r, c), cell in tb.get_celld().items():
    cell.set_edgecolor("#D5DBE1")
    if r == 0:
        cell.set_facecolor(NAVY); cell.get_text().set_color("white"); cell.get_text().set_fontweight("bold")
    elif c == 3 and rows[r - 1][3] in ("EA", "ESA"):
        cell.get_text().set_color(EA_C if rows[r - 1][3] == "EA" else GREY); cell.get_text().set_fontweight("bold")
fig.text(X[0] + 0.012, Y + 0.115, "• só dias com chuva > 10 mm", fontsize=12.5, color=NAVY)
fig.text(X[0] + 0.012, Y + 0.08, "• EA: ocorrências do COR na área", fontsize=12.5, color=NAVY)
fig.text(X[0] + 0.012, Y + 0.045, "• API = Σ Kⁱ · chuva do dia t − i", fontsize=12.5, color=NAVY)

# ---- 2. limiares
ax = fig.add_axes([X[1] + 0.03, Y + 0.17, W - 0.045, H - 0.26])
SUP, INF, YMAX = 45.0, 10.0, 60
api = np.linspace(0, 80, 300)
curve = np.clip(32 * np.exp(-0.055 * api) + 12, INF, SUP)
ax.fill_between(api, SUP, YMAX, color=RED, alpha=0.85, lw=0)
ax.fill_between(api, curve, SUP, color=ORANGE, alpha=0.75, lw=0)
ax.fill_between(api, INF, curve, color=YELLOW, alpha=0.75, lw=0)
ax.fill_between(api, 0, INF, color=BLUE, alpha=0.75, lw=0)
ax.plot(api, curve, color="black", lw=2.2)
for yv in (SUP, INF):
    ax.axhline(yv, color=NAVY, ls="--", lw=1.3)
ax.text(78, SUP + 1, "superior = P99 dos ESA", ha="right", va="bottom", fontsize=10.5, color="white")
ax.text(78, INF - 1, "inferior = P5 dos EA", ha="right", va="top", fontsize=10.5, color="white")
ax.text(52, 33, "I = a·e^(b·API) + c", fontsize=11.5, fontweight="bold", color="white", ha="center")
ax.set_xlim(0, 80); ax.set_ylim(0, YMAX); ax.set_xticks([]); ax.set_yticks([])
ax.set_xlabel("API (chuva antecedente)", fontsize=12); ax.set_ylabel("intensidade de pico", fontsize=12)
for sp in ("top", "right"):
    ax.spines[sp].set_visible(False)
fig.text(X[1] + 0.012, Y + 0.08, "• fora da faixa: decide a intensidade", fontsize=12.5, color=NAVY)
fig.text(X[1] + 0.012, Y + 0.045, "• dentro da faixa: decide a curva API", fontsize=12.5, color=NAVY)

# ---- 3. matriz de confusão
ax = fig.add_axes([X[2] + 0.02, Y + 0.30, W - 0.04, H - 0.40]); ax.axis("off")
ax.set_xlim(0, 3); ax.set_ylim(0, 3)
ax.text(2.0, 2.85, "alagou?", ha="center", fontsize=12, color=GREY)
ax.text(1.5, 2.5, "sim (EA)", ha="center", fontsize=12.5, fontweight="bold", color=NAVY)
ax.text(2.5, 2.5, "não (ESA)", ha="center", fontsize=12.5, fontweight="bold", color=NAVY)
ax.text(0.5, 1.65, "alerta", ha="center", fontsize=12.5, fontweight="bold", color=NAVY)
ax.text(0.5, 0.65, "sem\nalerta", ha="center", va="center", fontsize=12.5, fontweight="bold", color=NAVY)
for (x0, y0, t, sub, fc) in [(1, 1.2, "TP", "acerto", "#CFE8D5"), (2, 1.2, "FP", "alarme falso", "#F6D6CF"),
                             (1, 0.2, "FN", "perdeu", "#F6D6CF"), (2, 0.2, "TN", "silêncio certo", "#CFE8D5")]:
    ax.add_patch(Rectangle((x0 + 0.03, y0), 0.94, 0.95, fc=fc, ec="white", lw=2))
    ax.text(x0 + 0.5, y0 + 0.6, t, ha="center", fontsize=17, fontweight="bold", color=NAVY)
    ax.text(x0 + 0.5, y0 + 0.22, sub, ha="center", fontsize=11, color=NAVY)
for i, (lab, f) in enumerate([("POD", "TP / (TP + FN)   alagamentos pegos"),
                              ("PPV", "TP / (TP + FP)   alertas corretos"),
                              ("FAR", "FP / (FP + TN)   ESA com alerta")]):
    yy = Y + 0.20 - i * 0.045
    fig.text(X[2] + 0.012, yy, lab, fontsize=13, fontweight="bold", color=NAVY)
    fig.text(X[2] + 0.048, yy, f, fontsize=11, color=NAVY)

# ---- 4. escolha e validação
x4 = X[3] + 0.012
fig.text(x4, Y + 0.56, "Busca em grade", fontsize=13.5, fontweight="bold", color=NAVY)
fig.text(x4, Y + 0.525, "K × janela × a × b × c", fontsize=12, color=NAVY)
fig.text(x4, Y + 0.49, "fica a combinação com maior", fontsize=12, color=NAVY)
fig.text(X[3] + W / 2, Y + 0.435, "POD × PPV × (1 − FAR)", fontsize=15, fontweight="bold",
         color=RED, ha="center")
fig.text(x4, Y + 0.355, "Validação temporal", fontsize=13.5, fontweight="bold", color=NAVY)
ax = fig.add_axes([X[3] + 0.012, Y + 0.24, W - 0.024, 0.09]); ax.axis("off")
ax.set_xlim(2015.29, 2024.24); ax.set_ylim(0, 1)
ax.add_patch(Rectangle((2015.29, 0.45), 2022 - 2015.29, 0.45, fc=NAVY))
ax.add_patch(Rectangle((2022, 0.45), 2024.24 - 2022, 0.45, fc=ORANGE))
ax.text((2015.29 + 2022) / 2, 0.675, "calibração", color="white", ha="center", va="center", fontsize=11.5,
        fontweight="bold")
ax.text((2022 + 2024.24) / 2, 0.675, "teste", color="white", ha="center", va="center", fontsize=11.5,
        fontweight="bold")
for yr in (2015, 2022, 2024):
    ax.text(max(yr, 2015.29) if yr != 2024 else 2024.24, 0.2, str(yr), ha="center" if yr == 2022 else
            ("left" if yr == 2015 else "right"), fontsize=10.5, color=GREY)
fig.text(x4, Y + 0.20, "• ajusta só com 2015–2021", fontsize=12, color=NAVY)
fig.text(x4, Y + 0.165, "• aplica, sem mexer, em 2022–2024", fontsize=12, color=NAVY)
fig.text(x4, Y + 0.13, "• compara com o modelo só", fontsize=12, color=NAVY)
fig.text(x4 + 0.01, Y + 0.10, "de intensidade (sem API)", fontsize=12, color=NAVY)

fig.text(0.03, 0.035, "Valores do quadro 1 e da curva são ilustrativos.", fontsize=11, color=GREY)
fig.savefig(out)
print("saved", out)
