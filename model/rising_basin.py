"""Could a rising basin floor push the water out slowly?  (rules, fixed first, and results: notes/Rising basin test - rules and results.md)
python -m model.rising_basin PART [processes]    parts: main | rock | shape | bad | control | slow | strict | dams      run side by side
The outlet model of model/muddy.py with loose walls. The basin's level table is lowered by the rise still to come, so the pool's level against the outlet is (level in the basin) - (rise left)."""
import json, sys, numpy as np, model.muddy as M, model.outlet as o, model.ledge as g, model.plugged as pl, model.limestone as L
YR = M.YR; HEAD = 20.          # the outlet starts already washed open to the river's 5 km cap, with 20 m of water over it: the harshest width
def left(t, U, T, how):
    """Rise still to come, m, at time t (s)."""
    u = min(max(t/(T*YR), 0.), 1.)
    if how == "early": u = 1-(1-u)**2          # fast at first, then slowing
    if how == "late": u = u*u
    if how == "jerks": u = np.floor(u*12)/12+min((u*12) % 1*10, 1)/12 if u < 1 else 1.          # 12 jerks, each over a tenth of its interval
    return U*(1-u)
class Rising(M.Muddy):
    def __init__(s, *a, U=707., T=3., how="even", **k): super().__init__(*a, **k); s.U_, s.T_, s.how = U, T, how; s.g0 = s.g.copy(); s.v = float(np.interp(o.CREST+U+HEAD, s.g0, s.V)); s.H0 = 50.; s.g = s.g0-U
    def flow(s, z, X): s.g = s.g0-left(s.t, s.U_, s.T_, s.how); return super().flow(z, X)
    def advance(s, z, dt): s.g = s.g0-left(s.t+dt, s.U_, s.T_, s.how); return super().advance(z, dt)
def one(a):
    n, k = a; k = dict(k); M.WEAR.clear(); M.patch(k.pop("mud", 0.)); fine = k.pop("fine", 1.); kw = {q: k.pop(q) for q in ("U", "T", "how") if q in k}; k["Pc"] = 930./M.rel(M.MUD)
    O = Rising(p=dict(k), lakes=0, basin="doc", level=3000., b=5000., walls="plug", **kw); r = g.run(land="today", outlet=O, tmax=8., dtm=2.*fine, cfl=.5*fine, **k); H = np.array(O.log); q = H[:, 2]; dt = np.diff(H[:, 0], append=H[-1, 0])
    half = float(np.interp(.5*O.out, np.cumsum(q*dt)*YR, H[:, 0])); return n, dict(ends=r["ends"], miles=r["wall_miles"], yr=round(float(r["all_cut_yr"]), 2) if r["all_cut_yr"] else None, crest_yr=r["crest_yr"], width=round(float(H[:, 1].max())), peak_Mm3s=round(float(q.max()/1e6), 1), half_gone_yr=round(half, 2), out_km3=round(O.out/1e9), ledge_mi=r["ledge_miles_left"])
def jobs(p):
    H = pl.HELP; al = [tuple(b) for b in L.BASEMENT]
    if p == "main": return {f"rise {U:.0f} m over {T:g} yr | mud {m:.0%}": dict(H, U=U, T=T, mud=m) for m in (0., .1, .2) for U, T in ((707., 1.), (707., 2.), (707., 3.), (707., 4.))} | {f"rise {U:.0f} m over 2 yr | mud 10%": dict(H, U=U, T=2., mud=.1) for U in (300., 500.)}
    if p == "rock": return {f"{n} | {T:g} yr | mud {m:.0%}": dict(k, T=T, mud=m) for n, k in (("0.3 m blocks, 1.8%", dict(H, alpha=.018)), ("0.3 m blocks, 2.4%", dict(H, alpha=.024)), ("ordinary rock, 2%", {}), ("ordinary rock, 4%", dict(alpha=.04))) for T in (2., 3.) for m in (.1, .2)}
    if p == "shape": return {f"{h} | {T:g} yr | mud 10%": dict(H, T=T, mud=.1, how=h) for h in ("early", "late", "jerks") for T in (2., 3.)} | {f"half step | {T:g} yr | mud 10%": dict(H, T=T, mud=.1, fine=.5) for T in (2., 3.)}
    if p == "strict": return {f"0.3 m blocks, grinding slowed by mud ({al_:.1%}) | {T:g} yr | mud {m:.0%}": dict(H, alpha=al_, T=T, mud=m) for m, al_ in ((.1, .013), (.2, .008)) for T in (2., 3., 4.)} | {f"0.3 m blocks, 1.8% | 3 yr | mud 20% | half step": dict(H, alpha=.018, T=3., mud=.2, fine=.5)} | {f"rise 707 m over {T:g} yr | 0.3 m blocks, 1.8% | mud 10%": dict(H, alpha=.018, T=T, mud=.1) for T in (4., 6.)}
    if p == "control": return {f"no rise, floor {U:.0f} m lower | {n} | mud {m:.0%}": dict(k, U=U, T=1e6, mud=m) for U in (707., 500.) for n, k in (("helpful", H), ("0.3 m blocks, 2.4%", dict(H, alpha=.024)), ("ordinary rock, 2%", {})) for m in (0., .1, .2)}
    if p == "slow": return {f"rise 707 m over {T:g} yr | {n} | mud {m:.0%}": dict(k, T=T, mud=m) for T in (6., 10., 30.) for n, k in (("helpful", H), ("0.3 m blocks, 2.4%", dict(H, alpha=.024))) for m in (.1, .2)}
    return {f"{n} | {T:g} yr | mud 20%": dict(H, T=T, mud=.2, **k) for n, k in (("half pace", dict(M=.5)), ("85 m/day", dict(Rcap=85.)), ("74 slow miles at 0.05", dict(slow=al, pace=.05)), ("no limestone falls", dict(falls="none"))) for T in (2., 3.)}
def dams():
    import model.log_plugs as p, model.catchment as c
    z, a, h, w = p.basin(); A = float(a[z < 2293].sum()); V = p.held(3000, (z, a, h, w)); tall = lambda l: dict(tallest_m=round(l-h.min()), rim_km=round(w[h < l].sum()/1e3))
    return dict(rim_rises_too=tall(3000), rim_stays=tall(2303), floor_area_below_crest_km2=round(A/1e6), floor_rise_for_same_water_m=round(V[0]*1e9/A), water_above_and_below_crest_km3=[round(v) for v in V])
if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor
    p = sys.argv[1]
    if p == "dams": r = dams(); print(r)
    else:
        with ProcessPoolExecutor(int(sys.argv[2]) if len(sys.argv) > 2 else 2, initializer=M.start) as e: r = dict(e.map(one, jobs(p).items()))
        for n, v in r.items(): print(p, "|", n, "|", *(f"{a}={x}" for a, x in v.items()))
    json.dump(r, open(f"data/dem/rising_basin_{p}.json", "w"), indent=1)
