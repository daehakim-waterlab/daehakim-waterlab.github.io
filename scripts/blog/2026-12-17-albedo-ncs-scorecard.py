"""Counts of the 60 natural-climate-solution x climate-zone pairings by the effect of omitting
surface albedo from mitigation estimates, tallied from the expert-elicited assessment in
Cardinael et al. (2026, Global Change Biology, doi:10.1111/gcb.71226; their Figure 1).
Figure by Daeha Kim.
"""
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

INK, INK2, GRID, SURF = "#0b0b0b", "#52514e", "#e4e3df", "#fcfcfb"
BLUE, RED, GREY = "#1f6fb2", "#c4412b", "#8a8883"
YEL = "#d9b44a"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10.5, "axes.edgecolor": INK2,
                     "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2,
                     "figure.facecolor": SURF, "axes.facecolor": SURF})
zones = ["Boreal", "Temperate", "Dry tropics", "Wet tropics"]
# (overestimated, underestimated, uncertain, unknown), 15 practices per zone
counts = {"Boreal": (5, 1, 3, 6), "Temperate": (2, 3, 10, 0),
          "Dry tropics": (3, 0, 10, 2), "Wet tropics": (3, 0, 10, 2)}
notes = {"Boreal": "Over: afforestation, agroforestry, biochar,\nprotecting forests from cropland or grassland\nUnder: tree species choice",
         "Temperate": "Over: biochar, protecting forests from grassland\nUnder: cover crops, perennial energy crops,\ntree species choice",
         "Dry tropics": "Over: biochar, protecting forests\nfrom cropland or grassland",
         "Wet tropics": "Over: biochar, protecting forests\nfrom cropland or grassland"}
cols = [RED, BLUE, YEL, GREY]
labs = ["Overestimated without albedo", "Underestimated without albedo", "Uncertain", "Unknown (no evidence)"]
fig, ax = plt.subplots(figsize=(10.2, 5.0), dpi=170)
for i, z in enumerate(zones):
    y = 3 - i
    left = 0
    for n, c in zip(counts[z], cols):
        if n:
            ax.barh(y, n, left=left, color=c, height=0.62, edgecolor=SURF, lw=1.5)
            ax.text(left + n / 2, y, str(n), ha="center", va="center", fontsize=10,
                    color="white" if c in (RED, BLUE, GREY) else INK, fontweight="bold")
        left += n
    ax.text(15.6, y, notes[z], va="center", fontsize=8.4, color=INK2)
ax.set_yticks([3, 2, 1, 0], zones)
ax.set_xlim(0, 15)
ax.set_xticks([0, 5, 10, 15])
ax.set_xlabel("Number of practices (15 assessed in each zone)")
ax.tick_params(axis="y", length=0)
for s in ("top", "right", "left"):
    ax.spines[s].set_visible(False)
ax.legend(handles=[Patch(color=c, label=l) for c, l in zip(cols, labs)], frameon=False, fontsize=8.8,
          ncol=2, loc="upper left", bbox_to_anchor=(0, 1.2))
fig.suptitle("Carbon-only accounting overstates 13 of 60 cases and understates 4", x=0.012, ha="left",
             fontsize=13, color=INK, fontweight="bold")
fig.tight_layout(rect=(0, 0, 0.74, 0.95))
fig.savefig("assets/img/blog/2026-12-17-albedo-ncs-scorecard.png", facecolor=SURF)
