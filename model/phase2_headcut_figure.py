"""Figure for Section 11T: headcut retreat (example run) and which erosion rates work (ensemble)."""
import os, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from model.phase2_headcut import f_niagara
INK, SEC, GRID, BLUE, ORG = "#191919", "#666666", "#e7e7e7", "#257de0", "#f47230"
plt.rcParams.update({"font.size": 10, "axes.edgecolor": "#c2c2c2", "text.color": INK, "axes.labelcolor": SEC, "xtick.color": SEC, "ytick.color": SEC, "axes.spines.top": False, "axes.spines.right": False})
e = np.load("data/dem/phase2_headcut_example.npz"); s = np.load("data/dem/phase2_headcut_ensemble.npz"); YR = 365.25*86400
fig, (a, b) = plt.subplots(2, 1, figsize=(9.5, 9), constrained_layout=True); mi = e["x"]/1609.34
a.plot(mi, e["rim"], color="#9c9c9c", lw=1); a.plot(mi, e["z0"], color=BLUE, lw=2); a.plot(mi, e["bed"], color=ORG, lw=2)
a.text(3, 2330, "Plateau before the canyon (reconstructed)", color=SEC); a.text(3, 1630, "Valley floor (assumed)", color=INK); a.text(3, 610, "Riverbed today", color=INK)
t, X = e["hist"][:, 0]/YR, e["hist"][:, 1]/1609.34
for yr in (0.5, 1, 2, 3):
    x = np.interp(yr, t, X); lo, hi = np.interp(x, mi, e["bed"]), np.interp(x, mi, e["z0"]); a.plot([x, x], [lo, hi], color=INK, lw=2); a.text(x+2, (lo+hi)/2, f"{yr:g} yr", color=INK, va="center")
a.set(ylim=(200, 2500), xlim=(0, 224), xlabel="River miles below the Little Colorado confluence (lake at left, Grand Wash Cliffs at right)", ylabel="Elevation (m)")
a.set_title(f"Headcut retreats upstream and reaches the lake in {t[-1]:.1f} years,\nif 40,000 km³ of Flood water is added and rock cuts at Canyon Lake Gorge's rate", loc="left", fontsize=11, fontweight="bold")
ed = np.linspace(np.log10(f_niagara()), 0, 13); lf = np.log10(s["flood_f"]); n = np.histogram(lf, ed)[0]; c = (ed[1:]+ed[:-1])/2
b.bar(c, np.histogram(lf[s["flood_ok"]], ed)[0]/n*100, width=np.diff(ed)*.92, color=BLUE)
b.set(ylim=(0, 100), xlabel="Rock-cutting rate relative to Canyon Lake Gorge (log scale)", ylabel="Runs that succeed within 100 years (%)", xticks=[-4, -3, -2, -1, 0], xticklabels=["1/10,000", "1/1,000", "1/100", "1/10", "1"], xlim=(-4.25, .1))
b.text(ed[0], 7, "Niagara's rate", color=INK); b.text(0, 92, "Canyon Lake Gorge's rate", color=INK, ha="right")
b.set_title("Only rock cutting near Canyon Lake Gorge's rate works, even with Flood water.\nWith the lake alone, no run succeeds", loc="left", fontsize=11, fontweight="bold")
for ax in (a, b): ax.grid(axis="y", color=GRID, lw=.7); ax.set_axisbelow(True)
fig.supxlabel("Scenario visualization under stated premises. Section 11T; 2,000 runs, seed 11.", fontsize=8, color=SEC)
os.makedirs("outputs/phase2_years", exist_ok=True); fig.savefig("outputs/phase2_years/headcut_rebuild.png", dpi=130)
