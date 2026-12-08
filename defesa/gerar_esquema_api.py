"""Gera o esquema didático (valores fictícios) das zonas de alerta API para a defesa."""
import sys
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / "figuras_slides" / "esquema_curva_API.png"
out.parent.mkdir(parents=True, exist_ok=True)

SUP, INF = 45.0, 10.0
api = np.linspace(0, 80, 400)
curve = np.clip(32 * np.exp(-0.055 * api) + 12, INF, SUP)
YMAX = 60

plt.rcParams.update({"font.family": "Calibri", "font.size": 15})
fig, ax = plt.subplots(figsize=(7.4, 5.4), dpi=200)
ax.fill_between(api, SUP, YMAX, color="#B83227", alpha=0.85, lw=0)
ax.fill_between(api, curve, SUP, color="#D96C1A", alpha=0.75, lw=0)
ax.fill_between(api, INF, curve, color="#E8C547", alpha=0.75, lw=0)
ax.fill_between(api, 0, INF, color="#13607C", alpha=0.75, lw=0)
ax.axhline(SUP, color="#0B2545", ls="--", lw=1.6)
ax.axhline(INF, color="#0B2545", ls="--", lw=1.6)
ax.plot(api, curve, color="black", lw=2.6)

for x, y, t, c in [(40, 52.5, "Vermelho", "white"), (62, 30, "Laranja", "white"),
                   (15, 15.5, "Amarelo", "#3A2E00"), (40, 5, "Azul", "white")]:
    ax.text(x, y, t, ha="center", va="center", fontsize=17, fontweight="bold", color=c)
ax.text(79, SUP + 1.2, "limiar superior (P99 ESA)", ha="right", va="bottom", fontsize=12, color="white")
ax.text(79, INF - 1.2, "limiar inferior (P5 EA)", ha="right", va="top", fontsize=12, color="white")
ax.annotate("curva API", xy=(14, 32 * np.exp(-0.055 * 14) + 12), xytext=(22, 40),
            fontsize=13, fontweight="bold", arrowprops=dict(arrowstyle="->", lw=1.5))

Y0 = 25
for x, lab in [(6, "A"), (48, "B")]:
    ax.plot(x, Y0, "o", ms=15, mfc="white", mec="black", mew=2.2, zorder=5)
    ax.text(x, Y0, lab, ha="center", va="center", fontsize=12, fontweight="bold", zorder=6)
ax.annotate("", xy=(44.5, Y0), xytext=(9.5, Y0), arrowprops=dict(arrowstyle="->", lw=1.4, ls=":"))
ax.text(27, Y0 + 1.6, "mesma intensidade", ha="center", fontsize=12)

ax.set_xlim(0, 80)
ax.set_ylim(0, YMAX)
ax.set_xlabel("API: chuva antecedente (mm)")
ax.set_ylabel("Intensidade de pico (mm/h)")
ax.set_xticks([])
ax.set_yticks([])
ax.set_title("Uma duração · esquema ilustrativo", fontsize=14, color="#5B6670")
for sp in ("top", "right"):
    ax.spines[sp].set_visible(False)
fig.tight_layout()
fig.savefig(out)
print("saved", out)
