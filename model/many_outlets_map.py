"""Where does the rim's water go once the main canyon is open up to mile M?  (rules and results: notes/Many outlets test - rules and results.md)   python -m model.many_outlets_map   about 2 min, 7 processes. Needs model/rock_outlet.py's terrain.
Main canyon and side canyons filled (model/rock_outlet.py), then only the river's own line is opened again, from the cliffs up to mile M (miles from the Little Colorado). Water follows the lowest way out from each piece of the rim."""
import heapq, json, sys, numpy as np, model.rock_outlet as G
from concurrent.futures import ProcessPoolExecutor
def job(a):
    how, M, f = a; g = G.Grid(2*f); q = np.load(G.TMP+how+".npz"); Z = G.pool(q["Z"], f, "mean").astype(float); raw = G.pool(np.load(G.TMP+"raw.npz")["Z"], f, "min").astype(float); lab = G.pool(q["lab"].astype("uint8"), f, "max") > 0; H, W = Z.shape
    d = np.load("data/dem/phase2_profile_modern.npz"); mi = d["mile"]; t = np.linspace(mi.min(), 226, 12000); la, lo = np.interp(t, mi, d["lat"]), np.interp(t, mi, d["lon"]); trunk = np.full((H, W), np.nan)
    for x, y, m in zip(la, lo, t): i, j = g.ij(x, y); trunk[i, j] = m
    o = trunk >= M; Z[o] = raw[o]; seen = np.zeros((H, W), bool); rec = np.full((H, W, 2), -1); hp = []
    for i in range(H):
        for j in ((0, W-1) if 0 < i < H-1 else range(W)): seen[i, j] = 1; hp.append((Z[i, j], i, j))
    heapq.heapify(hp)
    while hp:
        z, i, j = heapq.heappop(hp)
        for u in (i-1, i, i+1):
            for v in (j-1, j, j+1):
                if 0 <= u < H and 0 <= v < W and not seen[u, v]: seen[u, v] = 1; rec[u, v] = (i, j); heapq.heappush(hp, (max(z, Z[u, v]), u, v))
    def go(p):
        for _ in range(20000):
            if p[0] < 0: return None
            if o[p]: return float(trunk[p])
            p = tuple(rec[p])
    c, s, h = q["cell"], q["s"], q["h"]; ds = np.diff(s, prepend=0); E = []
    for n in range(0, len(c), 4):
        i, j = c[n]//f
        if i >= H or j >= W: continue
        nb = [(u, v) for u in range(i-2, i+3) for v in range(j-2, j+3) if 0 <= u < H and 0 <= v < W and not lab[u, v]]
        if nb: e = go(min(nb, key=lambda x: Z[x])); E.append((h[n], ds[n:n+4].sum(), -999 if e is None else e, g.lat[i], g.lon[j]))
    E = np.array(E); b = (E[:, 0] >= 2293) & (E[:, 0] < 3000); r = E[:, 2] > -900; k = b & (E[:, 3] > 35.95) & (E[:, 3] < 36.85) & (E[:, 4] < -111.85) & (E[:, 4] > -112.35); w = E[:, 1]
    return f"{how} | open to mile {M}", dict(rim_2293_3000_km=round(w[b].sum()), reaches_canyon_km=round(w[b & r].sum()), share=round(float(w[b & r].sum()/w[b].sum()), 3), kaibab_flank_km=round(w[k].sum()), kaibab_flank_reaches_km=round(w[k & r].sum()), flank_enters_at_mile=[round(float(v)) for v in np.percentile(E[k & r, 2], [0, 50, 100])] if (k & r).any() else None, flank_floor_m=[round(float(v)) for v in (E[k, 0].min(), E[k, 0].max())], telegraph_flat_enters_at_mile=go(g.ij(37.067, -112.155)))
def kanab():
    """Kanab Creek's canyon: where the land is 100 m or more below the filled surface, within 12 km of the creek's line, more than 3 km from the river."""
    from scipy import ndimage as ndi
    g = G.Grid(2); a, b = g.ij(37.0, -112.95), g.ij(36.35, -112.3); s = (slice(a[0], b[0]), slice(a[1], b[1])); raw = np.load(G.TMP+"raw.npz")["Z"][s]; k = float(g.k[g.ij(36.6, -112.6)[0]]); L = [(36.395, -112.632), (36.44, -112.64), (36.52, -112.64), (36.61, -112.62), (36.69, -112.62), (36.78, -112.64), (36.85, -112.62)]; t = np.linspace(0, len(L)-1, 3000); m = np.ones(raw.shape, bool)
    for y, x in zip(np.interp(t, range(len(L)), [v[0] for v in L]), np.interp(t, range(len(L)), [v[1] for v in L])): i, j = g.ij(y, x); m[i-a[0], j-a[1]] = False
    d = np.load("data/dem/phase2_profile_modern.npz"); r = np.ones(raw.shape, bool); u = np.linspace(40, 140, 9000)
    for y, x in zip(np.interp(u, d["mile"], d["lat"]), np.interp(u, d["mile"], d["lon"])):
        i, j = g.ij(y, x); i -= a[0]; j -= a[1]
        if 0 <= i < raw.shape[0] and 0 <= j < raw.shape[1]: r[i, j] = False
    near = (ndi.distance_transform_edt(m)*k < 12) & (ndi.distance_transform_edt(r)*k > 3); out = {}
    for how in ("close10", "linear"):
        dep = np.where(near, np.load(G.TMP+how+".npz")["Z"][s]-raw, 0); lt = g.lat[a[0]:b[0]]; q = dep > 100; rows = q.sum(1)*k; o = (lt > 36.42) & (lt < 36.8) & (rows > 0)
        out[how] = dict(rock_km3=round(float(dep[q].sum()*k*k/1000), 1), width_km_10_50_90=[round(float(v), 1) for v in np.percentile(rows[o], [10, 50, 90])] if o.any() else None, north_end_lat=round(float(lt[(rows > 0)].max()), 2) if q.any() else None, length_km=round(float((lt[rows > 0].max()-36.39)*111.2), 0) if q.any() else None, deepest_m=round(float(dep.max())))
    return out
if __name__ == "__main__":
    J = [(h, M, 8) for h in ("close10", "linear") for M in (999, 150, 110, 82, 40, 0)]
    with ProcessPoolExecutor(6) as e: k = e.submit(kanab); R = dict(e.map(job, J)); K = k.result()
    json.dump(dict(rim=R, kanab=K), open("data/dem/many_outlets_map.json", "w"), indent=1); [print(a, b) for a, b in R.items()]; print(K)
