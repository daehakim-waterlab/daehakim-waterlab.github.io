"""Situational Awareness LP, Letter 5 (24 Nov 2026) vs. the 2024 essay.
(a) The letter's estimates of the pace of overall AI progress relative to the 2024/25 baseline.
(b) AI lab revenue run rates: reported values, the 2024 essay's milestone and the letter's forecast.
Values as stated in Aschenbrenner (2024) and Situational Awareness LP (2026), plus one press report.
Figure by Daeha Kim.
"""
import matplotlib.pyplot as plt

INK, INK2, GRID, SURF = "#0b0b0b", "#52514e", "#e4e3df", "#fcfcfb"
BLUE, RED, GREY = "#1f6fb2", "#c4412b", "#8a8883"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10.5, "axes.edgecolor": INK2,
                     "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2,
                     "figure.facecolor": SURF, "axes.facecolor": SURF})
fig, (a, b) = plt.subplots(1, 2, figsize=(10.4, 4.6), dpi=170)

# (a) pace of progress
a.axhline(1, color=GREY, lw=1.6, ls="--")
a.text(2024.05, 0.95, "2024 essay: trend pace (1×)\nuntil AI automates AI research", color=GREY, fontsize=8.6, va="top")
t = [2025.8, 2026.3, 2026.65, 2026.95]
v = [1.05, 1.2, 1.5, 2.0]
a.plot(t, v, color=RED, lw=2, marker="o", ms=6, label="Letter's estimates, 2025–26")
a.vlines(2026.3, 1.15, 1.25, color=RED, lw=2)
a.fill_between([2027, 2028], 1.5, 6, color=RED, alpha=0.12, lw=0)
a.hlines(3, 2027, 2028, color=RED, lw=2.6)
a.text(2027.5, 3.25, "2027 average:\n~3× (1.5–6×)", color=RED, ha="center", fontsize=8.8)
a.vlines(2028.0, 5, 10, color=RED, lw=4)
a.text(2027.93, 7.0, "end-2027\n5–10×+", color=RED, ha="right", fontsize=8.8, va="center")
a.scatter([2026.8], [2.0], s=55, facecolor="none", edgecolor=BLUE, lw=1.8, zorder=6, label="METR estimate for one lab, Oct 2026")
a.set_yscale("log")
a.set_ylim(0.7, 12)
a.set_yticks([1, 2, 3, 5, 10])
a.set_yticklabels(["1×", "2×", "3×", "5×", "10×"])
a.minorticks_off()
a.set_xlim(2024, 2028.3)
a.set_xticks([2024, 2025, 2026, 2027, 2028])
a.set_ylabel("Pace of AI progress vs. 2024–25 baseline")
a.set_title("(a) Is AI progress speeding up?", loc="left", fontsize=11, color=INK)
a.legend(frameon=False, fontsize=8.6, loc="upper left", bbox_to_anchor=(0, 0.86))
a.grid(color=GRID, lw=0.8)

# (b) revenue run rates, billions of US dollars
b.scatter([2024.12], [2], s=55, color=GREY, zorder=5)
b.text(2024.2, 1.2, "OpenAI ~\\$2B\n(Feb 2024)", color=GREY, fontsize=8.6)
b.plot([2025.0, 2026.8], [1, 81], color=BLUE, lw=2, marker="o", ms=6)
b.text(2025.1, 0.55, "Anthropic \\$1B\n(early 2025)", color=BLUE, fontsize=8.6)
b.text(2026.88, 70, "Anthropic\n\\$81B\n(Oct 2026)", color=BLUE, fontsize=8.6, ha="left", va="top")
b.scatter([2026.5], [100], s=80, facecolor="none", edgecolor=GREY, lw=1.8, zorder=4)
b.text(2025.55, 420, "2024 essay: one company\nat \\$100B by ~mid-2026", color=GREY, fontsize=8.6, ha="center")
b.annotate("", (2026.47, 112), (2025.75, 380), arrowprops=dict(arrowstyle="-", color=GREY, lw=0.8))
b.vlines(2027.95, 500, 3000, color=RED, lw=4)
b.scatter([2027.95], [1000], s=70, color=RED, zorder=5)
b.text(2027.85, 1500, "Letter: labs >\\$1T\nby end-2027 (range\n\\$0.5T to several T)", color=RED, fontsize=8.6, ha="right", va="center")
b.vlines(2027.6, 120, 200, color=GREY, lw=4)
b.text(2027.6, 250, "Market view of\nAnthropic, end-2027", color=GREY, fontsize=8.6, ha="center", va="bottom")
b.set_yscale("log")
b.set_ylim(0.3, 6000)
b.set_xlim(2024, 2028.3)
b.set_xticks([2024, 2025, 2026, 2027, 2028])
b.set_yticks([1, 10, 100, 1000])
b.set_yticklabels(["\\$1B", "\\$10B", "\\$100B", "\\$1T"])
b.minorticks_off()
b.set_ylabel("Annualized revenue (US dollars)")
b.set_title("(b) AI lab revenue: reported and forecast", loc="left", fontsize=11, color=INK)
b.grid(color=GRID, lw=0.8)
for ax in (a, b):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
fig.suptitle("What the 2026 letter adds: faster progress and a trillion dollars of revenue", x=0.012,
             ha="left", fontsize=13, color=INK, fontweight="bold")
fig.tight_layout(rect=(0, 0, 1, 0.94))
fig.savefig("assets/img/blog/2026-12-05-sa-letter.png", facecolor=SURF)
