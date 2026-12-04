"""Illustrative simulation: why single test events and AI-assisted products are weak evidence of learning,
and how many low-stakes observations can be combined into an inference with uncertainty.
Not data from the white paper. Figure by Daeha Kim.
"""
import numpy as np
import matplotlib.pyplot as plt

INK, INK2, GRID, SURF = "#0b0b0b", "#52514e", "#e4e3df", "#fcfcfb"
BLUE, RED, GREY = "#1f6fb2", "#c4412b", "#8a8883"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10.5, "axes.edgecolor": INK2,
                     "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2,
                     "figure.facecolor": SURF, "axes.facecolor": SURF})
rng = np.random.default_rng(7)
wk = np.linspace(0, 16, 400)
skill = 0.25 + 0.55 / (1 + np.exp(-(wk - 9) / 1.6))  # true, unobserved skill
f = lambda x: 0.25 + 0.55 / (1 + np.exp(-(x - 9) / 1.6))

fig, (a, b) = plt.subplots(1, 2, figsize=(10.4, 4.4), dpi=170, sharey=True)
for ax in (a, b):
    ax.plot(wk, skill, color=INK, lw=2.2, label="True skill (unobserved)")

# (a) snapshots and AI-assisted products
ex_w = np.array([8, 16])
ex = f(ex_w) + rng.normal(0, 0.07, 2)
a.errorbar(ex_w, ex, yerr=0.14, fmt="s", color=RED, ms=7, capsize=4, lw=1.5, label="Two exams (±measurement error)")
pw = np.array([3, 6, 10, 13])
prod = 0.88 + rng.normal(0, 0.03, 4)
a.scatter(pw, prod, s=55, color=GREY, marker="D", zorder=5, label="Graded final products, AI-assisted")
a.set_title("(a) Snapshots and finished products", loc="left", fontsize=11, color=INK)

# (b) many low-stakes observations -> inference
ow = np.sort(rng.uniform(0.5, 16, 34))
obs = f(ow) + rng.normal(0, 0.12, ow.size)
b.scatter(ow, obs, s=18, color=BLUE, alpha=0.55, label="Low-stakes process evidence")
h = 1.6
w = np.exp(-0.5 * ((wk[:, None] - ow[None, :]) / h) ** 2)
est = (w * obs).sum(1) / w.sum(1)
neff = w.sum(1) ** 2 / (w ** 2).sum(1)
se = 0.12 / np.sqrt(neff)
b.fill_between(wk, est - 2 * se, est + 2 * se, color=BLUE, alpha=0.18, lw=0)
b.plot(wk, est, color=BLUE, lw=2, ls="--", label="Inferred trajectory (±2 SE)")
b.set_title("(b) Accumulated evidence over time", loc="left", fontsize=11, color=INK)

for ax in (a, b):
    ax.set_xlim(0, 16.5)
    ax.set_ylim(0, 1.05)
    ax.set_xticks([0, 4, 8, 12, 16])
    ax.set_xlabel("Week of the semester")
    ax.grid(color=GRID, lw=0.8)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
a.set_ylabel("Skill or score (0–1)")
a.legend(frameon=False, fontsize=8.6, loc="lower right")
b.legend(frameon=False, fontsize=8.6, loc="upper left")
fig.suptitle("A test event versus a system of evidence (illustrative simulation)", x=0.012, ha="left",
             fontsize=13, color=INK, fontweight="bold")
fig.tight_layout(rect=(0, 0, 1, 0.94))
fig.savefig("assets/img/blog/2026-12-05-assessment-evidence.png", facecolor=SURF)
