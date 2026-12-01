# Figure 2 for the blog post on the 2023-2024 global surface water decline (2026-12-02).
# Data: global values from the text and continental values from Fig. 3B-G of
# Zhang et al. (2026), doi:10.1126/science.aei2575. Central values only.
# Drawn by Daeha Kim. Run from the repository root:
#   python scripts/blog/2026-12-02-surface-water-drivers.py
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ink, ink2, grid, surf = "#0b0b0b", "#52514e", "#e4e3df", "#fcfcfb"
cols = ("#1f6fb2", "#d9822b", "#7a9e5f")
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11})

rows = [  # name, precipitation, evapotranspiration, storage change, (sd)
    ("Globe", (48, 31, 21), (2, 2, 1)),
    ("South America", (82, 2, 15), (7, 7, 4)),
    ("Europe", (77, 1, 22), (10, 10, 6)),
    ("Australasia", (65, 35, 0), (12, 12, 0)),
    ("North America", (52, 19, 29), (15, 13, 6)),
    ("Asia", (48, 33, 19), (7, 13, 13)),
    ("Africa", (10, 48, 42), (6, 17, 15)),
]
pos = [7.5, 6, 5, 4, 3, 2, 1]
fig, ax = plt.subplots(figsize=(8.4, 4.5), facecolor=surf)
ax.set_facecolor(surf)
for sp in ("top", "right", "left"): ax.spines[sp].set_visible(False)
ax.spines["bottom"].set_color(ink2)
ax.tick_params(colors=ink2, labelsize=9.5, left=False)
for p, (name, val, sd) in zip(pos, rows):
    left = 0
    for k in range(3):
        if val[k] == 0: continue
        ax.barh(p, val[k], left=left, color=cols[k], height=0.66, ec=surf, lw=1.5, zorder=2)
        if val[k] >= 9:
            ax.text(left + val[k] / 2, p, f"{val[k]}", ha="center", va="center", color="white", fontsize=9.6, fontweight="bold")
        left += val[k]
ax.set_yticks(pos); ax.set_yticklabels([r[0] for r in rows], color=ink, fontsize=10)
ax.set_xlim(0, 100.5); ax.set_xlabel("Share attributed to each term (%)", color=ink2, fontsize=10)
hs = [plt.Rectangle((0, 0), 1, 1, color=c) for c in cols]
fig.suptitle("What drove the 2023–2024 changes in streamflow", x=0.012, ha="left", color=ink, fontsize=12.5)
fig.tight_layout(rect=(0, 0.07, 1, 1))
fig.legend(hs, ["Precipitation", "Evapotranspiration", "Change in land water storage"], frameon=False, fontsize=9.5,
           loc="lower center", ncol=3, labelcolor=ink)
fig.savefig("assets/img/blog/2026-12-02-surface-water-drivers.png", dpi=170, facecolor=surf)
