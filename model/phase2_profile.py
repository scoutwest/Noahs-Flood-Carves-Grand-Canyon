"""Phase 2, step 1: extract the real modern long profile (elevation vs. river distance) along the
actual Colorado River course through the Grand Canyon, from the Colorado/Little Colorado confluence
to Lake Mead, using the merged 6 arc-second DEM (~180 m, data/dem/dem_6as_full.tif). [M] data.

Method: minimax-weighted shortest path (Dijkstra with edge weight = destination-cell elevation, biased
toward low ground) from the confluence to a small target zone within Lake Mead, run on the RAW DEM so
the path follows the already-incised modern channel. This is the ENDPOINT (target) profile for Phase 2;
Gate G1's `Zf` (canyon-filled, closing-based) sampled along the same path gives a first-pass, lower-bound
PRE-CANYON (initial) profile -- flagged as a lower bound, per Section 14.
"""
import heapq, json, numpy as np, rasterio
from scipy import ndimage as ndi

import sys
DEM = sys.argv[1] if len(sys.argv) > 1 else "data/dem/dem_6as_full_v2.tif"   # v2 adds Lake Mohave / Laughlin (Section 11N)
r = rasterio.open(DEM)
Z = r.read(1).astype("float64")
Z = np.where(np.isnan(Z), 1e6, Z)   # nodata treated as a wall
H, W = Z.shape
MLAT, MLON = 111320.0, 111320.0 * np.cos(np.radians(36.1))
def ij(la, lo): return int((r.bounds.top - la) / r.res[1]), int((lo - r.bounds.left) / r.res[0])
def latlon(i, j): return r.bounds.top - (i + .5) * r.res[1], r.bounds.left + (j + .5) * r.res[0]
NB8 = [(-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,0),(1,1)]

def channel_path(src_ll, dst_box):
    si, sj = ij(*src_ll)
    di0, dj0 = ij(dst_box[1], dst_box[2]); di1, dj1 = ij(dst_box[0], dst_box[3])
    target = set((i, j) for i in range(min(di0,di1), max(di0,di1)+1) for j in range(min(dj0,dj1), max(dj0,dj1)+1))
    dist = np.full((H, W), np.inf); dist[si, sj] = 0.0
    heap = [(0.0, si, sj)]; par = {}
    seen = set()
    while heap:
        d, i, j = heapq.heappop(heap)
        if (i, j) in seen: continue
        seen.add((i, j))
        if (i, j) in target: end = (i, j); break
        for di, dj in NB8:
            a, b = i+di, j+dj
            if 0 <= a < H and 0 <= b < W and (a,b) not in seen:
                step = np.hypot(di, dj) * r.res[1] * MLAT
                # Channel-following bias. Originally step*(1 + z/50), a linear penalty that was adequate inside the
                # Grand Canyon but let the path cut across dry land around Lake Mead once the target moved to Laughlin
                # (a 680 m ridge cost only ~2x a 340 m lake cell). Now exponential: each 20 m of extra height
                # multiplies the step cost by e, so the path stays on the lowest continuous ground (Section 11N).
                cost = d + step * np.exp((max(Z[a,b], 0) - 150.0) / 20.0)
                if cost < dist[a, b]:
                    dist[a, b] = cost; par[(a,b)] = (i,j); heapq.heappush(heap, (cost, a, b))
    path = [end]
    while path[-1] in par: path.append(par[path[-1]])
    return path[::-1]

if __name__ == "__main__":
    # Endpoint: the Colorado River just below Davis Dam at Laughlin, NV (Section 11N). The earlier endpoint was a
    # target box inside Lake Mead (35.95-36.15 N, -114.45 to -114.20 W), which stopped the profile at about mile 195.
    path = channel_path((36.1401, -111.8160), (35.14, 35.17, -114.59, -114.56))
    ii = np.array([p[0] for p in path]); jj = np.array([p[1] for p in path])
    lat = r.bounds.top - (ii + .5) * r.res[1]; lon = r.bounds.left + (jj + .5) * r.res[0]
    z = Z[ii, jj]
    # Pre-canyon (initial) surface: closing-based reconstruction, radius 10 km, depth threshold 250 m (Section 11B).
    # This step was previously run outside this script; it is now part of it so the profile is reproducible (R9).
    ry = int(round(10000 / (r.res[1] * MLAT))); rx = int(round(10000 / (r.res[0] * MLON)))
    Zc = np.where(Z >= 1e6, -1e4, Z)
    mx = ndi.maximum_filter1d(ndi.maximum_filter1d(Zc, 2*ry+1, axis=0, mode="nearest"), 2*rx+1, axis=1, mode="nearest")
    cl = ndi.minimum_filter1d(ndi.minimum_filter1d(mx, 2*ry+1, axis=0, mode="nearest"), 2*rx+1, axis=1, mode="nearest")
    cmask = ndi.binary_closing((cl - Zc) > 250.0, iterations=2)
    z_pre = np.where(cmask, cl, Zc)[ii, jj]
    seg = np.hypot(np.diff(lat)*MLAT, np.diff(lon)*MLON)
    dist_km = np.concatenate([[0], np.cumsum(seg)]) / 1000.0
    dist_mi = dist_km * 0.621371
    print(f"path: {len(path)} cells, length {dist_km[-1]:.1f} km ({dist_mi[-1]:.1f} mi), "
          f"z range {z.min():.0f}-{z.max():.0f} m")
    # resample onto a clean, evenly-spaced mile grid for the model
    mile_grid = np.arange(0, dist_mi[-1], 0.5)
    z_grid = np.interp(mile_grid, dist_mi, z)
    lat_grid = np.interp(mile_grid, dist_mi, lat); lon_grid = np.interp(mile_grid, dist_mi, lon)
    zpre_grid = np.interp(mile_grid, dist_mi, z_pre)
    np.save("data/dem/phase2_path_latlon.npy", np.column_stack([lat, lon]))
    np.savez("data/dem/phase2_profile_modern.npz", mile=mile_grid, z_modern=z_grid, lat=lat_grid, lon=lon_grid,
             z_precanyon_closing=zpre_grid)
    print("saved data/dem/phase2_profile_modern.npz,", len(mile_grid), "points at 0.5-mi spacing")
    for m in range(0, int(dist_mi[-1])+1, 20):
        k = np.searchsorted(mile_grid, m)
        k = min(k, len(lat_grid)-1)
        print(f"  mile {m:3d}: lat {lat_grid[k]:.3f}  lon {lon_grid[k]:.3f}  z {z_grid[k]:.0f} m  pre-canyon {zpre_grid[k]:.0f} m")
