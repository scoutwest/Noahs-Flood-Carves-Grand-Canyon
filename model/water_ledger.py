"""SUPERSEDED for results by model/one_drop.py (Section 8), which reuses its transport formulas and gorge checks. Section 11W.
Phase 2 simplified: the canyon as a WATER LEDGER.  ~10 s: python -m model.water_ledger

Lamb & Fonstad (2010): at Canyon Lake Gorge "bedrock strength did not limit the rate of erosion"; the flood's ability to CARRY
the plucked blocks did. So strength sets only the plucking THRESHOLD, and speed is the slower of plucking and carrying.
  plucking   R = M K (rho g h - tau_c) if rho g q >= Pc      (law of 11T; M from events above threshold, not Niagara)
  boulders   Qb = 5.7 W (R g D^3)^.5 (tau* - tau*c)^1.5      (the formula Lamb & Fonstad used), flow depth from their eq. 1
  grinding   boulder flux falls as exp(-alpha x), so the boulder ramp below the waterfall has slope S = alpha dH and uses drop dH
  sand       Engelund & Hansen (1967) total load on the gentler river downstream; mud is carried freely
No free 'sediment concentration' remains: the old 2-15 % input is now an output."""
import json, sys, numpy as np
import model.phase2_headcut as h
G, RHO, YR, MI = 9.81, 1000., h.YR, h.MI
AREA = 330000.                       # km2, Colorado Plateau inside the river's catchment (Dorsey & Lazear poster 2011)

def depth(q, S, ks): return (q*ks**(1/6)/(8.1*np.sqrt(G*S)))**0.6                       # Lamb & Fonstad eq. 1 with u* = sqrt(g h S)
def tcrit(S): return 0.15*S**.25                                                       # their ref. 28 (Lamb et al. 2008)
def boulders(q, S, D, R=1.65, H=None, tc=None):
    """Boulder transport per unit width, m2/s of rock."""
    H = depth(q, S, D) if H is None else H; tc = tcrit(S) if tc is None else tc
    return 5.7*np.sqrt(R*G*D**3)*np.maximum(H*S/(R*D)-tc, 0)**1.5
def sand(q, S, d, R=1.65):
    """Engelund-Hansen volume concentration, bed roughness 0.1 m; capped at 0.25 (top of what is treated as water flow here)."""
    H = depth(q, S, .1); U = q/H; return np.minimum(.05*U**5/(np.sqrt(G)*(U/np.sqrt(H*S))**3*R*R*d)/q, .25)

def gorge_checks():
    o = {}
    o["canyon_lake_days (observed ~3; excess-stress range of the paper)"] = [round(2.3e5/(53.5*5.7*np.sqrt(1.5*G*.49**3)*(t/(RHO*1.5*G*.49)-.06)**1.5)/86400, 1) for t in (580., 610.)]
    o["box_canyon_days (paper 35-160)"] = [round(1.53e7/(W*float(boulders(0, .0185, .29, 1.8, H)))/86400) for W, H in ((47, 2.5), (56, 3.9))]
    r = lambda q: h.K*(RHO*G*(q*q/G)**(1/3)-h.b.TAU_C)*86400
    d = lambda y: h.K*(RHO*G*y-h.b.TAU_C)*86400
    o["retreat_m_per_day"] = {"Box Canyon": dict(law=[round(r(800/120)), round(r(2800/120))], reported=[round(2680/160), round(2680/35)]),
        "Dettifoss area, extreme flood (8.1 m toppling depth)": dict(law=round(d(8.1)), reported=[round(2000/(1000/24)), round(2000/(100/24))]),
        "Dettifoss between floods, m/yr": dict(law_if_threshold_ignored=round(d(3)*365), reported=.3)}
    q = 5184/670; o["niagara_stream_power_kW_m2"] = round(RHO*G*q/1000); return o

def terrain(sill, S=.6):
    T = h.terrain(); z = h.floor(T, sill, S); f = z[T["node"]]
    v = np.bincount(T["node"], np.clip(np.minimum(T["cl"], f)-T["zc"], 0, None)*T["cell"], len(T["x"]))
    dx = np.gradient(T["x"]); k = np.ones(21)/21; A = np.convolve(v/dx, k, "same")/np.convolve(np.ones(len(v)), k, "same"); A *= v.sum()/(A*dx).sum()
    return T, z, A, v.sum()                                                             # A = rock to remove per metre of river (10-mile mean)

def capacity(Q, p):
    """Rock-to-water volume ratio the flow can carry, and which load limits it."""
    W = p["a"]*np.sqrt(Q); q = Q/W; S0 = np.minimum(p["alpha"]*p["dH"]/1000, .08)
    cb = boulders(q, S0, p["D"])/q/p["coarse"]; cs = sand(q, p["S"], p["d"])/p["sandy"]; return np.minimum(cb, cs), cb < cs

def carve(T, A, p, tmax=100*YR, frac=1., track=False):
    n = len(p["M"]); X = np.full(n, T["x"][-1]); t = np.zeros(n); live = np.ones(n, bool); lim = np.zeros((3, n)); hist = [(0., X[0])]; dx0 = T["x"][1]-T["x"][0]
    while live.any():
        Q = p["Qin"]+p["VF"]/p["tau"]*np.exp(-t/p["tau"]); c, bl = capacity(Q, p)
        Rp = h.rate(Q, p["a"], p["M"], p["Pc"]); Rc = c*Q/np.interp(X, T["x"], A); R = np.minimum(Rp, Rc)
        dt = np.minimum(np.where(R > 0, dx0*frac/np.maximum(R, 1e-30), np.inf), .02*np.maximum(p["tau"], t)*frac)*live
        move = R*dt; lim += np.array([(Rp <= Rc), (Rp > Rc) & bl, (Rp > Rc) & ~bl])*move
        X = X-move; t = t+dt; live &= (X > 0) & (t < tmax); hist.append((t[0], max(X[0], 0)))
    return np.where(X <= 0, t, np.inf), np.maximum(X, 0), lim.argmax(0), np.array(hist)

def needed(T, A, **k):
    """Smallest Flood volume (km3) that finishes within 100 years, all else as the example."""
    v = np.logspace(4, 7, 121); p = {a: np.repeat(b, 121) for a, b in one(**k).items()}; p["VF"] = v*1e9; ok = np.isfinite(carve(T, A, p)[0]); return float(f"{v[ok][0]:.2g}") if ok.any() else None

BASE = dict(M=1., a=3., Pc=22.4, VF=6e14, tau=5*YR, Qin=100., alpha=.02, dH=600., D=1., d=3e-4, S=.002, coarse=.36, sandy=.40)
def one(**k): return {a: np.array([float(v)]) for a, v in {**BASE, **k}.items()}
def sample(n, seed):
    rng = np.random.default_rng(seed); u = lambda: (rng.permutation(n)+rng.random(n))/n; lg = lambda a, b: a*(b/a)**u(); ln = lambda a, b: a+(b-a)*u()
    return dict(M=lg(.1, 1), a=ln(1.4, 5), Pc=lg(22.4, 2200), VF=lg(1e13, 1e15), tau=lg(1, 30)*YR, Qin=lg(7, 500), alpha=lg(.002, .05), dH=ln(300, 850), D=lg(.5, 2),
                d=lg(1e-4, 1e-3), S=ln(.0013, .004), coarse=ln(.25, .60), sandy=ln(.25, .50))

if __name__ == "__main__":
    SILL = 1710.; T, z, A, V = terrain(SILL); out = dict(checks=gorge_checks(), sill_m=SILL, rock_below_floor_km3=round(V/1e9), rock_above_floor_km3=round(h.split(T, z)[1]/1e9), lake_km3=round(float(np.interp(SILL, T["stage"], T["vol"]))/1e9), lake_area_km2=round(float(np.interp(SILL, T["stage"], T["area"]))/1e6))
    runs = {}
    for nm, k in (("example 600,000 km3", {}), ("old example's water, 40,000 km3", dict(VF=4e13)), ("100,000 km3", dict(VF=1e14)), ("200,000 km3", dict(VF=2e14)), ("400,000 km3", dict(VF=4e14)), ("1,000,000 km3", dict(VF=1e15)), ("slow drain, 15 yr", dict(tau=15*YR)),
                  ("M = 0.3", dict(M=.3)), ("M = 0.1", dict(M=.1)), ("massive rock threshold", dict(Pc=2200)), ("slow grinding 0.5 %/km", dict(alpha=.005)), ("fast grinding 5 %/km", dict(alpha=.05)), ("lake alone", dict(VF=0))):
        arr, X, l, H = carve(T, A, one(**k)); c = float(capacity(np.array([one(**k)["VF"][0]/one(**k)["tau"][0]+100]), one(**k))[0][0])
        runs[nm] = dict(years=None if np.isinf(arr[0]) else round(float(arr[0]/YR), 2), miles_cut=round(float((T["x"][-1]-X[0])/MI), 1), limited_by=("plucking", "carrying boulders", "carrying sand")[l[0]], rock_to_water=round(c, 4))
        if k == {}: np.savez("data/dem/water_ledger_example.npz", hist=H, x=T["x"], bed=T["bed"], z0=z, rim=T["rim"]); out["example_miles"] = {str(d): round(float((T["x"][-1]-np.interp(d*86400, H[:, 0], H[:, 1]))/MI), 1) for d in (1, 7, 30, 90, 180, 365.25, 730.5, 1095.75, 1461, 1826.25)}
    out["water_needed_km3"] = {nm: {str(v): needed(T, A, **{key: v*f}) for v in vals} for nm, key, f, vals in (("grinding, % of mass per km", "alpha", .01, (.2, .5, 1, 2, 3, 5)), ("boulder size, m", "D", 1, (.3, .5, 1, 2)), ("drain time, yr", "tau", YR, (1, 5, 15, 30)),
        ("plucking rate M", "M", 1, (.1, .3, 1)), ("rock threshold, kW/m2", "Pc", 1, (22.4, 2200)), ("ramp drop, m", "dH", 1, (300, 600, 850)), ("boulder-forming share", "coarse", 1, (.25, .36, .6)))}
    ex = one(); Qa = float(ex["Qin"][0]+ex["VF"][0]/ex["tau"][0]*np.exp(-runs["example 600,000 km3"]["years"]*YR/ex["tau"][0])); o = h.drain(T["stage"], T["vol"], SILL, T["stage"][0], 3., 1., 22.4, .006, Qa); H = o["hist"]
    out["lake_drain_in_example"] = dict(flood_flow_at_arrival=float(f"{Qa:.3g}"), peak_m3_s=float(f"{o['Qpeak']:.3g}"), level_m_after_days={str(d): round(float(np.interp(d*86400, H[:, 0], H[:, 2]))) for d in (.25, .5, 1, 2, 3)})
    out["runs"] = runs; out["step_check_years"] = [round(float(carve(T, A, one(), frac=f)[0][0]/YR), 3) for f in (1, .5, .25)]; ens = []
    for seed in (11, 1, 2, 3):
        p = sample(2000, seed); arr, X, l, _ = carve(T, A, p); ok = np.isfinite(arr); v = p["VF"]/1e9; rk = lambda y: np.argsort(np.argsort(y)).astype(float); sc = -np.where(ok, arr/YR, 100+X/1e3)
        ens.append(dict(seed=seed, success=round(float(ok.mean()), 3), by_water={f"{lo:,}-{hi:,}": round(float(ok[(v >= lo) & (v < hi)].mean()), 3) for lo, hi in ((10000, 40000), (40000, 100000), (100000, 300000), (300000, 1000000))}, min_water_km3=round(float(v[ok].min())), median_years=round(float(np.median(arr[ok])/YR), 1), limited_by={k: round(float((l[ok] == i).mean()), 2) for i, k in enumerate(("plucking", "boulders", "sand"))},
             rank_correlation={k: round(float(np.corrcoef(rk(p[k]), rk(sc))[0, 1]), 2) for k in p}))
        if seed == 11: np.savez("data/dem/water_ledger_ensemble.npz", VF=v, ok=ok)
    out["ensemble"] = ens; out["water_depth_km_over_plateau"] = {f"{v:,}": round(v/AREA, 2) for v in (40000, 200000, 600000, 1000000)}
    Zs = T["stage"]; out["lake_km3_at"] = {str(int(s)): round(float(np.interp(s, Zs, T["vol"]))/1e9) for s in (1700, 1710, 1750, 1795)}
    print(json.dumps(out, indent=1)); json.dump(out, open("data/dem/water_ledger.json", "w"), indent=1)
