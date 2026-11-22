# Figure 2 for the blog post "Smarter AI or better-organized AI?" (2026-11-23).
# A map of the four capability regimes described in Imas, Koh & Legg (2026),
# "The economics of intelligence", DeepMind Institute essay. Summaries are in my own words.
# Drawn by Daeha Kim. Run from the repository root:
#   python scripts/blog/2026-11-23-agi-regimes.py
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

ink, ink2, grid, surf = "#0b0b0b", "#52514e", "#e4e3df", "#fcfcfb"
blue, red = "#1f6fb2", "#c4412b"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11})

fig, ax = plt.subplots(figsize=(8.6, 5.7), facecolor=surf)
ax.set_facecolor(surf)
ax.set_xlim(0, 10); ax.set_ylim(-0.2, 8.4)
ax.axis("off")

cells = [
    # x, y, face, title, lines
    (0.9, 0.6, "#ffffff", "Minimal AGI",
     "AI matches the average person\nacross tasks.\n\nFirms and headcounts look the same.\nWages move first: work that AI can\ndo is priced near the cost of\ncompute; specialists and managers\nearn more."),
    (5.4, 0.6, "#e8f0f8", "Supercompetent AI",
     "AI beats every expert at single\ntasks, but still coordinates poorly.\n\nMany lean, very productive firms;\ncheap goods without concentration.\nHuman value shifts to direction,\njudgment and coordination."),
    (0.9, 4.55, "#f8ebe8", "Supercooperative AI",
     "AI is only average at single tasks,\nbut teams of agents scale well.\n\nA sudden shift: a few large AI firms\ntake over big standardized markets;\nwages drop; people move into niche\nand human-centered work."),
    (5.4, 4.55, "#efe7f2", "Superintelligence (ASI)",
     "Both thresholds crossed.\n\nAI firms serve big and small\nmarkets alike. Spending may flow\nto the relational sector, where a\nhuman being involved is part of\nwhat people value."),
]
for x, y, fc, title, body in cells:
    ax.add_patch(FancyBboxPatch((x, y), 4.1, 3.3, boxstyle="round,pad=0.02,rounding_size=0.15",
                                fc=fc, ec=ink2, lw=1))
    ax.text(x + 0.2, y + 3.1, title, fontsize=11.5, fontweight="bold", color=ink, va="top")
    ax.text(x + 0.2, y + 2.6, body, fontsize=9.1, color=ink2, va="top", linespacing=1.35)

# axes arrows
ax.annotate("", (9.95, 0.3), (0.9, 0.3), arrowprops=dict(arrowstyle="->", color=blue, lw=1.8))
ax.text(5.4, -0.02, "Competence of a single agent  →  smooth, gradual change", color=blue, fontsize=9.6, ha="center", va="center")
ax.annotate("", (0.55, 8.2), (0.55, 0.6), arrowprops=dict(arrowstyle="->", color=red, lw=1.8))
ax.text(0.25, 4.3, "Coordination among agents  →  abrupt change", color=red, fontsize=9.6, ha="center", va="center",
        rotation=90)
# threshold line
ax.plot([0.75, 9.95], [4.22, 4.22], color=red, lw=1.2, ls="--")
ax.text(9.95, 4.27, "supercooperative threshold", color=red, fontsize=8.4, ha="right", va="bottom")
ax.plot([5.2, 5.2], [0.45, 8.15], color=blue, lw=1.2, ls="--")
ax.text(5.2, 8.22, "supercompetent threshold", color=blue, fontsize=8.4, ha="center", va="bottom")

fig.suptitle("Four regimes of AI capability and what they do to the economy", x=0.012, ha="left",
             fontsize=12.5, color=ink, fontweight="bold")
fig.tight_layout(rect=(0, 0, 1, 0.95))
fig.savefig("assets/img/blog/2026-11-23-agi-regimes.png", dpi=170, facecolor=surf)
