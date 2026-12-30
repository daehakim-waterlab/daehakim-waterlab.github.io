"""Figures for the post on AI and future CO2 emissions (Beath et al. 2026).

Figure 1: median expert estimates of AI electricity demand and of AI effects on
          transport and low-carbon technology costs.
Figure 2: cumulative CO2 emissions relative to a baseline without AI effects,
          for four AI scenarios.
All numbers are quoted from Beath et al. (2026), Nature Climate Change.
Run from the repository root.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

INK, INK2, GRID, SURF = "#0b0b0b", "#52514e", "#e4e3df", "#fcfcfb"
BLUE, RED, GREY = "#1f6fb2", "#c4412b", "#8a8883"
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 10.5, "text.color": INK,
    "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2,
    "axes.edgecolor": GRID, "figure.facecolor": SURF, "axes.facecolor": SURF,
    "axes.spines.top": False, "axes.spines.right": False,
})
OUT = "assets/img/blog/2026-12-31-"
BOX = dict(facecolor=SURF, edgecolor="none", pad=1.5)

# ---------------------------------------------------------------- Figure 1
fig, (a, b) = plt.subplots(1, 2, figsize=(11.2, 4.8), width_ratios=[1, 1.35])
a.bar([0], [600], bottom=[600], color=GREY, width=0.55)
a.text(0, 1290, "600–1,200", ha="center", fontweight="bold", bbox=BOX)
for x, v in ((1, 1395), (2, 3224)):
    a.bar([x], [v], color=BLUE, width=0.55)
    a.text(x, v + 90, f"{v:,}", ha="center", fontweight="bold", bbox=BOX)
a.set_xticks([0, 1, 2], ["2030\nIEA range,\nall data centers",
                         "2030\nexperts,\nAI only", "2040\nexperts,\nAI only"], color=INK)
a.set_ylim(0, 3700)
a.set_ylabel("Electricity demand (TWh per year)")
a.yaxis.grid(True, color=GRID)
a.set_title("(a) Direct: electricity for AI", loc="left", fontsize=11)

items = [("Passenger transport demand", 21.8), ("Passenger transport cost", -27.1),
         ("Cost of renewables", -16.3), ("Cost of carbon capture", -12.8),
         ("Cost of nuclear power", -7.0)]
ys = list(range(len(items)))[::-1]
b.barh(ys, [v for _, v in items], color=[RED if v > 0 else BLUE for _, v in items],
       height=0.55)
for y, (_, v) in zip(ys, items):
    b.text(v + (1.2 if v > 0 else -1.2), y, f"{v:+.1f}%".replace("-", "−"),
           va="center", ha="left" if v > 0 else "right", fontweight="bold", bbox=BOX)
b.axvline(0, color=INK2, lw=0.9)
b.set_yticks(ys, [n for n, _ in items], color=INK)
b.set_xlim(-46, 34)
b.set_xlabel("Change by 2040 caused by AI (%)")
b.xaxis.grid(True, color=GRID)
b.set_title("(b) Indirect: what AI changes elsewhere", loc="left", fontsize=11)
for ax in (a, b):
    ax.tick_params(length=0)
    ax.set_axisbelow(True)
fig.suptitle("What the experts expect: middle estimates", x=0.012, ha="left",
             fontsize=13, fontweight="bold")
fig.tight_layout(rect=(0, 0, 1, 0.96), w_pad=3)
fig.savefig(OUT + "expert-estimates.png", dpi=170)
plt.close(fig)

# ---------------------------------------------------------------- Figure 2
names = ["Climate-misaligned AI", "AI race", "AI flop", "Climate-aligned AI"]
to2030 = [6.7, 5.2, 0.3, -0.9]
to2040 = [11.2, 8.4, 0.5, -1.4]
gt = ["+53.8 Gt", "+40.4 Gt", "", "−6.7 Gt"]
fig, ax = plt.subplots(figsize=(11.2, 4.8))
h = 0.36
for i, n in enumerate(names):
    y = 3 - i
    dark = RED if to2040[i] > 0 else BLUE
    light = "#e3a89e" if to2040[i] > 0 else "#a9c8e3"
    for off, v, c, extra in ((h / 2, to2030[i], light, ""), (-h / 2, to2040[i], dark, gt[i])):
        ax.barh(y + off, v, height=h * 0.92, color=c)
        lab = f"{v:+.1f}%".replace("-", "−") + (f"  ({extra} CO₂)" if extra else "")
        ax.text(v + (0.15 if v > 0 else -0.15), y + off, lab, va="center",
                ha="left" if v > 0 else "right", bbox=BOX,
                fontweight="bold" if off < 0 else "normal", fontsize=10)
ax.axvline(0, color=INK2, lw=0.9)
ax.set_yticks([3, 2, 1, 0], names, color=INK)
ax.set_xlim(-6.2, 14.5)
ax.set_xticks(range(-6, 15, 2))
ax.set_xlabel("Cumulative CO₂ emissions compared with a future without AI effects (%)")
ax.tick_params(length=0)
ax.xaxis.grid(True, color=GRID)
ax.set_axisbelow(True)
ax.text(14.4, 0.62, "Light bars: 2025–2030\nDark bars: 2025–2040", ha="right", va="top",
        color=INK2, bbox=BOX)
fig.suptitle("Four AI futures, one lopsided result", x=0.012, ha="left",
             fontsize=13, fontweight="bold")
fig.tight_layout(rect=(0, 0, 1, 0.96))
fig.savefig(OUT + "four-futures.png", dpi=170)
