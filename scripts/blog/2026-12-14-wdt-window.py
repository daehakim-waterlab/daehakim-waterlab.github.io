"""How a wet-dry transition (WDT) before a wildfire is identified, after He et al. (2026):
an illustrative, synthetic 90-day SPEI series before a fire, not data from the paper.
Figure by Daeha Kim.
"""
import numpy as np
import matplotlib.pyplot as plt

INK, INK2, GRID, SURF = "#0b0b0b", "#52514e", "#e4e3df", "#fcfcfb"
BLUE, RED, GREY = "#1f6fb2", "#c4412b", "#8a8883"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10.5, "axes.edgecolor": INK2,
                     "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2,
                     "figure.facecolor": SURF, "axes.facecolor": SURF})
rng = np.random.default_rng(3)
d = np.arange(-90, 1)
knots = [(-90, 0.3), (-84, 0.9), (-60, 1.1), (-50, 0.8), (-44, 0.2), (-38, -0.6), (-30, -1.0), (0, -1.25)]
base = np.interp(d, [k[0] for k in knots], [k[1] for k in knots])
e = np.zeros_like(base)
for i in range(1, len(e)):
    e[i] = 0.8 * e[i - 1] + rng.normal(0, 0.07)
s = base + e
wet, dry = 0.52, -0.52   # thresholds standing in for the 70th and 30th percentiles

fig, ax = plt.subplots(figsize=(10.4, 4.6), dpi=170)
ax.axvspan(-90, -45, color=BLUE, alpha=0.08, lw=0)
ax.axvspan(-45, 0, color=RED, alpha=0.08, lw=0)
ax.axhline(wet, color=BLUE, lw=1, ls="--")
ax.axhline(dry, color=RED, lw=1, ls="--")
ax.axhline(0, color=GREY, lw=0.8)
ax.fill_between(d, wet, s, where=s > wet, color=BLUE, alpha=0.35, lw=0)
ax.fill_between(d, dry, s, where=s < dry, color=RED, alpha=0.35, lw=0)
ax.plot(d, s, color=INK, lw=1.8)
ax.plot(0, -1.25, marker="*", ms=20, color=RED, mec=INK, zorder=5)
ax.text(-1.5, -1.55, "fire", ha="right", fontsize=9.5, color=RED, fontweight="bold")
ax.text(-67.5, 1.55, "Wet window (ΔT − τ)\n≥60% of days above the wet threshold", ha="center", fontsize=9, color=BLUE)
ax.text(-22.5, 1.55, "Dry window (τ = ΔT/2)\na continuous dry spell over ≥60% of it", ha="center", fontsize=9, color=RED)
ax.text(-2, wet + 0.06, "wet threshold (e.g. 70th percentile)", fontsize=8.4, color=BLUE, ha="right")
ax.text(-89, dry - 0.06, "dry threshold (e.g. 30th percentile)", fontsize=8.4, color=RED, va="top")
# transition time between end of wet phase and onset of dry phase
we = d[np.where(s > wet)[0][-1]]
do = d[np.where(s < dry)[0][0]]
ax.annotate("", xy=(do, 0.05), xytext=(we, 0.05), arrowprops=dict(arrowstyle="<->", color=INK2, lw=1))
ax.text((we + do) / 2, 0.14, "transition\ntime", ha="center", fontsize=8.6, color=INK2)
ax.set_xlim(-91, 3)
ax.set_ylim(-1.9, 2.2)
ax.set_xlabel("Days before the fire (window ΔT = 90 days)")
ax.set_ylabel("90-day SPEI")
ax.grid(axis="y", color=GRID, lw=0.8)
ax.set_axisbelow(True)
for sp in ("top", "right"):
    ax.spines[sp].set_visible(False)
fig.suptitle("A wet spell grows the fuel, a dry spell dries it", x=0.012, ha="left",
             fontsize=13, color=INK, fontweight="bold")
fig.tight_layout(rect=(0, 0, 1, 0.95))
fig.savefig("assets/img/blog/2026-12-14-wdt-window.png", facecolor=SURF)
