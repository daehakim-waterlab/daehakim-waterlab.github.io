"""Global warming thresholds for ocean tipping under the Ross and Filchner-Ronne ice shelves,
as reported by Naughten et al. (2026, doi:10.1038/s41558-026-02809-4), set against present
warming and policy projections cited in the paper. Figure by Daeha Kim.
"""
import matplotlib.pyplot as plt

INK, INK2, GRID, SURF = "#0b0b0b", "#52514e", "#e4e3df", "#fcfcfb"
BLUE, RED, GREY = "#1f6fb2", "#c4412b", "#8a8883"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10.5, "axes.edgecolor": INK2,
                     "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2,
                     "figure.facecolor": SURF, "axes.facecolor": SURF})
fig, ax = plt.subplots(figsize=(10.4, 4.9), dpi=170)

# context bands (top area)
ctx = [("Pledges, 2100", 1.7, 2.7, 4.35), ("Current policies, 2100", 2.2, 3.4, 3.85)]
for lab, lo, hi, y in ctx:
    ax.plot([lo, hi], [y, y], color=GREY, lw=7, solid_capstyle="butt", alpha=0.75)
    ax.text(hi + 0.08, y, f"{lab}: {lo}–{hi} °C", va="center", fontsize=8.8, color=INK2)
ax.axvline(1.3, color=INK2, lw=1.2)
ax.text(1.33, 4.75, "Today\n1.3 °C", fontsize=8.6, color=INK2, va="top")
ax.axvspan(1.5, 2.0, color=BLUE, alpha=0.08, lw=0)
ax.text(1.75, -0.32, "Paris\n1.5–2 °C", ha="center", fontsize=8.4, color=BLUE, va="top")

rows = [("Ross", 2.4, 4.1, 1.3, (3.8, 4.6), (4.6, 0.4), (3.4, 0.6)),
        ("Filchner–Ronne", 0.9, 5.5, 1.3, (5.2, 6.0), (6.2, 0.5), (3.9, 0.5))]
for name, y, thr, unc, dz, tip, rec in rows:
    ax.plot([thr - unc, thr + unc], [y, y], color=RED, lw=1.6)
    for x in (thr - unc, thr + unc):
        ax.plot([x, x], [y - 0.1, y + 0.1], color=RED, lw=1.6)
    ax.fill_between(dz, y - 0.17, y + 0.17, color=RED, alpha=0.30, lw=0)
    ax.plot(thr, y, "o", color=RED, ms=9, zorder=5)
    ax.text(thr, y + 0.28, f"Threshold {thr} ± {unc} °C", ha="center", fontsize=9.2, color=RED)
    ax.errorbar(tip[0], y - 0.45, xerr=tip[1], fmt="v", color=INK, ms=6, capsize=3, lw=1)
    ax.errorbar(rec[0], y - 0.45, xerr=rec[1], fmt="^", color=BLUE, ms=6, capsize=3, lw=1)
    ax.text(tip[0] + tip[1] + 0.1, y - 0.45, f"warming when tipped {tip[0]}", va="center", fontsize=8.2, color=INK)
    ax.text(rec[0] - rec[1] - 0.1, y - 0.45, f"recovered at {rec[0]}", va="center", ha="right", fontsize=8.2, color=BLUE)
    ax.text(0.55, y, name, ha="left", va="center", fontsize=10.5, color=INK, fontweight="bold")
ax.fill_between([], [], color=RED, alpha=0.30, label="'Danger zone' of peak warming")
ax.legend(frameon=False, fontsize=8.8, loc="lower right")
ax.set_xlim(0.5, 8.6)
ax.set_ylim(-0.1, 4.8)
ax.set_yticks([])
ax.set_xticks(range(1, 9))
ax.set_xlabel("Global warming above pre-industrial (°C)")
ax.grid(axis="x", color=GRID, lw=0.8)
ax.set_axisbelow(True)
for s in ("top", "right", "left"):
    ax.spines[s].set_visible(False)
fig.suptitle("Antarctica's two largest ice shelves tip far above the Paris range", x=0.012, ha="left",
             fontsize=13, color=INK, fontweight="bold")
fig.tight_layout(rect=(0, 0, 1, 0.95))
fig.savefig("assets/img/blog/2026-12-14-ice-shelf-thresholds.png", facecolor=SURF)
