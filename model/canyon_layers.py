"""Elevation of each rock group's base along the river, from the sampled USGS map points (model/fetch_canyon_geology.py).
At each station the boundary between 'group k and above' and 'below group k' is the elevation that misplaces fewest points."""
import json, numpy as np
GROUPS = ["Kaibab-Toroweap", "Coconino", "Hermit", "Supai", "Redwall-Temple Butte", "Muav", "Bright Angel", "Tapeats", "Supergroup", "Basement"]
KEY = [("Kaibab", 0), ("Toroweap", 0), ("Coconino", 1), ("Hermit", 2), ("Esplanade", 3), ("Supai", 3), ("Wescogame", 3), ("Surprise Canyon", 4), ("Redwall", 4), ("Temple Butte", 4),
       ("Muav", 5), ("Bright Angel", 6), ("Tapeats", 7), ("Shinumo", 8), ("Bass", 8), ("Hakatai", 8), ("Dox", 8), ("Cardenas", 8), ("Nankoweap", 8), ("Chuar", 8), ("Galeros", 8), ("Kwagunt", 8)]
BASE = ("schist", "granite", "granodiorite", "pluton", "metavolcanic", "gneiss", "migmatite", "pegmatite")
def group(p):
    n = p["units"][0]["name"] if p["units"] else ""
    if any(w in n for w in ("Landslide", "gravel", "alluvi", "GWT", "conglomerate", "Basalt", "basalt", "dike")): return None
    for k, g in KEY:
        if k in n: return g
    return 9 if any(b in n.lower() for b in BASE) else None
def layers():
    pts = json.load(open("data/dem/canyon_geology_points.json")); P = np.array([(p["mile"], p["z"], group(p)) for p in pts if group(p) is not None], float)
    st = np.unique(P[:, 0]); B = np.full((len(st), 9), np.nan); bad = tot = 0
    for s, m in enumerate(st):
        q = P[P[:, 0] == m]; zs = np.sort(q[:, 1]); cand = np.r_[zs[0]-1, (zs[1:]+zs[:-1])/2, zs[-1]+1]
        for k in range(9):
            up = q[:, 2] <= k; e = [(up & (q[:, 1] < c)).sum()+(~up & (q[:, 1] > c)).sum() for c in cand]; best = np.flatnonzero(np.array(e) == min(e))
            B[s, k] = cand[best].mean() if not (up.all() or (~up).all()) else (-1e4 if up.all() else 1e4); bad += min(e); tot += len(q)
    lo = np.minimum.accumulate(B, axis=1); med = np.array([np.median(lo[max(i-1, 0):i+2], axis=0) for i in range(len(st))])
    return st, med, bad/tot, P
if __name__ == "__main__":
    st, B, err, P = layers(); d = np.load("data/dem/phase2_profile_modern.npz"); print("misplaced share %.3f"%err, "rock points", len(P))
    print("mile std  bed | base of:", " ".join(g[:7].rjust(7) for g in GROUPS[:9]), "| at river")
    for m, b in zip(st, B):
        z = d["z_bed_predam"][int(m*2)]; print("%4d %4d %5d | "%(m, m+61.5, z), "        ", " ".join("%7s"%("-" if abs(x) > 5e3 else round(x)) for x in b), "|", GROUPS[int((b > z+5).sum())])
