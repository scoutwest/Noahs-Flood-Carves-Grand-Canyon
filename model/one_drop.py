"""Phase 2, one-drop ledger (spec Section 8).  about 1 min, 6 processes: python -m model.one_drop

Same physics as model/water_ledger.py, with one accounting fix. The drop from the valley floor to the river is spent ONCE:
    total drop = free waterfall + boulder rapids above the river's own grade.
water_ledger.py gave the rapids a free 300-850 m, separately called the fall 1 km high, and gave the river another free slope.
Here the fall is an input held to heights seen in real gorges; the rapids get the rest; the river keeps today's measured profile.
  rapids   boulders shrink as they roll (flux exp(-a x), diameter exp(-a x/3)); the slope at each point is what carries that flux
  capacity the flux at the top whose rapids use exactly the drop available
  steps    rock under the rapids breaks at small falls (model/joints.py). They retreat at the plucking rate Rp while the whole profile moves at R,
           so they hold the share R/Rp of the drop, and only the rest carries boulders
Also: bed-lowering rate against Canyon Lake Gorge, clearing of leftover boulders, lake burst on the rapids, lava-dam lake filling."""
import json, numpy as np
import rasterio
from scipy import ndimage as ndi
import model.water_ledger as w, model.phase2_headcut as h
G, YR, MI = 9.81, h.YR, h.MI
LQ, LA, LH, LD = np.linspace(np.log(3), np.log(6000), 15), np.linspace(np.log(.002), np.log(.05), 9), np.linspace(np.log(60), np.log(1700), 9), np.linspace(np.log(.3), np.log(2), 6)

def ramp(q, al, H, D, Sb, n=100, it=6, bis=24, split=0.):
    """Boulder flux (m2/s) and slope at the head of rapids that spend drop H (m) above river grade Sb. split: extra fining per m by breakage at falls (model/breakage.py), no mass lost."""
    q, al, H, D = (np.asarray(v, float)[..., None] for v in (q, al, H, D)); y = np.linspace(0, 12, n); dx = (y[1]-y[0])*1000/al
    d = D*np.exp(-y*(1/3+split/al)); hs = (q*d**(1/6)/(8.1*np.sqrt(G)))**.6                          # depth = hs S^-0.3
    def slope(qb):
        S = np.full(np.broadcast(q, y).shape, .01); e = (qb*np.exp(-y)/(5.7*np.sqrt(1.65*G*d**3)))**(2/3)
        for _ in range(it): S = ((e+.15*S**.25)*1.65*d/hs)**(1/.7)
        return S
    lo, hi = np.full(q.shape, -14.), np.full(q.shape, 4.)
    for _ in range(bis):
        m = (lo+hi)/2; S = slope(np.exp(m)); s_ = np.clip(S-Sb, 0, None); use = (s_.sum(-1, keepdims=True)-(s_[..., :1]+s_[..., -1:])/2)*dx; big = (use > H) | (S[..., :1] > .08); hi = np.where(big, m, hi); lo = np.where(big, lo, m)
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

def carve(T, A, top, Sb, tab, p, tmax=100*YR, frac=1., steps=True, nb=9):
    n = len(p["M"]); X = np.full(n, T["x"][-1]); t = np.zeros(n); live = np.ones(n, bool); hist = [(0., X[0], 0., 0., 0.)]; dx = T["x"][1]-T["x"][0]
    while live.any():
        Q = p["Qin"]+p["VF"]/p["tau"]*np.exp(-t/p["tau"]); W = p["a"]*np.sqrt(Q); q = Q/W; H = np.maximum(np.interp(X, T["x"], top-T["bed"])-p["face"], 60)
        Rp = h.rate(Q, p["a"], p["M"], p["Pc"]); cs = w.sand(q, Sb, p["d"])/p["sandy"]; k = Q/np.interp(X, T["x"], A)
        def cap(f): Hc = H*(1-f); qb, S = tab(q, p["alpha"], Hc, p["D"]); return np.minimum(qb*np.minimum(Hc/60, 1)/q/p["coarse"], cs), S
        if steps:
            lo, hi = np.zeros(n), np.ones(n)
            for _ in range(nb): m = (lo+hi)/2; g = cap(m)[0]*k > m*Rp; lo = np.where(g, m, lo); hi = np.where(g, hi, m)
            f = (lo+hi)/2; R = f*Rp; S = cap(f)[1]/(1-f); c = R/k
        else: c, S = cap(0.); R = np.minimum(Rp, c*k); f = np.zeros(n)
        dt = np.minimum(np.where(R > 0, dx*frac/np.maximum(R, 1e-30), np.inf), .02*np.maximum(p["tau"], t)*frac)*live
        X = X-R*dt; t = t+dt; live &= (X > 0) & (t < tmax); hist.append((t[0], max(X[0], 0), R[0]*S[0]*86400, c[0], f[0]))
    return np.where(X <= 0, t, np.inf), np.maximum(X, 0), np.array(hist)

BASE = dict(M=1., a=3., Pc=930., VF=3e14, tau=5*YR, Qin=100., alpha=.02, face=54., D=.65, d=3e-4, coarse=.36, sandy=.40)
def one(**k): return {a: np.array([float(v)]) for a, v in {**BASE, **k}.items()}
def needed(run, **k):
    v = np.logspace(4, 7, 121); p = {a: np.repeat(b, 121) for a, b in one(**k).items()}; p["VF"] = v*1e9; ok = np.isfinite(run(p)[0]); return float(f"{v[ok][0]:.2g}") if ok.any() else None

def burst(T, sill, face, S, Qin, a=3., cap=None):
    """Lake drains over a sill that drops by the free fall at the retreat rate, then only as fast as the rapids slope passes (R S)."""
    v = float(np.interp(sill, T["stage"], T["vol"])); zs, t, H = sill, 0., []
    while t < 10*YR and v > .01*np.interp(sill, T["stage"], T["vol"]):
        zl = float(np.interp(v, T["vol"], T["stage"])); hd = max(zl-zs, 0); W = max(a*np.sqrt(Qin), h.WD_CLG*(sill-zs)); Q = h.CW*W*hd**1.5
        R = float(h.rate(np.array([max(Q, Qin)]), a, 1., BASE["Pc"])[0]); R = R if cap is None else min(R, cap); r = R if sill-zs < face else R*S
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

CASES = (("example: 300,000 km3, 5 yr", {}), ("600,000 km3, 5 yr", dict(VF=6e14)), ("400,000 km3, 5 yr", dict(VF=4e14)), ("300,000 km3, 1 yr", dict(tau=YR)), ("600,000 km3, 1 yr", dict(VF=6e14, tau=YR)), ("200,000 km3, 5 yr", dict(VF=2e14)), ("40,000 km3", dict(VF=4e13)), ("lake alone", dict(VF=0)), ("fall 288 m", dict(face=288.)),
    ("boulders 1 m", dict(D=1.)), ("boulders 1 m, 400,000 km3", dict(D=1., VF=4e14)), ("threshold 1,720", dict(Pc=1720.)), ("plucking 0.3", dict(M=.3)), ("plucking 0.1", dict(M=.1)))
SWEEP = (("grinding %/km", "alpha", .01, (.2, .5, 1, 2, 3, 5)), ("boulder m", "D", 1, (.3, .5, .65, 1, 2)), ("drain yr", "tau", YR, (.2, .5, 1, 2, 5, 15, 30)), ("fall m", "face", 1, (54, 288, 500)), ("coarse share", "coarse", 1, (.25, .36, .6)), ("plucking M", "M", 1, (.1, .3, 1)), ("threshold", "Pc", 1, (270, 930, 1720)))
def setup():
    global T, z, A, V, L, Sb, tab
    T, z, A, V = w.terrain(1710.); L = T["x"][-1]; Sb = float((T["bed"][0]-T["bed"][-1])/L); tab = Table(Sb)
def run(p, **k): return carve(T, A, z, Sb, tab, p, **k)
def need(k): return needed(run, **k)
def need_rim(n): r = np.maximum(T["rim"], z); return needed(lambda p: carve(T, A*(1+h.split(T, z)[1]/V), r, Sb, tab, p), tau=n*YR)
def ens(seed, n=2000):
    p = w.sample(n, seed); rng = np.random.default_rng(seed+100); u = lambda: (rng.permutation(n)+rng.random(n))/n
    p["face"] = 9+u()*45; p["Pc"] = 270*(1720/270)**u(); p["D"] = .3*(2/.3)**u(); t, X, _ = run(p, nb=7); ok = np.isfinite(t); v = p["VF"]/1e9
    if seed == 11: np.savez("data/dem/one_drop_ensemble.npz", VF=v, ok=ok)
    return dict(seed=seed, success=round(float(ok.mean()), 3), by_water={f"{lo:,}-{hi:,}": round(float(ok[(v >= lo) & (v < hi)].mean()), 3) for lo, hi in ((10000, 40000), (40000, 100000), (100000, 300000), (300000, 1000000))}, min_water=round(float(v[ok].min())), median_years=round(float(np.median(t[ok])/YR), 1))

if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor
    pool = ProcessPoolExecutor(6, initializer=setup); en = [pool.submit(ens, s) for s in (11, 1, 2, 3)]; nd = {(nm, v): pool.submit(need, {key: v*f}) for nm, key, f, vals in SWEEP for v in vals}; rimjob = {n: pool.submit(need_rim, n) for n in (1, 5)}
    setup(); out = dict(river_slope=round(Sb, 5)); dr = z-T["bed"]; out["drop_m_min_mean_max"] = [round(float(f(dr))) for f in (np.min, np.mean, np.max)]
    out["runs"] = {}
    for nm, k in CASES:
        p = one(**k); t, X, H = run(p); left = float(p["VF"][0]*np.exp(-min(t[0], 1e12)/p["tau"][0])/1e9)
        out["runs"][nm] = dict(years=None if np.isinf(t[0]) else round(float(t[0]/YR), 2), miles=round(float((L-X[0])/MI), 1), peak_flow=float(f"{p['VF'][0]/p['tau'][0]+100:.3g}"), bed_lowering_m_day=[round(float(np.quantile(H[1:, 2], q)), 2) for q in (.1, .5, .9)], share_of_drop_in_steps=[round(float(np.quantile(H[1:, 4], q)), 2) for q in (.1, .5, .9)], rock_to_water=round(float(np.median(H[1:, 3])), 4), flood_water_left_km3=round(left))
    out["one_change_at_a_time"] = {nm: [None if np.isinf(v) else round(float(v), 2) for v in [run(one(**k), steps=st)[0][0]/YR]][0] for nm, k, st in (("last version (1 m, no steps, 22.4)", dict(D=1., Pc=22.4), False), ("+ measured threshold", dict(D=1.), False), ("+ steps charged", dict(D=1.), True), ("+ 0.65 m blocks", {}, True))}
    t, X, H = run(one()); te = float(t[0]/YR); np.savez("data/dem/one_drop_example.npz", hist=H, x=T["x"], bed=T["bed"], z0=z, rim=T["rim"]); D = (1, 7, 30, 90, 180, *(365.25*np.arange(1, 13)))
    out["example_miles"] = {str(d): round(float((L-np.interp(d*86400, H[:, 0], H[:, 1]))/MI), 1) for d in D}
    for y in (0, te/2, te): q = np.sqrt((3e14/(5*YR))*np.exp(-y/5))/3; f = float(np.interp(y*YR, H[1:, 0], H[1:, 4])); sl = float(tab(np.array([q]), np.array([.02]), np.array([990.*(1-f)]), np.array([.65]))[1][0]); st = sl/(1-f); out.setdefault("example_rapids", {})[f"year {y:.1f}"] = dict(slope=round(st, 4), power_average_slope=round(9.81*q*st), power_on_step=round(9.81*q), step_share=round(f, 2), critical_depth_m=round(float((q*q/G)**(1/3)), 1), km_between_54m_steps=round(54/(f*st)/1000, 1), depth_m=round(float(w.depth(q, sl, .65)), 1))
    out["step_check"] = [round(float(run(one(), frac=f, nb=b)[0][0]/YR), 3) for f, b in ((1, 9), (.5, 9), (.25, 12))]
    qq = np.array([300., 700., 1500.]); g = (.02*np.ones(3), 900*np.ones(3), .65*np.ones(3)); a_, b_ = ramp(qq, *g, Sb, 400, 20, 40)[0], tab(qq, *g)[0]; out["table_error"] = [round(float(v), 3) for v in b_/a_-1]
    out["needed_km3"] = {nm: {str(v): nd[nm, v].result() for v in vals} for nm, _, _, vals in SWEEP}
    out["whole_canyon_from_rim"] = dict(rock_km3=round((V+h.split(T, z)[1])/1e9), **{f"needed_{n}yr": j.result() for n, j in rimjob.items()})
    out["boulders_past_cliffs_km3"] = {f"{k} km below": round(float(np.trapezoid(A*np.exp(-.02*((L-T["x"])/1000+k)), T["x"])*.36/1e9), 1) for k in (0, 50, 100, 200)}
    Qa = float(3e14/(5*YR)*np.exp(-te/5)); S0 = float(tab(np.sqrt(np.array([Qa]))/3, np.array([.02]), np.array([834.]), np.array([.65]))[1][0]); out["burst"] = dict(rapids_slope=round(S0, 4), **{f"Qin {q:.2g}": burst(T, 1710., 54., S0, q) for q in (1e5, Qa, 1e6)})
    lv = lava(T); out["lava_fill_years"] = lv; out["lava_total_years"] = round(sum(v[1] for v in lv.values()), 1); out["ensemble"] = [e.result() for e in en]
    print(json.dumps(out, indent=1)); json.dump(out, open("data/dem/one_drop.json", "w"), indent=1)
