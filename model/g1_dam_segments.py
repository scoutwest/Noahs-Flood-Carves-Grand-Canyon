"""List the wall (dam) segments needed at chosen crest uplifts X, with length, raise and volume."""
import json, numpy as np
from scipy import ndimage as ndi
import model.g1_mincut as m
out = {}
for X in (156, 300):
    L = 2296.0 - X; val, cut, w = m.mincut(L)
    raise_m = np.where(cut, np.clip(L - m.Z, 0, None), 0.0)
    lab, k = ndi.label(raise_m > 0, structure=np.ones((3, 3), bool)); segs = []
    for c in range(1, k+1):
        mk = lab == c; ii, jj = np.nonzero(mk); h = raise_m[mk]
        vol = float(h.sum())*m.area_km2/1000
        if vol < 0.05: continue
        # crest length: bounding extent along the longer axis (km)
        ext_y = (ii.max()-ii.min()+1)*m.dy*m.o.MLAT/1000; ext_x = (jj.max()-jj.min()+1)*m.dx*m.o.MLON/1000
        segs.append(dict(lat=round(float(m.lat(ii.mean())), 3), lon=round(float(m.lon(jj.mean())), 3), extent_km=round(float(max(ext_y, ext_x)), 0),
                         max_raise_m=round(float(h.max())), mean_raise_m=round(float(h.mean())), volume_km3=round(vol, 2),
                         floor_elev_m=round(float(L - h.max()))))
    segs.sort(key=lambda d: -d["volume_km3"]); out[str(X)] = dict(L=L, segments=segs)
    print(X, len(segs), "segments", flush=True)
json.dump(out, open("data/dem/g1_dam_segments.json", "w"), indent=1)
for X, v in out.items():
    print("X =", X, "L =", v["L"])
    for s in v["segments"]: print("  ", s)
