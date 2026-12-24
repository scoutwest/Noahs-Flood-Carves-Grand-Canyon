"""A river that rain keeps refilling, instead of a pool that empties.  (main document, Section 8.13)  python -m model.storm_river PART, parts independent, run them side by side: flow 100000 | 150000 | 200000 | 300000 | 470000, water, draws 0 | 1 | 2, least 0 | 1; a third argument picks cases by number, 0,1,...; then: merge

Same physics as model/ledge.py. Only the water changes: a steady flow for decades (P7 allows up to 100 years) instead of one body of Flood water draining away.
  land    'valley' = the valley floor across the Kaibab at 1,710 m. It is REQUIRED here: a rain-fed lake leaves by its lowest exit and can never stand at 2,300 m.
  flow    given in m3/s at the canyon head; 80 percent of it passes Lees Ferry, as elsewhere. Rain = flow / 366,000 km2 (USGS drainage area at the Grand Canyon gauge), all of it running off.
  pulses  the same yearly rain in half the year: twice the flow, half the time. Flows under the threshold are taken to do nothing.
  step    cfl 1, twice the usual step: checked against 0.5 in five cases, within 0.4 percent (and "half step" below)
  fade    flow falling off exponentially with the time given."""
import glob, json, os, sys, numpy as np
import model.ledge as g, model.limestone as L
from model.basement import KNOWN, rest
YR = L.YR; AREA = 366e9; OUT = "data/dem/storm_river.json"; TMP = "outputs/storm_river_"
def rain(Q): return Q*YR/AREA
def go(a):
    nm, k = a; k = {"land": "valley", "tmax": 150., "cfl": 1., **k}; Q = k.pop("Q"); duty = k.pop("duty", 1.); fade = k.pop("fade", 1e6); q = Q/duty
    r = g.run(VF=q*fade*YR, tau=fade*YR, **k); f = lambda v: round(v/duty, 1) if v else None; t = f(r["all_cut_yr"]); d = r["all_cut_yr"]
    return nm, dict(ends=r["ends"], rain_m_yr=round(rain(Q), 1), lake_yr=f(r["wall_at_lake_yr"]), lees_yr=f(r["wall_at_lees_yr"]), all_cut_yr=t, water_km3=round(float(q*fade*YR*(1-np.exp(-d/fade))/1e9), -3) if d else None, wall_miles=r["wall_miles"])
def least(a):
    """Least steady flow (5 percent steps) that cuts everything within the years given."""
    nm, yrs, k = a; Q = 2e4*1.05**np.arange(80); lo, hi = -1, 80
    while hi-lo > 1: m = (lo+hi)//2; lo, hi = (lo, m) if go(("", {**k, "Q": Q[m], "tmax": yrs}))[1]["ends"] == "finished" else (m, hi)
    return nm, None if hi == 80 else dict(flow_m3_s=float(f"{Q[hi]:.2g}"), rain_m_yr=round(rain(Q[hi]), 1))
def cases():
    un, al = rest(KNOWN), [tuple(b) for b in L.BASEMENT]
    return {"base": {}, "half step": dict(cfl=.5), "half pace": dict(M=.5), "pace 0.1": dict(M=.1), "pace 0.06": dict(M=.06), "no falls in limestone": dict(falls="none"), "60.5 slow miles at 0.05": dict(slow=un, pace=.05), "74 slow miles at 0.05": dict(slow=al, pace=.05), "74 slow miles at 0.04": dict(slow=al, pace=.04), "74 slow miles at 0.004": dict(slow=al, pace=.004),
        "never faster than 85 m/day": dict(Rcap=85.), "grinding 1%": dict(alpha=.01), "blocks 1 m": dict(D=1.), "threshold 1,720": dict(Pc=1720.), "sea at 550 m at Laughlin": dict(end=550.), "half pace + no falls + 60.5 slow": dict(M=.5, falls="none", slow=un, pace=.05), "blocks 0.3 m, grinding 5%": dict(D=.3, alpha=.05)}
if __name__ == "__main__":
    from model.fast_drain import draws
    part = sys.argv[1]; a = sys.argv[2] if len(sys.argv) > 2 else ""; C = cases()
    if part == "merge":
        out = {}
        for f in sorted(glob.glob(TMP+"*.json")): k = os.path.basename(f)[12:].split("_")[0].split(".")[0]; out.setdefault(k, {}).update(json.load(open(f)))
        d = out.pop("draws"); out["draws"] = {Q: dict(runs=len(v), reach_lake=sum(x["lake_yr"] is not None for x in v), both_within_100_yr=sum(x["ends"] == "finished" for x in v)) for Q in ("300000",) for v in [[x for n, x in d.items() if n.startswith(Q)]]}
        json.dump(out, open(OUT, "w"), indent=1); print(out["draws"]); sys.exit()
    g.load(); f = go
    if part == "flow": J = [(f"{int(a):,} | {n}", dict(k, Q=float(a))) for n, k in C.items()]
    if part == "water": J = [(f"{Q:,} mean | half-year pulses", dict(Q=float(Q), duty=.5, tmax=75.)) for Q in (50000, 100000, 150000, 200000)]+[(f"{Q:,} | fading over {y} yr", dict(Q=float(Q), fade=float(y))) for Q in (200000, 300000) for y in (30, 50, 100)]
    if part == "draws": J = [(f"300000|{i}", dict(q, Q=3e5, tmax=100.)) for i, q in enumerate(draws()) if i % 3 == int(a)]
    if part == "least": f = least; J = [(f"{n}, 100 yr", 100., C[n]) for n in ("base", "half pace", "no falls in limestone", "74 slow miles at 0.05", "grinding 1%", "blocks 0.3 m, grinding 5%")][int(a)::2]
    F = f"{TMP}{part}{'_'+a if a else ''}.json"; out = json.load(open(F)) if os.path.exists(F) else {}      # finished cases are kept; delete outputs/storm_river_* to start afresh
    if len(sys.argv) > 3: J = [J[int(i)] for i in sys.argv[3].split(",")]; F = F.replace(".json", f"_{sys.argv[3].replace(',', '-')}.json")
    for j in J:
        if j[0] in out: continue
        n, v = f(j); out[n] = v; json.dump(out, open(F, "w"), indent=1)
        if part != "draws": print(n, "|", *(v.values() if v else [v]), flush=True)
    print(part, a, "done")
