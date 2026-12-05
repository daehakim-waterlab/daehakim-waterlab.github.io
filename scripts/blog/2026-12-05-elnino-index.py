"""El Niño strength by two NOAA indices: the Oceanic Niño Index (ONI) and the relative ONI (RONI),
which subtracts the tropical-mean SST anomaly (L'Heureux et al. 2024). Data: NOAA CPC, downloaded at run time.
Figure by Daeha Kim.
"""
import urllib.request
import numpy as np
import matplotlib.pyplot as plt

INK, INK2, GRID, SURF = "#0b0b0b", "#52514e", "#e4e3df", "#fcfcfb"
BLUE, RED, GREY = "#1f6fb2", "#c4412b", "#8a8883"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10.5, "axes.edgecolor": INK2,
                     "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2,
                     "figure.facecolor": SURF, "axes.facecolor": SURF})
SEAS = ["DJF", "JFM", "FMA", "MAM", "AMJ", "MJJ", "JJA", "JAS", "ASO", "SON", "OND", "NDJ"]


def load(url, col):
    rows = urllib.request.urlopen(url).read().decode().split("\n")[1:]
    t, v = [], []
    for r in rows:
        p = r.split()
        if len(p) > col:
            t.append(int(p[1]) + (SEAS.index(p[0]) + 1) / 12)  # centre month of the season
            v.append(float(p[col]))
    return np.array(t), np.array(v)


t1, oni = load("https://www.cpc.ncep.noaa.gov/data/indices/oni.ascii.txt", 3)
t2, roni = load("https://www.cpc.ncep.noaa.gov/data/indices/RONI.ascii.txt", 2)

events = [("1982–83", 1982, 1983), ("1997–98", 1997, 1998), ("2015–16", 2015, 2016),
          ("2023–24", 2023, 2024), ("2026–27\n(so far)", 2026, 2027)]


def peak(t, v, a, b):
    m = (t >= a) & (t < b + 1)
    return v[m].max(), t[m][v[m].argmax()]


fig, (a, b) = plt.subplots(1, 2, figsize=(10.4, 4.5), dpi=170, gridspec_kw={"width_ratios": [1.6, 1]})
a.axhline(0, color=INK2, lw=0.8)
a.axhspan(0.5, 4, color=RED, alpha=0.04, lw=0)
a.plot(t1, oni, color=BLUE, lw=1.1, label="ONI (Niño 3.4 anomaly)")
a.plot(t2, roni, color=RED, lw=1.1, alpha=0.85, label="Relative ONI (minus tropical mean)")
for lab, y0, y1 in events[:-1]:
    v, tt = peak(t1, oni, y0, y1)
    a.text(tt, v + 0.12, lab, ha="center", fontsize=8.4, color=INK2)
v, tt = peak(t1, oni, 2026, 2027)
a.text(tt - 0.3, v + 0.12, "2026", ha="right", fontsize=8.6, color=BLUE, fontweight="bold")
a.set_xlim(1950, 2028)
a.set_ylim(-2.6, 3.3)
a.set_ylabel("Index (°C, 3-month mean)")
a.set_title("(a) NOAA indices, 1950 to Sep–Nov 2026", loc="left", fontsize=11, color=INK)
a.legend(frameon=False, fontsize=8.6, loc="lower left")
a.grid(color=GRID, lw=0.8)

x = np.arange(len(events))
po = [peak(t1, oni, e[1], e[2])[0] for e in events]
pr = [peak(t2, roni, e[1], e[2])[0] for e in events]
w = 0.38
b.bar(x - w / 2, po, w, color=BLUE, label="ONI")
b.bar(x + w / 2, pr, w, color=RED, label="Relative ONI")
for i in range(len(events)):
    b.text(x[i] - w / 2, po[i] + 0.04, f"{po[i]:.2f}", ha="center", fontsize=7.8, color=BLUE)
    b.text(x[i] + w / 2, pr[i] + 0.04, f"{pr[i]:.2f}", ha="center", fontsize=7.8, color=RED)
b.set_xticks(x)
b.set_xticklabels([e[0] for e in events], fontsize=8.6)
b.set_ylim(0, 3.1)
b.set_ylabel("Peak 3-month index (°C)")
b.set_title("(b) Peak strength of major events", loc="left", fontsize=11, color=INK)
b.legend(frameon=False, fontsize=8.6, loc="upper left")
b.grid(axis="y", color=GRID, lw=0.8)
for ax in (a, b):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
fig.suptitle("A record El Niño by the standard index, less so relative to a warmer tropics", x=0.012, ha="left",
             fontsize=13, color=INK, fontweight="bold")
fig.tight_layout(rect=(0, 0, 1, 0.94))
fig.savefig("assets/img/blog/2026-12-05-elnino-index.png", facecolor=SURF)
print("ONI peaks", [round(p, 2) for p in po], "RONI peaks", [round(p, 2) for p in pr])
