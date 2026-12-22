"""Diversion-to-streamflow ratio (D/Q) in forested catchments with diversion records across
five periods, 2011-2024, as reported by Chung et al. (2026, Nature Communications,
doi:10.1038/s41467-026-80391-1; mean across stations). Figure by Daeha Kim.
"""
import matplotlib.pyplot as plt

INK, INK2, GRID, SURF = "#0b0b0b", "#52514e", "#e4e3df", "#fcfcfb"
BLUE, RED, GREY = "#1f6fb2", "#c4412b", "#8a8883"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10.5, "axes.edgecolor": INK2,
                     "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2,
                     "figure.facecolor": SURF, "axes.facecolor": SURF})
periods = ["Pre-drought\n2011", "Drought\n2012–2015", "Post-drought\n2016–2019", "Drought\n2020–2022",
           "Post-drought\n2023–2024"]
series = [("Hydropower", [0.594, 0.616, 0.559, 0.547, 0.460], RED),
          ("Consumptive", [0.211, 0.280, 0.234, 0.250, 0.180], BLUE)]
fig, ax = plt.subplots(figsize=(10.4, 4.8), dpi=170)
x = range(5)
for i in (1, 3):
    ax.axvspan(i - 0.4, i + 0.4, color=GREY, alpha=0.13, lw=0)
for lab, ys, col in series:
    ax.plot(x, ys, "-o", color=col, lw=2.2, ms=7)
    for xi, y in zip(x, ys):
        ax.text(xi, y + 0.025, f"{y:.3f}", ha="center", va="bottom", fontsize=8.8, color=col)
    ax.text(4.15, ys[-1], lab, va="center", fontsize=10, color=col, fontweight="bold")
ax.annotate("lowest of all periods,\ndespite plentiful flow", (4, 0.18), (3.15, 0.07), fontsize=8.8, color=INK2,
            arrowprops=dict(arrowstyle="->", color=INK2, lw=0.9))
ax.set_xticks(list(x), periods)
ax.set_xlim(-0.5, 4.9)
ax.set_ylim(0, 0.75)
ax.set_ylabel("Diversion ÷ streamflow (D/Q)")
ax.grid(axis="y", color=GRID, lw=0.8)
ax.set_axisbelow(True)
ax.tick_params(axis="x", length=0)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
fig.suptitle("Diversions do not follow streamflow: the share taken rose in droughts and fell after",
             x=0.012, ha="left", fontsize=13, color=INK, fontweight="bold")
fig.tight_layout(rect=(0, 0, 1, 0.95))
fig.savefig("assets/img/blog/2026-12-22-diversion-streamflow-ratio.png", facecolor=SURF)
