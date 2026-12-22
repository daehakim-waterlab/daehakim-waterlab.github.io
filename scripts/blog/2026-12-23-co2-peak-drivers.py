"""What moves global fossil CO2 emissions: (a) 2025 to 2026, including the energy shock, and
(b) the underlying drivers from 2025 to 2028, using values reported by Le Quere et al. (2026,
Nature Climate Change, doi:10.1038/s41558-026-02821-8). Net changes in (b) are computed here
as demand minus clean technologies. Figure by Daeha Kim.
"""
import matplotlib.pyplot as plt

INK, INK2, GRID, SURF = "#0b0b0b", "#52514e", "#e4e3df", "#fcfcfb"
BLUE, RED, GREY = "#1f6fb2", "#c4412b", "#8a8883"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10.5, "axes.edgecolor": INK2,
                     "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2,
                     "figure.facecolor": SURF, "axes.facecolor": SURF})
fig, (a, b) = plt.subplots(1, 2, figsize=(11.2, 5.0), dpi=170, gridspec_kw={"width_ratios": [1.25, 1]})

# (a) waterfall 2025 -> 2026
start, steps = 38.40, [("Demand\ngrowth", 0.78, RED), ("Solar and\nwind", -0.49, BLUE),
                       ("Electric\nvehicles", -0.06, BLUE), ("Energy shock\nand other", -0.39, GREY)]
a.bar(0, start, color=INK2, width=0.62)
a.text(0, start + 0.03, f"{start:.2f}", ha="center", va="bottom", fontsize=9.2, color=INK)
level = start
for i, (lab, d, c) in enumerate(steps, 1):
    a.bar(i, abs(d), bottom=min(level, level + d), color=c, width=0.62)
    a.plot([i - 0.69, i - 0.31], [level, level], color=INK2, lw=0.8)
    a.text(i, max(level, level + d) + 0.03, f"{d:+.2f}".replace("-", "−"), ha="center", va="bottom",
           fontsize=9.2, color=INK)
    level += d
a.plot([4.31, 4.69], [level, level], color=INK2, lw=0.8)
a.bar(5, level, color=INK2, width=0.62)
a.text(5, level + 0.03, f"{level:.2f}", ha="center", va="bottom", fontsize=9.2, color=INK)
a.set_xticks(range(6), ["2025"] + [s[0] for s in steps] + ["2026\n(projected)"], fontsize=9)
a.set_ylim(37.8, 39.4)
a.set_ylabel("Fossil CO₂ emissions (GtCO₂ per year)")
a.set_title("(a) This year: the shock made the difference", loc="left", fontsize=11, color=INK)
a.text(5.35, 39.36, "axis starts at 37.8", fontsize=8.2, color=INK2, style="italic", va="top", ha="right")

# (b) underlying drivers 2025 -> 2028
rows = [("Present\ndeployment", 2.59, 1.64), ("Accelerated\ndeployment", 2.59, 2.04)]
for i, (lab, dem, cln) in enumerate(rows):
    b.bar(i - 0.26, dem, 0.24, color=RED)
    b.bar(i, -cln, 0.24, color=BLUE)
    b.bar(i + 0.26, dem - cln, 0.24, color=INK2)
    b.text(i - 0.26, dem + 0.06, f"+{dem:.2f}", ha="center", fontsize=9.2, color=INK)
    b.text(i, -cln - 0.06, f"−{cln:.2f}\n({cln / dem:.0%})", ha="center", va="top", fontsize=9.2, color=INK)
    b.text(i + 0.26, dem - cln + 0.06, f"+{dem - cln:.2f}", ha="center", fontsize=9.2, color=INK)
b.axhline(0, color=INK, lw=1)
b.set_xticks([0, 1], [r[0] for r in rows])
b.set_xlim(-0.55, 1.55)
b.set_ylim(-2.9, 3.9)
b.set_ylabel("Change 2025–2028 (GtCO₂ per year)")
b.set_title("(b) To 2028: demand still wins", loc="left", fontsize=11, color=INK)
from matplotlib.patches import Patch
b.legend(handles=[Patch(color=RED, label="Demand"), Patch(color=BLUE, label="Solar, wind, EVs"),
                  Patch(color=INK2, label="Net")], frameon=False, fontsize=8.8, ncol=3, loc="upper left",
         handlelength=1.2, columnspacing=1.2)
for ax in (a, b):
    ax.grid(axis="y", color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    ax.tick_params(axis="x", length=0)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
fig.suptitle("Clean energy offsets most of the growth in emissions, but not yet all of it", x=0.012,
             ha="left", fontsize=13, color=INK, fontweight="bold")
fig.tight_layout(rect=(0, 0, 1, 0.96))
fig.savefig("assets/img/blog/2026-12-23-co2-peak-drivers.png", facecolor=SURF)
