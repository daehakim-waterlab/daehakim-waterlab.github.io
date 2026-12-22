"""A household facing flood risk, drawn along the exposure-mediator-response-outcome framework
of Aziz and Anjum (2026, Nature Climate Change, doi:10.1038/s41558-026-02804-9). The flood
example and the 'capacity gate' are this post's own illustration. Figure by Daeha Kim.
"""
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

INK, INK2, GRID, SURF = "#0b0b0b", "#52514e", "#e4e3df", "#fcfcfb"
BLUE, RED, GREY = "#1f6fb2", "#c4412b", "#8a8883"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10.5, "axes.edgecolor": INK2,
                     "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2,
                     "figure.facecolor": SURF, "axes.facecolor": SURF})
fig, ax = plt.subplots(figsize=(11.2, 4.9), dpi=170)
ax.set_xlim(0, 112)
ax.set_ylim(1, 44)
ax.axis("off")


def box(x, w, title, lines, col):
    ax.add_patch(FancyBboxPatch((x, 17), w, 22, boxstyle="round,pad=0,rounding_size=1.2", fc=SURF, ec=col, lw=1.8))
    ax.text(x + w / 2, 36.2, title, ha="center", va="center", fontsize=11, fontweight="bold", color=col)
    ax.text(x + w / 2, 26.6, "\n".join(lines), ha="center", va="center", fontsize=9.2, color=INK, linespacing=1.55)


box(1, 21, "Exposure", ["a flood, repeated", "flooding, or a new", "flood map"], INK2)
box(29, 23, "Mind", ["Is it serious?", "Can I do anything?", "What do neighbors do?", "What does home mean?"], BLUE)
box(64, 21, "Response", ["insure, flood-proof,", "evacuate, organize,", "move, or look away"], BLUE)
box(91, 20, "Outcome", ["safety, well-being,", "fairness, or harm", "shifted elsewhere"], INK2)
for x0, x1 in ((22.5, 28.5), (85.5, 90.5)):
    ax.annotate("", (x1, 28), (x0, 28), arrowprops=dict(arrowstyle="-|>", color=INK2, lw=1.8))
ax.annotate("", (63.5, 28), (52.5, 28), arrowprops=dict(arrowstyle="-|>", color=RED, lw=1.8, ls="-"))
ax.plot([58, 58], [20.5, 35.5], color=RED, lw=3.2)
ax.text(58, 41.6, "Capacity gate", ha="center", va="center", fontsize=10.5, color=RED, fontweight="bold")
ax.plot([58, 58], [36.5, 39.8], color=RED, lw=0.9)
ax.add_patch(FancyBboxPatch((1, 3), 110, 8.5, boxstyle="round,pad=0,rounding_size=1.2", fc=RED, ec="none", alpha=0.10))
ax.text(56, 7.2, "Surrounding conditions: income, home ownership, insurance, infrastructure, institutions, political voice",
        ha="center", va="center", fontsize=9.6, color=INK)
ax.annotate("", (58, 19.8), (58, 12), arrowprops=dict(arrowstyle="-|>", color=RED, lw=1.6))
fig.suptitle("Between wanting to act and acting stands capacity", x=0.012, ha="left", fontsize=13, color=INK,
             fontweight="bold")
fig.tight_layout(rect=(0, 0, 1, 0.98))
fig.savefig("assets/img/blog/2026-12-23-adaptation-capacity-gate.png", facecolor=SURF)
