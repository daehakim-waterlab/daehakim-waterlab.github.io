"""Headline numbers from He et al. (2026, doi:10.1038/s41467-026-80375-1): relative risk of fire
under wet-dry transition (WDT) conditions, trend-derived changes over 2001-2021, and the
continental shares of people exposed in wildland-urban interface (WUI) areas. Values as reported
in the paper. Figure by Daeha Kim.
"""
import matplotlib.pyplot as plt

INK, INK2, GRID, SURF = "#0b0b0b", "#52514e", "#e4e3df", "#fcfcfb"
BLUE, RED, GREY = "#1f6fb2", "#c4412b", "#8a8883"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10.5, "axes.edgecolor": INK2,
                     "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2,
                     "figure.facecolor": SURF, "axes.facecolor": SURF})
fig = plt.figure(figsize=(10.4, 7.6), dpi=170)
gs = fig.add_gridspec(2, 2, height_ratios=[1, 1.05], hspace=0.62, wspace=0.42)
a, b, c = fig.add_subplot(gs[0, 0]), fig.add_subplot(gs[0, 1]), fig.add_subplot(gs[1, :])

# (a) relative risk
rows = [("Pooled globally", 0.91, 0.80, 1.02, GREY), ("Within location\nand season", 1.12, 1.05, 1.20, RED)]
for i, (lab, m, lo, hi, col) in enumerate(rows):
    a.plot([lo, hi], [i, i], color=col, lw=2.2)
    a.plot(m, i, "o", color=col, ms=9)
    a.text(hi + 0.015, i, f"{m:.2f} ({lo:.2f}–{hi:.2f})", va="center", fontsize=8.8, color=col)
a.axvline(1, color=INK2, lw=1, ls="--")
a.set_yticks([0, 1])
a.set_yticklabels([r[0] for r in rows], fontsize=9)
a.set_ylim(-0.6, 1.6)
a.set_xlim(0.75, 1.38)
a.set_xlabel("Relative risk of fire (95% CI)")
a.set_title("(a) Fire probability under WDT conditions", loc="left", fontsize=11, color=INK)
a.grid(axis="x", color=GRID, lw=0.8)

# (b) trend-derived relative change, 2001-2021
labs = ["Burned area\nlinked to WDTs", "WDT\nintensity", "WDT\ntransition time"]
vals = [2.5, 35.2, 34.3]
b.bar(range(3), vals, 0.55, color=[GREY, RED, RED])
for i, v in enumerate(vals):
    b.text(i, v + 1, f"+{v}%", ha="center", fontsize=9.5, color=INK)
b.set_xticks(range(3))
b.set_xticklabels(labs, fontsize=9)
b.set_ylim(0, 45)
b.set_ylabel("Change over 2001–2021\n(% of period mean)")
b.set_title("(b) Trends, 2001–2021", loc="left", fontsize=11, color=INK)
b.grid(axis="y", color=GRID, lw=0.8)
b.set_axisbelow(True)

# (c) shares of exposed population by continent
conts = ["Africa", "Asia", "South America", "North America", "Europe"]
cols = [RED, "#e08a5e", BLUE, "#7aa6cf", GREY]
shares = {"Interface WUI\n(about 29,000 people)": [66.6, 19.8, 6.3, 6.2, 1.0],
          "Intermix WUI\n(about 70,000 people)": [89.8, 4.7, 1.8, 3.19, 0.6]}
for i, (lab, sh) in enumerate(shares.items()):
    left = 0
    for k, v in enumerate(sh):
        c.barh(i, v, left=left, color=cols[k], height=0.55, label=conts[k] if i == 0 else None)
        if v > 4:
            c.text(left + v / 2, i, f"{v:g}%", ha="center", va="center", fontsize=8.8, color="white", fontweight="bold")
        left += v
c.set_yticks([0, 1])
c.set_yticklabels(list(shares.keys()), fontsize=9)
c.set_ylim(-0.5, 1.5)
c.invert_yaxis()
c.set_xlim(0, 100)
c.set_xlabel("Share of exposed population (%)")
c.set_title("(c) Who is exposed: people in wildland–urban interface areas", loc="left", fontsize=11, color=INK)
c.legend(frameon=False, fontsize=8.6, ncol=5, loc="upper center", bbox_to_anchor=(0.5, -0.32))
for ax in (a, b, c):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
fig.suptitle("Wet-to-dry transitions and wildfire: what the global analysis found", x=0.012, ha="left",
             fontsize=13, color=INK, fontweight="bold")
fig.subplots_adjust(left=0.15, right=0.97, top=0.89, bottom=0.14)
fig.savefig("assets/img/blog/2026-12-14-wdt-numbers.png", facecolor=SURF)
