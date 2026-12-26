"""Steps plus small dams on real ground.  (rules and results: notes/Steps and small dams test - rules and results.md)   python -m model.steps_dams PART [processes]
PART: check | main10 | main30 | main100 | alone | rim | bad | half.  After the first results: pace | rimhard
model/many_outlets.py with: wear (the higher outlets' floors are cut by their own flow), top (highest rock floor), rest (number of plugs elsewhere on the rim, all their water lost) and k (how many times longer those last)."""
import json, sys, time, numpy as np, model.many_outlets as m, model.ledge as g, model.limestone as L, model.water_ledger as w, model.coupled_notch as c
YR, DAY, F0, TOP = c.YR, c.DAY, 2293., 3000.
RIM = {2000: 157, 2100: 289, 2200: 361, 2300: 535, 2400: 299, 2500: 244, 2600: 216, 2700: 216, 2800: 202, 2900: 161}          # km of rim by floor height, Kaibab left out (measured, model/rock_outlet.py's rim)
class Steps(m.Many):
    def __init__(s, wear_floor=True, top=2790., slope=.018, flank=20e3, fpace=1., rest=0, k=1., **o):
        super().__init__(**o); s.fp = fpace; s.wf, s.slope, s.flank, s.nk = wear_floor, slope, flank, s.N
        if top: s.fl = np.linspace(F0, top, s.N) if s.N > 1 else np.array([F0])
        r = np.random.default_rng(o.get("seed", 0)); e = r.standard_normal(s.N); sig, T0 = o.get("sig", 0.), o["T0"]; s.phi_ = np.ones(s.N)
        life = lambda f, e: T0*(TOP-f)/(TOP-F0)*np.exp(sig*e)
        s.Tf = life(s.fl, e)*YR
        if rest:
            lo = np.array(list(RIM), float); p = np.array(list(RIM.values()), float); f = np.minimum(r.choice(lo, rest, p=p/p.sum())+100*r.random(rest), TOP-20); s.fl = np.r_[s.fl, f]; s.Tf = np.r_[s.Tf, k*life(f, r.standard_normal(rest))*YR]; s.phi_ = np.r_[s.phi_, np.zeros(rest)]
        n = len(s.fl); s.ph = TOP-s.fl; s.start = s.fl.copy(); s.w = np.full(n, s.b0); s.dw = np.zeros(n); s.isopen = s.Tf <= 0; s.df = np.zeros(n); s.step = max((TOP-F0)/s.N, 5.)
    def grow(s, h, b, hp): return super().grow(h, b, np.maximum(hp, 1.))
    def share_(s, qu): return float((qu*s.phi_[1:]).sum())
    def upper(s, l, each=False):
        q = super().upper(l, True); return q if each else float(q.sum())
    def cut(s, l):
        """Floors of the higher Kaibab outlets, m/s: slope x pluck rate x the share f of the drop that the boulders leave free."""
        s.df[:] = 0; h = np.clip(l-s.fl, 0, None); q = 1.7*h**1.5; k = s.isopen & (s.phi_ > 0) & (9.81*q >= s.p["Pc"]) & (s.fl > s.floor_lim); k[0] = False
        if not s.wf or not k.any(): return
        q = q[k]; r = np.minimum(s.p["M"]*c.h.K*np.maximum(9810*(q*q/9.81)**(1/3)-c.h.b.TAU_C, 0), s.p["Rcap"]/DAY); lo, hi = np.zeros(len(q)), np.ones(len(q))
        for _ in range(9): f = (lo+hi)/2; ok = w.boulders(q, np.maximum((1-f)*s.slope, 1e-6), s.p["D"]) > s.p["coarse"]*f*s.slope*r*s.flank; lo = np.where(ok, f, lo); hi = np.where(ok, hi, f)
        s.df[k] = lo*s.slope*r*s.fp
    floor_lim = 1700.
    def flow(s, z, X):          # many_outlets.flow uses one share for all higher outlets: give it this moment's flow-weighted share
        s.isopen |= s.t >= s.Tf; l = s.lev(); qu = s.upper(l, True); s.phi = s.share_(qu)/qu.sum() if qu.sum() > 0 else 1.; Q = super().flow(z, X); s.cut(s.lev()); return Q
    def dtmax(s, cfl):
        d = super().dtmax(cfl); return max(min(d, float((2./s.df[s.df > 0]).min())), 1.) if (s.df > 0).any() else d
    def advance(s, z, dt):
        s.cut(s.lev()); l0 = s.lev(); qu = s.upper(l0, True); s.phi = s.share_(qu)/qu.sum() if qu.sum() > 0 else 1.; z = super().advance(z, dt); s.fl = s.fl-s.df*dt; return z
OWN = m.OWN+"wear_floor top slope flank fpace rest k".split()
def run(a):
    n, o = a; o = dict(o); fine = o.pop("fine", 1.); own = {q: o.pop(q) for q in OWN if q in o}; O = Steps(p=dict(o), **own); v0 = O.v; t0 = time.time(); tr = []
    r = g.run(land="today", outlet=O, tmax=12., dtm=5.*fine, cfl=.5*fine, track=tr, **o); H = np.array(O.log); y = round(float(tr[-1][0]+O.idle/YR), 2); cutm = (O.start-O.fl)[1:O.N]
    return n, dict(ends=r["ends"], miles=r["wall_miles"], yr=y if r["ends"] == "finished" else None, stop_yr=y, peak=round(float(H[:, 2].max()/1e6), 1), level=round(O.lev()), lost=round(O.lost/1e9), deepest_floor_cut=round(float(cutm.max())) if len(cutm) else 0, ok=bool(abs(v0-O.v-O.out-O.gone) < 1e-3*v0), left=r["ledge_miles_left"], sec=round(time.time()-t0, 1))
def base(N=30, T=3., **k): return dict(m.H_, **{**dict(N=N, when="clock", T0=float(T), vol=5490., t1=float(T), dur=1.), **k})
def parts(p):
    OLD = dict(wear_floor=False, top=None)
    if p == "check": return {"changes off, 2 yr (many_outlets: 2.53)": base(T=2, **OLD), "changes off, 3 yr (3.07)": base(**OLD), "all on, 3 yr": base(), "all on, 3 yr, half step": base(fine=.5), "50 rim plugs, k 3": base(rest=50, k=3.)}
    if p[:4] == "main": N = int(p[4:]); return {f"N {N} | {T} yr | spread {s} | draw {d}": base(N, T, sig=float(s), seed=1000+d) for T in (2, 3) for s, n in ((0, 1), (.1, 10), (.3, 20), (1., 20)) for d in range(n)}
    if p == "alone": return {f"{nm} | {T} yr | spread {s} | draw {d}": base(T=T, sig=s, seed=1000+d, **k) for nm, k in (("floors wear, steps to 3,000 m", dict(top=None)), ("floors do not wear, steps to 2,790 m", dict(wear_floor=False)), ("neither", OLD), ("slope 0.005", dict(slope=.005)), ("slope 0.05", dict(slope=.05)), ("flank 5 km", dict(flank=5e3))) for T in (2, 3) for s, n in ((0., 1), (.3, 5)) for d in range(n)}
    if p == "rim": return {f"k {k} | {T} yr | spread 0.3 | draw {d}": base(T=T, sig=.3, seed=1000+d, rest=50, k=float(k)) for k in (1, 1.5, 2, 3, 5) for T in (2, 3) for d in range(20)}
    if p == "pace": return {f"floors wear at {f} x the law | {T} yr | spread {s} | draw {d}": base(T=T, sig=s, seed=1000+d, fpace=f) for f in (.3, .1, .03, .01, .003) for T in (2, 3) for s, n in ((0., 1), (.3, 10)) for d in range(n)}          # added after the first results
    if p == "rimhard": return {k: {**v, "wear_floor": False} for k, v in parts("rim").items()}          # added: with wearing floors nothing finishes at any k, so k is measured with floors that do not wear
    if p == "bad": return {nm: base(**k) for nm, k in (("middle rock", dict(alpha=.02, D=.65, coarse=.36, Dcoarse=.36)), ("grinding only", dict(D=.65, coarse=.36, Dcoarse=.36)), ("half pace", dict(M=.5)), ("85 m/day", dict(Rcap=85.)), ("74 slow miles at 0.05", dict(slow=[tuple(b) for b in L.BASEMENT], pace=.05)), ("no limestone falls", dict(falls="none")), ("no small dams", dict(vol=0.)), ("100 m small dams", dict(vol=18300.)))}
    if p == "half": return {f"half step | {T} yr | spread 0.3 | draw {d}": base(T=T, sig=.3, seed=1000+d, fine=.5) for T in (2, 3) for d in range(20)}
def show(R):
    G = {}
    for k, v in R.items(): G.setdefault(k.split(" | draw")[0], []).append(v)
    for k, v in G.items(): q = sorted(x["miles"] for x in v); y = sorted(x["yr"] for x in v if x["yr"]); print(f"{k}: {sum(t <= 4 for t in y)}/{len(v)} in 4 yr; miles {q[0]}/{q[len(q)//2]}/{q[-1]}; yr {y[0] if y else None}-{y[-1] if y else None}; peak {sorted(x['peak'] for x in v)[len(v)//2]}; deepest floor cut {max(x['deepest_floor_cut'] for x in v)}; ok {all(x['ok'] for x in v)}")
if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor
    p = sys.argv[1]; t = time.time(); J = parts(p)
    with ProcessPoolExecutor(int(sys.argv[2]) if len(sys.argv) > 2 else 6, initializer=m.start) as e: R = dict(e.map(run, J.items()))
    json.dump(R, open(f"data/dem/steps_dams_{p}.json", "w"), indent=1); show(R); print(p, len(R), "runs", round(time.time()-t), "s")
