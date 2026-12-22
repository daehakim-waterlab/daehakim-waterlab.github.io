"""Change in surface-water diversions, precipitation and evapotranspiration during the
2012-2015 and 2020-2022 California droughts relative to the preceding non-drought periods,
as reported by Chung et al. (2026, Nature Communications, doi:10.1038/s41467-026-80391-1).
Figure by Daeha Kim.
"""
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Patch

INK, INK2, GRID, SURF = "#0b0b0b", "#52514e", "#e4e3df", "#fcfcfb"
BLUE, RED, GREY = "#1f6fb2", "#c4412b", "#8a8883"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10.5, "axes.edgecolor": INK2,
                     "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2,
                     "figure.facecolor": SURF, "axes.facecolor": SURF})
vars_ = ["Hydropower\ndiversion", "Consumptive\ndiversion", "Precipitation", "Evapo-\ntranspiration"]
data = {"Forested watersheds": [(-48, -51), (-40, -33), (-46, -47), (8, -1)],
        "Non-forested watersheds": [(-60, -53), (-52, -53), (-60, -40), (-5, -3)]}
fig, axes = plt.subplots(1, 2, figsize=(11.2, 4.8), dpi=170, sharey=True)
x = np.arange(4)
w = 0.36
for ax, (title, vals) in zip(axes, data.items()):
    d1 = [v[0] for v in vals]
    d2 = [v[1] for v in vals]
    for off, d, col in ((-w / 2, d1, RED), (w / 2, d2, BLUE)):
        bars = ax.bar(x + off, d, w, color=col, alpha=0.88)
        for b, v in zip(bars, d):
            ax.text(b.get_x() + b.get_width() / 2, v + (1.5 if v >= 0 else -1.5), f"{v:+d}%",
                    ha="center", va="bottom" if v >= 0 else "top", fontsize=8.6, color=INK)
    ax.axhline(0, color=INK, lw=1)
    ax.axvspan(2.5, 3.5, color=GREY, alpha=0.10, lw=0)
    ax.set_xticks(x, vars_)
    ax.set_title(title, loc="left", fontsize=11, color=INK)
    ax.set_ylim(-72, 18)
    ax.grid(axis="y", color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    ax.tick_params(axis="x", length=0)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
axes[0].set_ylabel("Change from the preceding non-drought period (%)")
axes[1].legend(handles=[Patch(color=RED, alpha=0.88, label="Drought 2012–2015"),
                        Patch(color=BLUE, alpha=0.88, label="Drought 2020–2022")],
               frameon=False, fontsize=9, loc="lower right")
fig.suptitle("In both droughts, diversions fell by a third to almost two-thirds while ET barely moved",
             x=0.012, ha="left", fontsize=13, color=INK, fontweight="bold")
fig.tight_layout(rect=(0, 0, 1, 0.95))
fig.savefig("assets/img/blog/2026-12-22-diversion-drought-response.png", facecolor=SURF)
