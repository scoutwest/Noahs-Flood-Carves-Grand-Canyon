"""A notch that cuts down through a high rim: does its own cutting speed meter the water?  ~1.5 min: python -m model.cutting_notch

Same basin as model/drain_logs.py. The outlet (5 km wide) starts level with the water and its floor drops at a set rate; the water follows it down to 1,710 m.
Outside water is gone. Rates: 1.1-4.6 m/day is what one_drop.py computes under its rapids; 2.4 m/day is the measured average at Canyon Lake Gorge.
This assumes the notch at the lake can cut at that rate. Whether it can, 223 miles above the cliffs, is NOT shown here."""
import json, numpy as np
import model.drain_logs as d, model.rim_sectors as rs
DAY, YR, FL = 86400., d.YR, d.FL
def run(B, L0, rate, seal=(0, 1, 2, 3, 4), W=5000., dt=DAY/4, tmax=40):
    z, ar, P = B; P = P[~np.isin(rs.sector(P), seal)]; g = np.arange(FL, L0+5, 5.); i = np.argsort(z); zc, ac, az = z[i], np.cumsum(ar[i]), np.cumsum((ar*z)[i]); j = np.searchsorted(zc, g); V = np.where(j > 0, g*ac[np.maximum(j-1, 0)]-az[np.maximum(j-1, 0)], 0); V -= V[0]
    b = np.arange(1700, 4400, 10.); w = np.histogram(P[:, 0], np.r_[b, 4400], weights=P[:, 1])[0]; dt = min(dt, 5*DAY/max(rate, .01)/10); v, t, s, H = V[-1], 0., L0, []
    while v > .02*V[-1] and t < tmax*YR:
        s = max(s-rate*dt/DAY, FL); f = lambda v: (lambda L: (W*float(d.weir(L-s)), float((d.weir(L-b-5)*w).sum())))(np.interp(v, V, g)); lo, hi = 0., v
        for _ in range(30): m = (lo+hi)/2; lo, hi = (lo, m) if m+dt*sum(f(m)) > v else (m, hi)
        a, c = f(hi); x = (v-hi)/max(a+c, 1e-9); t += dt; H.append((t, a*x, a, np.interp(hi, V, g)-s)); v = hi
    H = np.array(H); c = np.cumsum(H[:, 1]); return dict(start_km3=round(V[-1]/1e9), by_notch_km3=round(c[-1]/1e9), yr_63pct=round(float(np.interp(.632*c[-1], c, H[:, 0])/YR), 2), yr_90pct=round(float(np.interp(.9*c[-1], c, H[:, 0])/YR), 2), peak_million_m3_s=round(float(H[:, 2].max()/1e6), 2), max_depth_m=round(float(H[:, 3].max())))
def canyon(out):
    """Feed the notch's water (3,650 m cases) to the canyon model: as far as the lake, then Marble Canyon from the rim."""
    import model.marble as m, model.one_drop as o
    m.setup(); ks = [k for k in out if k.startswith("start 3650")]; p = {a: np.repeat(b, len(ks)) for a, b in o.one().items()}; p["VF"] = np.array([out[k]["by_notch_km3"]*1e9 for k in ks]); p["tau"] = np.array([out[k]["yr_63pct"]*YR for k in ks])
    t, X, _ = o.run(p); ok = np.isfinite(t); t2, X2, _ = m.carve(m.M, m.TOP["rim"], m.AR["rim"], {a: b[ok] for a, b in m.after(p, t).items()}, m.tab, m.Sm); j = np.cumsum(ok)-1
    for i, k in enumerate(ks): out[k]["canyon"] = dict(lake_yr=round(float(t[i]/YR), 1), lees_ferry_yr=round(float((t[i]+t2[j[i]])/YR), 1) if np.isfinite(t2[j[i]]) else None) if ok[i] else dict(lake_yr=None, miles=round(float((o.L-X[i])/o.MI), 1))
if __name__ == "__main__":
    B = d.basin(); out = {}
    for L0 in (3000., 3650.):
        for r in (.3, 1., 2.4, 4.6): out[f"start {L0:.0f} m, {r} m/day, rim closed"] = run(B, L0, r)
    for nm, seal in (("rim as today", ()), ("west+south closed", (0, 1)), ("west+south+east closed", (0, 1, 2))): out[f"start 3000 m, 2.4 m/day, {nm}"] = run(B, 3000., 2.4, seal)
    out["start 2500 m, 2.4 m/day, west+south+east closed"] = run(B, 2500., 2.4, (0, 1, 2)); out["start 3650 m, 2.4 m/day, closed, notch 1 km"] = run(B, 3650., 2.4, W=1000.); out["start 3650 m, 2.4 m/day, closed, half step"] = run(B, 3650., 2.4, dt=DAY/8)
    out["power_kW_m2"] = {f"{Q/1e6} million m3/s": {"average slope, 3,000 to 1,494 m over 360 km": round(9.81*Q/5000*1506/360000, 1), "at a small fall": round(9.81*Q/5000)} for Q in (2.5e6, 5e6)}
    canyon(out); print(json.dumps(out, indent=1)); json.dump(out, open("data/dem/cutting_notch.json", "w"), indent=1)
