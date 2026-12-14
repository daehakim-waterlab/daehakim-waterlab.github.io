"""Why AMOC weakening cools some parts of Europe below pre-industrial levels and not others.
(a) Cooling per unit of additional AMOC weakening reported by Alastrue de Asenjo & Schaumann
(2026, doi:10.1038/s41586-026-11361-2): 0.23 C per 10% for the European land mean in
MPI-ESM1.2-LR, and roughly 1-4 C for 50% across models.
(b) The bookkeeping behind "net-cooling AMOC weakening" (their equation 6), drawn with
ILLUSTRATIVE numbers that are not taken from the paper. Figure by Daeha Kim.
"""
import matplotlib.pyplot as plt
import numpy as np

INK, INK2, GRID, SURF = "#0b0b0b", "#52514e", "#e4e3df", "#fcfcfb"
BLUE, RED, GREY = "#1f6fb2", "#c4412b", "#8a8883"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10.5, "axes.edgecolor": INK2,
                     "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2,
                     "figure.facecolor": SURF, "axes.facecolor": SURF})
fig, (a, b) = plt.subplots(1, 2, figsize=(11.2, 4.9), dpi=170)

# (a) cooling sensitivity
x = np.linspace(0, 80, 100)
a.fill_between(x, -x / 50 * 1.0, -x / 50 * 4.0, color=GREY, alpha=0.22, lw=0)
a.plot(x, -0.023 * x, color=RED, lw=2.4)
a.text(30, -0.1, "MPI-ESM1.2-LR (this study): 0.23 °C per 10%", ha="left", va="bottom",
       fontsize=9, color=RED)
a.text(2, -5.6, "Grey: range across models,\nabout 1–4 °C for a 50% weakening", ha="left", va="center",
       fontsize=9, color=INK2)
a.plot([50, 50], [-1, -4], color=INK, lw=1.2)
for yy in (-1, -4):
    a.plot([48.8, 51.2], [yy, yy], color=INK, lw=1.2)
a.set_xlim(0, 82)
a.set_ylim(-6.6, 0.4)
a.set_xlabel("Additional AMOC weakening (%)")
a.set_ylabel("Change in European mean land temperature (°C)")
a.set_title("(a) Cooling caused by extra weakening", loc="left", fontsize=11, color=INK)

# (b) illustrative bookkeeping
p0, xs = 25, np.linspace(0, 100, 200)
cases = [("Atlantic coast", 1.5, 0.06, BLUE), ("Continental interior", 2.2, 0.02, RED)]
for lab, warm, sens, col in cases:
    y = warm - sens * (xs - p0)
    b.plot(xs, y, color=col, lw=2.2)
    b.plot(p0, warm, "o", color=col, ms=7, zorder=5)
    cross = p0 + warm / sens
    if cross <= 100:
        b.plot(cross, 0, "s", color=col, ms=7, zorder=5)
        b.annotate(f"net cooling\nat {cross:.0f}%", (cross, 0), (cross + 4, 0.9), fontsize=8.8, color=col,
                   arrowprops=dict(arrowstyle="-", color=col, lw=0.8))
b.text(42, 2.0, "Continental interior", ha="left", va="bottom", fontsize=9, color=RED)
b.text(p0 + 6, 1.55, "Atlantic coast", ha="left", va="bottom", fontsize=9, color=BLUE)
b.text(95, -0.25, "never below 1850–1899,\neven at 100%", ha="right", va="top", fontsize=8.6, color=RED)
b.axhline(0, color=INK, lw=1)
b.text(1, 0.06, "1850–1899 level", fontsize=8.4, color=INK2, va="bottom")
b.axvline(p0, color=GREY, lw=0.9, ls="--")
b.text(p0 + 1, 3.05, "weakening the model\nalready projects", fontsize=8.4, color=INK2, va="top")
b.text(2, -2.55, "Illustrative numbers, not from the paper", fontsize=8.4, color=INK2, style="italic")
b.set_xlim(0, 101)
b.set_ylim(-2.7, 3.1)
b.set_xlabel("AMOC weakening by 2091–2100 (% of 1850–1899)")
b.set_ylabel("End-of-century temperature vs 1850–1899 (°C)")
b.set_title("(b) Warming minus AMOC cooling", loc="left", fontsize=11, color=INK)

for ax in (a, b):
    ax.grid(color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
fig.suptitle("A weaker AMOC cools Europe, but global warming pushes the other way", x=0.012, ha="left",
             fontsize=13, color=INK, fontweight="bold")
fig.tight_layout(rect=(0, 0, 1, 0.95))
fig.savefig("assets/img/blog/2026-12-15-amoc-net-cooling-logic.png", facecolor=SURF)
