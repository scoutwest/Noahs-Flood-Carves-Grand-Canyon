"""Does the cut finish Marble Canyon (Little Colorado confluence to Lees Ferry) with the water left over?  ~2 min, 6 processes: python -m model.marble

model/one_drop.py stops when the cut reaches the lake at the confluence. Here the same physics (one_drop.carve, nothing retuned) carries on upstream, starting on
the arrival day with only the Flood water still to come, times the share of the plateau's drainage that passes Lees Ferry. Rock volume from 1-arc-second elevation data."""
import json, heapq, numpy as np, rasterio
from scipy import ndimage as ndi
from scipy.spatial import cKDTree
import model.one_drop as o, model.water_ledger as w
YR, MI = o.YR, o.MI
SHARE = 279./(279+70)                  # drainage area above Lees Ferry against Little Colorado, thousand km2 (rounded, from memory, to verify)
MLA, MLO = 111320., 111320*np.cos(np.radians(36.5))

FILL = ((16, 1.), (64, 2.), (88, 3.), (999, 8.))      # km above which the fill radius (km) applies, measured from Lees Ferry: the canyon widens downstream
def reach(scale=1., wide=6.):
    """River path, bed, pre-canyon surface and missing rock per metre, confluence (x = 0) to Lees Ferry. The surface is a closing whose radius grows with the canyon.
    Check: rim beside Navajo Bridge (mile 4) is about 1,090 m. A single 8 km radius gave 1,650-1,800 m there, because it bridges to the Vermilion Cliffs."""
    r = rasterio.open("data/dem/dem_1as_merged_ns.tif"); s = r.res[0]; i0, i1 = int((r.bounds.top-36.95)/s), int((r.bounds.top-36.1)/s); Z = r.read(1)[i0:i1, 1200:].astype(float); f = 3
    Z = Z[:Z.shape[0]//f*f, :Z.shape[1]//f*f]; lo_ = Z.reshape(Z.shape[0]//f, f, -1, f); zmin, z = lo_.min((1, 3)), lo_.mean((1, 3)); s *= f; T, L = r.bounds.top-i0*s/f, r.bounds.left+1200*s/f
    rc = lambda a, b: (int((T-a)/s), int((b-L)/s)); snap = lambda c: min(((i, j) for i in range(c[0]-8, c[0]+9) for j in range(c[1]-8, c[1]+9)), key=lambda c: zmin[c]); A, B = snap(rc(36.1408, -111.8158)), snap(rc(36.8655, -111.587))
    C = 1+np.clip(zmin-zmin[A], 0, None)**2/10; D = {A: 0.}; P = {}; hp = [(0., A)]
    while hp:
        d, c = heapq.heappop(hp)
        if c == B: break
        if d > D[c]: continue
        for a in (-1, 0, 1):
            for b in (-1, 0, 1):
                n = (c[0]+a, c[1]+b)
                if (a or b) and 0 <= n[0] < C.shape[0] and 0 <= n[1] < C.shape[1]:
                    e = d+C[n]*np.hypot(a*MLA, b*MLO)/MLA
                    if e < D.get(n, 1e18): D[n] = e; P[n] = c; heapq.heappush(hp, (e, n))
    p = [B]
    while p[-1] != A: p.append(P[p[-1]])
    p = np.array(p[::-1]); xy = p*np.array([s*MLA, s*MLO]); x = np.r_[0, np.cumsum(np.hypot(*np.diff(xy, axis=0).T))]
    g = np.arange(0, x[-1], 800.); k = [int(np.argmin(abs(x-v))) for v in g]; bed = np.maximum.accumulate(zmin[p[k, 0], p[k, 1]]); up = (x[-1]-g)/1000
    I = np.indices(z.shape); dist, nd = cKDTree(xy[k]).query(np.c_[I[0].ravel()*s*MLA, I[1].ravel()*s*MLO]); m = (dist < wide*1000); cl = z.copy(); lo = 0; nd2 = nd.reshape(z.shape)
    for hi, R in FILL:
        n = [2*int(round(R*scale*1000/(s*m_)))+1 for m_ in (MLA, MLO)]; c = ndi.minimum_filter(ndi.maximum_filter(z, size=n), size=n); q = (up[nd2] >= lo) & (up[nd2] < hi); cl[q] = c[q]; lo = hi
    rim = cl[p[k, 0], p[k, 1]]; cell = s*s*MLA*MLO
    def area(top): v = np.bincount(nd[m], np.clip(np.minimum(cl.ravel()[m], top[nd[m]])-z.ravel()[m], 0, None)*cell, len(g))/800.; ker = np.ones(5)/5; return np.convolve(v, ker, "same")/np.convolve(np.ones(len(v)), ker, "same")
    return dict(x=g, bed=bed, rim=rim, area=area)

def carve(M, top, A, p, tab, Sb, **k): return o.carve(dict(x=M["x"], bed=M["bed"]), np.maximum(A, 1.), top, Sb, tab, p, **k)
def after(p, t, share=SHARE):
    """Water still to come at time t."""
    q = {a: b.copy() for a, b in p.items()}; q["VF"] = p["VF"]*np.exp(-np.minimum(t, 1e11)/p["tau"])*share; return q

def setup():
    """Reach and flux table. carve() cuts from the last node down to x = 0, so the reach is flipped: x is measured from Lees Ferry and the cut starts at the confluence."""
    global M, L, Sm, tab, TOP, AR
    o.setup(); M = reach(); L = M["x"][-1]; Sm = float((M["bed"][-1]-M["bed"][0])/L); tab = o.Table(Sm); TOP = dict(valley=np.minimum(M["rim"], 1710.), rim=M["rim"]); AR = {k: M["area"](v)[::-1] for k, v in TOP.items()}
    TOP = {k: v[::-1] for k, v in TOP.items()}; M = dict(x=L-M["x"][::-1], bed=M["bed"][::-1], rim=M["rim"][::-1])
def method(a): sc, wd = a; m = reach(sc, wd); return f"fill radius x{sc}, within {wd:.0f} km", round(float(m["area"](m["rim"]).sum()*800/1e9), 1)
def go(job):
    name, share, frac, k = job; p = o.one(**k); t0 = o.run(p)[0]; q = after(p, t0, share); r = dict(arrive_yr=None if np.isinf(t0[0]) else round(float(t0[0]/YR), 2), water_left_km3=round(float(q["VF"][0]/1e9)))
    if np.isfinite(t0[0]):
        for kk in TOP:
            t, X, H = carve(M, TOP[kk], AR[kk], q, tab, Sm, frac=frac); fin = np.isfinite(t[0]); Q = q["VF"][0]/q["tau"][0]*np.exp(-t[0]/q["tau"][0])+q["Qin"][0]
            r[kk] = dict(extra_yr=round(float(t[0]/YR), 2) if fin else None, miles=round(float((L-X[0])/MI), 1), flow_at_end=float(f"{Q:.2g}") if fin else None, power_on_fall=round(9.81*float(np.sqrt(Q)/q["a"][0])) if fin else None)
    return name, r
def least(k, n=61):
    """Smallest total Flood volume (km3) that cuts to the lake AND through Marble Canyon from the rim within 100 years."""
    v = np.logspace(5, 6.5, n); p = {a: np.repeat(b, n) for a, b in o.one(**k).items()}; p["VF"] = v*1e9; t = o.run(p)[0]; a = np.isfinite(t)
    if not a.any(): return None, None
    q = {c: b[a] for c, b in after(p, t).items()}; ok = t[a]+carve(M, TOP["rim"], AR["rim"], q, tab, Sm)[0] < 100*YR; return float(f"{v[a][0]:.2g}"), float(f"{v[a][ok][0]:.2g}") if ok.any() else None
def ens(job):
    """The same 2,000 runs per seed as one_drop.ens; optionally with the plucking range widened to Ricobayo's."""
    seed, nm, rg = job; n = 2000; p = w.sample(n, seed); rng = np.random.default_rng(seed+100); u = lambda: (rng.permutation(n)+rng.random(n))/n; p["face"] = 9+u()*45; p["Pc"] = 270*(1720/270)**u(); p["D"] = .3*(2/.3)**u()
    if rg: p["M"] = rg[0]*(rg[1]/rg[0])**(np.log(p["M"]/.1)/np.log(10))
    t, _, _ = o.run(p, nb=7); ok = np.isfinite(t); r = dict(seed=seed, plucking=nm, reach_lake=round(float(ok.mean()), 4)); q = {a: b[ok] for a, b in after(p, t).items()}
    for kk in ("rim",): r["also_marble_"+kk] = round(float(((carve(M, TOP[kk], AR[kk], q, tab, Sm, nb=7)[0]+t[ok]) < 100*YR).sum()/n), 4)
    return r

CASES = [("example", SHARE, 1., {}), ("example, half the step", SHARE, .5, {}), ("example, water share 0.5", .5, 1., {}), ("example, water share 0.2", .2, 1., {}), ("example, no Flood water left", 0., 1., {})]+[(n, SHARE, 1., k) for n, k in (
    ("280,000 km3", dict(VF=2.8e14)), ("400,000 km3", dict(VF=4e14)), ("600,000 km3 over 1 yr", dict(VF=6e14, tau=YR)), ("threshold 1,610, 400,000 km3", dict(Pc=1610., VF=4e14)), ("plucking 0.3, 600,000 km3", dict(M=.3, VF=6e14)), ("grinding 1%, 600,000 km3", dict(alpha=.01, VF=6e14)), ("boulders 1 m, 400,000 km3", dict(D=1., VF=4e14)))]
NEED = [("example", {})]+[(f"drain {t} yr", dict(tau=t*YR)) for t in (1, 2, 15)]+[("grinding 1%/km", dict(alpha=.01)), ("grinding 5%/km", dict(alpha=.05)), ("plucking 0.3", dict(M=.3)), ("plucking 0.06 (Ricobayo season)", dict(M=.06)), ("plucking 3 (Ricobayo floods)", dict(M=3.)), ("boulders 1 m", dict(D=1.))]
if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor
    pool = ProcessPoolExecutor(6, initializer=setup); J = [pool.submit(ens, (s, nm, rg)) for nm, rg in (("0.1-1", None), ("0.015-4 (Ricobayo)", (.015, 4.))) for s in (11, 1, 2, 3)]; R = [pool.submit(go, c) for c in CASES]; F = [pool.submit(method, a) for a in ((.7, 6.), (1.5, 6.), (1., 4.), (1., 9.))]; W = {n: pool.submit(least, k) for n, k in NEED}
    setup(); out = dict(miles=round(L/MI, 1), river_slope=round(Sm, 5), from_lees_ferry_every_8km=dict(rim_m=[round(float(v)) for v in M["rim"][::10]], bed_m=[round(float(v)) for v in M["bed"][::10]]), rock_km3={k: round(float(a.sum()*800/1e9), 1) for k, a in AR.items()})
    out["rock_from_rim_km3_by_method"] = dict(j.result() for j in F); out["runs"] = dict(j.result() for j in R); out["least_total_water_km3_[lake, lake + Marble]"] = {k: j.result() for k, j in W.items()}; out["ensemble"] = [j.result() for j in J]
    print(json.dumps(out, indent=1)); json.dump(out, open("data/dem/marble.json", "w"), indent=1)
