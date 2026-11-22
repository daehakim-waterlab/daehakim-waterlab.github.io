# Figure 1 for the blog post "Smarter AI or better-organized AI?" (2026-11-23).
# A schematic of the "organizational scaling laws" described in Imas, Koh & Legg (2026),
# "The economics of intelligence", DeepMind Institute essay.
# The curves are illustrative only. They use a simple made-up form,
# output per worker = A * n**0.4 / (1 + n / K)**0.8, which peaks at n = K,
# and are NOT taken from the authors' model.
# Drawn by Daeha Kim. Run from the repository root:
#   python scripts/blog/2026-11-23-org-scaling.py
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ink, ink2, grid, surf = "#0b0b0b", "#52514e", "#e4e3df", "#fcfcfb"
blue, red, grey = "#1f6fb2", "#c4412b", "#8a8883"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11})

n = np.logspace(0, 3, 400)  # firm size: 1 to 1000 workers


def f(x, A, K):
    return A * x ** 0.4 / (1 + x / K) ** 0.8


def y(A, K):
    return f(n, A, K)


def peak(ax, A, K, col):
    ax.plot([K], [f(K, A, K)], "o", color=col, ms=6, zorder=4)


fig, (a, b) = plt.subplots(1, 2, figsize=(9.4, 4.4), facecolor=surf, sharey=True)
for ax in (a, b):
    ax.set_facecolor(surf)
    for sp in ("top", "right"): ax.spines[sp].set_visible(False)
    for sp in ("left", "bottom"): ax.spines[sp].set_color(ink2)
    ax.tick_params(colors=ink2, labelsize=9.5)
    ax.grid(axis="y", color=grid, lw=0.8, zorder=0)
    ax.set_xscale("log")
    ax.set_xlim(1, 1000)
    ax.set_xticks([1, 10, 100, 1000]); ax.set_xticklabels(["1", "10", "100", "1000"])
    ax.set_xlabel("Size of the organization (workers or agents)", color=ink2, fontsize=10)
a.set_ylim(0, 4.4); a.set_yticks([])
a.set_ylabel("Output per worker (illustrative)", color=ink2, fontsize=10)

# (a) competence raises the level, the best size stays the same
a.plot(n, y(1.0, 6), color=grey, lw=2.2, zorder=3)
a.plot(n, y(1.8, 6), color=blue, lw=2.2, zorder=3)
peak(a, 1.0, 6, grey); peak(a, 1.8, 6, blue)
a.axvline(6, color=ink2, lw=0.8, ls=":", zorder=2)
a.text(6.6, 4.3, "best size\nunchanged", color=ink2, fontsize=9, va="top")
a.text(1.15, 0.45, "today", color=grey, fontsize=9.5)
a.text(30, 2.1, "more competent agents", color=blue, fontsize=9.5)
x0 = 20
a.annotate("", (x0, f(x0, 1.8, 6) - 0.05), (x0, f(x0, 1.0, 6) + 0.05),
           arrowprops=dict(arrowstyle="->", color=ink, lw=1.2))
a.set_title("(a) Competence raises the level", loc="left", fontsize=11, color=ink)

# (b) coordination moves the best size, and past a threshold removes the ceiling
b.plot(n, 1.0 * n ** -0.12, color=grey, lw=1.8, ls="--", zorder=3)
b.plot(n, y(1.0, 6), color=grey, lw=2.2, zorder=3)
b.plot(n, y(1.0, 60), color=blue, lw=2.2, zorder=3)
b.plot(n, 0.85 * n ** 0.22, color=red, lw=2.4, zorder=3)
peak(b, 1.0, 6, grey); peak(b, 1.0, 60, blue)
b.text(1.15, 0.25, "poor coordination: solo work wins", color=grey, fontsize=8.8)
b.text(14, 1.2, "today", color=grey, fontsize=9.5)
b.text(25, 3.35, "better coordination:\nbigger best size", color=blue, fontsize=9.5, ha="center")
b.text(300, 4.3, "past the threshold:\nbigger is always better", color=red, fontsize=9.5, ha="right", va="top")
b.set_title("(b) Coordination sets the scale", loc="left", fontsize=11, color=ink)

fig.suptitle("Organizational scaling: a sketch of the idea", x=0.012, ha="left", fontsize=12.5, color=ink, fontweight="bold")
fig.tight_layout(rect=(0, 0, 1, 0.95))
fig.savefig("assets/img/blog/2026-11-23-org-scaling.png", dpi=170, facecolor=surf)
