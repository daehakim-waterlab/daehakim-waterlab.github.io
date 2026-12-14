"""AMOC weakening at which end-of-century temperatures would fall below 1850-1899 levels in
MPI-ESM1.2-LR, as reported in the text of Alastrue de Asenjo & Schaumann (2026,
doi:10.1038/s41586-026-11361-2), set against published estimates of AMOC weakening by 2100:
CMIP6 SSP2-4.5 32 +/- 37% and an observational constraint of 51 +/- 8% (Portmann et al., 2026,
doi:10.1126/sciadv.adx4298), and a thermal-wind constraint of about 18-43% (Bonan et al., 2025,
doi:10.1038/s41561-025-01709-0). Figure by Daeha Kim.
"""
import matplotlib.pyplot as plt

INK, INK2, GRID, SURF = "#0b0b0b", "#52514e", "#e4e3df", "#fcfcfb"
BLUE, RED, GREY = "#1f6fb2", "#c4412b", "#8a8883"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10.5, "axes.edgecolor": INK2,
                     "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2,
                     "figure.facecolor": SURF, "axes.facecolor": SURF})
fig, ax = plt.subplots(figsize=(10.6, 5.6), dpi=170)

# estimates of weakening by 2100 (top block)
est = [(8.4, "CMIP6 models, SSP2-4.5: 32 ± 37%", 0, 69, None),
       (7.7, "Bonan et al. (2025): 18–43%", 18, 43, None),
       (7.0, "Portmann et al. (2026): 51 ± 8%", 43, 59, 51)]
for y, lab, lo, hi, mid in est:
    ax.plot([lo, hi], [y, y], color=GREY, lw=7, solid_capstyle="butt", alpha=0.8)
    if mid:
        ax.plot(mid, y, "o", color=INK, ms=5, zorder=5)
    ax.text(hi + 1.2, y, lab, va="center", fontsize=8.8, color=INK2)
ax.text(0, 9.15, "How much will the AMOC weaken by 2100?", fontsize=10, color=INK, fontweight="bold")

# net-cooling thresholds (MPI-ESM1.2-LR)
ax.text(0, 6.05, "Weakening needed for net cooling below 1850–1899 (MPI-ESM1.2-LR)", fontsize=10,
        color=INK, fontweight="bold")
cols = {"SSP1-2.6": BLUE, "SSP2-4.5": "#7a5aa6", "SSP3-7.0": RED}
rows = [(5.2, "Ireland", "SSP1-2.6", 35, None, "about 35%"),
        (4.5, "Ireland (parts)", "SSP2-4.5", 55, None, "about 55%"),
        (3.8, "Ireland and a few Atlantic coasts", "SSP3-7.0", 70, "more", "more than 70%"),
        (2.9, "Great Britain, Iceland, Atlantic\ncoasts of Iberia and France", "SSP1-2.6", 40, 70, "40–70%"),
        (1.9, "Most of Central and Eastern Europe", "SSP1-2.6", None, None, "no net cooling even at 100%")]
for y, lab, ssp, v, v2, txt in rows:
    c = cols[ssp]
    ax.text(-2, y, f"{lab}  ", ha="right", va="center", fontsize=9, color=INK)
    if v is None:
        ax.annotate("", (100, y), (60, y), arrowprops=dict(arrowstyle="->", color=c, lw=1.6, ls="--"))
        ax.text(59, y, txt + f" ({ssp})", ha="right", va="center", fontsize=8.6, color=c)
        continue
    if v2 == "more":
        ax.annotate("", (98, y), (v, y), arrowprops=dict(arrowstyle="->", color=c, lw=2.2))
        ax.plot(v, y, "s", color=c, ms=7)
    elif v2:
        ax.plot([v, v2], [y, y], color=c, lw=7, solid_capstyle="butt", alpha=0.85)
    else:
        ax.plot(v, y, "s", color=c, ms=8)
    xt = (v2 if isinstance(v2, int) else v) if v2 != "more" else 98
    ax.text(v - 2, y + 0.33, f"{txt} ({ssp})", ha="left", va="bottom", fontsize=8.6, color=c)

ax.set_xlim(0, 100)
ax.set_ylim(1.4, 9.5)
ax.set_yticks([])
ax.set_xticks(range(0, 101, 10))
ax.set_xlabel("AMOC weakening by the end of the century (% of 1850–1899 strength)")
ax.grid(axis="x", color=GRID, lw=0.8)
ax.set_axisbelow(True)
for s in ("top", "right", "left"):
    ax.spines[s].set_visible(False)
fig.suptitle("Ireland's threshold sits inside the range of published estimates", x=0.012, ha="left",
             fontsize=13, color=INK, fontweight="bold")
fig.tight_layout(rect=(0, 0, 1, 0.95))
fig.savefig("assets/img/blog/2026-12-15-amoc-net-cooling-thresholds.png", facecolor=SURF)
