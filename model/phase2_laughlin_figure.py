"""Section 11N figure: the long profile extended from the Little Colorado confluence to Laughlin, NV, and the
knickpoint run on it with the three corrections to model/phase2_knickpoint.py switched on one at a time."""
import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
import model.phase2_knickpoint as k

d = np.load("data/dem/phase2_profile_modern.npz"); mile, zm, z0 = d["mile"], d["z_modern"], d["z_precanyon_closing"]
STD = 61.5   # confluence = standard river mile ~61.5 below Lees Ferry
marks = {"Diamond Ck": 166.5, "Pearce Ferry": 223.5, "Hoover Dam": 291.0, "Davis Dam / Laughlin": 356.5}
res = [(0, 236.5, "Lake Mead surface (DEM)"), (302.5, 356.0, "Lake Mohave surface (DEM)")]

fig, ax = plt.subplots(1, 2, figsize=(14, 5))
a = ax[0]
a.plot(mile + STD, z0, color="tab:brown", label="pre-canyon surface (closing reconstruction, R=10 km)")
a.plot(mile + STD, zm, color="tab:blue", label="modern DEM along traced river path")
if "z_bed_predam" in d.files:
    a.plot(mile + STD, d["z_bed_predam"], color="k", lw=.8, label="pre-1935 Lake Mead bed (USGS OFR 03-320), Section 11O")
for lo, hi, lab in res[1:]: pass
a.axvspan(236.5 + STD, 290.5 + STD, color="tab:cyan", alpha=.15, label="reservoir: DEM is water surface, not bed")
a.axvspan(302.5 + STD, 356.0 + STD, color="tab:cyan", alpha=.15)
for n, m in marks.items():
    a.axvline(m + STD, color="grey", lw=.6, ls=":"); a.text(m + STD, 2150, n, rotation=90, va="top", ha="right", fontsize=8)
a.set_xlabel("standard river mile (below Lees Ferry)"); a.set_ylabel("elevation (m)")
a.set_title("Long profile, confluence to Laughlin, NV (359 mi)"); a.legend(fontsize=7, loc="lower left")

a = ax[1]
runs = [("legacy code (all three bugs)", dict(fix_units=False, fix_face=False, drain_lake=False), "tab:red", "--"),
        ("units + face fixed, lake never drains", dict(drain_lake=False), "tab:orange", "-."),
        ("all fixed: lake drains, no inflow", dict(), "tab:green", "-")]
for lab, kw, c, ls in runs:
    r = k.run(weeks=8, Pc_kWm2=0.3, **kw); a.plot(r["t_days"], r["x_knick"] + STD, c=c, ls=ls, label=lab)
r = k.run(weeks=8, Pc_kWm2=22.4); a.plot(r["t_days"], r["x_knick"] + STD, c="tab:blue", label="typical jointed rock (Pc=22.4)")
for n, m in marks.items(): a.axhline(m + STD, color="grey", lw=.6, ls=":"); a.text(55.5, m + STD, n, ha="right", va="bottom", fontsize=8)
a.set_xlabel("day"); a.set_ylabel("knickpoint position (standard river mile)")
a.set_title("Knickpoint, fault-gouge case (Pc=0.3 kW/m2)"); a.legend(fontsize=7, loc="center right")
fig.suptitle("Scenario visualization under stated premises. Section 11N: extended to Laughlin; three code errors corrected", fontsize=10)
fig.tight_layout(); fig.savefig("outputs/phase1_days/phase2_laughlin.png", dpi=110); print("saved")
