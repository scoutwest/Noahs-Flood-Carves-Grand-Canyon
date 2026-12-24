"""How fast could the flood have drained?  Least water, bad cases combined, and how long the water must stand high.  (main document, Sections 8.3 and 8.12)
6 processes: python -m model.fast_drain   (parts: tables | combos | ens | height)

Same physics as model/ledge.py (which equals model/limestone.py when no ledge is left). Drain time = time for 63 percent of the water to leave; the flow falls off exponentially.
MISSOULA: 17 million m3/s, the usual figure for the largest known flood's peak. Runs starting above it are marked beyond=True.
Baynes et al. 2018 (flume: ten times the flow, falls no faster, the channel widened instead) enters three ways:
  cap760  falls never faster than our law gives at the start of the 600,000 km3, 5 year example (760 m/day): extra flow buys no extra speed
  cap85   never faster than Canyon Lake's peak pace, the fastest pace measured at the calibration site
  wide    the channel may widen without limit (3 x flow^0.5) instead of stopping at 5 km"""
import itertools, json, sys, numpy as np
import model.ledge as g, model.limestone as L, model.coupled_notch as c
from model.basement import KNOWN, rest
YR = L.YR; MISSOULA = 17e6; OUT = "data/dem/fast_drain.json"
TAU = (5., 3., 2., 1.5, 1., .5, .25)
def spans(): return rest(KNOWN), [tuple(b) for b in L.BASEMENT]
def cases():
    un, al = spans()
    return dict(half=dict(M=.5), cap760=dict(Rcap=760.), nofalls=dict(falls="none"), slow60=dict(slow=un, pace=.05)), dict(slow74=dict(slow=al, pace=.05), slow74_11=dict(slow=al, pace=.11), cap85=dict(Rcap=85.), wide=dict(Wmax=1e9), end550=dict(end=550.))
def big(on=True):
    """Let the boulder-capacity table run to 40,000 m2/s instead of holding its value past 6,000 (about 30 million m3/s)."""
    import model.one_drop as o
    class C(c.Cap):
        def __init__(s, al, D, Sb, split=0.): s.q, s.H = np.linspace(np.log(3), np.log(40000), 26), np.linspace(np.log(30), np.log(3000), 15); a, b = np.exp(np.meshgrid(s.q, s.H, indexing="ij")); s.f = np.log(o.ramp(a, al, b, D, Sb, split=split)[0])
        def __call__(s, q, H):
            u = min(max((np.log(q)-s.q[0])/(s.q[1]-s.q[0]), 0), 24.9999); v = min(max((np.log(H)-s.H[0])/(s.H[1]-s.H[0]), 0), 13.9999); i, j = int(u), int(v); u -= i; v -= j; f = s.f
            return float(np.exp((1-u)*((1-v)*f[i, j]+v*f[i, j+1])+u*((1-v)*f[i+1, j]+v*f[i+1, j+1])))
    return C
def go(a):
    nm, k = a; k = dict(k); k["tau"] = k.pop("yr", 5.)*YR; old = c.Cap
    if k.pop("bigcap", False): c.Cap = big()
    try: r = g.run(**k)
    finally: c.Cap = old
    q0 = k["VF"]/k["tau"]; W = min(3*np.sqrt(q0), k.get("Wmax", 5000.)); r["start_flow_Mm3s"] = round(q0/1e6, 1); r["beyond"] = bool(q0 > MISSOULA*1.03); r["head_over_sill_m"] = round((q0/W/1.7)**(2/3)); return nm, r
def least(a):
    """Least water on a ladder of 15 percent steps through 470,000 km3."""
    nm, k = a; V = 470e3*1.15**np.arange(-3, 13)*1e9; lo, hi = -1, len(V)
    while hi-lo > 1: m = (lo+hi)//2; lo, hi = (lo, m) if go((nm, dict(k, VF=V[m])))[1]["ends"] == "finished" else (m, hi)
    if hi == len(V): return nm, None
    r = go((nm, dict(k, VF=V[hi])))[1]; return nm, dict(least_km3=float(f"{V[hi]/1e9:.2g}"), **{q: r[q] for q in ("start_flow_Mm3s", "beyond", "wall_at_lake_yr", "all_cut_yr", "crest_yr", "crest_share_gone", "below_1759_yr", "below_1759_share_gone", "head_over_sill_m")})
def draws(n=120, seed=11):
    """The project's usual 120 random draws (model/breakage.py), with water and drain time fixed instead of drawn."""
    r = np.random.default_rng(seed); u = lambda: (r.permutation(n)+r.random(n))/n; ln = lambda a, b: a+(b-a)*u(); lg = lambda a, b: a*(b/a)**u(); u(); u()
    P = dict(M=lg(.1, 1), a=ln(1.4, 5), Pc=lg(270, 1720), alpha=lg(.002, .05), D=lg(.3, 2), face=ln(9, 54), coarse=ln(.25, .6), sandy=ln(.25, .5), d=lg(1e-4, 1e-3)); return [{k: float(v[i]) for k, v in P.items()} for i in range(n)]
def height(a):
    """How long the route itself holds the water up, if small falls ALSO work on the route above the main fall (model/coupled_notch.py, given flow): the quickest the high ground can go. No limestone below the cliffs."""
    nm, v, y, falls = a; r, H, _, _ = c.run(keep=True, imposed=(v, y*YR), land="today", falls=falls); o = dict(ends=r["ends"], lees_yr=r["lees_yr"])
    for k, l in (("crest", 2200), ("below_1759", 1759)): i = np.argmax(H[:, 3] < l); ok = H[i, 3] < l; t = float(H[i, 0]); o[k+"_yr"] = round(t/YR, 2) if ok else None; o[k+"_share_gone"] = round(float(1-np.exp(-t/(y*YR))), 3) if ok else None
    return nm, o
EX = {"600,000 / 5 yr": dict(VF=6e14, yr=5.), "800,000 / 2 yr": dict(VF=8e14, yr=2.), "800,000 / 5 yr": dict(VF=8e14, yr=5.), "600,000 / 2 yr": dict(VF=6e14, yr=2.), "800,000 / 1 yr": dict(VF=8e14, yr=1.), "1,000,000 / 2 yr": dict(VF=1e15, yr=2.)}
if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor
    import os
    part = sys.argv[1]; F = f"data/dem/fast_drain_{part}.json"; A, B = cases(); out = {}
    with ProcessPoolExecutor(int(sys.argv[2]) if len(sys.argv) > 2 else 6, initializer=g.load) as e:
        if part == "tables":
            J = {f"{t:g} yr": dict(yr=t) for t in TAU} | {f"{t:g} yr, {n}": dict(yr=t, **k) for t in (5., 2., 1.) for n, k in ({"cap760": A["cap760"], "half": A["half"], "wide": B["wide"], "cap85": B["cap85"]}).items()} | {f"{t:g} yr, bigcap": dict(yr=t, bigcap=True) for t in (1., .5, .25)}
            out["least"] = dict(e.map(least, J.items()))
        if part == "combos":
            J = {}
            for n, k in EX.items():
                J[f"{n} | none"] = k
                for m in range(1, 5):
                    for s in itertools.combinations(A, m): J[f"{n} | {' + '.join(s)}"] = {**k, **{a: b for x in s for a, b in A[x].items()}}
                for x in B: J[f"{n} | {x}"] = {**k, **B[x]}
                J[f"{n} | half step"] = dict(k, cfl=.25); J[f"{n} | bigcap"] = dict(k, bigcap=True)
            out["runs"] = dict(e.map(go, J.items()))
        if part == "ens":
            for n in ("600,000 / 5 yr", "800,000 / 5 yr", "800,000 / 2 yr"):
                r = [v for _, v in e.map(go, [(i, dict(EX[n], **q)) for i, q in enumerate(draws())])]; out[n] = dict(runs=120, reach_lake=sum(v["wall_at_lake_yr"] is not None for v in r), both=sum(v["ends"] == "finished" for v in r))
        if part == "height": out = dict(e.map(height, [(f"{v/1e9:,.0f} / {y:g} yr, route falls {f}", v, y, f) for v, y in ((4.7e14, 5), (6e14, 5), (5.4e14, 2), (8e14, 2), (5.4e14, 1), (8e14, 1), (6.2e14, .5), (9.4e14, .25)) for f in ("all", "none")])); [print(k, x) for k, x in out.items()]
    json.dump(out, open(F, "w"), indent=1); print(part, "done")
    if part == "tables": [print(k, v) for k, v in out["least"].items()]
    if part == "combos": [print(k, "|", v["ends"], v["crest_yr"], v["crest_share_gone"], v["wall_at_lake_yr"], v["all_cut_yr"], v["wall_miles"], "BEYOND" if v["beyond"] else "") for k, v in out["runs"].items()]
    if part == "ens": print(out)
