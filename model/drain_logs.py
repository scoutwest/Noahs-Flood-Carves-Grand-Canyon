"""Leftover Flood water on the plateau: how much leaves by our valley, how fast, and how much would logs have to slow it?  ~1 min: python -m model.drain_logs

Today's land (USGS 12-arc-second data, canyons filled in) with a valley 5 km wide, floor 1,710 m, at the Little Colorado confluence.
 1. the basin that drains to that valley, and the height of every pass on its rim;
 2. water standing at a start level drains over ALL passes lower than itself (critical flow, 1.7 h^1.5 per metre; the valley also limited by friction).
    Outside water is taken as already gone, and the basin as a level pool: both make it drain at its fastest.
 3. k = slowing by logs, either at every exit or at our valley only."""
import heapq, json, numpy as np, rasterio
from scipy import ndimage as ndi
YR, FL = 365.25*86400, 1710.

def basin(f=3, R=3.):
    r = rasterio.open("data/dem/dem_12as_upper_basin.tif"); Z = r.read(1).astype(float); Z = np.where(Z < -100, np.nanmedian(Z), Z); s = r.res[0]; n = [2*int(round(R*1000/(s*m)))+1 for m in (111320., 89600.)]
    Z = ndi.minimum_filter(ndi.maximum_filter(Z, size=n), size=n); a, b = (v//f*f for v in Z.shape); Z = Z[:a, :b].reshape(a//f, f, b//f, f).mean((1, 3)); s *= f; T, L = r.bounds.top, r.bounds.left
    lab = np.zeros(Z.shape, np.int8); hp = []; H, W = Z.shape
    for i in range(H):
        for j in ((0, W-1) if 0 < i < H-1 else range(W)): lab[i, j] = 1; hp.append((Z[i, j], i, j))
    comp, _ = ndi.label(Z <= FL, np.ones((3, 3))); ids = {comp[int((T-a)/s), int((b-L)/s)] for a, b in ((35.8783, -111.4126), (36.95, -111.45))}-{0}      # Hopi Lake bowl, and the lowland by Lees Ferry
    for i, j in zip(*np.nonzero(np.isin(comp, list(ids)))):
        assert 0 < i < H-1 and 0 < j < W-1, "lowland reaches the edge of the map"; lab[i, j] = 2; hp.append((FL, i, j))
    heapq.heapify(hp)
    while hp:
        z, i, j = heapq.heappop(hp)
        for a in (-1, 0, 1):
            for b in (-1, 0, 1):
                u, v = i+a, j+b
                if 0 <= u < H and 0 <= v < W and not lab[u, v]: lab[u, v] = lab[i, j]; heapq.heappush(hp, (max(z, Z[u, v]), u, v))
    lat = T-(np.arange(H)+.5)*s; dy = s*111320; dx = dy*np.cos(np.radians(lat)); m = lab == 2; P = []
    for ax, w in ((0, dx), (1, np.full(H, dy))):
        A, B = (m[:-1], m[1:]) if ax == 0 else (m[:, :-1], m[:, 1:]); hgt = np.maximum(Z[:-1], Z[1:]) if ax == 0 else np.maximum(Z[:, :-1], Z[:, 1:]); I, J = np.nonzero(A != B); P += [(hgt[i, j], w[i], lat[i], L+(j+.5)*s) for i, j in zip(I, J)]
    return Z[m], np.broadcast_to((dx*dy)[:, None], Z.shape)[m], np.array(P)

def weir(h): return 1.7*np.maximum(h, 0)**1.5
def valley(h, W=5000., S=6e-4, n=.04): h = np.maximum(h, 0); return W*np.minimum(weir(h), h**(5/3)*np.sqrt(S)/n)
def drain(B, L0, kv=1., ko=1., W=5000.):
    z, ar, P = B; g = np.arange(FL, max(4400, L0+10), 5.); o = np.argsort(z); zc, ac, az = z[o], np.cumsum(ar[o]), np.cumsum((ar*z)[o]); i = np.searchsorted(zc, g); i0 = np.maximum(i-1, 0); V = np.where(i > 0, g*ac[i0]-az[i0], 0); V -= V[0]
    Qv = valley(g-FL, W)/kv; Qo = np.array([(weir(v-P[:, 0])*P[:, 1]).sum() for v in g])/ko; k = (g[1:] <= L0) & (g[1:] > FL+10); dV = np.diff(V)[k]; q, u = ((Qv[1:]+Qv[:-1])/2)[k], ((Qo[1:]+Qo[:-1])/2)[k]
    dt = dV/(q+u); out = (q*dt)[::-1]; t = np.cumsum(dt[::-1]); c = np.cumsum(out); T = c[-1]
    return dict(water_km3=round(dV.sum()/1e9), by_valley_km3=round(T/1e9), share=round(T/dV.sum(), 3), yr_to_63pct=float(f"{np.interp(.632*T, c, t)/YR:.2g}"), yr_to_90pct=float(f"{np.interp(.9*T, c, t)/YR:.2g}"))

if __name__ == "__main__":
    B = basin(); z, ar, P = B; out = dict(basin_km2=round(ar.sum()/1e6), exits={})
    for v in (1720, 1750, 1800, 1900, 2000, 2200, 2500, 3000):
        q = P[:, 0] < v; out["exits"][v] = dict(km_of_rim_below=round(P[q, 1].sum()/1e3), water_km3=drain(B, v)["water_km3"] if v > 1730 else 0)
    o = P[np.argsort(P[:, 0])]; seen = []
    for h, w, a, b in o:
        if all(np.hypot(a-c, (b-d)*.8) > .3 for _, c, d in seen): seen.append((round(h), round(a, 2), round(b, 2)))
        if len(seen) == 8: break
    out["lowest_other_passes"] = seen; out["drain"] = {}
    for L0 in (1800, 1900, 2000, 2500, 3000):
        for nm, a in (("no logs", (1, 1)), ("all exits 2x", (2, 2)), ("all exits 10x", (10, 10)), ("other exits sealed", (1, 1e9)), ("others sealed, valley 2x", (2, 1e9)), ("others sealed, valley 10x", (10, 1e9))): out["drain"][f"{L0} m, {nm}"] = drain(B, L0, *a)
    N = 6e12/1.49e14; tr = N*ar.sum(); out["trees"] = dict(per_hectare=round(N*1e4), basin_billion=round(tr/1e9, 1), wood_km3=round(tr*.18/1e9, 1))
    # rooted tree standing on the bed: 20 m x 0.4 m, drag coefficient 1; holds only while drag < 0.6 x net underwater weight
    out["speed_that_sweeps_a_rooted_tree_m_s"] = {f"{w} t net": round(float(np.sqrt(2*.6*w*9810/(1000*20*.4))), 1) for w in (.5, 2, 10)}; out["valley_speed_m_s"] = {f"{h} m deep": round(float(valley(h)/5000/h), 1) for h in (50, 100, 300, 800)}
    print(json.dumps(out, indent=1)); json.dump(out, open("data/dem/drain_logs.json", "w"), indent=1)
