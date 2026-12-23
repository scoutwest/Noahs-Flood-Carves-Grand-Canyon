"""Section 11S: canyon volume from the DEM, and what a correctly directed (upstream-retreating) headcut needs. ~20 s."""
import json, numpy as np, rasterio
from scipy import ndimage as ndi
import model.breach as b
out = {}
# --- canyon volume, Lees Ferry to Grand Wash Cliffs (closing surface minus modern; closing = lower rim = lower bound)
r = rasterio.open("data/dem/dem_12as_upper_basin.tif"); res = r.res[0]
i0, i1 = int((44.0-37.3)/res), int((44.0-35.2)/res); j0, j1 = int((115-114.4)/res), int((115-111.0)/res)
Z = r.read(1)[i0:i1, j0:j1].astype(float); la = 37.3-(np.arange(Z.shape[0])+.5)*res; lo = -114.4+(np.arange(Z.shape[1])+.5)*res
MLAT, MLON = 111320., 111320.*np.cos(np.radians(36.2)); cell = res*MLAT*res*MLON
LA, LO = np.meshgrid(la, lo, indexing="ij"); riv = np.load("data/dem/phase2_path_latlon.npy")
box = (LO > -113.97) & (LO < -111.55) & (LA > 35.6) & (LA < 36.87)
seed = tuple(int(x) for x in ((37.3-36.1401)/res, (-111.816+114.4)/res))
for R, D in ((5, 120), (10, 120), (10, 250), (15, 250)):
    ry, rx = [2*int(round(R*1000/(res*m)))+1 for m in (MLAT, MLON)]
    cl = ndi.minimum_filter(ndi.maximum_filter(Z, size=(ry, rx)), size=(ry, rx)); dep = cl-Z
    lab, _ = ndi.label((dep > D) & box, np.ones((3, 3)))
    m = lab == lab[max(range(seed[0]-4, seed[0]+5), key=lambda i: dep[i, seed[1]]), seed[1]]
    v = dep[m].sum()*cell/1e9; below = np.clip(np.minimum(cl, 1798)-Z, 0, None)[m].sum()*cell/1e9
    out[f"canyon_volume_km3_R{R}_D{D}"] = dict(total=round(v), below_1798m=round(below), area_km2=round(m.sum()*cell/1e6))
# --- threshold: unit stream power on a steep face, P = rho g q S (S = 1), vs Pc (kW/m2)
out["q_needed_m2_s_on_a_face"] = {k: round(Pc*1000/9810, 2) for k, Pc in (("massive", 1554), ("typical jointed", 22.4), ("gouge", 0.3))}
# --- upstream headcut retreat with the recalibrated law, 360 km from the Grand Wash Cliffs to the confluence
K, cal = b.calibrate_K(); out["K"] = K
def R_mday(q): return K*max(9810*b.critical_depth(q)-50, 0)*86400
rows = []
for name, Q, W in (("ordinary large river", 5e3, 200), ("Bonneville-size", 1e6, 1000), ("Missoula-size", 1.5e7, 5000)):
    R_ = R_mday(Q/W); t = 360e3/R_
    rows.append(dict(flow=name, Q=Q, W=W, retreat_m_per_day=round(R_), years_for_360km=round(t/365.25, 2), water_km3=round(Q*t*86400/1e9),
                     km_cut_by_3900km3_lake=round(3900e9/Q/86400*R_/1000, 1)))
out["headcut"] = rows; out["law_at_Niagara_m_per_yr"] = round(R_mday(5700/1000)*365.25)
print(json.dumps(out, indent=1)); json.dump(out, open("data/dem/review_scenario.json", "w"), indent=1)
