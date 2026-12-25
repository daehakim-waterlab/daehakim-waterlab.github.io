"""Lasting and temporary parts of two 2026 headlines. (a) November 2026 warming (2.05 C, Copernicus)
against human-induced warming of about 1.4 C (UNEP, 2026). (b) Change in fossil CO2 emissions
from 2025 to 2026 (Le Quere et al., 2026): demand minus clean technologies, and the energy
shock and other factors. The split is this post's own simplification. Figure by Daeha Kim.
"""
import matplotlib.pyplot as plt

INK, INK2, GRID, SURF = "#0b0b0b", "#52514e", "#e4e3df", "#fcfcfb"
BLUE, RED = "#1f6fb2", "#c4412b"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10.5, "axes.edgecolor": INK2,
                     "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2,
                     "figure.facecolor": SURF, "axes.facecolor": SURF})
fig, (a, b) = plt.subplots(1, 2, figsize=(11.2, 4.8), dpi=170)


def panel(ax, lasting, event, labels, fmt, pad):
    total = lasting + event
    ax.bar(0, lasting, 0.58, color=BLUE)
    ax.bar(1, event, 0.58, bottom=lasting, color=RED)
    ax.bar(2, total, 0.58, color=INK2)
    ax.plot([0.29, 0.71], [lasting] * 2, color=INK2, lw=0.8)
    ax.plot([1.29, 1.71], [total] * 2, color=INK2, lw=0.8)
    ax.set_xticks(range(3), labels, fontsize=9.6)
    ax.axhline(0, color=INK, lw=1)
    top = max(lasting, total)
    ax.text(0, lasting + pad, fmt[0], ha="center", va="bottom", fontsize=10, color=INK)
    ax.text(1, max(lasting, total) + pad, fmt[1], ha="center", va="bottom", fontsize=10, color=INK)
    ax.text(2, total + (pad if total > 0 else -pad), fmt[2], ha="center", va="bottom" if total > 0 else "top",
            fontsize=10, color=INK)


panel(a, 1.40, 0.65, ["Long-term\nwarming", "El Niño and other\nvariability", "November\n2026"],
      ["about 1.4", "about +0.65", "2.05"], 0.04)
a.set_ylim(0, 2.4)
a.set_yticks([0, 1, 2])
a.set_ylabel("Above the 1850–1900 level (°C)")
a.set_title("(a) “Above 2°C”", loc="left", fontsize=11, color=INK)
panel(b, 0.23, -0.39, ["Demand minus\nsolar, wind, EVs", "Energy shock\nand other", "Change\nin 2026"],
      ["+0.23", "−0.39", "−0.16"], 0.012)
b.set_ylim(-0.24, 0.32)
b.set_ylabel("Change from 2025 (GtCO₂ per year)")
b.set_title("(b) “Emissions fell”", loc="left", fontsize=11, color=INK)
b.tick_params(axis="x", length=0)
a.tick_params(axis="x", length=0)
for ax in (a, b):
    ax.grid(axis="y", color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
fig.suptitle("Two headlines of 2026, each a trend with an event on top", x=0.012, ha="left", fontsize=13,
             color=INK, fontweight="bold")
fig.tight_layout(rect=(0, 0, 1, 0.96))
fig.savefig("assets/img/blog/2026-12-25-trend-and-event.png", facecolor=SURF)
