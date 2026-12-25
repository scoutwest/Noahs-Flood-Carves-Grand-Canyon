"""The best rock-walled gaps in model/outlet.py.  (rules and results: notes/Rock outlet search - rules and results.md)   python -m model.rock_outlet_runs PART i/n      one process each; run up to 4 parts at once      PART: check | gaps | notch | half
gaps   each gap's measured section, as if it stood on the Grand Canyon route (GRANTED), with the Kaibab's own storage or with the gap's own
notch  the Kaibab with an older notch already cut to a lower floor (GRANTED), water at 2,280 m (the very top of the ground south of the gap: kind) or 2,180 m (the highest level at which it is still 100 km2); sides stand straight up (kind)"""
import json, sys, numpy as np, model.outlet as o
from model.coupled_notch import YR
def parts(p):
    D = {}; ROCK = (("helpful", o.HELP), ("middle", {}))
    if p == "check": return {k: dict(o.HELP, Pc=Pc, n=.04, b=b, walls="rock", lakes=0) for Pc in (270., 930.) for b in (50., 100.) for k in (f"threshold {Pc:.0f}, n 0.04, {b:.0f} m, doc basin",)}
    if p == "gaps":
        for r in json.load(open("data/dem/rock_outlet.json"))["gaps"][:7]:
            y, w = np.array(r["section"], float).T; y = y+r["narrows"]-r["floor"]; b = max(float(np.interp(5, y, w)), 20.); h = np.arange(0, r["depth"]+1, 10.); sh = [(float(a), float(max(np.interp(a, y, w)-b, 0))) for a in h]
            for nm, k in ROCK:
                for Pc in (270., 930., 1720.):
                    for ow in (None, r["floor"]): D[f"{r['at'][0]:.2f}, {r['at'][1]:.2f} | {nm} | {Pc:.0f} | {'own water' if ow else 'Kaibab water'}"] = dict(k, Pc=Pc, b=b, shape=sh, walls="rock", level=float(o.CREST+r["depth"]), own_water=ow)
    if p == "notch":
        for F in (2100., 1900., 1715.):
            for l in (2280., 2180.):
                for b in (50., 100., 200., 400.):
                    for Pc in (270., 930., 1720.): D[f"floor {F:.0f} | water {l:.0f} | {b:.0f} m | helpful | {Pc:.0f}"] = dict(o.HELP, Pc=Pc, b=b, walls="rock", level=l, floor=F)
                D[f"floor {F:.0f} | water {l:.0f} | 100 m | middle | 930"] = dict(b=100., walls="rock", level=l, floor=F)
    if p == "half":
        A = {**parts("gaps"), **parts("notch")}; D = {k: dict(v, fine=.5) for k, v in A.items() if "helpful | 930" in k and (("own water" in k or "37.69" in k or "39.40" in k) if "floor" not in k else ("floor 1715 | water 2280" in k and "400 m" not in k))}
    return D
def one(k):
    q, H, _ = o.run(keep=True, **k); O = H[:, 2]; t = np.diff(np.r_[H[:, 0], H[-1, 0]])*YR; g, V = o.storage("doc"); g = g-(k["own_water"]-o.CREST) if k.get("own_water") else g
    v0 = float(np.interp(k.get("level", 3000.), g, V)); above = v0-float(np.interp(k.get("floor") or o.CREST, g, V)); q.update(stored_km3=round(v0/1e9), above_floor_km3=round(above/1e9), used_km3=round(float((O*t).sum())/1e9)); q["water_ok"] = q["used_km3"] <= q["stored_km3"]*1.02; return q
if __name__ == "__main__":
    import os
    p = sys.argv[1]; i, n = map(int, sys.argv[2].split("/")); o.start(); J = dict(list(parts(p).items())[i::n]); out = {k: one(v) for k, v in J.items()}; json.dump(out, open(f"data/dem/_tiles/rock_runs_{p}_{i}.json", "w"), indent=1)
    if p == "check":
        old = json.load(open("data/dem/outlet_rock0.json"))
        for k, v in out.items(): print(k, "SAME" if all(old[k][a] == v[a] for a in old[k]) else ("DIFFERENT", old[k], v))
