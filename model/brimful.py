"""A plugged basin kept just brim-full by rain: does the outflow then meter itself, and which blockers ease?  (main document, Section 8.21)
python -m model.brimful PART   parts: outflow | lead | rock | pace | joint | draws | plugs | flush   (independent; 3 processes each, or give a number)

RULES, fixed before running.  Rain limit 13 m a year (top of the wettest region today); time limit 100 years (P7).
  OUTFLOW  PASS if both canyons are cut with the outflow worked out from the water level (nothing typed in), for gap widths over at least a factor of 4,
           whether the gap does not cut down at all or cuts down as fast as the project's own law lets it.  lead: the same test on the 2,700 m version, 10 m of rain; factor of 2 is enough there.
  ROCK     WEAKENED if the rain limit is met without all three rock inputs at their helpful ends; count of the usual 120 draws reported whatever it is.
  PACE     WEAKENED if 0.1 of the law AND the 85 m/day ceiling both finish inside both limits; SOLVED only if 0.06 does as well.
  PLUGS    height: PASS at 600 m or less (Usoi). sand: PASS if a layer of 1 m or less over the basin builds plugs wide enough to resist seepage with NO seal (base / height 18 and 25.5: Bligh's 18 for fine
           sand, and Lane's 8.5, which counts level paths at a third; both from memory. The first run wrongly used 8.5 as Lane's base ratio). remains: length of rim whose plug is over the 437 m that 8.16 credits to slow wear.
Physics: outflow and lead use model/coupled_notch.py (level pool, weir at the gap, route, main fall; no limestone below the cliffs, no lakes). rock, pace, draws use model/ledge.py (limestone included) with a steady
flow: rain on 366,000 km2, all running off, 80 percent of it past Lees Ferry. No lakes on the way. Of the water below the crest 50,000 km3 is counted, after the crest is cut (as in model/plug_then_rain.py)."""
import json, sys, numpy as np, model.plugged as pl, model.ledge as g, model.limestone as L, model.coupled_notch as c
YR, AREA, HELP, LIM = pl.YR, pl.AREA, pl.HELP, 13.; R = np.round(5*1.1**np.arange(0, 28), 1); LOW = 50000.
def flow(r): return r*AREA/YR
def go(rain, tmax=100., cfl=1., **k):
    Q = lambda t, crest: 100.+flow(rain)+(LOW*1e9/(.42*YR) if crest is not None and t-crest < .42*YR else 0.)
    r = g.run(**{**dict(land="today", Qf=Q, tmax=tmax, dtm=20., cfl=cfl), **k}); return {q: r[q] for q in ("ends", "crest_yr", "all_cut_yr", "wall_miles")}
def least(a):
    """Least steady rain, 10 percent steps, that cuts everything in 100 years; and what the rain limit itself gives."""
    n, k = a; lo, hi = -1, len(R)
    while hi-lo > 1: m = (lo+hi)//2; lo, hi = (lo, m) if go(float(R[m]), **k)["ends"] == "finished" else (m, hi)
    o = dict(least_rain=float(R[hi]) if hi < len(R) else None, at_13=go(LIM, **k)); 
    if hi < len(R): o["at_least"] = go(float(R[hi]), **k); o["half_step"] = go(float(R[hi]), cfl=.5, **k)["ends"]
    return n, o
def notch(a):
    n, k = a; r = c.run(**k); return n, {q: r.get(q) for q in ("ends", "lake_yr", "lees_yr", "miles_main", "start_level", "sill_end", "lake_level_at_arrival", "peak_before_lake_Mm3s", "peak_Mm3s", "water_out_km3")}
def draw(a): i, k = a; return i, go(LIM, **k)
def cases(p):
    H = {k: v for k, v in HELP.items() if k != "Dcoarse"}; al = [tuple(b) for b in L.BASEMENT]
    if p == "outflow":
        J = []
        for r in (10., 13.):
            for w in (300., 600., 1200., 2400., None):
                for f in ("none", "fast", "all"):
                    Q = flow(r); W = w or 3*np.sqrt(Q); J.append((f"rain {r:.0f}, gap {w or 'free'}, gap cutting {f}", dict(H, land="today", falls=f, Qin=Q, head=(Q/W/1.7)**(2/3), gap=w, rain_share=.8, tmax=100.)))
        return notch, J
    if p == "lead": return notch, [(f"2,700 m, gap {w:.0f}, gap cutting {f}", dict(H, land="today", falls=f, Qin=flow(10.), head=407., gap=w, rain_share=.8, tmax=100.)) for w in (25., 50., 100., 200., 400., 1000., 5000.) for f in ("none", "fast", "all")]
    G, B, S = dict(alpha=.05), dict(D=.3), dict(coarse=.25, Dcoarse=.25)
    if p == "rock": return least, [("all three helpful", HELP), ("grinding + blocks", {**G, **B}), ("grinding + share", {**G, **S}), ("blocks + share", {**B, **S}), ("grinding only", G), ("blocks only", B), ("share only", S), ("none (middle rock)", {}), ("grinding 3% only", dict(alpha=.03)), ("grinding 3% + blocks 0.5 m", dict(alpha=.03, D=.5))]
    if p == "pace": return least, [(n, {**HELP, **k}) for n, k in (("half pace", dict(M=.5)), ("pace 0.1", dict(M=.1)), ("pace 0.06", dict(M=.06)), ("never faster than 85 m/day", dict(Rcap=85.)), ("74 slow miles at 0.05", dict(slow=al, pace=.05)), ("74 slow miles at 0.04", dict(slow=al, pace=.04)), ("no falls in the limestone", dict(falls="none")), ("threshold 1,720", dict(Pc=1720.)))]
    if p == "joint":          # bad cases together, added after the first results: does the rain limit survive more than one at a time?
        return least, [(n, k) for n, k in (("blocks only, pace 0.1", {**B, "M": .1}), ("grinding only, pace 0.1", {**G, "M": .1}), ("grinding + blocks, pace 0.1", {**G, **B, "M": .1}), ("grinding + blocks, 85 m/day, no limestone falls, 74 slow miles", {**G, **B, "Rcap": 85., "falls": "none", "slow": al, "pace": .05}), ("helpful, pace 0.1, 74 slow miles", {**HELP, "M": .1, "slow": al, "pace": .5}), ("middle rock, half pace", dict(M=.5)), ("middle rock, 85 m/day", dict(Rcap=85.)), ("helpful, threshold 1,200", {**HELP, "Pc": 1200.}))]
    if p == "draws":
        from model.fast_drain import draws
        return draw, list(enumerate(draws()))
def start(): c.load(); g.load()
def plugs():
    import model.log_plugs as p; z, a, h, w = B = p.basin(); o = {}
    for l in (2293, 2311, 2330, 2350, 2510, 2700):
        q = np.clip(l-h, 0, None); v = lambda b: float((b*q*q/2*w).sum()/1e9); t = q > 437
        o[l] = dict(rim_km=round(w[q > 0].sum()/1e3), tallest_m=round(q.max()), mean_m=round(float((q*w).sum()/w[q > 0].sum())), rim_km_over_437=round(w[t].sum()/1e3), sand_over_437_km3=round(float((2*q*q*w)[t].sum()/1e9), 1), layer_over_basin_m={b: round(v(b)*1e9/a.sum(), 2) for b in (4, 18, 25.5)}, reservoir_km2=round(a[z < l].sum()/1e6))
    return o
def flush(L0=2311.):
    """Sand gone if the plugs break after the crest is cut, each with 50 or 20 m of water over its foot (model/plug_break.py's own drain), for plugs built 4, 18 and 25.5 times as wide as high. Rain alone wears 58 m at most (8.18 C), so plugs over 116 m need flushing."""
    import model.plug_break as b; z, a, P, S = b.rim(); h, w = P[:, 0], P[:, 1]; H = np.clip(L0-h, 0, None); tf = np.hypot(P[:, 2]-37.08, (P[:, 3]+112.18)*.79) < .35; o = dict(rim_km={f"over {x} m": round(w[H > x].sum()/1e3) for x in (0, 116, 437)}, of_437_at_telegraph_km=round(w[(H > 437) & tf].sum()/1e3))
    for d in (50, 20):
        s, gr, lost, r = b.drain(z, a, P, S, b.CREST, lambda L: L-h <= d); o[f"{d} m"] = dict(r)
        for base in (4, 18, 25.5):
            need = base/2*H**2
            for n, k in (("over 437 m", H > 437), ("116-437 m", (H > 116) & (H <= 437))): o[f"{d} m"][f"base {base}, {n}"] = dict(sand=round(float((np.minimum(s, need)*w)[k].sum()/(need*w)[k].sum()), 3), gravel=round(float((np.minimum(gr, need)*w)[k].sum()/(need*w)[k].sum()), 3), km3=round(float((need*w)[k].sum()/1e9), 1))
    return o
if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor
    p = sys.argv[1]
    if p in ("plugs", "flush"): out = plugs() if p == "plugs" else flush()
    else:
        f, J = cases(p)
        with ProcessPoolExecutor(int(sys.argv[2]) if len(sys.argv) > 2 else 3, initializer=start) as e: out = dict(e.map(f, J))
        if p == "draws": print("finished:", sum(v["ends"] == "finished" for v in out.values()), "of", len(out), "| crest cut:", sum(v["crest_yr"] is not None for v in out.values()))
    json.dump(out, open(f"data/dem/brimful_{p}.json", "w"), indent=1)
    if p != "draws": [print(k, "|", v) for k, v in out.items()]
