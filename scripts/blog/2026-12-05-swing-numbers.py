"""Headline numbers from Yang & Zhao (2026, doi:10.1038/s41558-026-02819-2): projected change in
rapid-swing frequency and affected area by 2070-2099, and swing-induced GPP losses over 2001-2021.
Values (ensemble mean ± 1 s.d.) are as reported in the paper. Figure by Daeha Kim.
"""
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from matplotlib.lines import Line2D

INK, INK2, GRID, SURF = "#0b0b0b", "#52514e", "#e4e3df", "#fcfcfb"
BLUE, RED, GREY = "#1f6fb2", "#c4412b", "#8a8883"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10.5, "axes.edgecolor": INK2,
                     "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2,
                     "figure.facecolor": SURF, "axes.facecolor": SURF})
fig, (a, b) = plt.subplots(1, 2, figsize=(10.4, 4.5), dpi=170, gridspec_kw={"width_ratios": [1.25, 1]})

# (a) multiples of the 1950-1979 baseline in 2070-2099
groups = ["Frequency,\nSSP1-2.6", "Frequency,\nSSP5-8.5", "Affected area,\nSSP5-8.5"]
dpat = [(1.3, 0.3), (1.5, 0.5), (1.6, 0.4)]
pdat = [(1.2, 0.2), (1.3, 0.4), (1.4, 0.3)]
w = 0.36
for i in range(3):
    for off, (v, e), c in [(-w / 2, dpat[i], RED), (w / 2, pdat[i], BLUE)]:
        a.bar(i + off, v, w * 0.92, color=c, yerr=e, capsize=3, ecolor=INK2, error_kw={"lw": 0.9})
        a.text(i + off, 0.06, f"{v:.1f}×", ha="center", va="bottom", fontsize=8.6, color="white", fontweight="bold")
a.axhline(1, color=INK2, lw=1, ls="--")
a.legend(handles=[Patch(color=RED, label="Drought-to-pluvial"), Patch(color=BLUE, label="Pluvial-to-drought"),
                  Line2D([], [], color=INK2, ls="--", lw=1, label="1950–1979 baseline")],
         frameon=False, fontsize=8.8, loc="upper left")
a.set_xticks(range(3))
a.set_xticklabels(groups, fontsize=9)
a.set_ylim(0, 2.45)
a.set_ylabel("Multiple of 1950–1979 baseline")
a.set_title("(a) By 2070–2099", loc="left", fontsize=11, color=INK)
a.grid(axis="y", color=GRID, lw=0.8)
a.set_axisbelow(True)

# (b) annual GPP loss, 2001-2021, split into additive and compound parts
tot = [171, 69]
sd = [56, 34]
comp = [21, 14]
for i, c in enumerate([RED, BLUE]):
    b.bar(i, tot[i] - comp[i], 0.55, color=c)
    b.bar(i, comp[i], 0.55, bottom=tot[i] - comp[i], color=c, alpha=0.45, hatch="///", edgecolor="white")
    b.errorbar(i, tot[i], yerr=sd[i], color=INK2, capsize=3, lw=0.9)
    b.text(i + 0.32, tot[i] - comp[i] / 2, f"compound\n{comp[i]} TgC", fontsize=8, color=INK2, va="center")
    b.text(i, tot[i] + sd[i] + 6, f"{tot[i]} TgC", ha="center", fontsize=9.2, color=INK)
b.set_xticks([0, 1])
b.set_xticklabels(["Drought-to-\npluvial", "Pluvial-to-\ndrought"], fontsize=9)
b.set_xlim(-0.5, 1.75)
b.set_ylim(0, 265)
b.set_ylabel("GPP loss (TgC per year)")
b.set_title("(b) Productivity loss, 2001–2021", loc="left", fontsize=11, color=INK)
b.text(0.62, 245, "Total about 240 TgC per year;\ncompound part about 15%", ha="center", fontsize=8.6, color=INK2)
b.grid(axis="y", color=GRID, lw=0.8)
b.set_axisbelow(True)
for ax in (a, b):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
fig.suptitle("More frequent swings, and a measurable cost to plant growth", x=0.012, ha="left",
             fontsize=13, color=INK, fontweight="bold")
fig.tight_layout(rect=(0, 0, 1, 0.94))
fig.savefig("assets/img/blog/2026-12-05-swing-numbers.png", facecolor=SURF)
