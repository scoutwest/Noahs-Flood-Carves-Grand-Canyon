"""Can the outlet stay narrow?  Pool, outlet, route, limestone, lakes and main fall in one model.  (rules and results: notes/Outlet test - rules and results.md)
python -m model.outlet PART [processes]   parts: check | rock | plug | regime | cases | stretch | rock0 | plug0 | cases0  (0: no lakes).  About 1-3 min each with 2 processes; run them side by side

The canyon below is model/ledge.py. This class gives it the flow and lowers the route above the main fall.
  pool     level pool. basin='runs': storage used in 8.22 (model/drain_logs.py). basin='doc': the whole Upper Colorado and Little Colorado (model/catchment.py), the figure the main document states.
           All water above the outlet's floor can leave; nothing is released by hand.
  outlet   critical flow through a slot of floor width b. Rock above the starting floor stands vertical unless vertical=False; rock cut later lies back at 50 degrees when collapse=True.
           slot_m > 0 adds friction along a flat slot of that length (favourable: it slows the water).
  floor    every point of the route drops at f S Rp (as in model/coupled_notch.py). own=True: across the high ground the outlet's own flow per metre does the cutting; False: the river's, as in 8.22.
  walls    'fixed'  typed-in width, as in 8.22
           'rock'   each wall is worn at K (shear - tau_c), as the bed law of model/phase2_headcut.py, where stream power on it passes Pc. Shear = 0.75 rho g n^2 U^2 / h^(1/3)
           'plug'   loose plug, base 4 x height: worn at the Engelund-Hansen rate the outlet's flow can carry (0.25 at most), times 'wear'
           'regime' never narrower than reg x (flow)^0.5
  width is capped at 5 km, the river's own cap.
Added for model/rock_outlet_runs.py (all off by default, so earlier results are unchanged)
  floor     another starting floor for the outlet: the route is lowered to it
  shape     the gap's measured cross-section above its floor, [(height, extra width), ...]
  own_water the storage above a gap whose real floor is at this level, moved to the Kaibab"""
import json, sys, numpy as np, model.plugged as pl, model.ledge as g, model.limestone as L, model.coupled_notch as c, model.water_ledger as w
G, YR, DAY, TAN, HELP = 9.81, c.YR, c.DAY, c.TAN, pl.HELP; CREST = 2293.
def storage(basin):
    if basin == "runs": return c.R["g"], c.R["V"]
    if basin not in c.R:
        from model.log_plugs import basin as B
        from model.catchment import store
        z, a, _, _ = B(); c.R[basin] = store(z, a, c.R["g"])
    return c.R["g"], c.R[basin]
class Outlet:
    def __init__(s, level=3000., b=100., walls="fixed", cutting="all", own=True, collapse=True, vertical=True, slot_m=0., n=.04, wear=1., reg=.4, lakes=0, basin="doc", floor=None, shape=None, own_water=None, p=None):
        s.__dict__.update({k: v for k, v in locals().items() if k != "s"}); s.p = p = {**L.BASE, **p}; R = c.R; s.g, s.V = storage(basin)
        if own_water: s.g = s.g-(own_water-CREST)          # the storage of a gap whose floor stands at own_water, moved to the Kaibab
        s.v = float(np.interp(level, s.g, s.V)); s.part = 1.; s.t = 0.; s.b0 = b
        s.z0 = c.surface({**c.BASE, "land": "today"}); s.high = np.arange(len(s.z0)) >= c.NM-1; s.high &= s.z0 > 2200
        if floor: s.z0 = np.minimum(s.z0, floor); s.high = (np.arange(len(s.z0)) >= c.NM-1) & (R["x"] <= R["x"][c.NM-1]+30*c.MI) & (s.z0 > floor-93)          # granted: an older notch through the high ground, down to 'floor'
        s.F = np.zeros(len(s.z0)); s.E = np.zeros(len(s.z0)); s.out = 0.; s.burst = []; s.log = []; s.Lc = R["x"][-1]; s.H0 = level-(floor or CREST); s.Sg = np.logspace(-6, 0, 240); s.db = 0.; s.top = b
    def rating(s, sill):
        """Flow, depth and speed against head, critical at the control; walls as described."""
        cut = max(s.z0.max()-sill, 0); y = np.r_[0, np.geomspace(.5, 2500, 60)]; cot = 1/TAN; d = np.minimum(y, cut) if s.collapse else 0*y
        T = s.b+2*cot*(d if s.vertical else y); A = s.b*y+(2*cot*(d*y-d*d/2) if s.vertical else cot*y*y); Q = np.sqrt(G*A**3/T); H = y+A/(2*T)
        if s.shape: hy, hw = np.array(s.shape).T; e = np.interp(y-cut, hy, hw, left=0.); T = T+e; A = A+np.r_[0, np.cumsum((e[1:]+e[:-1])/2*np.diff(y))]; Q = np.sqrt(G*A**3/T); H = y+A/(2*T)          # measured ground above the starting floor: extra width against height
        if s.slot_m: P = s.b+2*y; U = Q/np.maximum(A, 1e-9); H = H+s.slot_m*s.n**2*U**2/np.maximum(A/P, 1e-3)**(4/3)
        if s.slot_m: H = np.minimum.accumulate(H[::-1])[::-1]+1e-9*np.arange(len(H))          # friction makes very thin flow need more head than deeper flow: keep the deepest flow each head can drive
        s.H, s.Q, s.y, s.A, s.T = H, Q, y, A, T; s.top = s.b+2*cot*cut*s.collapse
    def weir(s, v): return float(np.interp(float(np.interp(v/s.part, s.V, s.g))-s.sill, s.H, s.Q)) if v > 1e8 else 0.          # an empty pool gives nothing, whatever level the table reads
    def flow(s, z, X):
        up = min(int(np.ceil(X/c.DX-1e-9)), len(z)-1); s.sill = float(z[:up].max()) if up > 0 else float(c.R["bed"][0]); s.rating(s.sill); s.q = s.weir(s.v)
        if s.walls == "regime" and X > c.R["x"][c.NM-1]:
            for _ in range(30): s.b = min(max(s.b, s.reg*np.sqrt(s.q)), 5000.); s.rating(s.sill); s.q = s.weir(s.v)
        while len(s.burst) < s.lakes and s.Lc-X >= len(s.burst)/s.lakes*(s.Lc-c.R["x"][c.NM-1]): s.burst.append(s.t)
        s.lk = sum(pl.HOPI*1e9/(11*DAY)*np.exp(-(s.t-b)/(11*DAY)) for b in s.burst)*(s.part)
        h = float(np.interp(s.q, s.Q, s.y)); s.h, s.U = h, s.q/max(float(np.interp(h, s.y, s.A)), 1e-9); s.db = 0.; s.pw = 0.
        if h > .5 and s.b < 5000. and X > c.R["x"][c.NM-1]:
            tau = .75*9810*s.n**2*s.U**2/h**(1/3); s.pw = tau*s.U/1000
            if s.walls == "rock" and s.pw >= s.p["Pc"]: s.db = 2*min(s.p["M"]*c.h.K*max(tau-c.h.b.TAU_C, 0), s.p["Rcap"]/DAY)
            if s.walls == "plug": s.db = s.wear*min(float(w.sand(s.q/s.b, s.n**2*s.U**2/h**(4/3), s.p["d"])), .25)*s.q/(2*s.H0**2*.65)
        s.Q_ = max(s.q+s.lk+s.p["Qin"], 1.); return s.Q_
    def route(s, z, X, Q, W, q, Rp, on, sand):
        up = min(int(np.ceil(X/c.DX-1e-9)), len(z)-1); n = len(z); s.E = np.zeros(n); s.Rmax = Rp
        if up < 2 or s.cutting == "none": s.F = np.zeros(n); return 0., 0.
        p, R, DX = s.p, c.R, c.DX; S = np.zeros(n); S[:up-1] = np.maximum((z[:up-1]-z[1:up])/DX, 0); S[:int(np.argmax(z[:up]))] = 0; col = np.arange(n); a = np.clip(((z-c.LEV[0])/20).astype(int), 0, len(c.LEV)-2)
        B = np.where(z > R["rim"], W+2*(s.z0-z)/TAN, np.maximum((R["A"][col, a+1]-R["A"][col, a])/20, W)); r = np.full(n, Rp); C = lambda x: np.interp(x, s.Sg, qc); qc = np.maximum.accumulate(w.boulders(q, s.Sg, p["D"]))*W; go = np.full(n, bool(on)); hi_ = s.high & (s.own and s.top < W)
        if hi_.any() and s.q > 1:
            be = s.top; qs = s.q/be; go[hi_] = 9.81*qs >= p["Pc"]; r[hi_] = min(p["M"]*c.h.K*max(9810*(qs*qs/G)**(1/3)-c.h.b.TAU_C, 0), p["Rcap"]/DAY); B[hi_] = be+(2*(s.z0-z)/TAN)[hi_]*0; q2 = np.maximum.accumulate(w.boulders(qs, s.Sg, p["D"]))*be; C = lambda x: np.where(hi_, np.interp(x, s.Sg, q2), np.interp(x, s.Sg, qc))
        dec = np.exp(-p["alpha"]*DX/1000); Fin = np.r_[0, s.F[:-1]]*dec; can = go & (S > 0)
        if s.cutting == "fast": dn = w.depth(q, np.maximum(S, 1e-9), p["D"]); can &= q/dn/np.sqrt(G*dn) > 1
        lo, hi = np.zeros(n), np.ones(n); mk = p["coarse"]*B*DX
        for _ in range(9): m = (lo+hi)/2; k = C((1-m)*S) > Fin+m*S*r*mk; lo = np.where(k, m, lo); hi = np.where(k, hi, m)
        E = np.where(can, lo*S*r, 0); rr = float((E*B).sum()*DX)
        if rr > sand: E *= sand/rr; rr = sand
        s.F = np.minimum(Fin+p["coarse"]*E*B*DX, C(S)); s.E = E; s.Rmax = float(np.where(can, r, 0).max(initial=0)); return rr, float(s.F[up-1])
    def dtmax(s, cfl): return min(.05*s.v/s.q if s.q > 1 else np.inf, cfl*c.DX/max(s.Rmax, 1e-9), .2*cfl*s.b/s.db if s.db > 0 else np.inf)
    def advance(s, z, dt):
        k = int(np.searchsorted(s.g, s.sill)); lv = np.sort(np.r_[s.sill+s.H[s.H < s.g[-1]-s.sill], s.g[k:]]); vol = s.part*np.interp(lv, s.g, s.V)          # one implicit step: volume + dt x outflow = volume now, exact for the two tables
        hi = min(s.v, float(np.interp(s.v, vol+dt*np.interp(lv-s.sill, s.H, s.Q), vol))) if s.v > vol[0] else s.v
        s.out += s.v-hi; s.v = hi; s.log.append((s.t/YR, s.b, s.q, s.sill, float(np.interp(s.v/s.part, s.V, s.g)), s.U, s.pw, s.h)); s.t += dt; s.b = min(s.b+s.db*dt, max(5000., s.b)); return z-s.E*dt
    def split(s, share): s.v *= share; s.part = share
    def side(s, share): return (s.q+s.lk)*(1/share-1)          # the Little Colorado side's own flow, which joins below the lake (model/ledge.py); small dams' water is already counted whole
OK = "level b walls cutting own collapse vertical slot_m n wear reg lakes basin floor shape own_water".split()
def run(fine=1., keep=False, tmax=20., **k):
    o = {a: k.pop(a) for a in OK if a in k}; O = Outlet(p=k, **o); tr = []
    r = g.run(**{**dict(land="today", outlet=O, tmax=tmax, dtm=(2. if O.lakes else 5.)*fine, cfl=.5*fine, track=tr), **k}); H = np.array(O.log); X = np.array([v[1] for v in tr])*c.MI; pre = X[:len(H)] > c.R["x"][c.NM-1]; P = H[pre] if pre.any() else H[:1]
    d = lambda f: next((round(float(a[0]*365.25), 2) for a in H if a[1] >= f*O.b0), None); top = P[P[:, 2].argmax()]
    q = dict(ends=r["ends"], crest_yr=r["crest_yr"], all_cut_yr=r["all_cut_yr"], miles=r["wall_miles"], width_start=O.b0, width_end=round(float(P[-1, 1])), days_to_double=d(2), days_to_10x=d(10), peak_Mm3s=round(float(P[:, 2].max()/1e6), 1), speed_at_start=round(float(H[0, 5])), wall_power_start=round(float(H[0, 6])), width_over_sqrtQ_at_peak=round(float(top[1]/np.sqrt(top[2])), 3), sill_after_1yr=round(float(np.interp(1, P[:, 0], P[:, 3]))))
    return (q, H, tr) if keep else q
def one(a): return a[0], run(**a[1])
def parts(p):
    if p.endswith("0"): return {k: {**v, "lakes": 0} for k, v in parts(p[:-1]).items()}          # the same part with no lakes (rock0, plug0, cases0)
    al = [tuple(b) for b in L.BASEMENT]; W = (50., 100., 200.); old = dict(own=False, collapse=False, basin="runs"); D = {}
    if p == "check":
        for b in (100., 200.): D[f"simple, not cutting, {b:.0f} m (8.22: 5.5 yr / 211 mi)"] = dict(HELP, **old, b=b, cutting="none", top=0.); D[f"simple, cutting, {b:.0f} m (8.22: 3.2 / 2.7 yr)"] = dict(HELP, **old, b=b, top=0.)
        for b in (100., 200.): D[f"full, 20 lakes, not cutting, {b:.0f} m (8.22: 4.3 yr / 287 mi)"] = dict(HELP, **old, b=b, cutting="none", lakes=20)
        for nm, k in (("all together, old outlet", {}), ("+ doc's basin", dict(basin="doc")), ("+ outlet cut by its own flow", dict(basin="doc", own=True)), ("+ new walls lie back at 50 deg", dict(basin="doc", own=True, collapse=True)), ("+ all walls at 50 deg", dict(basin="doc", own=True, collapse=True, vertical=False))):
            for b in W+(400.,):
                for l in (0, 20): D[f"{nm}, {b:.0f} m, {l} lakes"] = dict(HELP, **{**old, **k}, b=b, lakes=l)
    if p == "rock":
        for Pc in (270., 930., 1720.):
            for n in (.03, .04, .05):
                for b in W:
                    for bs in ("doc", "runs"): D[f"threshold {Pc:.0f}, n {n}, {b:.0f} m, {bs} basin"] = dict(HELP, Pc=Pc, n=n, b=b, walls="rock", lakes=20, basin=bs)
        for n in (.03, .05):
            for b in W: D[f"13 km slot with friction, threshold 930, n {n}, {b:.0f} m"] = dict(HELP, n=n, b=b, walls="rock", lakes=20, slot_m=13e3)
    if p == "plug": D = {f"wear {f:g}, {b:.0f} m": dict(HELP, wear=f, b=b, walls="plug", lakes=20) for f in (1, .1, .01, .001, 1e-4, 1e-5, 1e-6, 1e-7) for b in W}
    if p == "regime": D = {f"{a} x sqrt(Q), {n} lakes": dict(HELP, reg=a, b=100., walls="regime", lakes=n) for a in (.05, .1, .2, .4, 1.4, 3.) for n in (0, 20)}
    if p == "cases":
        V = (("helpful", HELP), ("grinding only", dict(alpha=.05)), ("blocks only", dict(D=.3)), ("share only", dict(coarse=.25, Dcoarse=.25)), ("grinding + blocks", dict(alpha=.05, D=.3)), ("grinding + share", dict(alpha=.05, coarse=.25, Dcoarse=.25)), ("blocks + share", dict(D=.3, coarse=.25, Dcoarse=.25)), ("middle rock", {}), ("half pace", {**HELP, "M": .5}), ("85 m/day", {**HELP, "Rcap": 85.}), ("74 slow miles at 0.05", {**HELP, "slow": al, "pace": .05}), ("no limestone falls", {**HELP, "falls": "none"}), ("no lakes", {**HELP, "lakes": 0}))
        for nm, k in V:
            for b in W: D[f"{nm}, {b:.0f} m"] = {**dict(b=b, walls="fixed", lakes=20), **k}
    if p == "stretch": D = {f"{l} m, {b:.0f} m wide, {n} lakes": dict(HELP, level=float(l), b=b, lakes=n) for l in (3000, 3250, 3500) for b in (50., 100., 200., 400., 800.) for n in (0, 20)}
    if p == "half": D = {f"{nm}, {b:.0f} m, half step": dict(HELP, **k, b=b, walls="rock", fine=.5) for nm, k in (("rock 930", {}), ("rock 1720", dict(Pc=1720.)), ("rock 270", dict(Pc=270.))) for b in W}; D |= {f"plug, wear {f:g}, 100 m, half step": dict(HELP, b=100., walls="plug", wear=f, fine=.5) for f in (1e-4, 1e-6)}
    return D
def start(): c.load(); g.load()
if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor
    p = sys.argv[1]; J = parts(p); i, k = map(int, sys.argv[3].split("/")) if len(sys.argv) > 3 else (0, 1); J = dict(list(J.items())[i::k])          # third argument, e.g. 0/4: run a quarter of the part, to a file of its own
    with ProcessPoolExecutor(int(sys.argv[2]) if len(sys.argv) > 2 else 6, initializer=start) as e: out = dict(e.map(one, J.items()))
    json.dump(out, open(f"data/dem/outlet_{p}{f'_{i}of{k}' if k > 1 else ''}.json", "w"), indent=1)
    for k, v in out.items(): print(k, "|", *(f"{a}={b}" for a, b in v.items()))
