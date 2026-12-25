"""Flood water only: is heavy rain needed?  Small log-and-mud dams as a brake or a valve, and moderate rain as a supplement.
python -m model.flood_only PART [processes]   parts: norain | full | need | brake | rain | valve | valverock | last | lastrock | half | half3000n | half3000f      (independent, 2 minutes or less; "need" 5)

RULES, fixed before running.  Helpful rock unless said. Time limit 100 years (P7). Outflow worked out from the water level: nothing typed in.
  NO RAIN  PASS if both canyons are cut at gap widths over a factor of 4 or more AND with the gap free to be as wide as the river makes it; WEAKENED if only over a factor of 4; else FAIL.
  DAMS     a dam is 'small' up to 30 m; 5 m is a large beaver dam. HELP if small dams turn a failed gap width into a pass. Best release time is picked for them (0.5 to 20 years), which favours them.
  RAIN     'moderate' is 3 m a year or less (wet coasts and rainforest today). HELP if it turns a failed width into a pass. Rain is NET: after losses to the air.
  VALVE    a small jam in the gap itself, on a brim-full basin: it holds until the water reaches its top, goes all at once, and forms again when the flow has fallen too low to break rock.
           PASS if both canyons are cut on moderate rain with jams of 30 m or less at gap widths over a factor of 4. That it re-forms every time is ASSUMED.
Two models.  norain: model/coupled_notch.py (gap may cut down; no limestone below the cliffs; no lakes on the way).
  all others: model/ledge.py (limestone included), fed by a level pool behind a gap that does NOT cut down until the main fall gets there. Lakes, where used: 20 of 2,221 km3, each bursting when the main fall reaches it.
  Once the crest is cut, what is left above it and 50,000 km3 from below it leave in 0.42 year (as in model/brimful.py), and rain runs straight through.
  last, lastrock, half: added after the first valve runs, which cut the crest and then stopped 7-10 miles short of Lees Ferry. They count all 82,700 km3 stored below the crest instead of 50,000 (the plugs then hold some months longer)."""
import json, sys, numpy as np, model.plugged as pl, model.ledge as g, model.limestone as L, model.coupled_notch as c
YR, DAY, AREA, HELP = pl.YR, pl.DAY, pl.AREA, pl.HELP; CREST = 2293.; UP = 101817e6      # UP: basin above the crest, m2
W5 = 5000.
def store(h, tau): return lambda t: UP*h/2/(tau*YR)*np.exp(-t/(tau*YR))                   # dams h high hold half their height over the high ground
def go(level=2700., gap=1000., rain=0., lakes=0, dams=0., tau=5., jam=0., low=50000., tmax=100., fine=1., **k):
    R = c.R; tab = lambda l: float(np.interp(l, R["g"], R["V"])); v0 = tab(CREST); tr = []; Lc = R["x"][-1]
    s = dict(v=tab(level), t=0., open=not jam, burst=[], left=None, n=0, out=0.)
    qr = 100.+rain*AREA/YR; need = lambda Q: 9.81*Q/min(k.get("a", 3.)*np.sqrt(Q), W5) >= k.get("Pc", 930.)*1.02
    def Qf(t, crest):
        dt = t-s["t"]; s["t"] = t; feed = store(dams, tau)(t) if dams else 0.
        if crest is None:
            m = max(int(np.ceil(dt/(.25*DAY))), 1) if dt > 0 else 1; d = dt/m; o = 0.
            weir = lambda v: 1.7*gap*max(float(np.interp(v, R["V"], R["g"]))-CREST, 0)**1.5
            for _ in range(m):
                if jam and not s["open"] and s["v"] >= tab(CREST+jam): s["open"] = True; s["n"] += 1
                q = weir(s["v"]) if s["open"] else 0.
                if jam and s["open"] and not need(max(q, 1.)): s["open"] = False; q = 0.
                q = min(q, max(s["v"]-v0, 0)/max(d, 1.)+qr+feed) if d else q; s["v"] += (qr+feed-q)*d; o += q*d
            Q = o/dt if dt > 0 else weir(s["v"]) if s["open"] else 0.
        else:
            if s["left"] is None: s["left"] = max(s["v"]-v0, 0)+low*1e9
            Q = qr+feed+(s["left"]/(.42*YR) if t-crest < .42*YR else 0.)
        if lakes:                                                  # each lake goes when the main fall reaches it
            X = tr[-1][1]*c.MI if tr else Lc
            while len(s["burst"]) < lakes and Lc-X >= len(s["burst"])/lakes*(Lc-R["x"][c.NM-1]): s["burst"].append(t)
            Q += sum(pl.HOPI*1e9/(11*DAY)*np.exp(-(t-b)/(11*DAY)) for b in s["burst"][-6:])
        s["out"] += Q*dt; return max(Q, 1.)
    r = g.run(**{**dict(land="today", Qf=Qf, tmax=tmax, dtm=(2. if lakes else 5.)*fine, cfl=fine*.5, track=tr, wait=bool(jam)), **k})
    return dict(ends=r["ends"], crest_yr=r["crest_yr"], all_cut_yr=r["all_cut_yr"], miles=r["wall_miles"], jams=s["n"], water_km3=round(s["out"]/1e9))
def one(a): n, k = a; return n, go(**k)
def notch(a):
    n, k = a; h = k.pop("dams", 0); tau = k.pop("tau", 5.); r = c.run(**k, feed=store(h, tau) if h else None)
    return n, {q: r.get(q) for q in ("ends", "lake_yr", "lees_yr", "miles_main", "miles_marble", "peak_Mm3s", "water_out_km3")}
TAUS = (.5, 1., 2., 5., 10., 20.)
def need(a):
    """Lowest dams, m, that finish the job without rain, with the best release time."""
    n, k = a; H = (5, 30, 60, 100, 150, 200, 300, 400, 600, 800, 1100); lo, hi = -1, len(H); best = None
    while hi-lo > 1:
        m = (lo+hi)//2; ok = [t for t in TAUS if go(**k, dams=H[m], tau=t)["ends"] == "finished"]; lo, hi, best = (lo, m, ok) if ok else (m, hi, best)
    return n, dict(dams_m=H[hi] if hi < len(H) else None, held_km3=round(UP*H[hi]/2/1e9) if hi < len(H) else None, release_yr=best)
def least(a):
    n, k = a; V = (0, .5, 1, 2, 3, 5, 7, 9, 11, 13); lo, hi = -1, len(V); best = None
    while hi-lo > 1: m = (lo+hi)//2; o = go(**k, rain=float(V[m])); ok = o["ends"] == "finished"; lo, hi, best = (lo, m, o) if ok else (m, hi, best)
    return n, dict(rain=V[hi] if best else None, **(best or {}))
def cases(p):
    H = {k: v for k, v in HELP.items() if k != "Dcoarse"}; W = (25., 50., 100., 200., 400., 1000., 2400., 5000.); al = [tuple(b) for b in L.BASEMENT]
    if p == "norain": return notch, [(f"{l} m, gap {w or 'free'}, gap cutting {f}, dams {h} m", dict(H, land="today", falls=f, Qin=100., head=l-CREST, gap=w, tmax=100., dams=h)) for l in (2700, 3000) for w in W+(None,) for f in ("none", "fast", "all") for h in (0, 30)]
    if p == "full": return one, [(f"{l} m, gap {w:.0f}, {n} lakes, dams {h} m, release {t} yr", dict(HELP, level=float(l), gap=w, lakes=n, dams=h, tau=t)) for l in (2700, 3000) for w in W for n in (0, 20) for h, t in ((0, 5.), (5, 2.), (30, 1.), (30, 2.), (30, 5.))]
    if p == "half3000n": return notch, [(f"3000 m, gap {w:.0f}, gap cutting {f}, half step", dict(H, land="today", falls=f, Qin=100., head=3000-CREST, gap=w, tmax=100., cfl=.25)) for w in (50., 100., 200., 400.) for f in ("none", "all")]
    if p == "half3000f": return one, [(f"3000 m, gap {w:.0f}, {n} lakes, half step", dict(HELP, level=3000., gap=w, lakes=n, fine=.5)) for w in (50., 100., 200.) for n in (0, 20)]
    if p == "need": return need, [(f"{l} m, gap {w:.0f}, {n} lakes", dict(HELP, level=float(l), gap=w, lakes=n)) for l in (2700, 3000) for w in (100., 400., 1000., 5000.) for n in (0, 20)]
    if p == "rain": return least, [(f"{l} m, gap {w:.0f}, {n} lakes, dams {h} m", dict(HELP, level=float(l), gap=w, lakes=n, dams=h, tau=2.)) for l in (2510, 2700, 3000) for w in W[1:] for n in (0, 20) for h in (0, 30)]
    if p == "valve": return one, [(f"{l} m start, net rain {r}, jam {j} m, gap {w:.0f}", dict(HELP, level=float(l), gap=w, rain=r, jam=float(j))) for l in (2293, 2700) for r in (1., 2., 3.) for j in (5, 10, 20, 30) for w in (600., 1200., 2400., 5000.)]
    F = dict(low=82700.)
    if p == "last": return one, [(f"{l} m start, net rain {r}, jam {j} m, gap {w:.0f}", dict(HELP, **F, level=float(l), gap=w, rain=r, jam=float(j))) for l in (2293, 2700) for r in (2., 3.) for j in (10, 20, 30) for w in (600., 1200., 2400., 5000.) if (l, r) != (2293, 2.)]
    if p == "half": return one, [(f"{l} m start, net rain {r}, jam 20 m, gap {w:.0f}, half step", dict(HELP, **F, level=float(l), gap=w, rain=r, jam=20., fine=.5)) for l, r in ((2293, 3.), (2700, 2.), (2700, 3.)) for w in (600., 1200., 2400.)]
    if p == "lastrock":
        V = (("helpful + 20 lakes", {**HELP, "lakes": 20}), ("grinding + blocks", dict(alpha=.05, D=.3)), ("grinding only", dict(alpha=.05)), ("middle rock", {}), ("half pace", {**HELP, "M": .5}), ("pace 0.1", {**HELP, "M": .1}), ("85 m/day", {**HELP, "Rcap": 85.}), ("74 slow miles at 0.05", {**HELP, "slow": al, "pace": .05}), ("no limestone falls", {**HELP, "falls": "none"}), ("threshold 1,200", {**HELP, "Pc": 1200.}), ("threshold 1,720", {**HELP, "Pc": 1720.}))
        return one, [(f"{n}, 2700 m start, net rain {r}, jam 20 m, gap 1200", dict(k, **F, level=2700., gap=1200., rain=r, jam=20.)) for n, k in V for r in (2., 3.)]
    if p == "valverock":
        V = (("helpful", HELP), ("grinding + blocks", dict(alpha=.05, D=.3)), ("grinding only", dict(alpha=.05)), ("blocks only", dict(D=.3)), ("middle rock", {}), ("half pace", {**HELP, "M": .5}), ("pace 0.1", {**HELP, "M": .1}), ("85 m/day", {**HELP, "Rcap": 85.}), ("74 slow miles at 0.05", {**HELP, "slow": al, "pace": .05}), ("no limestone falls", {**HELP, "falls": "none"}), ("threshold 1,200", {**HELP, "Pc": 1200.}), ("threshold 1,720", {**HELP, "Pc": 1720.}))
        return one, [(f"{n}, net rain {r}, jam {j} m, gap 2400", dict(k, level=CREST, gap=2400., rain=r, jam=float(j))) for n, k in V for r in (2., 3.) for j in (20, 30)]
def brake():
    """Can small dams standing in the gap hold the flow back? Water over a drowned dam: the gap's floor rises by the dam's height at most. Speeds against what a rooted tree stands (1-4 m/s, 11Z)."""
    o = {}
    for l in (2311, 2330, 2510, 2700, 3000):
        H = l-CREST; o[l] = dict(speed_m_s=round(float(np.sqrt(9.81*2/3*H)), 1), **{f"flow kept with a {h} m dam": round(float((max(H-h, 0)/H)**1.5), 2) for h in (5, 30)})
    return o
def start(): c.load(); g.load()
if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor
    p = sys.argv[1]
    if p == "brake": out = brake()
    else:
        f, J = cases(p)
        with ProcessPoolExecutor(int(sys.argv[2]) if len(sys.argv) > 2 else 6, initializer=start) as e: out = dict(e.map(f, J))
    json.dump(out, open(f"data/dem/flood_only_{p}.json", "w"), indent=1); print(p, len(out))
