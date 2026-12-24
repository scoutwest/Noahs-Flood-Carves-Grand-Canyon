"""Do the side canyons remember a river at about 1,700 m?  (main document, Section 8.14)  about 1 min: python -m model.side_canyons
Rule fixed before running.  SUPPORTED if (a) at least half the side canyons have an upper reach aimed at 1,600-1,800 m where it would meet the river, (b) that band beats every other 200 m band from 1,000 to 2,300 m,
and (c) the steps below those reaches keep to a level better than they keep to a rock layer.  Anything less: NO EVIDENCE. It cannot rule the valley out: a short-lived valley may never have shaped its side canyons.
Method: USGS 30 m land, thinned to 90 m keeping the lowest cell of each 3 x 3. Hollows filled, flow to the steepest neighbour, drainage added up. Each side canyon's trunk is plotted as height against chi (Perron & Royden 2013: distance
weighted by drainage area; an evenly graded reach is a straight line). Five straight pieces are fitted
(3 and 4 as checks); each piece above the lowest one is run on down to the river: that is the level it is aimed at. The fit is first tried on the same canyons with a 1,700 m reach planted in them: it must find most of those.
Covers the crossing of the Kaibab, river miles 61-113 or so (the fine grid's edges), where the land beside the river stands above 1,700 m."""
import heapq, json, sys, numpy as np, rasterio
import model.canyon_layers as cl
AMIN, HEAD = 8., 1.                                               # km2: smallest side canyon used; where its trunk is taken to begin
def land():
    r = rasterio.open("data/dem/dem_1as_merged.tif"); s = r.res[0]; Z = r.read(1).astype(float); n, m = Z.shape[0]//3*3, Z.shape[1]//3*3; Z = Z[:n, :m].reshape(n//3, 3, m//3, 3).min((1, 3)); return Z, 3*s, r.bounds
def route(Z, s, b):
    """River cells: the measured river path, lowered so everything beside it drains in."""
    d = np.load("data/dem/phase2_profile_modern.npz"); k = np.linspace(0, len(d["mile"])-1, 60000); ix = np.arange(len(d["mile"])); la, lo, mi, z = (np.interp(k, ix, d[q]) for q in ("lat", "lon", "mile", "z_bed_predam"))
    i, j = ((b.top-la)/s).astype(int), ((lo-b.left)/s).astype(int); g = (i >= 0) & (i < Z.shape[0]) & (j >= 0) & (j < Z.shape[1]); R = {}
    for a, c, m, h in zip(i[g], j[g], mi[g], z[g]): R.setdefault((a, c), (m, h))
    return R
def drain(Z, R, s):
    """Priority flood from the river and the map edge; returns each cell's downstream cell, order and drainage area (km2)."""
    n, m = Z.shape; N = n*m; z = Z.ravel().tolist(); to = [-1]*N; seen = bytearray(N); H = []; order = []; edge = bytearray(N)
    for (a, c), (_, h) in R.items(): k = a*m+c; z[k] = min(z[k], h); seen[k] = 1; heapq.heappush(H, (z[k], k))
    for k in list(range(m))+list(range(N-m, N))+list(range(0, N, m))+list(range(m-1, N, m)):
        if not seen[k]: seen[k] = 1; edge[k] = 1; heapq.heappush(H, (z[k], k))
    while H:
        h, k = heapq.heappop(H); order.append(k); a, c = divmod(k, m)
        for q in (k-m-1, k-m, k-m+1, k-1, k+1, k+m-1, k+m, k+m+1):
            if 0 <= q < N and not seen[q] and abs(q % m-c) <= 1: seen[q] = 1; to[q] = k; f = z[q] if z[q] > h else h+1e-4; z[q] = f; heapq.heappush(H, (f, q))
    A = [0.]*N; dy = s*111.32
    for k in reversed(order): A[k] += dy*dy*np.cos(np.radians(36.)); A[to[k]] += A[k] if to[k] >= 0 else 0.
    return np.array(z), np.array(to), np.array(A), edge
def trunks(Z, R, s, b):
    z, to, A, edge = drain(Z, R, s); m = Z.shape[1]; up = {}
    for k in np.flatnonzero((A >= HEAD) & (to >= 0)): up.setdefault(int(to[k]), []).append(int(k))
    out = []
    for (a, c), (mi, h) in R.items():
        for k in up.get(a*m+c, []):
            if A[k] < AMIN or (k//m, k % m) in R: continue
            t = [k]
            while up.get(t[-1]): t.append(max(up[t[-1]], key=lambda q: A[q]))
            t = np.array(t); y, x = t//m, t % m; dl = np.hypot(np.diff(y)*s*111320, np.diff(x)*s*111320*np.cos(np.radians(36.))); out.append(dict(mile=mi, river=h, area=float(A[k]), lat=float(b.top-(y[0]+.5)*s), lon=float(b.left+(x[0]+.5)*s), z=z[t], A=A[t], d=np.r_[0, np.cumsum(dl)], y=y, x=x))
    return out
def chi(t, th): f = t["A"]**-th; return np.r_[0, np.cumsum((f[1:]+f[:-1])/2*np.diff(t["d"]))]/1000
def pieces(x, z, k=5):
    """Best k straight pieces (exact least squares by dynamic programming on 120 points), each at least 6 points long."""
    n = 120; g = np.linspace(0, x[-1], n); y = np.interp(g, x, z); S = np.array([np.r_[0, np.cumsum(v)] for v in (np.ones(n), g, y, g*g, g*y, y*y)]); a, b = np.meshgrid(np.arange(n+1), np.arange(n+1), indexing="ij"); D = S[:, b]-S[:, a]
    with np.errstate(all="ignore"): v = D[3]-D[1]**2/D[0]; m = (D[4]-D[1]*D[2]/D[0])/v; e = np.where(b-a >= 6, D[5]-D[2]**2/D[0]-m*(D[4]-D[1]*D[2]/D[0]), np.inf); c = (D[2]-m*D[1])/D[0]
    e = np.where(np.isnan(e), np.inf, e); F = e[0].copy(); back = []
    for _ in range(k-1): M = F[:, None]+e; back.append(M.argmin(0)); F = M.min(0)
    cut = [n]
    for q in reversed(back): cut.append(int(q[cut[-1]]))
    cut = [0]+cut[::-1]; return [(g[u], g[w-1], y[u], y[w-1], m[u, w], c[u, w]) for u, w in zip(cut[:-1], cut[1:])]
def plant(T, level=1700., th=.45, seed=0):
    """Control: the same canyons with everything above a step replaced by an evenly graded reach aimed at 'level', 100-250 m of relief, keeping the real profile's own roughness; None where the canyon is too small to hold it."""
    r = np.random.default_rng(seed); out = []
    for t in T:
        x = chi(t, th); foot = r.uniform(level+20, level+150); i = np.argmax(t["z"] > foot)
        if t["z"][-1] < foot or i < 5 or len(x)-i < 6 or x[-1]-x[i] < .1*x[-1]: continue
        ks = (foot-level)/x[i]; g = foot+ks*(x[i:]-x[i]); rough = t["z"][i:]-np.interp(x[i:], *(np.linspace(x[i], x[-1], 8), np.interp(np.linspace(x[i], x[-1], 8), x, t["z"]))); out.append({**t, "z": np.r_[t["z"][:i], g+.5*rough]})
    return out
def test(T, th, LY, k=5, relief=30):
    st, B = LY; res = []
    for t in T:
        x = chi(t, th); p = pieces(x, t["z"], k); aims = [(q[5], q[2], q[3]) for q in p[1:]]                           # (level aimed at, foot, head) of each upper reach
        aims = [a for a in aims if a[2]-a[1] >= relief]; lay = B[np.abs(st-t["mile"]).argmin()]; res.append(dict(mile=round(t["mile"]+61.5, 1), area_km2=round(t["area"]), river=round(t["river"]), head=round(float(t["z"][-1])), aims=[round(float(a[0])) for a in aims], foot=[round(float(a[1])) for a in aims], layers=lay))
    return res
def verdict(res):
    band = lambda lo: sum(any(lo <= a < lo+200 for a in r["aims"]) for r in res)/len(res); W = {lo: round(band(lo), 2) for lo in range(1000, 2101, 50)}
    hit = [(f, r["layers"]) for r in res for a, f in zip(r["aims"], r["foot"]) if 1600 <= a < 1800]; o = dict(canyons=len(res), share_by_200m_band=W, share_1600_1800=W[1600], best_band=max(W, key=W.get))
    if len(hit) > 2:
        f = np.array([h[0] for h in hit], float); L = np.array([h[1] for h in hit]); o["step_spread_level_m"] = round(float(f.std())); sp = []
        for k in range(8): q = np.abs(L[:, k]) < 5000; sp.append((float((f-L[:, k])[q].std()), cl.GROUPS[k]) if q.sum() >= .8*len(f) else (1e9, "")); 
        o["step_spread_best_layer_m"] = [round(min(sp)[0]), "base of "+min(sp)[1]] if min(sp)[0] < 1e8 else None
    o["supported"] = bool(W[1600] >= .5 and W[1600] >= max(W.values()) and "step_spread_level_m" in o and (not o.get("step_spread_best_layer_m") or o["step_spread_level_m"] < o["step_spread_best_layer_m"][0])); return o
if __name__ == "__main__":
    Z, s, b = land(); R = route(Z, s, b); T = trunks(Z, R, s, b); st, B, _, _ = cl.layers()
    T = [t for t in T if t["z"][-1] > 1750 and t["area"] < 2000]           # leaves out canyons too low to record the level, and the Little Colorado (its own valley, and cut off by the map edge)
    out = {"control": {}, "runs": {}}
    for k in (3, 4, 5):
        c = [r for s_ in range(20) for r in test(plant(T, seed=s_), .45, (st, B), k)]; out["control"][f"{k} pieces"] = dict(planted=len(c), found_1600_1800=round(float(np.mean([any(1600 <= a < 1800 for a in r["aims"]) for r in c])), 2)) if c else None
        for th in (.35, .45, .55):
            r = test(T, th, (st, B), k); o = verdict(r); out["runs"][f"{k} pieces, theta {th}"] = o; print(k, th, "supported", o["supported"], "| 1600-1800:", o["share_1600_1800"], "| best band", o["best_band"], max(o["share_by_200m_band"].values()), "| spread", o.get("step_spread_level_m"), o.get("step_spread_best_layer_m"), flush=True)
            if (k, th) == (5, .45): tab = r
    print("control", out["control"]); out["side_canyons"] = [{a: v for a, v in r.items() if a != "layers"} for r in tab]; [print(*r.values()) for r in out["side_canyons"]]
    json.dump(out, open("data/dem/side_canyons.json", "w"), indent=1)
