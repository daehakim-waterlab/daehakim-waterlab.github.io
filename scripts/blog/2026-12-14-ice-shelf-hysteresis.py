"""(a) A schematic of the hysteresis loop of ice-shelf cavity temperature against global warming,
placed at the mean tipping and recovery warming levels for the Ross cavity reported by Naughten
et al. (2026); the shape is illustrative, not model output. (b) Sea-level contribution rates after
tipping as reported in the paper. Figure by Daeha Kim.
"""
import numpy as np
import matplotlib.pyplot as plt

INK, INK2, GRID, SURF = "#0b0b0b", "#52514e", "#e4e3df", "#fcfcfb"
BLUE, RED, GREY = "#1f6fb2", "#c4412b", "#8a8883"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10.5, "axes.edgecolor": INK2,
                     "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2,
                     "figure.facecolor": SURF, "axes.facecolor": SURF})
fig, (a, b) = plt.subplots(1, 2, figsize=(10.4, 4.5), dpi=170, gridspec_kw={"width_ratios": [1.35, 1]})

tip, rec = 4.6, 3.4
x1 = np.linspace(1.5, tip, 80)
a.plot(x1, -1.95 + 0.06 * (x1 - 1.5), color=RED, lw=2.2)
a.annotate("", xy=(tip, 0.9), xytext=(tip, -1.75), arrowprops=dict(arrowstyle="-|>", color=RED, lw=2.2))
x2 = np.linspace(tip, 5.6, 30)
a.plot(x2, 0.9 + 0.25 * (x2 - tip), color=RED, lw=2.2)
x3 = np.linspace(5.6, rec, 80)
a.plot(x3, 1.15 - 0.12 * (5.6 - x3), color=BLUE, lw=2.2)
a.annotate("", xy=(rec, -1.85), xytext=(rec, 0.89), arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=2.2))
x4 = np.linspace(rec, 1.5, 40)
a.plot(x4, -1.85 - 0.03 * (rec - x4), color=BLUE, lw=2.2)
a.annotate("", xy=(2.6, -1.88), xytext=(3.0, -1.87), arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.5))
a.annotate("", xy=(3.2, -1.85), xytext=(2.8, -1.87), arrowprops=dict(arrowstyle="-|>", color=RED, lw=1.5))
a.text(2.0, -1.55, "warming", color=RED, fontsize=9)
a.text(4.3, 1.45, "cooling", color=BLUE, fontsize=9)
a.text(tip + 0.08, -0.6, f"tips at\n{tip} °C", color=RED, fontsize=9)
a.text(rec - 0.08, -0.6, f"recovers\nat {rec} °C", color=BLUE, fontsize=9, ha="right")
a.annotate("", xy=(rec, -2.35), xytext=(tip, -2.35), arrowprops=dict(arrowstyle="<->", color=INK2, lw=1))
a.text((tip + rec) / 2, -2.6, "1.2 °C of 'undershoot'", ha="center", va="top", fontsize=8.8, color=INK2)
a.set_yticks([-1.9, 1.0])
a.set_yticklabels(["cold\n(near freezing)", "warm\n(deep water\nflows in)"], fontsize=8.6)
a.set_ylim(-3.0, 2.0)
a.set_xlim(1.4, 6.0)
a.set_xlabel("Global warming (°C)")
a.set_ylabel("Cavity temperature")
a.set_title("(a) Hysteresis, sketched for the Ross cavity", loc="left", fontsize=11, color=INK)
a.grid(color=GRID, lw=0.8)
a.set_axisbelow(True)

vals = [1.6, 5.4]
pct = [59, 206]
b.bar([0, 1], vals, 0.55, color=[RED, RED])
for i in range(2):
    b.text(i, vals[i] + 0.15, f"{vals[i]} cm per century\n({pct[i]}% of today's rate\nfor all of Antarctica)",
           ha="center", va="bottom", fontsize=8.6, color=INK)
b.set_xticks([0, 1])
b.set_xticklabels(["Ross\ncatchment", "Filchner–Ronne\ncatchment"])
b.set_ylim(0, 7.8)
b.set_ylabel("Sea-level contribution after tipping\n(cm per century)")
b.set_title("(b) After tipping", loc="left", fontsize=11, color=INK)
b.text(0.5, 7.45, "Before tipping, both catchments lower sea level slightly\n(more snowfall thickens the ice)",
       ha="center", va="top", fontsize=8.4, color=INK2)
b.grid(axis="y", color=GRID, lw=0.8)
b.set_axisbelow(True)
for ax in (a, b):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
fig.suptitle("Easy to tip, hard to undo", x=0.012, ha="left", fontsize=13, color=INK, fontweight="bold")
fig.tight_layout(rect=(0, 0, 1, 0.95))
fig.savefig("assets/img/blog/2026-12-14-ice-shelf-hysteresis.png", facecolor=SURF)
