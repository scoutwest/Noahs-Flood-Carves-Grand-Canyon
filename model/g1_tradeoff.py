"""Tradeoff: uplift X at the crest (m, since breach) versus minimum vertical-wall volume needed at all other outlets."""
import json, numpy as np
from scipy import ndimage as ndi
import model.g1_mincut as m
res = {}
for X in (100, 200, 300, 400):
    L = 2296.0 - X; val, cut, w = m.mincut(L)
    raise_m = np.where(cut, np.clip(L - m.Z, 0, None), 0.0)
    lab, k = ndi.label(raise_m > 0, structure=np.ones((3, 3), bool))
    segs = sorted([float(raise_m[lab == c].sum())*m.area_km2/1000 for c in range(1, k+1)], reverse=True)
    res[X] = dict(L=L, total_wall_km3=round(float(val)*m.area_km2/1000, 2), max_raise_m=round(float(raise_m.max())),
                  n_segments_over_0p05_km3=int(sum(s >= 0.05 for s in segs)), largest_segment_km3=round(segs[0], 2) if segs else 0)
    print(X, res[X], flush=True); json.dump(res, open("data/dem/g1_tradeoff.json", "w"), indent=1)
