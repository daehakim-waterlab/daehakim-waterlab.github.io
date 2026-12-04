"""Situational Awareness (2024): ratio of observed (or officially projected) values to the essay's numbers.
Sources: Epoch AI (2025, 2026), Ho et al. (2024), company capex guidance via press (big four, 2026),
Shehabi et al. (2024, LBNL). Figure by Daeha Kim.
"""
import numpy as np
import matplotlib.pyplot as plt

INK, INK2, GRID, SURF = "#0b0b0b", "#52514e", "#e4e3df", "#fcfcfb"
BLUE, RED, GREY = "#1f6fb2", "#c4412b", "#8a8883"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10.5, "axes.edgecolor": INK2,
                     "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2,
                     "figure.facecolor": SURF, "axes.facecolor": SURF})

rows = [  # label, predicted text, observed text, ratio low, ratio high, kind
    ("Frontier training compute growth", "0.5 OOM/yr", "0.62 OOM/yr (4.2×/yr)", 0.623 / 0.5, None, "obs"),
    ("Algorithmic efficiency gain", "0.5 OOM/yr", "0.45 OOM/yr (2.8×/yr)*", 0.447 / 0.5, None, "obs"),
    ("Largest cluster, 2026", "~1M H100e, ~1 GW", "~1.4M H100e projected; ~1 GW", 1.4, None, "obs"),
    ("AI investment, 2026", "~US\\$500B (world)", "~US\\$725–750B (big-four capex)", 725 / 500, 750 / 500, "obs"),
    ("Power for AI, 2028", "~20% of US electricity", "6.7–12% for all data centers", 6.7 / 20, 12 / 20, "proj"),
]
fig, (tx, ax) = plt.subplots(1, 2, figsize=(10.4, 4.3), dpi=170, gridspec_kw={"width_ratios": [1.25, 1]})
tx.axis("off")
tx.set_xlim(0, 1)
y = np.arange(len(rows))[::-1]
ax.axvline(1, color=INK2, lw=1.2)
ax.text(1.0, len(rows) - 0.35, "as the essay\nprojected", ha="center", va="bottom", fontsize=8.8, color=INK2)
for yi, (lab, p, o, r1, r2, kind) in zip(y, rows):
    c = BLUE if kind == "obs" else GREY
    if r2 is None:
        ax.scatter([r1], [yi], s=70, color=c, zorder=5)
    else:
        ax.plot([r1, r2], [yi, yi], color=c, lw=6, solid_capstyle="round", zorder=4)
    tx.text(0, yi + 0.13, lab, fontsize=10, color=INK, va="bottom")
    tx.text(0, yi - 0.05, f"Essay: {p}   →   2026: {o}", fontsize=8.6, color=INK2, va="top")
ax.set_xscale("log")
ax.set_xlim(0.25, 2.2)
ax.set_xticks([0.25, 0.5, 1, 2])
ax.minorticks_off()
ax.set_xticklabels(["¼×", "½×", "1×", "2×"])
ax.set_ylim(-0.7, len(rows) - 0.1)
tx.set_ylim(-0.7, len(rows) - 0.1)
ax.set_yticks([])
ax.set_xlabel("Ratio to the essay's number\n(blue: observed; grey: official projection)")
ax.grid(axis="x", color=GRID, lw=0.8)
for s in ("top", "right", "left"):
    ax.spines[s].set_visible(False)
fig.suptitle("Where the 2024 numbers stand at the end of 2026", x=0.012, ha="left",
             fontsize=13, color=INK, fontweight="bold")
fig.tight_layout(rect=(0, 0, 1, 0.95))
fig.savefig("assets/img/blog/2026-12-05-sa-scorecard.png", facecolor=SURF)
