"""Sensitivity of the Grandview-route saddle to how completely the Grand Canyon is filled (closing radius R km)."""
import json, numpy as np
from scipy import ndimage as ndi
import model.g1_outlets as o
import model.g1_crest_saddle as cs
def closing_sep(zz, R_km):
    ry = int(round(R_km*1000/(o.res_y*o.MLAT))); rx = int(round(R_km*1000/(o.res_x*o.MLON)))
    d = ndi.maximum_filter1d(ndi.maximum_filter1d(zz, 2*ry+1, axis=0, mode="nearest"), 2*rx+1, axis=1, mode="nearest")
    return ndi.minimum_filter1d(ndi.minimum_filter1d(d, 2*ry+1, axis=0, mode="nearest"), 2*rx+1, axis=1, mode="nearest")
res = {}
for R in (10, 15, 20):
    cl = closing_sep(o.Z0, R); canyon = ndi.binary_closing((cl - o.Z0) > 120, iterations=1)
    Zf = o.blk(np.where(canyon, cl, o.Z0)); cs.Z = Zf; cs.o.Zf = Zf
    Bs = cs.minimax_from([o.SRC])
    row = {"canyon_frac": round(float(canyon.mean()), 3)}
    for name, tgt in {"west": (36.00, 36.10, -112.25, -112.15), "north": (36.90, 37.10, -112.40, -112.30)}.items():
        Bt = cs.minimax_from(cs.box(*tgt)); M = np.maximum(Bs, Bt)
        for wn, wb in {"crest": (35.95, 36.10, -112.05, -111.85), "arch_south_limb": (35.90, 36.25, -112.20, -111.80)}.items():
            v, i, j = min((M[i, j], i, j) for i, j in cs.box(*wb))
            row[f"{name}_via_{wn}"] = dict(saddle_m=round(float(v), 1), lat=round(o.lat(i), 3), lon=round(o.lon(j), 3))
    # also the lowest outlet of the basin overall (first pour) for this fill
    filled, parent = o.flood(Zf); s = o.SRC[0]*o.W + o.SRC[1]; row["first_pour_m"] = round(float(filled[s]), 1)
    res[f"R={R} km"] = row; print(f"R={R} km:", row, flush=True)
    json.dump(res, open("data/dem/g1_crest_saddle_R.json", "w"), indent=1)
