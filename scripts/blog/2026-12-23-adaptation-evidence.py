"""(a) Pooled prevalence of response trajectories after potentially traumatic events
(Galatzer-Levy et al., 2018, doi:10.1016/j.cpr.2018.05.008) and (b) pooled correlations of
coping and threat appraisal with flood preparedness (Bamberg et al., 2017,
doi:10.1016/j.jenvp.2017.08.001), both as cited in Aziz and Anjum (2026, Nature Climate Change,
doi:10.1038/s41558-026-02804-9). Figure by Daeha Kim.
"""
import matplotlib.pyplot as plt

INK, INK2, GRID, SURF = "#0b0b0b", "#52514e", "#e4e3df", "#fcfcfb"
BLUE, RED, GREY = "#1f6fb2", "#c4412b", "#8a8883"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10.5, "axes.edgecolor": INK2,
                     "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2,
                     "figure.facecolor": SURF, "axes.facecolor": SURF})
fig, (a, b) = plt.subplots(1, 2, figsize=(11.2, 4.5), dpi=170, gridspec_kw={"width_ratios": [1.35, 1]})
traj = [("Resilience\n(little disturbance)", 65.7, 61.6, 69.8, BLUE), ("Recovery\n(distress, then back)", 20.8, 16.2, 25.8, INK2),
        ("Chronic distress", 10.6, 8.6, 12.7, RED), ("Delayed onset", 8.9, 5.3, 13.3, RED)]
for i, (lab, m, lo, hi, c) in enumerate(traj):
    y = 3 - i
    a.plot([lo, hi], [y, y], color=c, lw=2.4)
    a.plot(m, y, "o", color=c, ms=9)
    a.text(hi + 1.8, y, f"{m}%", va="center", fontsize=9.6, color=c)
a.set_yticks([3, 2, 1, 0], [t[0] for t in traj])
a.set_xlim(0, 82)
a.set_ylim(-0.6, 3.6)
a.set_xlabel("Share of exposed people (%), with 95% interval")
a.set_title("(a) After a traumatic event", loc="left", fontsize=11, color=INK)

b.barh([1, 0], [0.30, 0.23], color=[BLUE, GREY], height=0.5)
for y, v in ((1, 0.30), (0, 0.23)):
    b.text(v + 0.008, y, f"r = {v:.2f}", va="center", fontsize=9.6, color=INK)
b.set_yticks([1, 0], ["Coping appraisal\n“I can do something”", "Threat appraisal\n“It is dangerous”"])
b.set_xlim(0, 0.4)
b.set_ylim(-0.6, 1.6)
b.set_xlabel("Correlation with flood preparedness")
b.set_title("(b) What goes with preparing", loc="left", fontsize=11, color=INK)
for ax in (a, b):
    ax.grid(axis="x", color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    ax.tick_params(axis="y", length=0)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
fig.suptitle("Most people cope, and feeling able to act matters more than feeling afraid", x=0.012, ha="left",
             fontsize=13, color=INK, fontweight="bold")
fig.tight_layout(rect=(0, 0, 1, 0.96))
fig.savefig("assets/img/blog/2026-12-23-adaptation-evidence.png", facecolor=SURF)
