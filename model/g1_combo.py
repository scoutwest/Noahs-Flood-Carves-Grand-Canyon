"""Combination test: rate-capped uplift U at the crest + documented-maximum cover removal C, then the dam residual.
L = 2296 - U - C. Segments are compared with the largest documented natural dam (Usoi: 567 m, 2 km3, 1.4 km)."""
import json, numpy as np
from scipy import ndimage as ndi
import model.g1_mincut as m
DAM = dict(h=567.0, v=2.0, w=1.4)
cases = {"U=156 (rate cap), C=138": (156, 138), "U=65 (amplitude cap), C=138": (65, 138), "U=65 (amplitude cap), C=0": (65, 0)}
out = {}
for name, (U, C) in cases.items():
    L = 2296.0 - U - C; val, cut, w = m.mincut(L)
    raise_m = np.where(cut, np.clip(L - m.Z, 0, None), 0.0)
    lab, k = ndi.label(raise_m > 0, structure=np.ones((3, 3), bool)); segs = []
    for c in range(1, k+1):
        mk = lab == c; ii, jj = np.nonzero(mk); h = raise_m[mk]; vol = float(h.sum())*m.area_km2/1000
        if vol < 0.05: continue
        ext = max((ii.max()-ii.min()+1)*m.dy*m.o.MLAT/1000, (jj.max()-jj.min()+1)*m.dx*m.o.MLON/1000)
        segs.append(dict(lat=round(float(m.lat(ii.mean())), 3), lon=round(float(m.lon(jj.mean())), 3), extent_km=round(float(ext)),
                         max_raise_m=round(float(h.max())), volume_km3=round(vol, 2)))
    segs.sort(key=lambda d: -d["volume_km3"])
    tot = round(float(val)*m.area_km2/1000, 2)
    summ = dict(L=L, total_wall_km3=tot, n_segments=len(segs), tallest_m=max((s["max_raise_m"] for s in segs), default=0),
                largest_km3=max((s["volume_km3"] for s in segs), default=0), widest_km=max((s["extent_km"] for s in segs), default=0),
                n_over_volume_cap=sum(s["volume_km3"] > DAM["v"] for s in segs), n_over_height_cap=sum(s["max_raise_m"] > DAM["h"] for s in segs),
                n_over_width_cap=sum(s["extent_km"] > DAM["w"] for s in segs), segments=segs[:8])
    out[name] = summ; print(name, {k: v for k, v in summ.items() if k != "segments"}, flush=True)
    json.dump(out, open("data/dem/g1_combo.json", "w"), indent=1, default=float)
