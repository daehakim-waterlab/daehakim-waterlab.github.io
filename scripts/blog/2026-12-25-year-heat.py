"""(a) Monthly global surface air temperature anomalies and (b) daily sea surface temperature
(60S-60N), 2026 against earlier years. Data: ERA5 daily series from the Copernicus Climate
Change Service / ECMWF Climate Pulse, downloaded when the script runs. Figure by Daeha Kim.
"""
import csv
import datetime as dt
import subprocess
from collections import defaultdict

import matplotlib.pyplot as plt

INK, INK2, GRID, SURF = "#0b0b0b", "#52514e", "#e4e3df", "#fcfcfb"
BLUE, RED, GREY = "#1f6fb2", "#c4412b", "#c9c7c1"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10.5, "axes.edgecolor": INK2,
                     "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2,
                     "figure.facecolor": SURF, "axes.facecolor": SURF})
END = "2026-12-22"
BASE = "https://sites.ecmwf.int/data/climatepulse/data/series/era5_daily_series_"


def load(name):
    """Rows of (date, value, anomaly) up to END."""
    txt = subprocess.run(["curl", "-sfL", "--compressed", BASE + name], capture_output=True, text=True, check=True).stdout
    rows = csv.DictReader(x for x in txt.splitlines() if not x.startswith("#"))
    col = "2t" if name.startswith("2t") else "sst"
    out = [(dt.date.fromisoformat(r["date"]), float(r[col]), float(r["ano_91-20"])) for r in rows if r["date"] <= END]
    assert out[-1][0].isoformat() == END, "incomplete download"
    return out


t, s = load("2t_global.csv"), load("sst_60S-60N_ocean.csv")
fig, (a, b) = plt.subplots(1, 2, figsize=(11.2, 4.9), dpi=170)

days = defaultdict(list)
for d, _, ano in t:
    days[d.year, d.month].append(ano)
mon = {y: {m: sum(days[y, m]) / len(days[y, m]) for m in range(1, 13)} for y in range(1979, 2027)}
months = list(range(1, 13))
for y in range(1979, 2026):
    a.plot(months, list(mon[y].values()), color=GREY, lw=0.8, alpha=0.75, zorder=1)
a.plot(months, list(mon[2024].values()), color=BLUE, lw=2.2, zorder=3)
a.plot(months[:11], [mon[2026][m] for m in months[:11]], color=RED, lw=2.6, zorder=4)
a.plot([11, 12], [mon[2026][11], mon[2026][12]], color=RED, lw=1.6, ls=":", zorder=4)
a.plot(12, mon[2026][12], "o", mfc=SURF, mec=RED, mew=1.6, ms=6, zorder=5)
a.annotate(f"Nov 2026\n+{mon[2026][11]:.2f}°C", (11, mon[2026][11]), xytext=(9.0, 1.13), fontsize=9.4, color=RED,
           ha="center", va="center")
a.text(2.0, mon[2024][2] + 0.09, "2024", color=BLUE, fontsize=10, ha="center", fontweight="bold")
a.text(1.1, -0.72, "gray: 1979–2023 and 2025", color=INK2, fontsize=8.8)
a.set_xticks(range(1, 13), list("JFMAMJJASOND"))
a.set_xlim(0.7, 12.4)
a.set_ylim(-0.85, 1.3)
a.set_ylabel("Difference from 1991–2020 (°C)")
a.set_title("(a) Global air temperature, monthly", loc="left", fontsize=11, color=INK)

sst = defaultdict(list)
for d, v, _ in s:
    if (d.month, d.day) != (2, 29):
        sst[d.year].append(v)
for y in range(1979, 2026):
    b.plot(range(1, len(sst[y]) + 1), sst[y], color=GREY, lw=0.7, alpha=0.75, zorder=1)
b.plot(range(1, 366), sst[2024], color=BLUE, lw=2.0, zorder=3)
b.plot(range(1, len(sst[2026]) + 1), sst[2026], color=RED, lw=2.4, zorder=4)
start = dt.date(2026, 6, 17).timetuple().tm_yday
b.axvline(start, color=INK2, lw=0.9, ls="--", zorder=2)
b.text(start - 4, 19.72, "from 17 June: a record\nfor the date, every day", ha="right", fontsize=8.8, color=INK2)
b.text(352, sst[2026][-1] + 0.07, "2026", color=RED, fontsize=10, ha="center", fontweight="bold")
b.text(352, sst[2024][350] - 0.13, "2024", color=BLUE, fontsize=10, ha="center", fontweight="bold")
b.set_xticks([1, 60, 121, 182, 244, 305], ["Jan", "Mar", "May", "Jul", "Sep", "Nov"])
b.set_xlim(1, 366)
b.set_ylabel("Sea surface temperature (°C)")
b.set_title("(b) Sea surface temperature, daily (60°S–60°N)", loc="left", fontsize=11, color=INK)
for ax in (a, b):
    ax.grid(axis="y", color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
fig.suptitle("2026 began as an ordinary recent year and ended off the chart", x=0.012, ha="left", fontsize=13,
             color=INK, fontweight="bold")
fig.tight_layout(rect=(0, 0, 1, 0.96))
fig.savefig("assets/img/blog/2026-12-25-year-heat.png", facecolor=SURF)
