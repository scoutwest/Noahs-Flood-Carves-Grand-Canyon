"""How little water could do it, with every input at the helpful end of its measured range? And does muddy water help?  (main document, 8.9)  ~30 s: python -m model.least_water
All rock from the rim, limestone included, searched in 10 percent steps. Grinding 5 percent per km is the top of the fair range for pebbles; 0.3 m is the low end of the measured crack spacing; 0.25 is the lowest boulder share swept in 8.3."""
import json, numpy as np
from concurrent.futures import ProcessPoolExecutor
import model.limestone as L, model.water_ledger as w
V = 1e14*1.1**np.arange(20)
def least(a):
    n, k = a; lo, hi = -1, len(V)
    while hi-lo > 1: m = (lo+hi)//2; lo, hi = (lo, m) if L.run(land="today", VF=V[m], **k)["ends"] == "Lees Ferry" else (m, hi)
    return n, float(f"{V[hi]/1e9:.2g}") if hi < len(V) else None
def mud(c, q=500., S=.01, D=.65):
    """Boulders carried, against clear water, when sand and mud fill a share c of the flow (denser water, lighter boulders)."""
    rho = 1000+1650*c; return round(float(w.boulders(q, S, D, R=2650/rho-1)/w.boulders(q, S, D)), 2)
if __name__ == "__main__":
    J = {"base": {}, "grinding 5%": dict(alpha=.05), "blocks 0.3 m": dict(D=.3), "both": dict(alpha=.05, D=.3), "both, boulder share 0.25": dict(alpha=.05, D=.3, coarse=.25, Dcoarse=.25), "all three, basement at 0.11": dict(alpha=.05, D=.3, coarse=.25, Dcoarse=.25, stall=.11)}
    with ProcessPoolExecutor(6, initializer=L.load) as e: o = dict(least_km3=dict(e.map(least, J.items())))
    o["rock_share_of_flow"] = {"600,000 km3": round(3700/6e5, 3), "150,000 km3": round(3700/1.5e5, 3)}; o["boulders_carried_in_muddy_water"] = {f"{c:.1%}": mud(c) for c in (.006, .025, .1, .2)}
    print(json.dumps(o, indent=1)); json.dump(o, open("data/dem/least_water.json", "w"), indent=1)
