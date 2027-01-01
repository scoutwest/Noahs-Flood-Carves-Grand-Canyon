"""Can the notch cut?  Lake level, notch, route and main waterfall solved together (set-aside file, Section 11AB).
~1 min, 6 processes: python -m model.coupled_notch   ("sweep" instead runs only the 240 random runs and the least-water search, ~1.5 min; "rebuild" redoes the route tables)

One route, Lees Ferry -> confluence (notch) -> Grand Wash Cliffs. Nothing is typed in for the notch's speed: it comes out of the project's own laws.
  lake      level pool behind a closed rim; storage from model/drain_logs.basin(). Outlet = highest ground left on the route. Critical flow over it.
  route     every point upstream of the main fall lowers at E = f S Rp: small falls holding a share f of the local slope S retreat at the plucking speed Rp.
            f is what still leaves enough slope, (1-f) S, to carry the boulders arriving from upstream plus those made on the spot (as in one_drop.carve).
  main fall one_drop.carve's rule, from the cliffs up to Lees Ferry, sharing its carrying capacity with the boulders sent down by the route above it.
  rock      cut from the rim, both canyons, each cubic metre once (canyon shape from elevation data; anything above today's rim is a box as wide as the flow, 50-degree walls).
Where falls exist upstream of the main one is NOT known, so three cases:  all = everywhere there is a slope;  fast = only where the slope makes the flow
supercritical;  none = nowhere (bare slope still erodes if its own power passes the threshold)."""
import json, sys, numpy as np
from scipy.signal import lfilter
import model.water_ledger as w, model.phase2_headcut as h
G, YR, DAY, MI, TAN = 9.81, h.YR, 86400., h.MI, h.TAN
FILE, LEV = "data/dem/route_tables.npz", np.arange(300., 3000., 20.)

def build():
    """Route, rock area below each level at each node, lake storage. Cached: about 40 s."""
    import model.one_drop as o, model.marble as m, model.drain_logs as d
    m.setup(); T, M = o.T, m.M; n = len(T["x"]); dx = np.gradient(T["x"]); k = np.ones(21)/21; norm = np.convolve(np.ones(n), k, "same")
    A = np.array([np.convolve(np.bincount(T["node"], np.clip(np.minimum(T["cl"], l)-T["zc"], 0, None)*T["cell"], n)/dx, k, "same")/norm for l in LEV]).T
    f = M["area"] if "area" in M else m.reach()["area"]; B = np.array([f(np.full(len(M["x"]), l))[::-1] for l in LEV]).T
    z, ar, _ = d.basin(); g = np.arange(1100., 4001., 5.); i = np.argsort(z); zc, ac, az = z[i], np.cumsum(ar[i]), np.cumsum((ar*z)[i]); j = np.searchsorted(zc, g); V = np.where(j > 0, g*ac[np.maximum(j-1, 0)]-az[np.maximum(j-1, 0)], 0)
    np.savez(FILE, x=np.r_[M["x"], T["x"][1:]+M["x"][-1]], bed=np.r_[M["bed"], T["bed"][1:]], rim=np.r_[M["rim"], T["rim"][1:]], valley=np.r_[M["rim"], o.z[1:]], A=np.r_[B, A[1:]], nm=len(M["x"]), g=g, V=V, Sm=m.Sm, Sb=o.Sb)

def load():
    global R, NM, DX
    R = {k: v for k, v in np.load(FILE).items()}; NM = int(R["nm"]); DX = float(R["x"][1])
class Cap:
    """one_drop.ramp at fixed grinding and boulder size, on a fine (flow, drop) grid, as fast scalar lookups.
    Flow runs to about 58,000 m2/s. Until 2027-01-01 it stopped at 6,000, which held the main fall's carrying power down in the loose-wall runs (peak 33,000). Values below 6,000 are unchanged."""
    def __init__(s, al, D, Sb, split=0.):
        import model.one_drop as o
        s.q, s.H = np.log(3)+np.log(2000)/20*np.arange(27), np.linspace(np.log(30), np.log(3000), 15); a, b = np.exp(np.meshgrid(s.q, s.H, indexing="ij")); s.f = np.log(o.ramp(a, al, b, D, Sb, split=split)[0])
    def __call__(s, q, H):
        u = min(max((np.log(q)-s.q[0])/(s.q[1]-s.q[0]), 0), 25.9999); v = min(max((np.log(H)-s.H[0])/(s.H[1]-s.H[0]), 0), 13.9999); i, j = int(u), int(v); u -= i; v -= j; f = s.f
        return float(np.exp((1-u)*((1-v)*f[i, j]+v*f[i, j+1])+u*((1-v)*f[i+1, j]+v*f[i+1, j+1])))

BASE = dict(crest=3650., land="ramp", falls="all", head=20., M=1., a=3., Pc=930., alpha=.02, face=54., D=.65, d=3e-4, coarse=.36, sandy=.40, Qin=100., Wmax=5000., face_slope=.05, share=.8, imposed=None, typed=None, shape=1., route_rock=1., base=0., cfl=.5, tmax=60., gap=None, rain_share=1., feed=None)      # gap: fixed width of the opening, m (None: as wide as the river makes it); rain_share: share of Qin that passes Lees Ferry (model/brimful.py); feed: extra inflow, m3/s, as a function of time (model/flood_only.py)
def surface(p):
    """Land along the route at the start. 'today': today's rim, hollows filled to their outlets. 'ramp': straight slope from the crest to the cliffs. 'wall': today's land with a high rim at the notch only."""
    x, rim = R["x"], R["rim"].copy(); i = NM-1; t = rim.copy(); t[i:] = np.maximum.accumulate(rim[i:][::-1])[::-1]
    if p["land"] == "valley": return R["valley"].copy()
    if p["land"] == "today": return t
    s = (p["crest"]-rim[-1])/(x[-1]-x[i]) if p["land"] == "ramp" else p["face_slope"]; u = (x[i:]-x[i])/(x[-1]-x[i]); line = p["crest"]-(p["crest"]-rim[-1])*u**p["shape"] if p["land"] == "ramp" else p["crest"]-s*(x[i:]-x[i]); t[i:] = np.maximum(t[i:], line); return t

def run(keep=False, **k):
    p = {**BASE, **k}; x, bed, rim, A = R["x"], R["bed"], R["rim"], R["A"]; n = len(x)
    if p["base"]: bed = np.minimum(np.maximum(bed, p["base"]+R["Sb"]*(x[-1]-x)), surface({**p, "land": "valley"})-60)      # fall lands on a trough filled to this level, held there (a bound: the fill would be cut down in time)
    z = surface(p); z0 = z.copy(); dec = np.exp(-p["alpha"]*DX/1000); cap = [Cap(p["alpha"], p["D"], s) for s in (R["Sm"], R["Sb"])]
    c0 = p["crest"] if p["typed"] else z.max(); L0 = c0+p["head"]; Vt = lambda l: float(np.interp(l, R["g"], R["V"])); v = Vt(L0); v0 = v; part = 1.; X = x[-1]; F = np.zeros(n); t = out = rock = lost = 0.; H = []; arr = None; Sg = np.logspace(-6, 0, 240); why = "time"; cut0 = None; split = False
    col = np.arange(n); ref = surface({**p, "land": "today"})          # hollows below their outlets held water, not rock
    def below(i, l):                                              # rock area under level l at node i (m2)
        return float(np.interp(l, LEV, A[i]))+max(l-ref[i], 0)*(W+max(l-ref[i], 0)/TAN)
    imp = p["imposed"]; W = 100.
    while True:
        up = int(np.ceil(X/DX-1e-9)); up = min(up, n-1); m = z[:up] if up > 0 else z[:1]; sill = m.max() if up > 0 else bed[0]
        if p["typed"] and X > x[NM-1]: sill = max(c0-p["typed"]*t/DAY, 1710.)          # typed-in notch, as in cutting_notch.py
        if imp: Q = p["Qin"]+imp[0]/imp[1]*np.exp(-t/imp[1])*(p["share"] if split else 1); lev = np.nan
        else:
            def flow(vv):
                hh = max(float(np.interp(vv/part, R["V"], R["g"]))-sill, 0.); q1 = (1.7*p["a"]*hh**1.5)**2
                if p["gap"]: return 1.7*p["gap"]*hh**1.5
                return q1 if p["a"]*np.sqrt(q1) < p["Wmax"] else 1.7*p["Wmax"]*hh**1.5
            lev = float(np.interp(v/part, R["V"], R["g"])); Q = flow(v)
        Q = max(Q, 1.); W = min(p["a"]*np.sqrt(Q), p["Wmax"]); q = Q/W; hc = (q*q/G)**(1/3); on = 9.81*q >= p["Pc"]; Rp = p["M"]*h.K*max(9810*hc-h.b.TAU_C, 0) if on else 0.
        # --- route above the main fall
        E = np.zeros(n); Fout = np.zeros(n); S = np.zeros(n); f = np.zeros(n); B = np.full(n, W)
        if up > 1 and not (imp and p["land"] == "valley") and not p["typed"]:
            S[:up-1] = np.maximum((z[:up-1]-z[1:up])/DX, 0); cs = int(np.argmax(m)); S[:cs] = 0
            qc = np.maximum.accumulate(w.boulders(q, Sg, p["D"]))*W; C = lambda s: np.interp(s, Sg, qc)
            a = np.clip(((z-LEV[0])/20).astype(int), 0, len(LEV)-2); B = np.where(z > rim, W+2*(z0-z)/TAN, np.maximum((A[col, a+1]-A[col, a])/20, W)) if p["route_rock"] == 1 else np.full(n, W*p["route_rock"]); Fin = np.r_[0, F[:-1]]*dec
            can = on & (S > 0)
            if p["falls"] == "fast": dn = w.depth(q, np.maximum(S, 1e-9), p["D"]); can &= q/dn/np.sqrt(G*dn) > 1
            if p["falls"] == "none": can &= False
            if can.any():
                lo, hi = np.zeros(n), np.ones(n); mk = p["coarse"]*B*DX
                for _ in range(9): mid = (lo+hi)/2; g = C((1-mid)*S) > Fin+mid*S*Rp*mk; lo = np.where(g, mid, lo); hi = np.where(g, hi, mid)
                f = np.where(can, lo, 0); E = f*S*Rp
            bare = 9.81*q*S >= p["Pc"]
            if bare.any(): E = np.where(bare, np.maximum(E, np.minimum(p["M"]*h.K*np.maximum(9810*hc*S-h.b.TAU_C, 0), np.maximum(C(S)-Fin, 0)/(p["coarse"]*B*DX))), E)
            rr = float((E*B).sum()*DX); lim = float(w.sand(q, R["Sb"], p["d"]))/p["sandy"]*Q
            if rr > lim: E *= lim/rr; rr = lim
            Fout = np.minimum(Fin+p["coarse"]*E*B*DX, C(S)); dep = float((Fin+p["coarse"]*E*B*DX-Fout)[:up].sum())
        else: rr = dep = 0.; lim = float(w.sand(q, R["Sb"], p["d"]))/p["sandy"]*Q
        # --- main fall
        i = min(int(X/DX), n-2); j = up-1 if up > 0 else 0; zt = float(np.interp(X, x[:up+1], np.r_[z[:up], z[up-1]])) if up > 0 else z[0]; HH = max(zt-float(np.interp(X, x, bed))-p["face"], 60.); u = X/DX-i; Ar = max((1-u)*below(i, zt)+u*below(i+1, zt), 1.); mr = X < x[NM-1]; cp = cap[0 if mr else 1]
        lo, hi = 0., 1.; inc = Fout[max(up-1, 0)]
        for _ in range(12):
            mid = (lo+hi)/2; Hc = max(HH*(1-mid), 1.); g = min((cp(q, Hc)*min(Hc/60, 1)*W-inc)/p["coarse"], lim-rr)/Ar; lo, hi = (mid, hi) if g > mid*Rp else (lo, mid)
        r = lo*Rp
        # --- advance
        cel = float((E[:up]/np.maximum(S[:up], 1e-9)).max()) if up > 1 else 0.; dt = min(p["cfl"]*DX/max(r, cel, 1e-9), 5*DAY if t < YR else 10*DAY, .02*YR); dt = min(dt, max(X, 1.)/max(r, 1e-12)) if r > 0 else dt
        if not imp:
            qi = p["Qin"]+(p["feed"](t) if p["feed"] else 0.); lo, hi = 0., v+dt*(qi if p["feed"] else 0.)
            for _ in range(40): mid = (lo+hi)/2; lo, hi = (lo, mid) if mid+dt*(flow(mid)-qi) > v else (mid, hi)
            qo = (v-hi)/dt+qi; v = hi
        else: qo = Q
        z = z-E*dt; X = max(X-r*dt, 0.); t += dt; F = Fout; out += qo*dt; rock += (rr+r*Ar)*dt; lost += dep*dt
        H.append((t, Q, lev, sill, 0., X, r, rr, dt, q))
        if not split and X <= x[NM-1]:
            split = True; arr = dict(yr=t/YR, level=lev, left=v, sill=sill)
            if not imp: v *= p["share"]; part = p["share"]; p["Qin"] *= p["rain_share"]          # the Little Colorado side drains away; the level stays
        if X <= 0: why = "Lees Ferry"; break
        if t > p["tmax"]*YR: break
        if not on and 9.81*np.sqrt(max(Q, p["Qin"]))/p["a"] < p["Pc"] and (imp is None or t > imp[1]): why = "stalled"; break
    H = np.array(H); o = dict(ends=why, years=round(t/YR, 2), lake_yr=round(arr["yr"], 2) if arr else None, lees_yr=round(t/YR, 2) if X <= 0 else None, miles_main=round((x[-1]-max(X, x[NM-1]))/MI, 1), miles_marble=round(max(x[NM-1]-X, 0)/MI, 1),
        start_level=round(L0), start_km3=round((v0-Vt(R["rim"].min()))/1e9), water_out_km3=round(out/1e9), sill_end=round(float(H[-1, 3])), peak_Mm3s=round(float(H[:, 1].max()/1e6), 2), rock_km3=round(rock/1e9), boulders_stranded_km3=round(lost/1e9))
    if not imp:
        pre = H[:, 5] > x[NM-1]; o["notch_drop_m"] = round(float(H[0, 3]-H[pre][-1, 3])); o["notch_rate_m_day"] = round(float(o["notch_drop_m"]/(H[pre][-1, 0]/DAY)), 2); o["peak_before_lake_Mm3s"] = round(float(H[pre, 1].max()/1e6), 2)
        if arr: o["lake_level_at_arrival"] = round(arr["level"]); o["water_left_km3"] = round(arr["left"]/1e9)
    o = {a: (b.item() if hasattr(b, "item") else b) for a, b in o.items()}; return (o, H, z0, z) if keep else o

def sweep(n, seed):
    """Everything uncertain at once, falls allowed everywhere (the lead's best case). Ranges as in one_drop.ens / water_ledger.sample; crest, shape and width limit added."""
    g = np.random.default_rng(seed); u = lambda: (g.permutation(n)+g.random(n))/n; ln = lambda a, b: a+(b-a)*u(); lg = lambda a, b: a*(b/a)**u()
    P = dict(crest=ln(2500, 3950), M=lg(.06, 1), a=ln(1.4, 5), Pc=lg(270, 1720), alpha=lg(.01, .05), D=lg(.3, 1), face=ln(9, 54), coarse=ln(.25, .6), sandy=ln(.25, .5), d=lg(1e-4, 1e-3), shape=lg(.5, 2), Wmax=lg(2000, 20000), head=ln(20, 60))
    return [{k: float(v[i]) for k, v in P.items()} for i in range(n)]
def job(a): return a[0], run(**a[1])
def pool(jobs):
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(6, initializer=load) as e: return dict(e.map(job, jobs))
def least(a):
    """Least Flood water (km3, 5 or 1 yr drain) that cuts both canyons from the rim, for a given boulder-forming share."""
    c, tau = a
    V = np.logspace(4.5, 6, 25); lo, hi = -1, 25                    # more water always gets farther, so bisect
    while hi-lo > 1:
        m = (lo+hi)//2; ok = run(imposed=(V[m]*1e9, tau*YR), land="today", coarse=c)["ends"] == "Lees Ferry"; lo, hi = (lo, m) if ok else (m, hi)
    return a, float(f"{V[hi]:.2g}") if hi < 25 else None
if __name__ == "__main__":
    import os
    from concurrent.futures import ProcessPoolExecutor
    if not os.path.exists(FILE) or "rebuild" in sys.argv: build()
    V4, V6 = (4e14, 5*YR), (6e14, 5*YR); G_ = {}
    G_["checks"] = {"400,000 km3 over 5 yr, valley floor (documents: 5.8 / 8.4 yr)": dict(imposed=V4, land="valley"), "same, half step": dict(imposed=V4, land="valley", cfl=.25), "300,000 km3 (documents: 9.9 yr, then 22 miles)": dict(imposed=(3e14, 5*YR), land="valley")}
    G_["land and falls"] = {f"{l}, falls {f}": dict(land=l, falls=f) for l in ("ramp", "wall", "today") for f in ("all", "fast", "none")}
    G_["plucking rate and crest"] = {f"crest {c}, plucking {m}": dict(crest=float(c), M=m) for c in (3000, 3650, 3950) for m in (1, .5, .3, .2, .1, .06, .03)}
    G_["one change"] = {nm: k for nm, k in (("step 0.25", dict(cfl=.25)), ("step 0.1", dict(cfl=.1)), ("width limit 2 km", dict(Wmax=2e3)), ("width limit 20 km", dict(Wmax=2e4)), ("width factor 5", dict(a=5.)), ("boulders 1 m", dict(D=1.)), ("boulders 0.3 m", dict(D=.3)), ("grinding 5%", dict(alpha=.05)), ("grinding 1%", dict(alpha=.01)), ("water 14 m over the notch", dict(head=14.)), ("water 15 m over the notch", dict(head=15.)), ("water 100 m over the notch", dict(head=100.)), ("notch box only, walls free", dict(route_rock=.999)), ("rock above the main fall free", dict(route_rock=1e-6)), ("land steep near notch", dict(shape=.5)), ("land flat near notch", dict(shape=2.)), ("wall 1 in 100", dict(land="wall", face_slope=.01)), ("wall 1 in 10", dict(land="wall", face_slope=.1)))}
    G_["typed-in notch, all rock from the rim"] = {f"crest {c}, {r} m/day": dict(crest=float(c), typed=r, land="today") for c in (3000, 3100, 3200, 3300, 3650, 3950) for r in (.2, .3, .6, 1, 2.4)}
    G_["landing level (Hualapai Limestone)"] = {f"{n} km3, lands at {b or 'river bed'}": dict(imposed=v, land="valley", base=b) for n, v in (("400,000", V4), ("600,000", V6)) for b in (0., 600., 900.)}
    G_["boulder share, ramp"] = {f"crest {c}, boulder share {f}": dict(crest=float(c), coarse=f) for c in (2500, 3000, 3650) for f in (.2, .1, .05, .02)}
    OUT = "data/dem/coupled_notch.json"; slow = "sweep" in sys.argv; out = json.load(open(OUT)) if os.path.exists(OUT) else {}
    with ProcessPoolExecutor(6, initializer=load) as e:
        jobs = [] if slow else [((g, n), k) for g, d in G_.items() for n, k in d.items()]
        for g in ({} if slow else G_): out[g] = {}
        for (g, n), o in e.map(job, jobs): out.setdefault(g, {})[n] = o
        if slow:
            out["least_km3_both_from_rim_[share, drain yr]"] = {f"{a[0]}, {a[1]} yr": v for a, v in e.map(least, [(c, t) for c in (.36, .2, .1, .05) for t in (5, 1)])}
            for seed in (11, 1):
                P = sweep(120, seed); o = [v for _, v in e.map(job, list(enumerate(P)))]; out[f"sweep seed {seed}"] = dict(runs=120, reach_lake=sum(v["lake_yr"] is not None for v in o), both=sum(v["lees_yr"] is not None for v in o), miles_10_50_90_max=[round(float(q), 1) for q in np.quantile([v["miles_main"] for v in o], [.1, .5, .9, 1])], stalled_under_5_miles=sum(v["miles_main"] < 5 for v in o))
    json.dump(out, open(OUT, "w"), indent=1)
    for g, d in out.items():
        print("##", g)
        for n, o in d.items(): print("  ", n, "|", {k: o.get(k) for k in ("ends", "lake_yr", "lees_yr", "miles_main", "miles_marble", "water_out_km3", "peak_Mm3s", "rock_km3", "notch_rate_m_day")} if isinstance(o, dict) else o)
