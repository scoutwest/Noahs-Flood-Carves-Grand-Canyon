"""Small dams that start underwater and let go late (Ray's "capacitors").  (main document, Section 8.22)   about 1 min, 6 processes: python -m model.late_dams

The model is model/outlet.py with no lakes. The small dams let go from year t0 at an even rate over dur years, and all of that water is sent through the canyon.
Favourable: dams of height h hold h/2 over the whole 366,000 km2 basin, none breaks early, helpful rock. If the river falls too low to cut before t0, time skips to t0.
RULE, fixed before running: HELP if dams of 30 m or less turn a failed outlet into a finish; WEAK if only 30-100 m does.
'half' repeats the deciding cases at half the time step."""
import json, numpy as np
import model.outlet as o, model.coupled_notch as c, model.ledge as g, model.plugged as pl
YR = c.YR; BASIN = 366e9
class Late(o.Outlet):
    def __init__(s, *a, vol=0., t0=2., dur=1., **k): super().__init__(*a, **k); s.vol, s.t0, s.dur, s.skip = vol*1e9, t0*YR, dur*YR, 0.
    def feed(s): return s.vol/s.dur if s.t0 <= s.t < s.t0+s.dur else 0.
    def flow(s, z, X):
        Q = super().flow(z, X)
        if s.vol and s.t < s.t0 and Q < 81500: s.skip += s.t0-s.t; s.t = s.t0      # idle until the dams let go
        s.Q_ = Q+s.feed(); return s.Q_
    def dtmax(s, cfl):
        d = super().dtmax(cfl)
        for e in (s.t0, s.t0+s.dur):
            if s.vol and s.t < e: d = min(d, e-s.t+1.)
        return d
def one(a):
    n, k = a; k = dict(k); fine = k.pop("fine", 1.); w = {q: k.pop(q) for q in ("level","b","walls","vol","t0","dur") if q in k}
    O = Late(p=dict(k), lakes=0, basin="doc", **w); r = g.run(land="today", outlet=O, tmax=40., dtm=5.*fine, cfl=.5*fine, **k)
    return n, dict(ends=r["ends"], miles=r["wall_miles"], all_cut_yr=round(float(r["all_cut_yr"]+O.skip/YR), 1) if r["all_cut_yr"] else None)
def least(a):
    n, k = a; V = 5000*1.15**np.arange(36); lo, hi = -1, 36
    while hi-lo > 1:
        m = (lo+hi)//2; ok = one((0, {**k, "vol": V[m]}))[1]["ends"] == "finished"; lo, hi = (lo, m) if ok else (m, hi)
    return n, dict(late_water_km3=round(float(V[hi])) if hi < 36 else None, dam_height_m=round(float(V[hi]*1e9*2/BASIN)) if hi < 36 else None)
def start(): c.load(); g.load()
if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor
    H = pl.HELP; J = {}; N = {}
    for l, b, w in ((3000,100.,"plug"),(2700,100.,"plug"),(2510,100.,"plug"),(3000,100.,"fixed"),(3000,200.,"fixed"),(3000,400.,"fixed")):
        nm = f"{l} m, {b:.0f} m, {w}"; base = dict(H, level=float(l), b=b, walls=w); J[nm+" | none"] = base
        for h in (30,100):
            for d in (.25,1.,2.): J[f"{nm} | {h} m dams = {h/2*BASIN/1e9:.0f} km3 over {d} yr from yr 2"] = dict(base, vol=h/2*BASIN/1e9, t0=2., dur=d)
        if b == 100. and w == "plug":
            for d in (1., 2.): N[f"{nm} | least late water, {d} yr"] = dict(base, t0=2., dur=d)
    P = dict(H, level=3000., b=100., walls="plug", t0=2., dur=2., fine=.5); F = dict(P, b=200., walls="fixed")
    J |= {f"half step: {n}": k for n, k in (("plug, none", P), ("plug, 30 m dams, 2 yr", dict(P, vol=5490.)), ("plug, 100 m dams, 2 yr", dict(P, vol=18300.)), ("plug, 53,806 km3, 2 yr", dict(P, vol=53806.)), ("200 m held, none", F), ("200 m held, 30 m dams, 2 yr", dict(F, vol=5490.)))}
    with ProcessPoolExecutor(6, initializer=start) as e: a, b = e.map(one, J.items()), e.map(least, N.items()); out = dict(runs=dict(a), least_late_water=dict(b))
    json.dump(out, open("data/dem/late_dams.json", "w"), indent=1)
    for d in out.values():
        for n, v in d.items(): print(n, "|", *(f"{q}={x}" for q, x in v.items()))
