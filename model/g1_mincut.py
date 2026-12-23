"""Gate G1, Steps 2-6: minimum restored-material 'wall' needed so that NO outlet of the basin is lower than level L.

Cost of raising a cell to L = max(0, L - z) metres. The cheapest set of cells that separates the basin (source
region = lake at the lowest outlet level) from the domain edge is a minimum vertex cut, solved as max-flow on a
node-split grid graph (8-connected water flow, so the wall is 4-connected). One cell thick = a vertical wall, so this
is a LOWER BOUND on the volume (a real embankment or cover sheet is wider). 4x block-averaged canyon-filled DEM (~720 m).
"""
import json, sys, numpy as np, scipy.sparse as sp
from scipy import ndimage as ndi
from scipy.sparse.csgraph import maximum_flow
import model.g1_outlets as o   # reuses the DEM, canyon fill and helpers (module-level load)

FB = 2                                # further 2x on top of o.F=2 -> ~720 m
def blk2(a):
    h, w = (a.shape[0]//FB)*FB, (a.shape[1]//FB)*FB
    return a[:h, :w].reshape(h//FB, FB, w//FB, FB).mean(axis=(1, 3))
Z = blk2(o.Zf); H, W = Z.shape
dy, dx = o.dy*FB, o.dx*FB; area_km2 = (dy*o.MLAT/1000)*(dx*o.MLON/1000)
top, left = o.top, o.left
lat = lambda i: top - (i+.5)*dy; lon = lambda j: left + (j+.5)*dx
si, sj = int((top-35.8783)/dy), int((-111.4126-left)/dx)

def mincut(L, source_level=1797.5):
    lab, _ = ndi.label(Z <= source_level, structure=np.ones((3, 3), bool)); S = lab == lab[si, sj]
    T = np.zeros((H, W), bool); T[0, :] = T[-1, :] = T[:, 0] = T[:, -1] = True; T &= ~S
    w = np.clip(np.round(L - Z), 0, None).astype(np.int64)         # metres to raise
    INF = 10**8; w[S | T] = INF
    n = H*W; idx = np.arange(n).reshape(H, W); vin = idx.ravel(); vout = vin + n
    rows, cols, cap = [vin], [vout], [w.ravel()]
    for di, dj in [(-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,0),(1,1)]:
        a = (slice(max(0,-di), H-max(0,di)), slice(max(0,-dj), W-max(0,dj))); b = (slice(max(0,di), H-max(0,-di)), slice(max(0,dj), W-max(0,-dj)))
        rows.append(idx[a].ravel()+n); cols.append(idx[b].ravel()); cap.append(np.full(idx[a].size, INF))
    src, snk = 2*n, 2*n+1
    rows.append(np.full(S.sum(), src)); cols.append(idx[S]); cap.append(np.full(S.sum(), INF))
    rows.append(idx[T]+n); cols.append(np.full(T.sum(), snk)); cap.append(np.full(T.sum(), INF))
    G = sp.csr_matrix((np.concatenate(cap).astype(np.int32), (np.concatenate(rows), np.concatenate(cols))), shape=(2*n+2, 2*n+2))
    fl = maximum_flow(G, src, snk, method="dinic"); val = fl.flow_value
    # recover the cut: cells whose in-node is reachable from the source in the residual graph but out-node is not
    resid = (G - fl.flow); resid.data = resid.data; resid = resid.tocsr(); resid.eliminate_zeros(); resid.data = (resid.data > 0).astype(np.int8)
    resid.eliminate_zeros()
    from scipy.sparse.csgraph import breadth_first_order
    reach = np.zeros(2*n+2, bool); reach[breadth_first_order(resid, src, directed=True, return_predecessors=False)] = True
    cut = (reach[:n] & ~reach[n:2*n]).reshape(H, W)
    return val, cut, w

if __name__ == "__main__":
    out = {}
    for name, L in [("L=2296 (modern crest, no uplift)", 2296.0), ("L=2140 (crest lowered 156 m by maximum documented uplift)", 2140.0),
                    ("L=1860 (Austin overflow level)", 1860.0)]:
        val, cut, w = mincut(L)
        raise_m = np.where(cut, np.clip(L - Z, 0, None), 0.0)
        lab, k = ndi.label(raise_m > 0, structure=np.ones((3, 3), bool)); comps = []
        for c in range(1, k+1):
            m = lab == c; ii, jj = np.nonzero(m); h = raise_m[m]
            comps.append(dict(lat=round(float(lat(ii.mean())), 2), lon=round(float(lon(jj.mean())), 2), length_km=round(float(m.sum())*0.7, 0),
                              max_raise_m=round(float(h.max())), mean_raise_m=round(float(h.mean())), wall_volume_km3=round(float(h.sum())*area_km2/1000, 2)))
        comps.sort(key=lambda d: -d["wall_volume_km3"])
        tot = round(float(val)*area_km2/1000, 2); big = [c for c in comps if c["wall_volume_km3"] >= 0.05]
        print(f"{name}: minimum vertical-wall volume = {tot} km3; segments needing raise > 0: {len(comps)}; segments >= 0.05 km3: {len(big)}; max raise {max((c['max_raise_m'] for c in comps), default=0)} m", flush=True)
        for c in comps[:10]: print("   ", c)
        out[name] = dict(total_wall_volume_km3=tot, n_segments=len(comps), segments=comps[:40])
        json.dump(out, open("data/dem/g1_mincut_results.json", "w"), indent=1)
