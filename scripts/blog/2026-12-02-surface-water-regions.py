# Figure 1 for the blog post on the 2023-2024 global surface water decline (2026-12-02).
# Data: values printed in Fig. 2C and 2D of Zhang et al. (2026), doi:10.1126/science.aei2575.
# Drawn by Daeha Kim. Run from the repository root:
#   python scripts/blog/2026-12-02-surface-water-regions.py
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ink, ink2, grid, surf = "#0b0b0b", "#52514e", "#e4e3df", "#fcfcfb"
c_q, c_s = "#1f6fb2", "#c98a1b"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11})

# region: (streamflow %, sd, storage %, sd, streamflow contribution, sd, storage contribution, sd)
d = {
    "South America": (-17.8, 4.8, -16.5, 3.6, -70.4, 4.2, -5.1, 1.1),
    "North America": (-7.3, 0.9, -20.6, 5.0, -10.2, 3.5, -45.1, 11.0),
    "Asia": (-1.2, 1.3, 0.1, 3.7, -2.6, 4.4, 0.0, 1.3),
    "Africa": (-1.0, 2.9, 31.3, 20.7, -1.3, 3.4, 12.9, 8.6),
    "Siberia": (-1.0, 0.5, 5.5, 3.4, -1.2, 0.7, 5.5, 3.5),
    "Arctic": (3.5, 4.3, -15.2, 3.0, 1.5, 1.7, -16.9, 3.4),
    "Europe": (4.1, 1.4, -11.9, 2.5, 3.8, 0.9, -14.1, 3.0),
    "Australia": (7.7, 3.3, -5.0, 3.1, 9.1, 2.8, -0.4, 0.2),
}
names = list(d)
v = np.array([d[k] for k in names])
y = np.arange(len(names))[::-1]

fig, axs = plt.subplots(1, 2, figsize=(9.4, 4.9), facecolor=surf, sharey=True)
for ax, (i, j), title, xl in zip(
    axs, ((0, 2), (4, 6)),
    ("(a) Change within each region", "(b) Share of the gross global change"),
    ("Anomaly from the 1991–2020 mean (%)", "Share of all gains and losses (%)")):
    ax.set_facecolor(surf)
    for sp in ("top", "right", "left"): ax.spines[sp].set_visible(False)
    ax.spines["bottom"].set_color(ink2)
    ax.tick_params(colors=ink2, labelsize=9.5, left=False)
    ax.grid(axis="x", color=grid, lw=0.8, zorder=0)
    ax.axvline(0, color=ink2, lw=1, zorder=1)
    ax.errorbar(v[:, i], y + 0.14, xerr=v[:, i + 1], fmt="o", color=c_q, ms=6.5, lw=1.6, zorder=3, label="Streamflow")
    ax.errorbar(v[:, j], y - 0.14, xerr=v[:, j + 1], fmt="s", color=c_s, ms=5.8, lw=1.6, zorder=3, label="Lake and reservoir storage")
    ax.set_title(title, loc="left", fontsize=10.8, color=ink)
    ax.set_xlabel(xl, color=ink2, fontsize=10)
axs[0].set_yticks(y); axs[0].set_yticklabels(names, color=ink, fontsize=10)
axs[0].set_ylim(-0.6, len(names) - 0.4)
axs[1].annotate("70.4%", (-70.4, y[0] + 0.14), (-70.4, y[0] - 0.42), ha="center", fontsize=9.2, color=c_q)
axs[1].annotate("45.1%", (-45.1, y[1] - 0.14), (-45.1, y[1] - 0.70), ha="center", fontsize=9.2, color=c_s)
h, l = axs[0].get_legend_handles_labels()
fig.suptitle("Where the surface water went missing, 2023–2024", x=0.012, ha="left", color=ink, fontsize=12.5)
fig.tight_layout(rect=(0, 0.06, 1, 1))
fig.legend(h, l, frameon=False, fontsize=9.5, loc="lower center", ncol=2, labelcolor=ink)
fig.savefig("assets/img/blog/2026-12-02-surface-water-regions.png", dpi=170, facecolor=surf)
print("sum |contrib| flow, storage:", np.abs(v[:, 4]).sum().round(1), np.abs(v[:, 6]).sum().round(1),
      "| net:", v[:, 4].sum().round(1), v[:, 6].sum().round(1), "| net flow without S. America:", (v[:, 4].sum() + 70.4).round(1))
