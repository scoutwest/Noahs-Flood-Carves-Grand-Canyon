"""The run behind the step-by-step table in 'Non-scientific overview.md'.  About 80 s, 3 processes: python -m model.overview_timeline     Results: data/dem/overview_timeline.json
Water at 3,000 m, no rain, helpful rock (model/plugged.py). An even release over 90 percent of 4 years is GRANTED: nothing found so far keeps the outflow even (main document, 8.22-8.26). This is an illustration, not a pass.
  lakes  six, evenly spaced along the 223.5 miles below the reservoir, 12,700 km3 in all, the most that fits (8.15). Each bursts when the main fall reaches its dam (solved by repeating the run), emptying with an 11-day time constant.
  rock   share of all the rock from the rim, both canyons, that the main fall has passed.
Checks: the same run at half the step, and with no lakes."""
import json, numpy as np, model.plugged as p, model.ledge as g, model.coupled_notch as c
from model.log_plugs import held
YR, DAY, T, N, LAKES, LIP = p.YR, p.DAY, 4., 6, 12700., 223.5
DAYS = (7, 30, 90, 180, 365, 548, 731, 913, 1096)
def run(a):
    nm, lakes, fine = a; R = c.R; x = R["x"]; end = x[-1]/c.MI; up, low = held(3000); Tc = .9*T*YR; tau = 11*DAY; q0 = LAKES/N*1e9/tau; bt = np.array([]); ok = not lakes
    area = np.array([np.interp(R["rim"][i], c.LEV, R["A"][i])-np.interp(R["bed"][i], c.LEV, R["A"][i]) for i in range(len(x))]); m = (x[-1]-x)[::-1]/c.MI; cum = np.cumsum(area[::-1]); cum = cum/cum[-1]
    for _ in range(8 if lakes else 1):
        Qf = lambda t, crest: 100.+(up*1e9/Tc if t < Tc else 0.)+sum(q0*np.exp(-(t-s)/tau) for s in bt if t >= s)+(low*1e9/max(T*YR-crest, 30*DAY) if crest is not None else 0.)
        tr = []; r = g.run(land="today", Qf=Qf, tmax=T+1, dtm=2.*fine, cfl=.5*fine, track=tr, **p.HELP); t = np.array([v[0] for v in tr]); X = np.array([end-v[1] for v in tr])
        if not lakes: break
        new = np.array([np.interp((j+.03)*LIP/N, X, t)*YR for j in range(N)]); ok = len(bt) > 0 and np.abs(new-bt).max() < 2*DAY
        if ok: break
        bt = new
    lv = np.arange(2295., 3001., 5.); vol = np.array([held(l)[0] for l in lv]) if nm == "main" else None; o = {}
    for d in DAYS:
        mi = float(np.interp(d/365.25, t, X)); o[d] = dict(miles=round(mi, 1), km=round(mi*c.MI/1000, 1), rock_percent=round(100*float(np.interp(mi, m, cum)), 1), lakes_burst=int((bt <= d*DAY).sum()))
        if vol is not None: o[d]["level_m"] = round(float(np.interp(up*(1-d*DAY/Tc), vol, lv)))
    return nm, dict(ends=r["ends"], crest_yr=r["crest_yr"], reservoir_yr=round(float(np.interp(LIP, X, t)), 2), finished_yr=round(float(t[-1]), 2), rock_km3=r["wall_rock_km3"], rock_percent_at_reservoir=round(100*float(np.interp(LIP, m, cum)), 1), burst_times_settled=bool(ok), burst_day=[round(float(b/DAY)) for b in bt], water_km3=[round(up), round(low)], days=o)
if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(3, initializer=g.load) as e: out = dict(e.map(run, [("main", True, 1.), ("half step", True, .5), ("no lakes", False, 1.)]))
    json.dump(out, open("data/dem/overview_timeline.json", "w"), indent=1)
    for k, v in out.items(): print(k, {a: b for a, b in v.items() if a != "days"}); [print("  ", d, w) for d, w in v["days"].items()]
