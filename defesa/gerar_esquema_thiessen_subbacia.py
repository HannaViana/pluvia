"""Esquema didático (geometria fictícia): chuva da sub-bacia como média ponderada
pelas áreas de interseção com os polígonos de Thiessen."""
import sys
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import shapely
from shapely.geometry import MultiPoint, Polygon, box

out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / "figuras_slides" / "esquema_thiessen_subbacia.png"
out.parent.mkdir(parents=True, exist_ok=True)

frame = box(0, 0, 10, 7)
gauges = {"P1": (2.0, 5.2), "P2": (5.4, 5.9), "P3": (8.4, 4.6), "P4": (3.3, 1.6), "P5": (7.3, 1.4)}
pts = MultiPoint(list(gauges.values()))
# ordered=True mantém a ordem das células igual à ordem dos pontos
cells = shapely.voronoi_polygons(pts, extend_to=frame, ordered=True)
cells = {k: c.intersection(frame) for k, c in zip(gauges, cells.geoms)}
basin = Polygon([(2.6, 3.0), (3.6, 4.6), (5.2, 5.2), (6.9, 4.9), (7.9, 3.7), (7.4, 2.3),
                 (5.9, 1.9), (4.4, 2.2), (3.1, 2.1)]).buffer(0.35, join_style=1)

COL = {"P1": "#8DA9C4", "P2": "#E8C547", "P3": "#D96C1A", "P4": "#2E7D4F", "P5": "#B83227"}
inter = {k: c.intersection(basin) for k, c in cells.items()}
w = {k: g.area / basin.area for k, g in inter.items() if g.area > 0}

plt.rcParams.update({"font.family": "Calibri", "font.size": 15})
fig, axes = plt.subplots(1, 2, figsize=(11.5, 4.6), dpi=200)
for ax, step in zip(axes, (1, 2)):
    for k, c in cells.items():
        x, y = c.exterior.xy
        if step == 1:
            ax.fill(x, y, color=COL[k], alpha=0.30, lw=0)
        ax.plot(x, y, color="#5B6670", lw=1.2)
    if step == 2:
        for k, g in inter.items():
            for part in getattr(g, "geoms", [g]):
                if part.area > 0:
                    x, y = part.exterior.xy
                    ax.fill(x, y, color=COL[k], alpha=0.85, lw=0)
            if k in w:
                c = g.representative_point()
                ax.text(c.x, c.y, f"{w[k]*100:.0f}%", ha="center", va="center", fontsize=15,
                        fontweight="bold", color="white" if k in ("P3", "P4", "P5") else "#0B2545")
    bx, by = basin.exterior.xy
    ax.plot(bx, by, color="#0B2545", lw=3 if step == 2 else 2.4, ls="-" if step == 2 else "--")
    for k, (gx, gy) in gauges.items():
        ax.plot(gx, gy, marker="^", ms=13, mfc="white" if step == 2 else "#B83227", mec="#0B2545", mew=1.8, zorder=5)
        ax.text(gx + 0.22, gy + 0.22, k, fontsize=13, fontweight="bold", zorder=6,
                bbox=dict(boxstyle="round,pad=0.12", fc="white", ec="none", alpha=0.85))
    ax.set_xlim(0, 10); ax.set_ylim(0, 7); ax.set_aspect("equal"); ax.axis("off")
axes[0].set_title("1. Um polígono de Thiessen por pluviômetro", fontsize=15, color="#0B2545", fontweight="bold")
axes[1].set_title("2. Interseção com a sub-bacia = peso", fontsize=15, color="#0B2545", fontweight="bold")
axes[0].text(5.0, 3.6, "sub-bacia", ha="center", fontsize=14, color="#0B2545", style="italic")
fig.tight_layout()
fig.savefig(out)
print("saved", out, {k: round(v, 3) for k, v in w.items()})
