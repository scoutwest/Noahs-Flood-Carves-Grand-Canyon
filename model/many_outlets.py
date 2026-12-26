"""Many outlets instead of one.  (rules and results: notes/Many outlets test - rules and results.md)   python -m model.many_outlets PART [processes]
PART: check | cue | clock (or clock10, clock30, clock100, to run side by side) | order | side.  After the first results: times | frozen | dams10, dams30, dams100 | share | bad | half | count3-5-20 (any list of N)
model/outlet.py's pool, outlet and route, plus N-1 higher outlets with rock floors that do not wear (GRANTED) and loose walls that wash back by the same law.
The lowest outlet is outlet.py's own; until its plug opens nothing passes it. phi: share of the higher outlets' water that reaches the canyon; the rest is lost.
vol, t1, dur: water from small dams that let go late (km3, start year, years), as in model/late_dams.py. Added after the first results.
side: Telegraph Flat opens at time tb; its water is credited to the main fall only while the fall is below 'mouth'.
While the river is too weak to break rock, model/ledge.py stops. Here the pool carries on by itself (idle) until the flow recovers; idle time is counted in the result."""
import json, sys, time, numpy as np, model.outlet as o, model.coupled_notch as c, model.ledge as g, model.limestone as L, model.water_ledger as w
YR, MI, DAY, G, F0, TOP = c.YR, c.MI, c.DAY, 9.81, 2293., 3000.
class Many(o.Outlet):
    def __init__(s, N=10, when="cue", T0=2., sig=0., seed=0, phi=1., b0=100., trig=.3, tb=None, late=True, vol=0., t1=2., dur=1., zt=1714., mouth=82., **k):
        super().__init__(level=TOP, b=b0, walls="plug", lakes=0, basin="doc", **k); s.late = late; s.vol, s.t1, s.dur = vol*1e9, t1*YR, dur*YR; s.N, s.when, s.phi, s.idle, s.tb, s.mouth = N, when, phi, 0., (tb*YR if tb is not None else None), c.R["x"][c.NM-1]+mouth*MI
        s.step = (TOP-F0)/N; s.fl = F0+s.step*np.arange(N); s.fl_all = s.fl.copy(); hp = TOP-s.fl; r = np.exp(sig*np.random.default_rng(seed).standard_normal(N)); s.trig = trig*s.step
        s.Tf = {"clock": T0*hp/hp[0]*r, "same": np.full(N, T0/2)*r, "tall first": T0*(1-hp/hp[0]+hp[-1]/hp[0])*r, "cue": np.full(N, np.inf), "open": np.zeros(N)}[when]*YR
        s.isopen = s.Tf <= 0; s.isopen[-1] |= when == "cue"; s.w = np.full(N, b0); s.dw = np.zeros(N); s.lost = s.gone = 0.; s.tz, s.tw, s.dtw = zt, b0, 0.
        s.xtop = c.R["x"][int(np.argmax(s.z0))]; s.end = int(np.flatnonzero(s.high)[-1]) if s.high.any() else 0; s.area = lambda l: (np.interp(l+1, s.g, s.V)-np.interp(l-1, s.g, s.V))/2
    def lev(s, v=None): return float(np.interp(s.v if v is None else v, s.V, s.g))
    def grow(s, h, b, hp):
        """Loose wall washing back, both sides: outlet.py's law."""
        y = 2/3*h; U = np.sqrt(G*y); q = U*y; return np.minimum(w.sand(q, s.n**2*U**2/y**(4/3), s.p["d"]), .25)*q*b/(2*hp**2*.65)
    def upper(s, l, each=False):
        k = s.isopen[1:]; q = 1.7*np.clip(l-s.fl[1:], 0, None)**1.5*s.w[1:]*k; return q if each else float(q.sum())
    def tele(s, l): return 1.7*max(l-s.tz, 0)**1.5*s.tw if s.tb is not None and s.t >= s.tb else 0.
    def main(s, l): return float(np.interp(l-s.sill, s.H, s.Q)) if s.mopen else 0.
    def flow(s, z, X):
        while True:
            l = s.lev(); s.isopen |= s.t >= s.Tf
            if s.when == "cue":
                j = np.flatnonzero(~s.isopen)
                if len(j) and l-s.fl[j[-1]+1] <= s.trig: s.isopen[j[-1]] = True
            s.mopen = bool(s.isopen[0]) or X <= s.xtop          # the main fall has reached the crest and undermines the plug
            super().flow(z, X)
            if not s.mopen: s.q = 0.; s.db = 0.
            elif s.late and X <= c.R["x"][c.NM-1]:          # outlet.py stops the widening once the main fall is through the crest. Here it goes on: loose walls while water touches them, and never narrower than reg x (flow)^0.5
                for _ in range(30):
                    nb = min(max(s.b, s.reg*np.sqrt(s.q)), 5000.)
                    if nb-s.b < 1e-3*s.b: break
                    s.b = nb; s.rating(s.sill); s.q = s.main(l)
                h = float(np.interp(s.q, s.Q, s.y)); U = s.q/max(float(np.interp(h, s.y, s.A)), 1e-9)
                if l > F0 and h > .5 and s.b < 5000: s.db = min(float(w.sand(s.q/s.b, s.n**2*U**2/h**(4/3), s.p["d"])), .25)*s.q/(2*s.H0**2*.65)
            qu = s.upper(l, True); h = np.clip(l-s.fl, 0, None); s.dw[:] = 0; k = s.isopen & (h > .5) & (s.w < 5000); k[0] = False
            if k.any(): s.dw[k] = s.grow(h[k], s.w[k], TOP-s.fl[k])
            s.qu = float(qu.sum()); s.qt = s.tele(l); s.dtw = float(s.grow(l-s.tz, s.tw, TOP-s.tz)) if s.qt > 0 and l-s.tz > .5 and s.tw < 5000 else 0.
            Q = s.Q_ = max(s.q+s.phi*s.qu+(s.qt if X > s.mouth else 0.)+s.p["Qin"]+(s.vol/s.dur if s.t1 <= s.t < s.t1+s.dur else 0.), 1.); need = (s.p["Pc"]*s.p["a"]/G)**2
            if Q >= need or (X <= c.R["x"][c.NM-1] and not (s.vol and s.t < s.t1)) or s.idle > 20*YR: return Q
            if s.isopen.all() and s.db <= 0 and s.dw.max() <= 0 and not (s.vol and s.t < s.t1): return Q          # every outlet is open and none is growing: the flow can only fall
            s.E = np.zeros(len(z)); s.Rmax = 0.; dt = min(s.dtmax(.5), 5*DAY); s.advance(z, dt); s.log.pop(); s.idle += dt
    def route(s, z, X, Q, W, q, Rp, on, sand):
        if not s.mopen: z = z.copy(); e = min(s.end+1, len(z)-1); z[:e] = z[e]          # the higher outlets' water joins the route below the high ground; under a closed plug the floor is not cut
        return super().route(z, X, Q, W, q, Rp, on, sand)
    def split(s, share): s.gone = s.v*(1-share); super().split(share)          # the Little Colorado side drains away once the fall has passed it (older rule, kept)
    def dtmax(s, cfl):
        d = super().dtmax(cfl) if s.q > 1 else np.inf; tot = s.q+s.qu+s.qt; l = s.lev()
        if tot > 1: d = min(d, .04*s.v/tot, max(.4*s.step, .5)*float(s.area(l))/tot)
        k = s.dw > 0
        if k.any(): d = min(d, float((.4*cfl*s.w[k]/s.dw[k]).min()))
        if s.dtw > 0: d = min(d, .4*cfl*s.tw/s.dtw)
        for T in list(s.Tf[~s.isopen])+([s.tb] if s.tb is not None and s.t < s.tb else [])+([v for v in (s.t1, s.t1+s.dur) if s.t < v] if s.vol else []):
            if np.isfinite(T): d = min(d, max(T-s.t, 0)+1.)
        return max(min(d, cfl*c.DX/max(s.Rmax, 1e-9)), 1.)
    def advance(s, z, dt):
        lo, hi = s.g[0], s.lev(); vol = lambda l: float(np.interp(l, s.g, s.V)); tot = lambda l: s.main(l)+s.upper(l)+s.tele(l)
        for _ in range(27): m = (lo+hi)/2; lo, hi = (m, hi) if vol(m)+dt*tot(m) < s.v else (lo, m)
        l = hi; f = (s.v-vol(l))/max(tot(l), 1e-9) if tot(l) > 0 else 0.; s.lost += f*((1-s.phi)*s.upper(l)+s.tele(l)); s.out += s.v-vol(l) if tot(l) > 0 else 0.; s.v = vol(l) if tot(l) > 0 else s.v
        s.log.append((s.t/YR, s.b, s.Q_, s.sill, s.lev())); s.t += dt; s.b = min(s.b+s.db*dt, max(5000., s.b)); s.w = np.minimum(s.w+s.dw*dt, 5000.); s.tw = min(s.tw+s.dtw*dt, 5000.); return z-s.E*dt
OWN = "N when T0 sig seed phi b0 trig tb zt mouth own collapse late reg vol t1 dur".split()
def run(a):
    n, k = a; k = dict(k); fine = k.pop("fine", 1.); own = {q: k.pop(q) for q in OWN if q in k}; O = Many(p=dict(k), **own); v0 = O.v; t0 = time.time(); tr = []
    r = g.run(land="today", outlet=O, tmax=12., dtm=5.*fine, cfl=.5*fine, track=tr, **k); H = np.array(O.log); yr = r["all_cut_yr"]
    return n, dict(ends=r["ends"], miles=r["wall_miles"], yr=round(tr[-1][0]+O.idle/YR, 2) if r["ends"] == "finished" else None, stop_yr=round(tr[-1][0]+O.idle/YR, 2), idle=round(O.idle/YR, 2), peak=round(float(H[:, 2].max()/1e6), 1), level=round(O.lev()), used=round(O.out/1e9), lost=round(O.lost/1e9), ok=bool(O.out <= v0*1.001 and abs(v0-O.v-O.out-O.gone) < 1e-3*v0), left=r["ledge_miles_left"], wmax=round(float(O.w[1:].max())) if O.N > 1 else None, b=round(O.b), sec=round(time.time()-t0, 1))
def start(): o.start()
H_ = dict(alpha=.05, D=.3, coarse=.25, Dcoarse=.25)
def parts(p, extra=None):
    D = {}
    if p == "check": D = {"one outlet, no plug (8.23: 141)": dict(H_, N=1, when="open"), "half step": dict(H_, N=1, when="open", fine=.5), "10 on cue": dict(H_, N=10), "1000 on cue": dict(H_, N=1000), "30 by the clock, 2 yr": dict(H_, N=30, when="clock"), "30 by the clock, 2 yr, half step": dict(H_, N=30, when="clock", fine=.5)}
    if p == "cue": D = {f"cue | N {N} | first width {b} | trigger {t}": dict(H_, N=N, b0=float(b), trig=t) for N in (3, 5, 10, 20, 30, 100, 300, 1000) for b, t in ((100, .3), (1000, .3), (100, .1))}
    if p == "clock": D = {f"clock | N {N} | {T} yr | spread {s} | draw {d}": dict(H_, N=N, when="clock", T0=float(T), sig=s, seed=d) for N in (10, 30, 100) for T in (1, 2, 3) for s in (0, .1, .3, 1.) for d in range(10 if s else 1)} | {f"clock | N 1000 | {T} yr | spread 0 | draw 0": dict(H_, N=1000, when="clock", T0=float(T)) for T in (1, 2, 3)}
    if p == "order": D = {f"{w_} | N {N} | {T} yr": dict(H_, N=N, when=w_, T0=float(T)) for w_ in ("same", "tall first") for N in (10, 30, 100) for T in (1, 2, 3)}
    if p[:5] == "clock" and len(p) > 5: D = {k: v for k, v in parts("clock").items() if f"N {p[5:]} " in k}
    if p == "frozen": D = {f"width frozen after the crest | N {N} | {T} yr": dict(H_, N=N, when="clock", T0=float(T), late=False) for N in (10, 30, 100) for T in (1, 2, 3)}
    if p == "times": D = {f"spread 0 | N {N} | {T} yr": dict(H_, N=N, when="clock", T0=float(T)) for N in (10, 30, 100) for T in (1.5, 2.5, 3.5, 4, 5)}
    d30 = lambda T, **k: dict(H_, **{**dict(N=30, when="clock", T0=float(T), vol=5490., t1=float(T), dur=1.), **k})
    if p == "share": D = {f"30 m dams | share reaching the canyon {f} | {T} yr": d30(T, phi=f) for f in (.95, .9, .8, .7, .6, .5, .25, .06) for T in (2, 3)}
    if p == "bad": D = {f"30 m dams | {nm} | {T} yr": {**d30(T), **k} for T in (2, 3) for nm, k in (("middle rock", dict(alpha=.02, D=.65, coarse=.36, Dcoarse=.36)), ("grinding only", dict(D=.65, coarse=.36, Dcoarse=.36)), ("half pace", dict(M=.5)), ("85 m/day", dict(Rcap=85.)), ("74 slow miles at 0.05", dict(slow=[tuple(b) for b in L.BASEMENT], pace=.05)), ("no limestone falls", dict(falls="none")), ("river-wide outlet, 3 x (flow)^0.5", dict(reg=3.)), ("dams 3 months", dict(dur=.25)), ("dams a year late", dict(t1=T+1.)), ("dams from year 1", dict(t1=1.)), ("5 m dams", dict(vol=915.)), ("plugs open 1000 m wide", dict(b0=1000.)))}
    if p == "half": D = {f"30 m dams | half step | {T} yr | spread 0.3 | draw {d}": d30(T, sig=.3, seed=d, fine=.5) for T in (2, 3) for d in range(10)}
    if p[:5] == "count": D = {f"30 m dams | N {N} | {T} yr | spread 0.3 | draw {d}": d30(T, N=N, sig=.3, seed=d) for N in map(int, p[5:].split("-")) for T in (2, 3) for d in range(10)}          # how many outlets is best?
    if p == "side":
        for nm, k in (("one outlet", dict(N=1, when="open")), ("30 steps, 2 yr", dict(N=30, when="clock", T0=2.)), ("30 steps, 3 yr", dict(N=30, when="clock", T0=3.))):
            for tb in (None, 0., .1, .5, 1., 1.5, 2., 2.5): D[f"{nm} | Telegraph Flat opens at {tb}"] = dict(H_, **k, tb=tb)
    if p[:4] == "dams":          # after the results: small dams that let go when the last step is due
        for s, n in ((0, 1), (.1, 10), (.3, 10), (1., 10)): D |= {f"30 m dams | N {p[4:]} | {T} yr | spread {s} | draw {d}": dict(H_, N=int(p[4:]), when="clock", T0=float(T), sig=float(s), seed=d, vol=5490., t1=float(T), dur=1.) for T in (2, 3) for d in range(n)}
    return D
if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor
    p = sys.argv[1]; J = parts(p); t = time.time()
    with ProcessPoolExecutor(int(sys.argv[2]) if len(sys.argv) > 2 else 6, initializer=start) as e: R = dict(e.map(run, J.items()))
    json.dump(R, open(f"data/dem/many_outlets_{p}.json", "w"), indent=1)
    if len(R) < 40: [print(k, v) for k, v in R.items()]
    print(p, len(R), "runs", round(time.time()-t), "s; water ok:", all(v["ok"] for v in R.values()))
