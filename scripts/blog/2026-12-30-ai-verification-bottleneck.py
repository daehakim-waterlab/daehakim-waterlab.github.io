"""Figures for the post on AI, "everybody could become a PI" and verification.

Figure 1: survey shares from Google's "AI in Science" summary (December 2026) and
          submissions to three AI conferences (Google Research, Deep Review post).
Figure 2: share of floods missed and of false alarms for one flood model under
          three evaluation rules (Li et al. 2026, Journal of Hydrology X).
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
OUT = "assets/img/blog/2026-12-30-"

# ---------------------------------------------------------------- Figure 1
fig, (a, b) = plt.subplots(1, 2, figsize=(11.2, 4.8), width_ratios=[1.45, 1])
items = [
    ("Spend over a quarter of the time\nsaved on checking AI output", 50),
    ("Think low-quality papers\nare rising", 49),
    ("Feel nudged toward safer,\nbenchmarked problems", 38),
    ("Report a growing backlog of\nuntested hypotheses", 37),
    ("Main bottleneck has moved to\nexperiments, validation, writing", 36),
]
y = range(len(items))[::-1]
a.barh(list(y), [v for _, v in items], color=BLUE, height=0.58)
for yi, (_, v) in zip(y, items):
    a.text(v + 1, yi, f"{v}%", va="center", color=INK, fontweight="bold",
           bbox=dict(facecolor=SURF, edgecolor="none", pad=1.5))
a.set_yticks(list(y), [t for t, _ in items], color=INK)
a.set_xlim(0, 60)
a.set_xlabel("Share of surveyed scientists (%)")
a.tick_params(length=0)
a.xaxis.grid(True, color=GRID)
a.set_axisbelow(True)
a.set_title("(a) What scientists report", loc="left", fontsize=11)

yrs, sub = ["2023", "2024", "2025", "2026"], [23, 32, 45, 74]
b.bar(yrs, sub, color=[GREY, GREY, GREY, RED], width=0.6)
for i, v in enumerate(sub):
    b.text(i, v + 1.5, f"{v}", ha="center", color=INK, fontweight="bold")
b.set_ylim(0, 85)
b.set_ylabel("Submissions (thousands)")
b.tick_params(length=0)
b.yaxis.grid(True, color=GRID)
b.set_axisbelow(True)
b.set_title("(b) Papers sent to three AI conferences", loc="left", fontsize=11)
fig.suptitle("More is being produced, and more has to be checked", x=0.012, ha="left",
             fontsize=13, fontweight="bold")
fig.tight_layout(rect=(0, 0, 1, 0.96), w_pad=3)
fig.savefig(OUT + "checking-bottleneck.png", dpi=170)
plt.close(fig)

# ---------------------------------------------------------------- Figure 2
rules = ["Model's own threshold,\nwithin 2 days (2024 paper)",
         "Observed threshold,\nwithin 2 days",
         "Observed threshold,\nsame day"]
cols = ["#a9c8e3", "#5b9bd0", "#154d7d"]
missed = [[66, 79, 86], [78, 83, 84], [94, 95, 94]]
false = [[68, 79, 83], [77, 93, 96], [93, 98, 99]]
fig, axes = plt.subplots(1, 2, figsize=(11.2, 4.8), sharey=True)
w = 0.26
for ax, data, title in ((axes[0], missed, "(a) Floods the model missed"),
                        (axes[1], false, "(b) Predicted floods that were false alarms")):
    for k, vals in enumerate(data):
        xs = [i + (k - 1) * w for i in range(3)]
        ax.bar(xs, vals, width=w * 0.92, color=cols[k], label=rules[k])
        for x, v in zip(xs, vals):
            ax.text(x, v + 1.5, str(v), ha="center", fontsize=9.5, color=INK,
                    bbox=dict(facecolor=SURF, edgecolor="none", pad=0.8))
    ax.set_xticks(range(3), ["10-year flood", "50-year flood", "100-year flood"],
                  color=INK)
    ax.set_ylim(0, 108)
    ax.set_yticks(range(0, 101, 20))
    ax.tick_params(length=0)
    ax.yaxis.grid(True, color=GRID)
    ax.set_axisbelow(True)
    ax.set_title(title, loc="left", fontsize=11)
axes[0].set_ylabel("Share (%)")
h, l = axes[0].get_legend_handles_labels()
fig.legend(h, l, loc="lower center", ncol=3, frameon=False, fontsize=10)
fig.suptitle("One model, three ways to count a correct flood prediction",
             x=0.012, ha="left", fontsize=13, fontweight="bold")
fig.tight_layout(rect=(0, 0.1, 1, 0.96), w_pad=3)
fig.savefig(OUT + "flood-model-scoring.png", dpi=170)
