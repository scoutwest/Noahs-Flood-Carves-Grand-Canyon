"""Phase 2, one-drop ledger (spec Section 8).  under 1 min: python -m model.one_drop

Same physics as model/water_ledger.py, with one accounting fix. The drop from the valley floor to the river is spent ONCE:
    total drop = free waterfall + boulder rapids above the river's own grade.
water_ledger.py gave the rapids a free 300-850 m, separately called the fall 1 km high, and gave the river another free slope.
Here the fall is an input held to heights seen in real gorges; the rapids get the rest; the river keeps today's measured profile.
  rapids   boulders shrink as they roll (flux exp(-a x), diameter exp(-a x/3)); the slope at each point is what carries that flux
  capacity the flux at the top whose rapids use exactly the drop available
Also: bed-lowering rate against Canyon Lake Gorge, clearing of leftover boulders, lake burst on the rapids, lava-dam lake filling."""
import json, numpy as np
import rasterio
from scipy import ndimage as ndi
import model.water_ledger as w, model.phase2_headcut as h
G, YR, MI = 9.81, h.YR, h.MI
LQ, LA, LH, LD = np.linspace(np.log(3), np.log(6000), 15), np.linspace(np.log(.002), np.log(.05), 9), np.linspace(np.log(60), np.log(1700), 9), np.linspace(np.log(.5), np.log(2), 5)

def ramp(q, al, H, D, Sb, n=100, it=6, bis=24):
    """Boulder flux (m2/s) and slope at the head of rapids that spend drop H (m) above river grade Sb."""
    q, al, H, D = (np.asarray(v, float)[..., None] for v in (q, al, H, D)); y = np.linspace(0, 12, n); dx = (y[1]-y[0])*1000/al
    d = D*np.exp(-y/3); hs = (q*d**(1/6)/(8.1*np.sqrt(G)))**.6                          # depth = hs S^-0.3
    def slope(qb):
        S = np.full(np.broadcast(q, y).shape, .01); e = (qb*np.exp(-y)/(5.7*np.sqrt(1.65*G*d**3)))**(2/3)
        for _ in range(it): S = ((e+.15*S**.25)*1.65*d/hs)**(1/.7)
        return S
    lo, hi = np.full(q.shape, -14.), np.full(q.shape, 4.)
    for _ in range(bis):
        m = (lo+hi)/2; S = slope(np.exp(m)); use = (np.clip(S-Sb, 0, None)*dx).sum(-1, keepdims=True); big = (use > H) | (S[..., :1] > .08); hi = np.where(big, m, hi); lo = np.where(big, lo, m)
    return np.exp(lo)[..., 0], slope(np.exp(lo))[..., 0]

class Table:
    """log flux and slope of ramp() on a grid; linear interpolation in logs."""
    def __init__(s, Sb):
        g = np.exp(np.meshgrid(LQ, LA, LH, LD, indexing="ij")); s.ax = (LQ, LA, LH, LD)
        r = [ramp(*[g[k][..., j] for k in range(4)], Sb) for j in range(len(LD))]
        s.f, s.S = (np.log(np.stack([o[k] for o in r], -1)) for k in (0, 1))
    def __call__(s, q, al, H, D):
        ix, fr = [], []
        for v, a in zip((q, al, H, D), s.ax):
            u = np.clip((np.log(np.maximum(v, 1e-9))-a[0])/(a[1]-a[0]), 0, len(a)-1.000001); ix.append(u.astype(int)); fr.append(u-u.astype(int))
        F = S = 0.
        for c in np.ndindex(2, 2, 2, 2):
            wt = np.prod([f if b else 1-f for f, b in zip(fr, c)], axis=0); k = tuple(i+b for i, b in zip(ix, c)); F = F+wt*s.f[k]; S = S+wt*s.S[k]
        return np.where(q < 3, 0, np.exp(F)), np.exp(S)

def carve(T, A, top, Sb, tab, p, tmax=100*YR, frac=1.):
    n = len(p["M"]); X = np.full(n, T["x"][-1]); t = np.zeros(n); live = np.ones(n, bool); hist = [(0., X[0], 0., 0.)]; dx = T["x"][1]-T["x"][0]
    while live.any():
        Q = p["Qin"]+p["VF"]/p["tau"]*np.exp(-t/p["tau"]); W = p["a"]*np.sqrt(Q); q = Q/W; H = np.maximum(np.interp(X, T["x"], top-T["bed"])-p["face"], 60)
        qb, S = tab(q, p["alpha"], H, p["D"]); c = np.minimum(qb/q/p["coarse"], w.sand(q, Sb, p["d"])/p["sandy"])
        R = np.minimum(h.rate(Q, p["a"], p["M"], p["Pc"]), c*Q/np.interp(X, T["x"], A))
        dt = np.minimum(np.where(R > 0, dx*frac/np.maximum(R, 1e-30), np.inf), .02*np.maximum(p["tau"], t)*frac)*live
        X = X-R*dt; t = t+dt; live &= (X > 0) & (t < tmax); hist.append((t[0], max(X[0], 0), R[0]*S[0]*86400, c[0]))
    return np.where(X <= 0, t, np.inf), np.maximum(X, 0), np.array(hist)

BASE = dict(M=1., a=3., Pc=22.4, VF=3e14, tau=5*YR, Qin=100., alpha=.02, face=54., D=1., d=3e-4, coarse=.36, sandy=.40)
def one(**k): return {a: np.array([float(v)]) for a, v in {**BASE, **k}.items()}
def needed(run, **k):
    v = np.logspace(4, 7, 121); p = {a: np.repeat(b, 121) for a, b in one(**k).items()}; p["VF"] = v*1e9; ok = np.isfinite(run(p)[0]); return float(f"{v[ok][0]:.2g}") if ok.any() else None

def burst(T, sill, face, S, Qin, a=3., cap=None):
    """Lake drains over a sill that drops by the free fall at the retreat rate, then only as fast as the rapids slope passes (R S)."""
    v = float(np.interp(sill, T["stage"], T["vol"])); zs, t, H = sill, 0., []
    while t < 10*YR and v > .01*np.interp(sill, T["stage"], T["vol"]):
        zl = float(np.interp(v, T["vol"], T["stage"])); hd = max(zl-zs, 0); W = max(a*np.sqrt(Qin), h.WD_CLG*(sill-zs)); Q = h.CW*W*hd**1.5
        R = float(h.rate(np.array([max(Q, Qin)]), a, 1., 22.4)[0]); R = R if cap is None else min(R, cap); r = R if sill-zs < face else R*S
        dt = min(.5/max(r, 1e-12), .02*max(v, 1)/max(Q, 1), 21600.); v += (min(Qin, Q)-Q)*dt; zs = max(zs-r*dt, T["stage"][0]); t += dt; H.append((t, Q, zl))
    H = np.array(H); return dict(peak_m3_s=float(f"{H[:, 1].max():.2g}"), days_to_90pct=round(float(np.interp(-(.1*np.interp(sill, T['stage'], T['vol'])), -np.interp(H[:, 2], T['stage'], T['vol']), H[:, 0])/86400), 1))

DAMS = dict(Prospect=699, Lava_Butte=560, Toroweap=424, Ponderosa=300, Esplanade=None, Buried_Canyon=None, Whitmore=None, D_Dam=191, Lava_Falls=191, Black_Ledge=111, Layered_Diabase=89, Massive_Diabase=68, Gray_Ledge=61)
def lava(T, mile=117.7, flow=18.5):
    """Years for the river (18.5 km3/yr, about 15 million acre-feet) to fill the lake behind each dam: DEM volume below the dam top, connected upstream.
    Heights above today's river from Dalrymple & Hamblin 1998 (three unknown ones set to 300 m). Lake Powell's own 30 km3 is added where a lake tops it."""
    d = np.load("data/dem/phase2_profile_modern.npz"); i = np.searchsorted(d["mile"], mile); z0, la, lo = T["bed"][i], d["lat"][i], d["lon"][i]
    r = rasterio.open("data/dem/dem_12as_upper_basin.tif"); Z = r.read(1).astype(float); s = r.res[0]; Z[:, :int((lo-r.bounds.left)/s)] = 9999
    cell = (s*111320)**2*np.cos(np.radians(36.4)); k = [(int((r.bounds.top-a)/s), int((b-r.bounds.left)/s)) for a, b in zip(d["lat"][:i-20], d["lon"][:i-20])]; out = {}
    for n, H in DAMS.items():
        top = z0+(H or 300); lb, _ = ndi.label(Z <= top, np.ones((3, 3))); ids = {lb[c] for c in k if lb[c]}; q = np.isin(lb, list(ids)); out[n] = [round(float(top)), round((float((top-Z[q]).sum()*cell)/1e9+30*(top > 1128))/flow, 2)]
    return out

if __name__ == "__main__":
    T, z, A, V = w.terrain(1710.); L = T["x"][-1]; Sb = float((T["bed"][0]-T["bed"][-1])/L); tab = Table(Sb); run = lambda p, **k: carve(T, A, z, Sb, tab, p, **k); out = dict(river_slope=round(Sb, 5))
    dr = z-T["bed"]; out["drop_m_min_mean_max"] = [round(float(f(dr))) for f in (np.min, np.mean, np.max)]
    out["old_model_fall_after_its_own_600m_rapids"] = [round(float(np.quantile(dr, q)-600)) for q in (.05, .95)]
    old = [(lambda p, ok: dict(seed=s, over_budget=round(float((p["S"]*L+p["dH"] > z[0]-T["bed"][-1]).mean()), 2), success_within_budget=round(float(ok[p["S"]*L+p["dH"] <= z[0]-T["bed"][-1]].mean()), 3)))(p, np.isfinite(w.carve(T, A, p)[0])) for s in (11, 1) for p in [w.sample(2000, s)]]; out["old_ensemble_drop_check"] = old
    out["runs"] = {}
    for nm, k in (("example: 300,000 km3, 5 yr", {}), ("600,000 km3, 5 yr", dict(VF=6e14)), ("300,000 km3, 1 yr", dict(tau=YR)), ("600,000 km3, 1 yr", dict(VF=6e14, tau=YR)), ("200,000 km3, 1 yr", dict(VF=2e14, tau=YR)), ("40,000 km3", dict(VF=4e13)), ("lake alone", dict(VF=0)), ("fall 9 m", dict(face=9.)), ("fall 288 m", dict(face=288.)), ("plucking 0.3", dict(M=.3)), ("plucking 0.1", dict(M=.1))):
        p = one(**k); t, X, H = run(p); left = float(p["VF"][0]*np.exp(-min(t[0], 1e12)/p["tau"][0])/1e9)
        out["runs"][nm] = dict(years=None if np.isinf(t[0]) else round(float(t[0]/YR), 2), miles=round(float((L-X[0])/MI), 1), peak_flow=float(f"{p['VF'][0]/p['tau'][0]+100:.3g}"), bed_lowering_m_day=[round(float(np.quantile(H[1:, 2], q)), 2) for q in (.1, .5, .9)], rock_to_water=round(float(np.median(H[1:, 3])), 4), flood_water_left_km3=round(left))
    t, X, H = run(one()); np.savez("data/dem/one_drop_example.npz", hist=H, x=T["x"], bed=T["bed"], z0=z, rim=T["rim"]); D = (1, 7, 30, 90, 180, 365.25, 730.5, 1095.75, 1461, 1826.25, 2191.5)
    out["example_miles"] = {str(d): round(float((L-np.interp(d*86400, H[:, 0], H[:, 1]))/MI), 1) for d in D}
    for d in (1, 1095, 2190): q = np.sqrt((3e14/(5*YR))*np.exp(-d*86400/(5*YR)))/3; sl = float(tab(np.array([q]), np.array([.02]), np.array([990.]), np.array([1.]))[1][0]); out.setdefault("example_rapids", {})[f"day {d}"] = dict(slope=round(sl, 4), stream_power_kW_m2=round(9.81*q*sl), depth_m=round(float(w.depth(q, sl, 1.)), 1))
    out["step_check"] = [round(float(run(one(), frac=f)[0][0]/YR), 3) for f in (1, .5, .25)]
    qq = np.array([300., 700., 1500.]); a_, b_ = ramp(qq, .02*np.ones(3), 900*np.ones(3), np.ones(3), Sb, 400, 20, 40)[0], tab(qq, .02*np.ones(3), 900*np.ones(3), np.ones(3))[0]; out["table_error"] = [round(float(v), 3) for v in b_/a_-1]
    out["needed_km3"] = {nm: {str(v): needed(run, **{key: v*f}) for v in vals} for nm, key, f, vals in (("grinding %/km", "alpha", .01, (.2, .5, 1, 2, 3, 5)), ("boulder m", "D", 1, (.5, 1, 2)), ("drain yr", "tau", YR, (.2, .5, 1, 2, 5, 15, 30)), ("fall m", "face", 1, (9, 54, 288, 500)), ("coarse share", "coarse", 1, (.25, .36, .6)), ("plucking M", "M", 1, (.1, .3, 1)))}
    # the rock above the valley floor (1,306 km3), never charged before: whole canyon in one pass from the rim
    r = T["rim"]; Vt = V+h.split(T, z)[1]; At = A*Vt/V; out["whole_canyon_from_rim"] = dict(rock_km3=round(Vt/1e9), **{f"needed_{n}yr": needed(lambda p: carve(T, At, np.maximum(r, z), Sb, tab, p), tau=n*YR) for n in (1, 5)})
    # leftover rapids: boulders standing in the canyon when the head arrives, and boulders pushed past the cliffs
    p = one(); y = np.linspace(0, 12, 240)
    out["boulders_past_cliffs_km3"] = {f"{k} km below": round(float(np.trapezoid(A*np.exp(-.02*((L-T["x"])/1000+k)), T["x"])*.36/1e9), 1) for k in (0, 50, 100, 200)}
    S0 = float(tab(np.array([400.]), np.array([.02]), np.array([834.]), np.array([1.]))[1][0]); out["burst"] = dict(rapids_slope=round(S0, 4), **{f"Qin {q:.0g}": burst(T, 1710., 54., S0, q) for q in (1e2, 1e5, 1e6)})
    out["burst"]["fall 9 m"] = burst(T, 1710., 9., S0, 1e5); out["burst"]["old: whole drop at the retreat rate"] = burst(T, 1710., 9999., S0, 1e5)
    lv = lava(T); out["lava_fill_years"] = lv; out["lava_total_years"] = round(sum(v[1] for v in lv.values()), 1)
    out["ensemble"] = []
    for seed in (11, 1, 2, 3):
        p = w.sample(2000, seed); rng = np.random.default_rng(seed+100); p["face"] = 9+(rng.permutation(2000)+rng.random(2000))/2000*45; t, X, _ = run(p); ok = np.isfinite(t); v = p["VF"]/1e9
        out["ensemble"].append(dict(seed=seed, success=round(float(ok.mean()), 3), by_water={f"{lo:,}-{hi:,}": round(float(ok[(v >= lo) & (v < hi)].mean()), 3) for lo, hi in ((10000, 40000), (40000, 100000), (100000, 300000), (300000, 1000000))}, min_water=round(float(v[ok].min())), median_years=round(float(np.median(t[ok])/YR), 1)))
        if seed == 11: np.savez("data/dem/one_drop_ensemble.npz", VF=v, ok=ok)
    print(json.dumps(out, indent=1)); json.dump(out, open("data/dem/one_drop.json", "w"), indent=1)
