"""Where AI enters the assessment chain, and the responses discussed in McGee et al. (2026).
Text paraphrased from the white paper. Figure by Daeha Kim.
"""
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

INK, INK2, GRID, SURF = "#0b0b0b", "#52514e", "#e4e3df", "#fcfcfb"
BLUE, RED, GREY = "#1f6fb2", "#c4412b", "#8a8883"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10})
stages = [
    ("1. Work is produced", "AI can produce a polished\nanswer without the learning\nit is meant to show",
     "Look at the process:\ndrafts, revisions,\ndialogue, live tasks"),
    ("2. Work is scored", "Construct-irrelevant variance\n(e.g. rewarding language,\nnot reasoning); partial\ncoverage; rubric mismatch",
     "Validity evidence for\nAI scoring; tests across\ndiverse learners"),
    ("3. Results are\ninterpreted", "Models may not generalize\nto new contexts or to\ngroups missing from\ntraining data",
     "Many sources of evidence\nover time; context; limits\nof interpretation stated"),
    ("4. Decisions are made", "Fully automated high-stakes\ndecisions; passive data\ncollection and privacy",
     "Humans in the loop;\ntransparency; learners\ncontrol their data"),
]
fig, ax = plt.subplots(figsize=(10.4, 4.3), dpi=170)
fig.patch.set_facecolor(SURF)
ax.set_facecolor(SURF)
ax.set_xlim(0, 4)
ax.set_ylim(0, 1)
ax.axis("off")
for i, (head, risk, resp) in enumerate(stages):
    x = i + 0.06
    ax.add_patch(FancyBboxPatch((x, 0.80), 0.88, 0.12, boxstyle="round,pad=0.005,rounding_size=0.02",
                                fc=INK, ec="none"))
    ax.text(x + 0.44, 0.86, head, color="white", ha="center", va="center", fontsize=10.2, fontweight="bold")
    ax.add_patch(FancyBboxPatch((x, 0.43), 0.88, 0.32, boxstyle="round,pad=0.005,rounding_size=0.02",
                                fc="#f6e3df", ec=RED, lw=1.2))
    ax.text(x + 0.05, 0.72, "Risk with AI", color=RED, fontsize=9, fontweight="bold", va="top")
    ax.text(x + 0.05, 0.655, risk, color=INK, fontsize=9.6, va="top", linespacing=1.3)
    ax.add_patch(FancyBboxPatch((x, 0.05), 0.88, 0.32, boxstyle="round,pad=0.005,rounding_size=0.02",
                                fc="#dfe9f3", ec=BLUE, lw=1.2))
    ax.text(x + 0.05, 0.34, "Responsible response", color=BLUE, fontsize=9, fontweight="bold", va="top")
    ax.text(x + 0.05, 0.275, resp, color=INK, fontsize=9.6, va="top", linespacing=1.3)
    if i < 3:
        ax.annotate("", (i + 1.05, 0.86), (i + 0.95, 0.86),
                    arrowprops=dict(arrowstyle="-|>", color=INK2, lw=1.4))
fig.suptitle("Where AI enters assessment, and what responsible use looks like", x=0.012, ha="left",
             fontsize=13, color=INK, fontweight="bold")
fig.tight_layout(rect=(0, 0, 1, 0.95))
fig.savefig("assets/img/blog/2026-12-05-assessment-chain.png", facecolor=SURF)
