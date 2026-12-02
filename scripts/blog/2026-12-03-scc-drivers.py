# Figure 1 for the blog post on the social cost of carbon review (2026-12-03).
# Data: values reported in the text of Rising, Moore & Howard (2026), Nature Climate Change,
# doi:10.1038/s41558-026-02810-x ("Current state of knowledge" section).
# Drawn by Daeha Kim. Run from the repository root:
#   python scripts/blog/2026-12-03-scc-drivers.py
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ink, ink2, grid, surf = "#0b0b0b", "#52514e", "#e4e3df", "#fcfcfb"
up, down = "#c4412b", "#1f6fb2"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11})

effects = [("Damages that persist\nfor years", 80), ("Up-to-date climate\nscience", 75), ("Tipping points", 50),
           ("Nature cannot be\nreplaced by income", 40), ("Learning and\nadaptation", -20)]
shares = [("Market impacts of\ntemperature", 30), ("Non-market impacts\nof temperature", 29), ("Catastrophic risk\nand disasters", 18),
          ("Adaptation costs", 15), ("Sea-level rise", 7)]

fig, (a, b) = plt.subplots(1, 2, figsize=(9.6, 4.6), facecolor=surf, gridspec_kw={"width_ratios": [1.1, 1]})
for ax in (a, b):
    ax.set_facecolor(surf)
    for sp in ("top", "right", "left"): ax.spines[sp].set_visible(False)
    ax.spines["bottom"].set_color(ink2)
    ax.tick_params(colors=ink2, labelsize=9.5, left=False)
    ax.grid(axis="x", color=grid, lw=0.8, zorder=0)

y = range(len(effects))[::-1]
a.barh(list(y), [e[1] for e in effects], color=[up if e[1] > 0 else down for e in effects], height=0.6, zorder=2)
for yy, (n, v) in zip(y, effects):
    a.text(v + (3 if v > 0 else -3), yy, f"{v:+d}%".replace("-", "−"), va="center", ha="left" if v > 0 else "right", fontsize=9.6, color=ink)
a.axvline(0, color=ink2, lw=1, zorder=3)
a.set_yticks(list(y)); a.set_yticklabels([e[0] for e in effects], color=ink, fontsize=9.6)
a.set_xlim(-50, 100); a.set_xlabel("Average change in the SCC (%)", color=ink2, fontsize=10)
a.set_title("(a) Adding a model feature", loc="left", fontsize=10.8, color=ink)

y = range(len(shares))[::-1]
b.barh(list(y), [s[1] for s in shares], color="#8a8883", height=0.6, zorder=2)
for yy, (n, v) in zip(y, shares):
    b.text(v + 0.8, yy, f"{v}%", va="center", fontsize=9.6, color=ink)
b.set_yticks(list(y)); b.set_yticklabels([s[0] for s in shares], color=ink, fontsize=9.6)
b.set_xlim(0, 36); b.set_xlabel("Share of total damages (%)", color=ink2, fontsize=10)
b.set_title("(b) Where the damages come from", loc="left", fontsize=10.8, color=ink)

fig.suptitle("What moves the social cost of carbon", x=0.012, ha="left", color=ink, fontsize=12.5)
fig.tight_layout()
fig.savefig("assets/img/blog/2026-12-03-scc-drivers.png", dpi=170, facecolor=surf)
