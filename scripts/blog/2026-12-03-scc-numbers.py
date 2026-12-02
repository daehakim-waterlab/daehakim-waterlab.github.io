# Figure 2 for the blog post on the social cost of carbon review (2026-12-03).
# (a) Numbers reported in Rising, Moore & Howard (2026), Nature Climate Change,
#     doi:10.1038/s41558-026-02810-x. SCC values are for 1 t CO2 in 2025 US dollars;
#     the IPCC cost threshold and the 2025 average carbon price are quoted there in other dollar years.
# (b) An illustration of the review's rule of thumb that each percentage-point decrease in the
#     discount rate roughly doubles the SCC: index = 2**(2 - r), relative to r = 2%. Not a model result.
# Drawn by Daeha Kim. Run from the repository root:
#   python scripts/blog/2026-12-03-scc-numbers.py
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ink, ink2, grid, surf = "#0b0b0b", "#52514e", "#e4e3df", "#fcfcfb"
c_scc, c_ref = "#c4412b", "#8a8883"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11})

fig, (a, b) = plt.subplots(1, 2, figsize=(9.6, 4.5), facecolor=surf, gridspec_kw={"width_ratios": [1.25, 1]})
for ax in (a, b):
    ax.set_facecolor(surf)
    for sp in ("top", "right"): ax.spines[sp].set_visible(False)
    for sp in ("left", "bottom"): ax.spines[sp].set_color(ink2)
    ax.tick_params(colors=ink2, labelsize=9.5)
    ax.grid(axis="y", color=grid, lw=0.8, zorder=0)

bars = [("US EPA\n2013", 62, c_scc), ("US EPA\n2023", 233, c_scc), ("Synthesis\nmean", 346, c_scc),
        ("Cheap\nmitigation*", 100, c_ref), ("Carbon price\n2025*", 4, c_ref)]
x = np.arange(len(bars))
a.bar(x, [v for _, v, _ in bars], color=[c for *_, c in bars], width=0.62, zorder=2)
for xx, (_, v, _) in zip(x, bars):
    a.text(xx, v + 7, f"{v}", ha="center", fontsize=9.8, color=ink)
a.set_xticks(x); a.set_xticklabels([n for n, *_ in bars], fontsize=9.2, color=ink)
a.set_ylim(0, 390); a.set_ylabel("US$ per tonne of CO₂", color=ink2, fontsize=10)
a.set_title("(a) Estimates of the SCC and two benchmarks", loc="left", fontsize=10.8, color=ink)

r = np.linspace(1, 4, 100)
b.plot(r, 2 ** (2 - r), color=c_scc, lw=2.4, zorder=3)
for rr in (1, 2, 3, 4):
    b.plot(rr, 2 ** (2 - rr), "o", color=c_scc, ms=6, zorder=4)
    b.text(rr + 0.07, 2 ** (2 - rr) + 0.07, f"×{2 ** (2 - rr):g}", fontsize=9.6, color=ink)
b.set_xticks([1, 2, 3, 4]); b.set_xticklabels(["1%", "2%", "3%", "4%"])
b.set_xlim(0.8, 4.4); b.set_ylim(0, 2.3)
b.set_xlabel("Discount rate", color=ink2, fontsize=10)
b.set_ylabel("SCC relative to its value at 2%", color=ink2, fontsize=10)
b.set_title("(b) Rule of thumb for discounting", loc="left", fontsize=10.8, color=ink)

fig.suptitle("Estimates of the social cost of carbon sit far above today's carbon prices", x=0.012, ha="left", color=ink, fontsize=12.5)
fig.tight_layout()
fig.savefig("assets/img/blog/2026-12-03-scc-numbers.png", dpi=170, facecolor=surf)
