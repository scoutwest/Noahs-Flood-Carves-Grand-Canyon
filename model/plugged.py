"""A reservoir behind plugged exits, let out slowly, with lakes bursting along the canyon and rain refilling it.  (main document, Section 8.15)
python -m model.plugged PART, parts independent, run them side by side: funnel | lakes | levels | bad | bad4 | story | fastest0 | fastest10 | draws10 | draws20      1 to 3.5 min each with 3 processes; run two at a time

Same physics as model/ledge.py; only the flow history changes. Everything is cut from the rim; 80 percent of every flow passes Lees Ferry.
  reservoir  water above the 2,293 m crest is let out evenly over the first 90 percent of the time allowed; water below the crest only after the run itself has cut the crest. An even release is ASSUMED: something must still meter it.
  lakes      n in-line lakes, evenly spaced in time, each emptying with an 11-day time constant (Hopi Lake's 90 percent in 3-4 weeks), or a third of the spacing if shorter. The solver stops once the flow is too weak to break rock, so lakes on their own are set 33 days apart (T = 1.8 years): longer gaps would end the run, not change the cutting.
  rain       on 366,000 km2, all of it running off, as in model/storm_river.py.
  helpful    blocks 0.3 m, grinding 5 percent per km, a quarter of the rock making boulders: all three at the kind end of their ranges.
Every least value is run again with half the step ('fine')."""
import json, sys, numpy as np, model.ledge as g, model.limestone as L
from model.log_plugs import held
from model.basement import KNOWN, rest
YR, DAY, AREA, HOPI = L.YR, 86400., 366e9, 2221.
HELP = dict(alpha=.05, D=.3, coarse=.25, Dcoarse=.25)
def go(T, rain=0., up=0., low=0., n=0, vol=HOPI, steady=0., fine=1., **k):
    gap = T*YR/max(n, 1); tau = min(11*DAY, gap/3); Tc = .9*T*YR
    def Qf(t, crest):
        i = int(t//gap); q = 100.+rain*AREA/YR+steady+(up*1e9/Tc if t < Tc else 0.)+(vol*1e9/tau*np.exp(-(t-i*gap)/tau)/(1-np.exp(-gap/tau)) if i < n else 0.)
        return q+(low*1e9/max(T*YR-crest, 30*DAY) if crest is not None else 0.)
    return g.run(**{**dict(land="today", Qf=Qf, tmax=T, dtm=(min(tau/DAY/6, 10.) if n else 10.)*fine, cfl=.5*fine), **k})
def least(a):
    nm, var, vals, k = a; lo, hi = -1, len(vals)
    while hi-lo > 1: m = (lo+hi)//2; lo, hi = (lo, m) if go(**{**k, var: float(vals[m])})["ends"] == "finished" else (m, hi)
    if hi == len(vals): return nm, None
    v = float(vals[hi]); f = go(**{**k, var: v}, fine=.5); return nm, dict(least=float(f"{v:.3g}"), fine=f["ends"], all_cut_yr=f["all_cut_yr"], crest_yr=f["crest_yr"], miles=f["wall_miles"])
def one(a): nm, k = a; r = go(**k); return nm, {q: r[q] for q in ("ends", "wall_miles", "all_cut_yr", "crest_yr")}
def job(a): return least(a) if len(a) == 4 else one(a)
def parts():
    al = [tuple(b) for b in L.BASEMENT]; R = np.r_[0, 1.05**np.arange(0, 130)]; Q = 1e6*1.07**np.arange(0, 50); o = {}
    o["funnel"] = [(f"{n}, {T} yr", "steady", Q, dict(k, T=float(T))) for n, k in (("base", {}), ("grinding 5%", dict(alpha=.05)), ("all 74 miles slow", dict(slow=al, pace=.05)), ("never faster than 85 m/day", dict(Rcap=85.))) for T in (1, 2, 3, 4)]
    o["lakes"] = [(f"20 lakes of {v:,.0f} km3", dict(T=1.8, n=20, vol=v)) for v in (HOPI, 12500.)]+[("20 lakes, size", "vol", 5000*1.1**np.arange(32), dict(T=3., n=20)), ("steady + 0", "steady", Q, dict(T=3.)), ("steady + 20 Hopi-size", "steady", Q, dict(T=3., n=20)), ("steady + 20 of 12,500", "steady", Q, dict(T=3., n=20, vol=12500.))]+[(f"600,000 km3 in {n} bursts", dict(T=3., n=n, vol=6e5/n)) for n in (20, 100, 500)]+[("600,000 km3 steady", dict(T=3., steady=6e14/(3*YR)))]
    o["levels"] = [(f"{r} rock, {l or 'no reservoir'}, {T} yr", "rain", R, dict(k, T=float(T), **(dict(zip(("up", "low"), held(l))) if l else {}), n=20 if l else 0)) for r, k in (("middle", {}), ("helpful", HELP)) for l in (0, 2350, 2510, 2700, 3000) for T in (4, 10)]
    u, w = held(2510); b = dict(HELP, T=10., up=u, low=w, n=20)
    o["bad"] = [(n, "rain", R, {**b, **k}) for n, k in (("scenario", {}), ("no lakes", dict(n=0)), ("half pace", dict(M=.5)), ("no falls in the limestone", dict(falls="none")), ("never faster than 85 m/day", dict(Rcap=85.)), ("all 74 basement miles at 0.05", dict(slow=al, pace=.05)), ("blocks 0.65 m", dict(D=.65)), ("grinding 2%", dict(alpha=.02)), ("36 percent boulders", dict(coarse=.36, Dcoarse=.36)))]
    b4 = dict(HELP, T=4., up=held(2700)[0], low=held(2700)[1], n=20)
    o["bad4"] = [(n, "rain", R, {**b4, **k}) for n, k in (("overview version, 2,700 m, 4 years", {}), ("no lakes", dict(n=0)), ("half pace", dict(M=.5)), ("no falls in the limestone", dict(falls="none")), ("never faster than 85 m/day", dict(Rcap=85.)), ("all 74 basement miles at 0.05", dict(slow=al, pace=.05)), ("blocks 0.65 m", dict(D=.65)), ("grinding 2%", dict(alpha=.02)), ("36 percent boulders", dict(coarse=.36, Dcoarse=.36)))]
    t = np.round(np.arange(.5, 8, .1), 1)
    for r in (0, 10): o[f"fastest{r}"] = [(f"helpful rock, {l} m, {r} m of rain", "T", t, dict(HELP, rain=float(r), up=held(l)[0], low=held(l)[1], n=20)) for l in (2510, 2700, 3000, 3500)]
    from model.fast_drain import draws
    for T in (10, 20): o[f"draws{T}"] = [(str(i), dict(q, T=float(T), rain=13., up=u, low=w, n=20)) for i, q in enumerate(draws())]          # rain 13 m: the top of the wettest region today
    return o
if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor
    p = sys.argv[1]
    if p == "story":          # the run behind the overview's step-by-step table and map: 2,700 m, helpful rock, 10 m of rain a year, 4 years
        g.load(); tr = []; r = go(4., rain=10., up=held(2700)[0], low=held(2700)[1], n=20, track=tr, **HELP); t = [v[0] for v in tr]; end = g.c.R["x"][-1]/g.c.MI; X = [end-v[1] for v in tr]
        out = dict(run=r, miles_at_day={d: round(float(np.interp(d/365.25, t, X)), 1) for d in (7, 30, 90, 180, 365, 548, 731, 913, 1096, 1278)}); json.dump(out, open("data/dem/plugged_story.json", "w"), indent=1); print(out); sys.exit()
    J = parts()[p]
    with ProcessPoolExecutor(3, initializer=g.load) as e: out = dict(e.map(job, J))
    if p.startswith("draws"): out = {"13 m of rain": dict(runs=120, reach_lake=sum(v["wall_miles"] >= 223 for v in out.values()), both=sum(v["ends"] == "finished" for v in out.values()))}
    json.dump(out, open(f"data/dem/plugged_{p}.json", "w"), indent=1); [print(k, "|", *(f"{a}={b}" for a, b in v.items()) if v else ["never"]) for k, v in out.items()]
