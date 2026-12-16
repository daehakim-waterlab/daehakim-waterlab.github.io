"""Surface albedo and how much of a natural climate solution's carbon benefit an albedo
decrease can cancel, using values reported in Cardinael et al. (2026, Global Change Biology,
doi:10.1111/gcb.71226) and the studies it cites. Figure by Daeha Kim.
"""
import matplotlib.pyplot as plt

INK, INK2, GRID, SURF = "#0b0b0b", "#52514e", "#e4e3df", "#fcfcfb"
BLUE, RED, GREY = "#1f6fb2", "#c4412b", "#8a8883"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10.5, "axes.edgecolor": INK2,
                     "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2,
                     "figure.facecolor": SURF, "axes.facecolor": SURF})
fig, (a, b) = plt.subplots(1, 2, figsize=(11.2, 4.6), dpi=170, gridspec_kw={"width_ratios": [1, 1.15]})

# (a) albedo of surfaces
surf = [("Fresh snow", 0.80, 0.90, "#9fb8cc"), ("Bare soil", 0.05, 0.40, "#a0794f"),
        ("Tree canopy", 0.10, 0.20, "#3d7a4a")]
for i, (lab, lo, hi, c) in enumerate(surf):
    y = 2 - i
    a.plot([lo, hi], [y, y], color=c, lw=14, solid_capstyle="butt")
    a.text(hi + 0.025, y, f"{lo:.2f}–{hi:.2f}", va="center", fontsize=9.2, color=INK2)
a.set_yticks([2, 1, 0], [s[0] for s in surf])
a.text(0.36, 0.42, "Boreal trees that stand above winter snow\nturn a 0.8–0.9 surface into a 0.1–0.2 one", fontsize=8.6,
       color=INK2, ha="left", va="center", style="italic")
a.set_xlim(0, 1)
a.set_ylim(-0.6, 2.6)
a.set_xlabel("Surface albedo (fraction of sunlight reflected)")
a.set_title("(a) How bright is the surface?", loc="left", fontsize=11, color=INK)

# (b) albedo offsets as share of the carbon benefit
rows = [("Trees planted over\nsnow-covered land", 37, 137, "37–137%"),
        ("Biochar in soils", 0, 30, "up to 30%"),
        ("Biochar plus organic\namendments (modeled)", 0, 20, "up to 20%")]
for i, (lab, lo, hi, txt) in enumerate(rows):
    y = 2 - i
    b.plot([lo, hi], [y, y], color=RED, lw=14, solid_capstyle="butt", alpha=0.85 if lo else 0.55)
    b.text(hi + 3, y, txt, va="center", fontsize=9.2, color=RED)
b.axvline(100, color=INK, lw=1.1)
b.text(101.5, 2.55, "carbon benefit\nfully cancelled", fontsize=8.6, color=INK, va="top")
b.set_yticks([2, 1, 0], [r[0] for r in rows])
b.set_xlim(0, 160)
b.set_ylim(-0.6, 2.6)
b.set_xlabel("Albedo warming as % of the carbon-sequestration benefit")
b.set_title("(b) How much of the carbon benefit is lost?", loc="left", fontsize=11, color=INK)

for ax in (a, b):
    ax.grid(axis="x", color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    ax.tick_params(axis="y", length=0)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
fig.suptitle("Darker land absorbs more sunlight, and that can eat into carbon gains", x=0.012, ha="left",
             fontsize=13, color=INK, fontweight="bold")
fig.tight_layout(rect=(0, 0, 1, 0.95))
fig.savefig("assets/img/blog/2026-12-17-albedo-offsets.png", facecolor=SURF)
