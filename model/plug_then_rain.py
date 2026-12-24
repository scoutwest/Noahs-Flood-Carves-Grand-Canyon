"""Plugs first, rain after: does joining 8.15 (plugged reservoir) to 8.13 (storm river) clear the bad cases of both?  (main document, Section 8.19)   python -m model.plug_then_rain PART   parts: ledge | speed | rock | fade   (independent, about 1 min each, 3 processes)

The plugs hold for 'hold' years: the water above the crest is let out over 90 percent of that time and 20 lakes burst in it. Once the crest is cut the plugs may go (8.18): only 50,000 km3 of the water below the crest is counted.
Rain then goes on alone, up to 100 years (P7). The cut is by then through the Kaibab, so the storm river needs no older valley. 'crest_yr' is how long the plugs must really hold: PASS only if it is within 'hold'.
Reported: least steady rain, m a year, 25 percent steps. fade: rain that halves every so many years after the start."""
import json, sys, numpy as np, model.plugged as pl, model.ledge as g, model.limestone as L
from model.log_plugs import held
YR, DAY = pl.YR, pl.DAY; R = 2*1.25**np.arange(0, 20); LOW = 50000.
def go(hold, rain, half=None, level=2700, fine=1., up=None, **k):
    n = 20; gap = hold*YR/n; tau = min(11*DAY, gap/3); Tc = .9*hold*YR
    def Q(t, crest):
        i = int(t//gap); q = 100.+rain*(.5**(t/YR/half) if half else 1.)*pl.AREA/YR+(up*1e9/Tc if t < Tc else 0.)+(pl.HOPI*1e9/tau*np.exp(-(t-i*gap)/tau)/(1-np.exp(-gap/tau)) if i < n else 0.)
        return q+(LOW*1e9/(.42*YR) if crest is not None and t-crest < .42*YR else 0.)
    return g.run(**{**dict(land="today", Qf=Q, tmax=100., dtm=min(tau/DAY/6, 10.)*fine, cfl=.5*fine), **k})
def least(a):
    n, k = a; lo, hi = -1, len(R)
    ok = lambda r: r["ends"] == "finished" and r["crest_yr"] is not None and r["crest_yr"] <= k["hold"]
    while hi-lo > 1: m = (lo+hi)//2; lo, hi = (lo, m) if ok(go(rain=float(R[m]), **k)) else (m, hi)
    if hi == len(R): r = go(rain=float(R[-1]), **k); return n, dict(least_rain=None, at_rain=round(float(R[-1])), **{q: r[q] for q in ("ends", "crest_yr", "all_cut_yr", "wall_miles", "ledge_miles_left")})
    r = go(rain=float(R[hi]), **k); return n, dict(least_rain=round(float(R[hi]), 1), **{q: r[q] for q in ("crest_yr", "all_cut_yr")})
def parts():
    al = [tuple(b) for b in L.BASEMENT]; H = pl.HELP; u = held(2700)[0]; u5 = held(2510)[0]; b = lambda hold, **k: dict(H, hold=hold, up=u, **k); o = {}
    o["ledge"] = [(f"74 miles at {p}, plugs {T} yr", b(T, slow=al, pace=p)) for p in (.05, .04, .004) for T in (4., 10.)]
    o["speed"] = [(f"never faster than 85 m/day, plugs {T} yr", b(T, Rcap=85.)) for T in (4., 10., 15.)]+[(f"pace {m}, plugs {T} yr", b(T, M=m)) for m, T in ((.5, 4.), (.5, 10.), (.1, 10.))]
    o["rock"] = [("none", b(4.)), ("no falls in limestone", b(4., falls="none")), ("no falls in limestone, plugs 10 yr", b(10., falls="none")), ("middle rock, plugs 4 yr", dict(hold=4., up=u)), ("middle rock, plugs 10 yr", dict(hold=10., up=u)), ("2,510 m, plugs 10 yr", dict(H, hold=10., up=u5))]
    o["fade"] = [(f"74 miles at 0.05, plugs {T} yr, rain halves every {h} yr", b(T, slow=al, pace=.05, half=h)) for T in (4., 10.) for h in (5., 20.)]
    return o
if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor
    p = sys.argv[1]
    with ProcessPoolExecutor(3, initializer=g.load) as e: out = dict(e.map(least, parts()[p]))
    json.dump(out, open(f"data/dem/plug_then_rain_{p}.json", "w"), indent=1); [print(k, "|", v) for k, v in out.items()]
