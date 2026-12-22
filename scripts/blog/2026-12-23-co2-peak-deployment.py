"""What the accelerated-deployment scenario of Le Quere et al. (2026, Nature Climate Change,
doi:10.1038/s41558-026-02821-8; Extended Data Tables 1 and 2) assumes: battery-electric share
of new car sales and solar plus wind share of electricity, 2025 (observed), 2026 (estimated
from partial-year data) and 2028 (logistic projection). Figure by Daeha Kim.
"""
import matplotlib.pyplot as plt

INK, INK2, GRID, SURF = "#0b0b0b", "#52514e", "#e4e3df", "#fcfcfb"
BLUE, RED, GREY = "#1f6fb2", "#c4412b", "#8a8883"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10.5, "axes.edgecolor": INK2,
                     "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2,
                     "figure.facecolor": SURF, "axes.facecolor": SURF})
regions = ["China", "EU27", "USA", "India", "Rest of world"]
bev = {"China": (33.2, 40.5, 60.0), "EU27": (17.3, 24.3, 36.7), "USA": (7.7, 5.6, 9.1),
       "India": (4.2, 6.5, 19.4), "Rest of world": (11.2, 16.0, 30.8)}
sw = {"China": (21.8, 23.3, 30.0), "EU27": (30.3, 32.4, 40.3), "USA": (18.9, 20.8, 26.0),
      "India": (14.4, 17.2, 24.9), "Rest of world": (10.0, 10.7, 14.2)}
fig, axes = plt.subplots(1, 2, figsize=(11.2, 4.7), dpi=170, sharey=True)
for ax, d, title in ((axes[0], bev, "(a) Battery-electric share of new car sales"),
                     (axes[1], sw, "(b) Solar and wind share of electricity")):
    for i, r in enumerate(regions):
        y = 4 - i
        v25, v26, v28 = d[r]
        ax.plot([min(v25, v26), v28], [y, y], color=GRID, lw=5, solid_capstyle="round", zorder=1)
        ax.plot(v25, y, "o", mfc=SURF, mec=INK2, mew=1.6, ms=8, zorder=3, label="2025, observed" if i == 0 else None)
        ax.plot(v26, y, "o", color=INK2, ms=8, zorder=3, label="2026, estimated" if i == 0 else None)
        ax.plot(v28, y, "D", color=BLUE, ms=8, zorder=3, label="2028, accelerated scenario" if i == 0 else None)
        ax.text(v28 + 1.6, y, f"{v28:.0f}%", va="center", fontsize=9.2, color=BLUE)
    ax.set_yticks([4, 3, 2, 1, 0], regions)
    ax.set_xlim(0, 68)
    ax.set_ylim(-0.6, 4.6)
    ax.set_xlabel("Share (%)")
    ax.set_title(title, loc="left", fontsize=11, color=INK)
    ax.grid(axis="x", color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    ax.tick_params(axis="y", length=0)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
axes[1].legend(frameon=False, fontsize=8.8, loc="lower right")
fig.suptitle("Even this pace of growth would not quite bring emissions down by 2028", x=0.012, ha="left",
             fontsize=13, color=INK, fontweight="bold")
fig.tight_layout(rect=(0, 0, 1, 0.96))
fig.savefig("assets/img/blog/2026-12-23-co2-peak-deployment.png", facecolor=SURF)
