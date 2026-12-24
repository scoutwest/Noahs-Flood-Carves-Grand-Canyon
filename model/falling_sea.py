"""Can a slowly falling Flood surface, with log jams, meter the plateau's water out through our valley?  ~1 min: python -m model.falling_sea

Builds on model/drain_logs.py (same basin, passes and valley). Outside water falls steadily from the start level to 300 m (foot of the Grand Wash Cliffs).
Flow over each pass = critical flow x Villemonte's drowning factor (1-(hd/hu)^1.5)^0.385, so nothing flows until the outside is lower than the plateau's water.
Only water passing our valley once the outside is BELOW the valley floor can feed a waterfall. 'useful' counts from 1,710 m (generous: the sill);
'at_cliffs' from 1,494 m (floor at the cliffs, 0.6 m/km). kv, ko = slowing by logs at our valley and at all other passes (1e9 = sealed)."""
import json, numpy as np
import model.drain_logs as d, model.one_drop as o
YR, FL, LIP = d.YR, d.FL, 1494.

def run(B, L0, years, kv=1., ko=1., W=5000., n=3000, tmax=40.):
    z, ar, P = B; g = np.arange(FL, L0+5, 5.); i = np.argsort(z); zc, ac, az = z[i], np.cumsum(ar[i]), np.cumsum((ar*z)[i]); j = np.searchsorted(zc, g); V = np.where(j > 0, g*ac[np.maximum(j-1, 0)]-az[np.maximum(j-1, 0)], 0); V -= V[0]
    b = np.arange(1700, 4400, 10.); w = np.histogram(P[:, 0], np.r_[b, 4400], weights=P[:, 1])[0]; zb = b+5                                   # passes grouped by height
    def Q(Lp, Ls):
        f = lambda c: np.clip(1-(np.maximum(Ls-c, 0)/np.maximum(Lp-c, 1e-9))**1.5, 0, 1)**.385
        return float(d.valley(Lp-FL, W)*f(FL))/kv, float((d.weir(Lp-zb)*w*f(zb)).sum())/ko
    ts = max(years, 1e-6)*YR; t = 0.; v = V[-1]; H = []
    while v > .002*V[-1] and t < tmax*YR:
        Ls = lambda t: max(L0-(L0-300)*t/ts, 300); Lp = np.interp(v, V, g); q = sum(Q(Lp, Ls(t))); dt = min(max(.004*V[-1]/max(q, 1), 60.), ts/n if t < ts else 1e9, YR/4); s = Ls(t+dt); lo, hi = 0., v
        for _ in range(40):
            m = (lo+hi)/2; big = m+dt*sum(Q(np.interp(m, V, g), s)) > v; lo, hi = (lo, m) if big else (m, hi)
        a, c = Q(np.interp(hi, V, g), s); f = (v-hi)/max(a+c, 1e-9); H.append((t+dt, dt, a*f, c*f, s, np.interp(hi, V, g))); v = hi; t += dt
    H = np.array(H); vv, tt = H[:, 2], H[:, 0]
    r = dict(start_km3=round(V[-1]/1e9), through_valley_km3=round(vv.sum()/1e9))
    for nm, lev in (("useful", FL), ("at_cliffs", LIP)):
        u = np.where(H[:, 4] < lev, vv, 0); s = u.sum(); r[nm+"_km3"] = round(s/1e9)
        if s > 1e9: c = np.cumsum(u); t0 = tt[np.argmax(u > 0)]; r[nm+"_yr_63pct"] = float(f"{max((np.interp(.632*s, c, tt)-t0)/YR, 1e-3):.2g}")
    return r

def cut(r):
    """Miles of canyon (of 223.5) that the useful water could cut."""
    if r["useful_km3"] < 100: return 0.
    p = o.one(VF=r["useful_km3"]*1e9, tau=max(r["useful_yr_63pct"], .01)*YR); t, X, _ = o.run(p); return round(float((o.L-X[0])/o.MI), 1)

if __name__ == "__main__":
    o.setup(); B = d.basin(); out = {}
    H = 3650.                                                                    # start level at which the basin holds about 400,000 km3
    for nm, a in (("sea gone at once, no logs", (3000., 0)), ("sea falls in 0.6 yr (Day 150-371)", (3000., .6)), ("sea falls in 2 yr", (3000., 2)), ("sea falls in 5 yr", (3000., 5)), ("sea falls in 15 yr", (3000., 15)),
                  ("0.6 yr + logs 2x everywhere", (3000., .6, 2, 2)), ("0.6 yr + logs 10x everywhere", (3000., .6, 10, 10)), ("5 yr + logs 10x everywhere", (3000., 5, 10, 10)), ("0.6 yr + logs seal other passes", (3000., .6, 1, 1e9)), ("5 yr + logs seal other passes", (3000., 5, 1, 1e9)),
                  ("0.6 yr + others sealed + valley 10x", (3000., .6, 10, 1e9)), ("everything: 3,650 m, 0.6 yr, others sealed, valley 10x", (H, .6, 10, 1e9)), ("everything, valley 50x", (H, .6, 50, 1e9)), ("everything, valley 250x", (H, .6, 250, 1e9)), ("3,650 m, 0.6 yr, all exits 250x, none sealed", (H, .6, 250, 250)), ("3,650 m, 0.6 yr, others sealed, valley 250x, 5 yr sea", (H, 5, 250, 1e9))):
        r = run(B, *a); r["miles_cut"] = cut(r); out[nm] = r; print(nm, r, flush=True)
    out["step_check"] = [run(B, 3000., .6, 10, 10, n=k)["useful_km3"] for k in (1500, 3000, 6000)]; print(out["step_check"]); json.dump(out, open("data/dem/falling_sea.json", "w"), indent=1)
