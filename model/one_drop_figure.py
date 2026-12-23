"""Figure for Section 8: the worked example, and how success depends on the amount of Flood water."""
import os, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
INK, SEC, GRID, BLUE, ORG = "#191919", "#666666", "#e7e7e7", "#257de0", "#f47230"
plt.rcParams.update({"font.size": 10, "axes.edgecolor": "#c2c2c2", "text.color": INK, "axes.labelcolor": SEC, "xtick.color": SEC, "ytick.color": SEC, "axes.spines.top": False, "axes.spines.right": False})
e = np.load("data/dem/one_drop_example.npz"); s = np.load("data/dem/one_drop_ensemble.npz"); YR = 365.25*86400
fig, (a, b) = plt.subplots(2, 1, figsize=(9.5, 9), constrained_layout=True); mi = e["x"]/1609.34
a.plot(mi, e["rim"], color="#9c9c9c", lw=1); a.plot(mi, e["z0"], color=BLUE, lw=2, ls="--"); a.plot(mi, e["bed"], color=ORG, lw=2)
a.text(3, 2330, "Plateau before the canyon (reconstructed)", color=SEC); a.text(25, 1790, "Valley floor (assumed)"); a.text(3, 610, "Riverbed today")
t, X = e["hist"][:, 0]/YR, e["hist"][:, 1]/1609.34
for yr in (1, 2, 3, 4, 6, 8):
    x = np.interp(yr, t, X); lo, hi = np.interp(x, mi, e["bed"]), np.interp(x, mi, e["z0"]); a.plot([x, x], [hi-54, hi], color=INK, lw=3); d = np.linspace(0, 224-x, 60); a.plot(x+d, np.interp(x+d, mi, e["bed"])+(hi-54-lo)*np.exp(-d*1.609*.02), color=INK, lw=1, ls=":"); a.text(x+2, hi+35, f"{yr} yr", va="center")
a.set(ylim=(200, 2500), xlim=(0, 224), xlabel="River miles below the Little Colorado confluence (lake at left, Grand Wash Cliffs at right)", ylabel="Elevation (m)")
a.set_title(f"With 300,000 km³ of Flood water the cut reaches the lake in {t[-1]:.1f} years,\nif boulders start at 0.65 m and grind down by 2% per km", loc="left", fontsize=11, fontweight="bold")
ed = np.array([1e4, 2e4, 5e4, 1e5, 2e5, 5e5, 1e6]); v, ok = s["VF"], s["ok"]; pc = [100*ok[(v >= l) & (v < u)].mean() for l, u in zip(ed[:-1], ed[1:])]
bars = b.bar(range(6), pc, width=.7, color=BLUE)
for i, p in enumerate(pc): b.text(i, p+.8, f"{p:.0f}%", ha="center")
b.set(xticks=range(6), xticklabels=["10,000-\n20,000", "20,000-\n50,000", "50,000-\n100,000", "100,000-\n200,000", "200,000-\n500,000", "500,000-\n1,000,000"], ylim=(0, max(pc)*1.25), xlabel="Flood water through the valley (km³)", ylabel="Runs that succeed within 100 years (%)")
b.set_title("Water decides it: almost no run works below 100,000 km³", loc="left", fontsize=11, fontweight="bold")
b.grid(axis="y", color=GRID, lw=.7); b.set_axisbelow(True); a.grid(axis="y", color=GRID, lw=.7); a.set_axisbelow(True)
fig.supxlabel("Scenario visualization under stated premises. Section 8; 2,000 runs, seed 11.", fontsize=8, color=SEC)
os.makedirs("outputs/phase2_years", exist_ok=True); fig.savefig("outputs/phase2_years/one_drop.png", dpi=130); print([round(p, 1) for p in pc])
