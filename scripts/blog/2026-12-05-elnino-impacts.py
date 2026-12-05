"""What past research says about El Niño impacts: income losses (Callahan & Mankin 2023) and
global-mean crop yield changes (Iizumi et al. 2014). Figure by Daeha Kim.
"""
import matplotlib.pyplot as plt

INK, INK2, GRID, SURF = "#0b0b0b", "#52514e", "#e4e3df", "#fcfcfb"
BLUE, RED, GREY = "#1f6fb2", "#c4412b", "#8a8883"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10.5, "axes.edgecolor": INK2,
                     "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2,
                     "figure.facecolor": SURF, "axes.facecolor": SURF})
fig, (a, b) = plt.subplots(1, 2, figsize=(10.4, 4.3), dpi=170, gridspec_kw={"width_ratios": [1, 1.25]})

a.bar([0, 1], [4.1, 5.7], width=0.55, color=RED)
for i, v in enumerate([4.1, 5.7]):
    a.text(i, v + 0.12, f"US\\${v} trillion", ha="center", fontsize=9.5, color=INK)
a.set_xticks([0, 1])
a.set_xticklabels(["1982–83\nEl Niño", "1997–98\nEl Niño"])
a.set_ylim(0, 7)
a.set_ylabel("Global income loss (trillion US dollars)")
a.set_title("(a) Persistent economic losses", loc="left", fontsize=11, color=INK)
a.text(0.5, 6.55, "Losses accumulate for years after the event", ha="center", fontsize=8.6, color=INK2)

rows = [("Soybean, El Niño", 2.1, 5.4, BLUE), ("Maize, rice, wheat, El Niño", -4.3, 0.8, RED),
        ("All four crops, La Niña", -4.5, 0.0, GREY)]
for i, (lab, lo, hi, c) in enumerate(rows[::-1]):
    b.plot([lo, hi], [i, i], color=c, lw=9, solid_capstyle="butt")
    b.text(lo, i + 0.22, lab, va="bottom", fontsize=9.2, color=INK)
    sgn = lambda v: f"{v:+.1f}".replace("-", "−") if v != 0 else "0.0"
    b.text(hi + 0.25, i, f"{sgn(lo)} to {sgn(hi)}%", va="center", fontsize=8.6, color=c)
b.axvline(0, color=INK2, lw=1)
b.set_xlim(-5.5, 8.5)
b.set_ylim(-0.6, 2.8)
b.set_yticks([])
b.set_xticks([-4, -2, 0, 2, 4])
b.set_xticklabels(["−4", "−2", "0", "+2", "+4"])
b.set_xlabel("Change in global-mean yield (%)")
b.set_title("(b) Global crop yields in ENSO years", loc="left", fontsize=11, color=INK)
b.grid(axis="x", color=GRID, lw=0.8)
b.spines["left"].set_visible(False)
for ax in (a, b):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
fig.suptitle("What earlier research found about El Niño's costs", x=0.012, ha="left",
             fontsize=13, color=INK, fontweight="bold")
fig.tight_layout(rect=(0, 0, 1, 0.94))
fig.savefig("assets/img/blog/2026-12-05-elnino-impacts.png", facecolor=SURF)
