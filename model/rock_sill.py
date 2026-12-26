"""Can a high rock sill let the water out slowly enough?  (rules and results: notes/Rock sill test - rules and results.md)   python -m model.rock_sill PART [processes]   PART: check | main | pace | walls | bad | half | slow (added after the results: does the slow-sill finish hold up?)
model/outlet.py with a raised Kaibab crest (GRANTED).  crest: its height. land: 'wall' (1 in 20 west face) or 'ramp' (straight to the cliffs). head: water above it at the start. msill: pace of the sill rock as a share of the law.
Added rock above today's rim is charged to the main fall as well: a box 'box' m wide with 50-degree sides (model/ledge.py alone would leave it free).
While the river is too weak to break rock at the main fall, model/ledge.py stops. Here the pool and the sill carry on by themselves (idle), and the run resumes if the flow recovers. Idle time is added to the result."""
import json, sys, numpy as np, model.outlet as o, model.coupled_notch as c, model.ledge as g, model.limestone as L, model.water_ledger as w
YR, MI = c.YR, c.MI; LEV0 = A0 = None
class Sill(o.Outlet):
    def __init__(s, crest=None, land="wall", head=50., msill=1., box=5000., **k):
        super().__init__(level=(crest+head) if crest else 3000., **k); s.msill = msill; c.LEV, c.R["A"] = LEV0, A0
        if crest:
            ref = s.z0; s.z0 = c.surface({**c.BASE, "land": land, "crest": float(crest), "face_slope": .05}); s.high = (np.arange(len(s.z0)) >= c.NM-1) & (s.z0 > 2200)
            c.LEV = np.arange(300., 4200., 20.); add = np.clip(np.minimum(c.LEV[None], s.z0[:, None])-ref[:, None], 0, None)
            c.R["A"] = np.array([np.interp(c.LEV, LEV0, a) for a in A0])+add*(box+add/c.TAN)
        s.start_floor = float(s.z0.max()); s.raised, s.idle = bool(crest), 0.
    def flow(s, z, X):
        Q = super().flow(z, X); p = s.p; need = (p["Pc"]*p["a"]/9.81)**2
        while s.raised and Q < need and X > c.R["x"][c.NM-1] and s.idle < 20*YR and s.q > 1:
            W = p["a"]*np.sqrt(Q); q = Q/W; sand = float(w.sand(q, c.R["Sb"], p["d"]))/p["sandy"]*Q; k = len(s.log)
            s.route(z, X, Q, max(W, s.top+1), q, 0., False, sand)
            if s.E.max() <= 0 and s.db <= 0: break          # nothing is being cut, so the flow can only fall
            dt = min(s.dtmax(.5), 5*c.DAY); z[:] = s.advance(z, dt); del s.log[k:]; s.idle += dt; Q = super().flow(z, X)
        return Q
    def route(s, z, X, Q, W, q, Rp, on, sand):
        own = s.top < W; M = s.p["M"]; s.p["M"] = M*s.msill          # inside route() p['M'] is used only for the high ground
        try: r = super().route(z, X, Q, W, q, Rp, on, sand)
        finally: s.p["M"] = M
        if not own and s.msill != 1: s.E = np.where(s.high, s.E*s.msill, s.E); s.Rmax *= max(s.msill, 1)
        return r
def start():
    global LEV0, A0
    o.start(); LEV0, A0 = c.LEV, c.R["A"].copy()
def run(a):
    n, k = a; k = dict(k); fine = k.pop("fine", 1.); own = {q: k.pop(q) for q in ("crest", "land", "head", "msill", "box", "b", "walls", "reg", "n") if q in k}
    O = Sill(p=dict(k), lakes=0, basin="doc", **own); v0 = O.v; f0 = O.start_floor; tr = []; r = g.run(land="today", outlet=O, tmax=20., dtm=5.*fine, cfl=.5*fine, track=tr, **k)
    H = np.array(O.log); X = np.array([v[1] for v in tr])*MI; pre = H[X[:len(H)] > c.R["x"][c.NM-1]]; top = pre[pre[:, 2].argmax()]; t = lambda y, j: round(float(np.interp(y, pre[:, 0], pre[:, j])))
    return n, dict(ends=r["ends"], miles=r["wall_miles"], all_cut_yr=round(float(r["all_cut_yr"]+O.idle/YR), 1) if r["all_cut_yr"] else None, idle_yr=round(O.idle/YR, 2), ledge_miles_left=r["ledge_miles_left"], yr_end=round(float(H[-1, 0]), 2), water_level=round(own["crest"]+own.get("head", 50.)) if own.get("crest") else 3000, stored_km3=round(v0/1e9), above_floor_km3=round((v0-float(np.interp(f0, O.g, O.V)))/1e9), used_km3=round(O.out/1e9), water_ok=bool(O.out <= v0*1.001),
        peak_Mm3s=round(float(top[2]/1e6), 2), width_at_peak=round(float(top[1])), width_over_sqrtQ=round(float(top[1]/np.sqrt(top[2])), 2), sill_at_half_1_2_yr=[t(y, 3) for y in (.5, 1, 2)], lake_at_half_1_2_yr=[t(y, 4) for y in (.5, 1, 2)], left_when_fall_reaches_lake_km3=round(float(np.interp(pre[-1, 4], O.g, O.V))/1e9))
REAL = dict(walls="regime", reg=.4, b=100.); CR = (2293, 2500, 2700, 2850, 3000, 3250, 3500); AL = [tuple(b) for b in L.BASEMENT]
def parts(p):
    H = o.HELP; D = {}
    if p == "check": D = {f"{b:.0f} m rock walls": dict(H, b=b, walls="rock") for b in (50., 100.)} | {"plug 100 m": dict(H, b=100., walls="plug")}
    if p == "main":
        for rk, k in (("helpful", H), ("middle", {})):
            for l in ("wall", "ramp"):
                for C in CR:
                    D[f"{rk} | {l} | {C} | head 50"] = dict(k, **REAL, crest=C, land=l)
                    if rk == "helpful": D |= {f"{rk} | {l} | {C} | head {h}": dict(k, **REAL, crest=C, land=l, head=float(h)) for h in (20, 100)}
    if p == "pace": D = {f"sill x{m} | {l} | {C}": dict(H, **REAL, crest=C, land=l, msill=m) for m in (.1, .25, .5, 2., 4.) for l in ("wall", "ramp") for C in CR[1:]}
    if p == "walls":
        for l in ("wall", "ramp"):
            for C in CR[1:]:
                D[f"0.7 x sqrt(Q) | {l} | {C}"] = dict(H, **{**REAL, "reg": .7}, crest=C, land=l)
                if C in (2700, 3000, 3250): D |= {f"rock walls {b} m, {Pc} | {l} | {C}": dict(H, walls="rock", b=float(b), Pc=float(Pc), crest=C, land=l) for b in (100, 400, 1600) for Pc in (270, 930, 1720)}
    if p == "bad":
        V = (("half pace", {**H, "M": .5}), ("85 m/day", {**H, "Rcap": 85.}), ("74 slow miles at 0.05", {**H, "slow": AL, "pace": .05}), ("no limestone falls", {**H, "falls": "none"}), ("grinding only", dict(alpha=.05)))
        D = {f"{nm} | {l} | {C}": dict(k, **REAL, crest=C, land=l) for nm, k in V for l in ("wall", "ramp") for C in CR[1:]}
    if p == "half": D = {f"{nm} | {l} | {C}": dict(H, **REAL, crest=C, land=l, **k) for nm, k in (("half step", dict(fine=.5)), ("added rock 1 km wide", dict(box=1000.))) for l in ("wall", "ramp") for C in CR[1:]}
    if p == "slow":
        R = dict(REAL, land="ramp", msill=.1); D = {f"half step | {C}": dict(H, **R, crest=C, fine=.5) for C in CR[2:]}
        for nm, k in (("middle rock", {}), ("grinding only", dict(alpha=.05)), ("half pace", {**H, "M": .5}), ("85 m/day", {**H, "Rcap": 85.}), ("74 slow miles at 0.05", {**H, "slow": AL, "pace": .05}), ("no limestone falls", {**H, "falls": "none"})): D |= {f"{nm} | {C}": dict(k, **R, crest=C) for C in (3000, 3500)}
    return D
if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor
    p = sys.argv[1]; J = parts(p)
    with ProcessPoolExecutor(int(sys.argv[2]) if len(sys.argv) > 2 else 6, initializer=start) as e: out = dict(e.map(run, J.items()))
    json.dump(out, open(f"data/dem/rock_sill_{p}.json", "w"), indent=1)
    for k, v in out.items(): print(k, "|", *(f"{a}={b}" for a, b in v.items()))
    if p == "check":
        rk, pl = json.load(open("data/dem/outlet_rock0.json")), json.load(open("data/dem/outlet_plug0.json"))
        for n, q in (("50 m rock walls", rk["threshold 930, n 0.04, 50 m, doc basin"]), ("100 m rock walls", rk["threshold 930, n 0.04, 100 m, doc basin"]), ("plug 100 m", pl["wear 1, 100 m"])): print("CHECK", n, "old", q["ends"], q["miles"], q["all_cut_yr"], q["peak_Mm3s"], "new", out[n]["ends"], out[n]["miles"], out[n]["all_cut_yr"], out[n]["peak_Mm3s"])
