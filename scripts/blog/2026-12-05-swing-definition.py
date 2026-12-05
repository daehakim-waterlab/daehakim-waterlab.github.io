"""How a rapid soil moisture swing is defined (after Yang & Zhao, 2026): an illustrative,
synthetic soil moisture percentile series, not data from the paper. Figure by Daeha Kim.
"""
import numpy as np
import matplotlib.pyplot as plt

INK, INK2, GRID, SURF = "#0b0b0b", "#52514e", "#e4e3df", "#fcfcfb"
BLUE, RED, GREY = "#1f6fb2", "#c4412b", "#8a8883"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10.5, "axes.edgecolor": INK2,
                     "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2,
                     "figure.facecolor": SURF, "axes.facecolor": SURF})
rng = np.random.default_rng(7)


def series(knots):
    """Piecewise-linear percentile path through (day, value) knots, with mild red noise."""
    d = np.arange(knots[-1][0] + 1)
    base = np.interp(d, [k[0] for k in knots], [k[1] for k in knots])
    e = np.zeros_like(base)
    for i in range(1, len(e)):
        e[i] = 0.7 * e[i - 1] + rng.normal(0, 1.2)
    return d, np.clip(base + e, 1, 99)


# Drought -> pluvial: dry for 32 days, swing over 8 days, wet for 14 days
dp = [(0, 45), (12, 16), (16, 11), (44, 9), (48, 12), (56, 88), (70, 90), (90, 62)]
# Pluvial -> drought: wet for 16 days, swing over 12 days, dry for 30 days
pd = [(0, 55), (10, 86), (14, 90), (30, 88), (34, 80), (46, 14), (52, 10), (76, 12), (90, 30)]
stages_dp = [("Drought", 15, 48, RED), ("Swing", 48, 56, GREY), ("Pluvial", 56, 72, BLUE)]
stages_pd = [("Pluvial", 12, 33, BLUE), ("Swing", 33, 46, GREY), ("Drought", 46, 78, RED)]

fig, axes = plt.subplots(1, 2, figsize=(10.4, 4.4), dpi=170, sharey=True)
for ax, knots, stages, title in [(axes[0], dp, stages_dp, "(a) Drought-to-pluvial abrupt transition"),
                                 (axes[1], pd, stages_pd, "(b) Pluvial-to-drought abrupt transition")]:
    d, s = series(knots)
    for lab, t0, t1, c in stages:
        ax.axvspan(t0, t1, color=c, alpha=0.10, lw=0)
        ax.text((t0 + t1) / 2, 102, lab, ha="center", va="bottom", fontsize=9, color=c)
    ax.axhline(20, color=RED, lw=1, ls="--")
    ax.axhline(80, color=BLUE, lw=1, ls="--")
    ax.plot(d, s, color=INK, lw=1.8)
    ax.set_xlim(0, 90)
    ax.set_ylim(0, 100)
    ax.set_xlabel("Day")
    ax.set_title(title, loc="left", fontsize=11, color=INK, pad=20)
    ax.grid(axis="y", color=GRID, lw=0.8)
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
axes[0].set_ylabel("Top 1-m soil moisture percentile")
axes[1].text(77, 22, "20th percentile", ha="right", va="bottom", fontsize=8.4, color=RED)
axes[1].text(89, 82, "80th percentile", ha="right", va="bottom", fontsize=8.4, color=BLUE)
axes[0].text(31.5, 30, "below the 20th\npercentile for\n≥20 days", ha="center", fontsize=8.2, color=RED)
axes[0].text(64, 60, "above the\n80th for\n≥5 days", ha="center", fontsize=8.2, color=BLUE)
axes[0].annotate("swing: ≤20 days\nintensity = change in\npercentile ÷ duration", xy=(51, 45), xytext=(72, 34),
                 fontsize=8, color=INK2, arrowprops=dict(arrowstyle="->", color=INK2, lw=0.9))
fig.suptitle("What counts as a rapid soil moisture swing", x=0.012, ha="left",
             fontsize=13, color=INK, fontweight="bold")
fig.tight_layout(rect=(0, 0, 1, 0.95))
fig.savefig("assets/img/blog/2026-12-05-swing-definition.png", facecolor=SURF)
