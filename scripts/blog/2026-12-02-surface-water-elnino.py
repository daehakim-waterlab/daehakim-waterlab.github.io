# Figure 3 for the blog post on the 2023-2024 global surface water decline (2026-12-02).
# Data: values printed in Fig. 5B of Zhang et al. (2026), doi:10.1126/science.aei2575
# (mean and SD over earlier El Nino events, and the 2023-2024 value; South America).
# Drawn by Daeha Kim. Run from the repository root:
#   python scripts/blog/2026-12-02-surface-water-elnino.py
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ink, ink2, grid, surf = "#0b0b0b", "#52514e", "#e4e3df", "#fcfcfb"
c_old, c_new = "#8a8883", "#c4412b"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11})

drivers = [("Pacific (Niño 3.4)", 2.04, 0.51, 2.03), ("Tropical North Atlantic", 0.07, 0.23, 0.88),
           ("Air over South America", 0.08, 0.34, 0.88)]
resp = [("Precipitation", -0.8, 3.5, -9.5), ("Streamflow", 1.7, 2.1, -17.8), ("Lake and reservoir\nstorage", -3.9, 5.9, -16.5)]

fig, axs = plt.subplots(1, 2, figsize=(9.6, 3.9), facecolor=surf)
for ax, rows, title, xl, f in ((axs[0], drivers, "(a) How warm it was", "Temperature anomaly (°C)", "{:.2f}"),
                               (axs[1], resp, "(b) How the water responded", "Anomaly from the 1991–2020 mean (%)", "{:.1f}")):
    ax.set_facecolor(surf)
    for sp in ("top", "right", "left"): ax.spines[sp].set_visible(False)
    ax.spines["bottom"].set_color(ink2)
    ax.tick_params(colors=ink2, labelsize=9.5, left=False)
    ax.grid(axis="x", color=grid, lw=0.8, zorder=0)
    ax.axvline(0, color=ink2, lw=1, zorder=1)
    for p, (n, m, s, x) in zip((2, 1, 0), rows):
        ax.errorbar(m, p + 0.13, xerr=s, fmt="o", color=c_old, ms=7, lw=1.8, zorder=3)
        ax.plot(x, p - 0.13, "D", color=c_new, ms=7.5, zorder=4)
        ax.text(x, p - 0.28, f.format(x).replace("-", "−"), color=c_new, fontsize=9.2, ha="center", va="top")
    ax.set_yticks((2, 1, 0)); ax.set_yticklabels([r[0] for r in rows], color=ink, fontsize=9.8)
    ax.set_ylim(-0.65, 2.5); ax.set_title(title, loc="left", fontsize=10.8, color=ink)
    ax.set_xlabel(xl, color=ink2, fontsize=10)
axs[0].set_xlim(-0.45, 2.8); axs[1].set_xlim(-21, 6)
h = [plt.Line2D([], [], marker="o", color=c_old, lw=1.8, ms=7), plt.Line2D([], [], marker="D", color=c_new, lw=0, ms=7.5)]
fig.suptitle("An ordinary strong El Niño, but a much warmer Atlantic and a much drier continent", x=0.012, ha="left", color=ink, fontsize=12.5)
fig.tight_layout(rect=(0, 0.08, 1, 1))
fig.legend(h, ["Earlier El Niño events (mean ± SD)", "2023–2024"], frameon=False, fontsize=9.5, loc="lower center", ncol=2, labelcolor=ink)
fig.savefig("assets/img/blog/2026-12-02-surface-water-elnino.png", dpi=170, facecolor=surf)
