"""Gate G1 support: lowest spill level (minimax route) from the LCR/Bidahochi basin into the
Grand Canyon corridor, using the modern 3DEP DEM with incised canyons masked out.

Canyon mask: cells more than DELTA m below a morphological closing (half-width R km) of the DEM.
Route: minimum spanning tree over unmasked cells (edge weight = max elevation of the two cells);
the path between the SOURCE cell and a virtual TARGET node (linked to unmasked cells touching
canyon-masked cells of the Grand Canyon downstream of the Colorado/LCR confluence) has the lowest
possible highest point = spill level L*. The controlling col is that highest point.
DEM is block-averaged by FACT (3 => ~90 m) for speed. Only routes inside the DEM are considered.
"""
import json, os, numpy as np, rasterio, scipy.sparse as sp
from scipy import ndimage as ndi
from scipy.sparse.csgraph import minimum_spanning_tree, breadth_first_order

MAIN, SOUTH, MERGED = ("data/dem/dem_1as_east_kaibab.tif", "data/dem/dem_1as_south_ext.tif",
                       "data/dem/dem_1as_merged.tif")
if not os.path.exists(MERGED):
    with rasterio.open(MAIN) as a, rasterio.open(SOUTH) as b:
        z = np.vstack([a.read(1), b.read(1)]); prof = a.profile
        prof.update(height=z.shape[0], transform=rasterio.transform.from_origin(a.bounds.left, a.bounds.top, a.res[0], a.res[1]))
        with rasterio.open(MERGED, "w", **prof) as d: d.write(z, 1)
r = rasterio.open(MERGED); Z = r.read(1).astype("float64"); H, W = Z.shape
lon = r.bounds.left + (np.arange(W) + .5) * r.res[0]; lat = r.bounds.top - (np.arange(H) + .5) * r.res[1]
LON, LAT = np.meshgrid(lon, lat)
MLAT, MLON = 111320., 111320. * np.cos(np.radians(36.0))
FACT = 3
SRC = (35.8783, -111.4126)   # LCR basin floor near Cameron
S8 = np.ones((3, 3), bool)

def closing(zz, R):
    ry = int(round(R * 1000 / (r.res[1] * MLAT))); rx = int(round(R * 1000 / (r.res[0] * MLON)))
    return ndi.minimum_filter(ndi.maximum_filter(zz, size=(2*ry+1, 2*rx+1), mode="nearest"), size=(2*ry+1, 2*rx+1), mode="nearest")

def blk(a, f=FACT):
    h, w = (a.shape[0] // f) * f, (a.shape[1] // f) * f
    return a[:h, :w].reshape(h // f, f, w // f, f).mean(axis=(1, 3))

def solve(R, delta):
    canyon = ndi.binary_closing((closing(Z, R) - Z) > delta, iterations=1)
    target = canyon & (LON < -111.83) & (LAT < 36.19) & (LAT > 35.95)
    zc, cc, tc = blk(Z), blk(canyon.astype(float)) > .5, blk(target.astype(float)) > .5
    lac, loc = blk(LAT), blk(LON)
    h, w = zc.shape; N = h * w; T = N; idx = np.arange(N).reshape(h, w); free = ~cc
    rows, cols, wts = [], [], []
    def add(a, b):
        m = free[a] & free[b]; rows.append(idx[a][m]); cols.append(idx[b][m]); wts.append(np.maximum(zc[a], zc[b])[m])
    add((slice(0,h), slice(0,w-1)), (slice(0,h), slice(1,w))); add((slice(0,h-1), slice(0,w)), (slice(1,h), slice(0,w)))
    add((slice(0,h-1), slice(0,w-1)), (slice(1,h), slice(1,w))); add((slice(0,h-1), slice(1,w)), (slice(1,h), slice(0,w-1)))
    adj = ndi.binary_dilation(tc, structure=S8) & free
    rows.append(idx[adj]); cols.append(np.full(adj.sum(), T)); wts.append(zc[adj])
    G = sp.coo_matrix((np.concatenate(wts), (np.concatenate(rows), np.concatenate(cols))), shape=(N+1, N+1)).tocsr()
    M = minimum_spanning_tree(G); M = M + M.T
    si = int((r.bounds.top - SRC[0]) / r.res[1]) // FACT; sj = int((SRC[1] - r.bounds.left) / r.res[0]) // FACT
    s = idx[si, sj]
    if cc[si, sj]: return None
    _, pred = breadth_first_order(M, s, directed=False, return_predecessors=True)
    path = [T]
    while path[-1] != s: path.append(pred[path[-1]])
    path = np.array(path[::-1])[:-1]
    zz = zc.ravel()[path]; k = int(np.argmax(zz)); i, j = divmod(path[k], w)
    return dict(R_km=R, delta_m=delta, L_star_m=round(float(zz[k]), 1), col_lat=round(float(lac[i, j]), 4),
                col_lon=round(float(loc[i, j]), 4), path_km=round(len(path) * FACT * r.res[1] * MLAT / 1000, 0))

if __name__ == "__main__":
    out = []
    print("DEM window: lat %.2f..%.2f lon %.2f..%.2f" % (r.bounds.bottom, r.bounds.top, r.bounds.left, r.bounds.right))
    for R in (2, 3, 5):
        for d in (120, 200):
            res = solve(R, d); print(res, flush=True); out.append(res)
    json.dump(out, open("data/dem/g1_minimax_results.json", "w"), indent=1)
