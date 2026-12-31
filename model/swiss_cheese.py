"""Can holes at most 100 m deep still clear the basement ledge, if drilling starts again each time the holed rock is stripped?  Rules, fixed first, and results: notes/Swiss cheese test - rules and results.md
python -m model.swiss_cheese     about 1 min. Results: data/dem/swiss_cheese.json
A timing sum, not the full model: the flow history, the cutting law's speed and the main fall's place come from one full run per mud share (ledge at 0.01, so the run lasts 4 years). Then, for each gorge,
  benches  the ledge is split into lifts at most 'cap' high. Bench 1 is drilled from the moment the main fall passes; bench k only after bench k-1 has been stripped at that place.
  speed    law x base x weakening at the drilled share of that bench's height; never above the law. Each bench stays behind the one above. All benches move at once, each at the full base pace (favourable).
  after    behind each ledge the held-up flat rock is cut at the full law to the next ledge or Lees Ferry, as in model/ledge.py.
Left out: the river's limits for carrying sand and boulders, checked by comparing with the full model.
Weakening at full depth: 'old' = 1/(1-share)^3. 'measured' = strength left in lab blocks with holes (LEFT), put through the Tuttle Creek retreat equation's rock term, strength^-0.57 (Mathews et al. 1998, notes/Slowest pace test), over (1-share) for rock already gone."""
import json, sys, numpy as np
LEFT = {0.: 1., .06: .41, .13: .28, .20: .20}          # share of holes: strength left (OSTI 908818 and Yousif & Karakouzian; 0.18-0.20 at 20 percent, the weaker effect used)
SETS = ((162., 202.), (18., 52.)); NM = 67.; DAY = 86400.; YR = 365.25*DAY; MI = 1609.344
def mult(kind, p, g):
    if kind == "old": return (1-p*g)**-3
    s = np.interp(p*g, list(LEFT), list(LEFT.values())); return s**-.57/(1-p*g)
def history(mud):
    import model.fall_mill as f, model.muddy as M, model.ledge as L
    M.start(); keep = []; r0 = L.run
    def spy(**k): r = r0(**k); keep.append(k["track"]); return r
    L.run = spy
    try: f.fin("steady", f.HELP, 0., mud, slow=f.SLOW, pace=.01)
    finally: L.run = r0
    tr = keep[-1]; c = L.c; x = c.R["x"]/MI; H = np.maximum(L.TOP-c.R["bed"], 0.); own = [(x >= a+NM) & (x <= b+NM) for a, b in SETS]
    return mud, dict(t=[a[0]*YR for a in tr], X=[a[1] for a in tr], v=[a[3] for a in tr], x=list(x), H=list(H), own=[list(map(bool, o)) for o in own])
def finish(h, base, kind="old", p=0., d=0., cap=1e9, tmax=4.):
    """Year in which both ledges, and the rock held up behind them, are gone; None if later than tmax."""
    T = np.array(h["t"]); v = np.array(h["v"])/DAY/MI; x = np.array(h["x"]); H = np.array(h["H"]); C = np.r_[0, np.cumsum((v[1:]+v[:-1])/2*np.diff(T))]          # C: miles the law could have cut by time T
    passed = np.interp(-x, -np.array(h["X"]), T); done = []; fine = np.arange(0, tmax*YR, DAY/2); cf = np.interp(fine, T, C); vf = np.gradient(cf, fine)
    for own, stop in zip(h["own"], (52.+NM, 0.)):
        i = np.flatnonzero(own)[::-1]; free = passed[i].copy(); dx = np.r_[0, -np.diff(x[i])]          # from the downstream end up
        for k in range(int(np.ceil(H[i].max()/cap)) if cap < 1e8 else 1):
            hb = np.clip(H[i]-k*cap, 0, cap); arr = np.empty(len(i)); t = free[0]
            for j in range(len(i)):
                t = max(t, free[j]) if j else t
                if hb[j] > 1 and dx[j] > 0:
                    left = dx[j]; n = int(np.searchsorted(fine, t))
                    while left > 0 and n < len(fine): g = min(1., d*(fine[n]-free[j])/DAY/hb[j]) if d else 0.; left -= min(1., base*mult(kind, p, max(g, 0.)))*vf[n]*DAY/2; n += 1
                    t = fine[n-1] if left <= 0 else np.inf
                elif dx[j] > 0: t = np.interp(np.interp(t, T, C)+dx[j], C, T, right=np.inf) if np.isfinite(t) else np.inf
                arr[j] = t
                if not np.isfinite(t): return None
            free = np.maximum(arr, free)
        done.append(np.interp(np.interp(free[-1], T, C)+x[i[-1]]-stop, C, T, right=np.inf))
    m = max(done); return round(float(m/YR), 2) if m <= tmax*YR else None
def least(h, **k):
    for b in np.arange(.01, .2, .005):
        if finish(h, b, **k): return round(float(b), 3)
def job(a): n, h, k = a; return n, least(h, **k)
if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(7) as e:
        HS = dict(e.map(history, (.1, .2))); J = []
        for m, h in HS.items():
            J.append((f"mud {m:.0%} | CHECK no holes", h, {})); J += [(f"mud {m:.0%} | CHECK old weakening, 0.2, {d} m/day, no limit", h, dict(p=.2, d=d)) for d in (.24, 1., 2.)]
            J += [(f"mud {m:.0%} | measured weakening | holes {p:.0%} | {d} m/day | no limit", h, dict(kind="measured", p=p, d=d)) for p in (.06, .13, .2) for d in (.24, 2.)]
            J += [(f"mud {m:.0%} | {kd} weakening | holes {p:.0%} | {d} m/day | benches {cap}", h, dict(kind=kd, p=p, d=d, cap=float(cap))) for kd, ps in (("old", (.2,)), ("measured", (.06, .13, .2))) for p in ps for d in (.24, 2.) for cap in (50, 100)]
        r = dict(e.map(job, J))
    json.dump(r, open("data/dem/swiss_cheese.json", "w"), indent=1); [print(k, "|", v) for k, v in r.items()]
