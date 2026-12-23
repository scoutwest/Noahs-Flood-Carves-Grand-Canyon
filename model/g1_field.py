"""Regional field for Gate G1: which post-breach (or missing-cover) elevation changes DZ(x,y)
would make the Grandview crest the LOWEST outlet of the basin at breach time?

Barriers (modern DEM, 3DEP 1 arc-second, canyons masked as in g1_minimax.py):
  crest  = Grandview / South Rim high                (measured, DEM max in Desert View-Grandview box)
  north  = lowest route from the LCR basin to the Kanab-side lowlands (minimax route search)
  col    = lowest route from the basin onto the Coconino Plateau / Grand Canyon south rim (minimax)
Paleo elevation of a barrier = modern + D, where D = (missing cover restored) - (uplift since breach).
G1 passes when crest_paleo <= min(north_paleo, col_paleo).
"""
import json, numpy as np, rasterio, scipy.sparse as sp
from scipy import ndimage as ndi
from scipy.sparse.csgraph import minimum_spanning_tree, breadth_first_order

r = rasterio.open("data/dem/dem_1as_merged_ns.tif"); Z = r.read(1).astype("float64"); H, W = Z.shape
lon = r.bounds.left + (np.arange(W) + .5) * r.res[0]; lat = r.bounds.top - (np.arange(H) + .5) * r.res[1]
LON, LAT = np.meshgrid(lon, lat); MLAT, MLON = 111320., 111320. * np.cos(np.radians(36.5)); FACT = 3
SRC = (35.8783, -111.4126); S8 = np.ones((3, 3), bool)

def closing(zz, R):
    ry = int(round(R*1000/(r.res[1]*MLAT))); rx = int(round(R*1000/(r.res[0]*MLON)))
    return ndi.minimum_filter(ndi.maximum_filter(zz, size=(2*ry+1, 2*rx+1), mode="nearest"), size=(2*ry+1, 2*rx+1), mode="nearest")

def blk(a, f=FACT):
    h, w = (a.shape[0]//f)*f, (a.shape[1]//f)*f
    return a[:h, :w].reshape(h//f, f, w//f, f).mean(axis=(1, 3))

def route(canyon, target, src=SRC):
    zc, cc, tc = blk(Z), blk(canyon.astype(float)) > .5, blk(target.astype(float)) > .5
    lac, loc = blk(LAT), blk(LON); h, w = zc.shape; N = h*w; T = N; idx = np.arange(N).reshape(h, w); free = ~cc
    rows, cols, wts = [], [], []
    def add(a, b):
        m = free[a] & free[b]; rows.append(idx[a][m]); cols.append(idx[b][m]); wts.append(np.maximum(zc[a], zc[b])[m])
    add((slice(0,h), slice(0,w-1)), (slice(0,h), slice(1,w))); add((slice(0,h-1), slice(0,w)), (slice(1,h), slice(0,w)))
    add((slice(0,h-1), slice(0,w-1)), (slice(1,h), slice(1,w))); add((slice(0,h-1), slice(1,w)), (slice(1,h), slice(0,w-1)))
    adj = ndi.binary_dilation(tc, structure=S8) & free
    rows.append(idx[adj]); cols.append(np.full(adj.sum(), T)); wts.append(zc[adj])
    G = sp.coo_matrix((np.concatenate(wts), (np.concatenate(rows), np.concatenate(cols))), shape=(N+1, N+1)).tocsr()
    M = minimum_spanning_tree(G); M = M + M.T
    si = int((r.bounds.top - src[0]) / r.res[1]) // FACT; sj = int((src[1] - r.bounds.left) / r.res[0]) // FACT
    s = idx[si, sj]; _, pred = breadth_first_order(M, s, directed=False, return_predecessors=True)
    path = [T]
    while path[-1] != s:
        nxt = pred[path[-1]]
        if nxt < 0: return None   # target not connected to the source
        path.append(nxt)
    path = np.array(path[::-1])[:-1]; zz = zc.ravel()[path]; k = int(np.argmax(zz)); i, j = divmod(path[k], w)
    return round(float(zz[k]), 1), round(float(lac[i, j]), 4), round(float(loc[i, j]), 4)

if __name__ == "__main__":
    out = {"note": 'With canyons WALLED there is no route from the basin to the north-west target inside the DEM window (null). An earlier version of this file reported north_pass = 2,255.9 m at 35.208 N; that was an artifact of a route wandering to the far south edge and is withdrawn. Use the filled-canyon route (1,798 m at 36.33 N, -111.71 W) or the Telegraph Flat point (1,713 m). See Outline.md Section 14.'}
    def at(la, lo):
        i = int((r.bounds.top - la) / r.res[1]); j = int((lo - r.bounds.left) / r.res[0]); return round(float(Z[i, j]), 1)
    m = (LAT >= 35.95) & (LAT <= 36.08) & (LON >= -112.05) & (LON <= -111.80)
    zz = np.where(m, Z, np.nan); k = np.nanargmax(zz); i, j = divmod(k, W)
    out["crest_grandview"] = [round(float(Z[i, j]), 1), round(float(LAT[i, j]), 4), round(float(LON[i, j]), 4)]
    out["telegraph_flat_point"] = [at(37.0659, -112.1563), 37.0659, -112.1563]
    t_north = (LON < -112.37) & (LAT > 36.98) & (LAT < 37.19); t_west = (LON < -112.37) & (LAT > 35.90) & (LAT < 36.30)
    for R, d in [(3, 120), (5, 200)]:
        cl = closing(Z, R); canyon = ndi.binary_closing((cl - Z) > d, iterations=1)
        tag = f"R{R}_d{d}"
        out[f"walled_{tag}"] = {
            "west_col": route(canyon, canyon & (LON < -111.83) & (LAT < 36.19) & (LAT > 35.95)),
            "north_to_NW_edge": route(canyon, t_north & ~canyon)}
        Zsave = globals()["Z"]; globals()["Z"] = np.where(canyon, cl, Zsave); none = np.zeros_like(canyon)
        out[f"filled_{tag}"] = {"north_to_NW_edge": route(none, t_north), "west_edge": route(none, t_west)}
        globals()["Z"] = Zsave
    print(json.dumps(out, indent=1)); json.dump(out, open("data/dem/g1_barriers.json", "w"), indent=1)
