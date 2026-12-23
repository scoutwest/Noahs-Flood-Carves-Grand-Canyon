"""Consistent barrier comparison: lowest basin outlet H1 and the Grandview-route saddle H_G computed on the SAME
pre-canyon surface (canyons filled by a closing surface, radius R km, depth threshold DELTA m)."""
import json, sys, numpy as np
from scipy import ndimage as ndi
import model.g1_outlets as o
import model.g1_crest_saddle as cs
import model.g1_crest_saddle2 as c2
o.F = 3
def blk3(a):
    h, w = (a.shape[0]//3)*3, (a.shape[1]//3)*3
    return a[:h, :w].reshape(h//3, 3, w//3, 3).mean(axis=(1, 3))
res = {}
Zsave = None
for R, D in [(5, 250), (10, 250), (15, 250), (10, 120), (15, 120)]:
    cl = c2.closing_sep(o.Z0, R); canyon = ndi.binary_closing((cl - o.Z0) > D, iterations=1)
    Zf = blk3(np.where(canyon, cl, o.Z0)); H, W = Zf.shape
    # rebind module state for a 3x grid
    o.Zf = Zf; o.H, o.W = H, W; o.dy, o.dx = o.res_y*3, o.res_x*3
    o.lat = lambda i, t=o.top, d=o.dy: t - (i + .5)*d; o.lon = lambda j, l=o.left, d=o.dx: l + (j + .5)*d
    o.ij = lambda la, lo, t=o.top, l=o.left, dy=o.dy, dx=o.dx: (int((t - la)/dy), int((lo - l)/dx)); o.SRC = o.ij(35.8783, -111.4126)
    cs.Z, cs.H, cs.W = Zf, H, W
    filled, parent = o.flood(Zf); s = o.SRC[0]*W + o.SRC[1]; H1 = float(filled[s])
    chain = [s]
    while parent[chain[-1]] >= 0: chain.append(parent[chain[-1]])
    zf = Zf.ravel(); p = next(c for c in chain if zf[c] >= H1 - 1e-6); pi, pj = divmod(p, W)
    Bs = cs.minimax_from([o.SRC]); row = dict(canyon_frac=round(float(canyon.mean()), 3), H1_lowest_outlet=round(H1, 1),
                                                H1_at=[round(o.lat(pi), 3), round(o.lon(pj), 3)])
    Bt = cs.minimax_from(cs.box(36.00, 36.10, -112.25, -112.15)); M = np.maximum(Bs, Bt)
    for wn, wb in {"crest_window": (35.95, 36.10, -112.05, -111.85), "arch_south_limb": (35.90, 36.25, -112.20, -111.80)}.items():
        v, i, j = min((M[a, b], a, b) for a, b in cs.box(*wb)); row[f"H_G_{wn}"] = dict(saddle_m=round(float(v), 1), at=[round(o.lat(i), 3), round(o.lon(j), 3)])
    row["differential_H_G_minus_H1"] = round(row["H_G_arch_south_limb"]["saddle_m"] - H1, 1)
    res[f"R={R} km, depth>{D} m"] = row; print(f"R={R}, D={D}:", row, flush=True)
    json.dump(res, open("data/dem/g1_consistent.json", "w"), indent=1)
