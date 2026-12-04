"""Situational Awareness (2024) projections vs measured trends.
(a) Cumulative effective-compute scale-up since GPT-4 (2023): the essay's best guess
    (~5 OOMs by end of 2027, range 3-6) vs. extrapolating measured trend rates
    (frontier training compute 4.2x/yr, Epoch AI 2025; algorithmic efficiency 2.8x/yr, Ho et al. 2024).
(b) Largest training cluster in H100-equivalents: the essay's Table 4 vs. Epoch AI estimates.
Figure by Daeha Kim.
"""
import numpy as np
import matplotlib.pyplot as plt

INK, INK2, GRID, SURF = "#0b0b0b", "#52514e", "#e4e3df", "#fcfcfb"
BLUE, RED, GREY = "#1f6fb2", "#c4412b", "#8a8883"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10.5, "axes.edgecolor": INK2,
                     "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2,
                     "figure.facecolor": SURF, "axes.facecolor": SURF})

fig, (a, b) = plt.subplots(1, 2, figsize=(10.4, 4.5), dpi=170)

# (a) cumulative OOMs since 2023
yrs = np.linspace(2023, 2027, 100)
t = yrs - 2023
best, lo, hi = 5 / 4 * t, 3 / 4 * t, 6 / 4 * t
meas = (np.log10(4.2) + np.log10(2.8)) * t
a.fill_between(yrs, lo, hi, color=RED, alpha=0.12, lw=0, label="Essay's range (3–6 OOMs by 2027)")
a.plot(yrs, best, color=RED, lw=2.2, label="Essay's best guess (~5 OOMs)")
a.plot(yrs, meas, color=BLUE, lw=2.2, ls="--", label="Measured trend rates, extrapolated")
a.set_xlim(2023, 2027.6)
a.set_ylim(0, 6.5)
a.set_xticks([2023, 2024, 2025, 2026, 2027])
a.set_ylabel("Orders of magnitude (OOMs) above GPT-4")
a.set_title("(a) Effective compute since GPT-4", loc="left", fontsize=11, color=INK)
a.legend(frameon=False, fontsize=8.8, loc="upper left")
a.grid(color=GRID, lw=0.8)
a.text(2027.08, meas[-1], f"≈{meas[-1]:.1f}", color=BLUE, va="center", fontsize=9.5)
a.text(2027.08, best[-1], "≈5", color=RED, va="center", fontsize=9.5)

# (b) largest cluster
py = [2022, 2024, 2026, 2028, 2030]
ph = [1e4, 1e5, 1e6, 1e7, 1e8]
pw = ["~10 MW", "~100 MW", "~1 GW", "~10 GW", "~100 GW"]
b.plot(py, ph, color=RED, lw=2.2, marker="o", ms=6, label="Essay's projection (Table 4)")
for x, y, s in zip(py, ph, pw):
    b.text(x - 0.25, y * 1.9, s, color=RED, fontsize=8.8, ha="right")
ox, oy = [2024.5, 2026], [1e5, 1.4e6]
b.scatter(ox, oy, s=60, color=BLUE, zorder=5, label="Epoch AI estimates")
b.annotate("~100k (mid-2024)", (2024.5, 1e5), xytext=(2025.0, 2.2e4), color=BLUE, fontsize=8.8)
b.annotate("~1.4M projected (2026);\nlargest sites ≈1 GW", (2026, 1.4e6), xytext=(2026.35, 2.6e5),
           color=BLUE, fontsize=8.8)
b.set_yscale("log")
b.set_xlim(2020.6, 2031)
b.set_ylim(3e3, 1e9)
b.set_ylabel("Largest cluster (H100-equivalents)")
b.set_title("(b) Largest training cluster", loc="left", fontsize=11, color=INK)
b.legend(frameon=False, fontsize=8.8, loc="upper left")
b.grid(color=GRID, lw=0.8, which="major")
for ax in (a, b):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)

fig.suptitle("The 2024 compute forecast, checked against 2026 estimates", x=0.012, ha="left",
             fontsize=13, color=INK, fontweight="bold")
fig.tight_layout(rect=(0, 0, 1, 0.94))
fig.savefig("assets/img/blog/2026-12-05-sa-ooms.png", facecolor=SURF)
