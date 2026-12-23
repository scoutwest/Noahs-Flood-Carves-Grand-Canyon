"""Barrier ALONG THE OBSERVED CANYON PATH: trace the Colorado River through the Kaibab arch (lowest-elevation path from the
confluence to the west edge of the window on the raw DEM), then sample each reconstructed pre-canyon surface along it.
The highest value of the reconstructed surface along the path = the divide the river crosses."""
import json, numpy as np
import model.g1_reconstruct as g
S10, m10 = g.surfaces(10, 250); S15, m15 = g.surfaces(15, 250)
Z = g.Z90; H, W = Z.shape
# river path: minimax on the raw DEM from the confluence to the canyon west edge, then follow parents via a second pass
import heapq
def trace(seed, target_box):
    B = np.full((H, W), np.inf); par = np.full((H, W, 2), -1, dtype=np.int32); heap = [(Z[seed], seed[0], seed[1])]; B[seed] = Z[seed]
    tgt = set(target_box)
    while heap:
        b, i, j = heapq.heappop(heap)
        if b > B[i, j]: continue
        if (i, j) in tgt: end = (i, j); break
        for di, dj in g.NB:
            a, c = i+di, j+dj
            if 0 <= a < H and 0 <= c < W:
                v = max(b, Z[a, c])
                if v < B[a, c]: B[a, c] = v; par[a, c] = (i, j); heapq.heappush(heap, (v, a, c))
    path = [end]
    while tuple(par[path[-1]]) != (-1, -1): path.append(tuple(par[path[-1]]))
    return path[::-1]
seed = g.ij(36.1401, -111.816)                       # Colorado / LCR confluence (DEM channel)
tbox = g.box(36.10, 36.40, -112.40, -112.39)         # canyon at the west edge of the window
path = trace(seed, tbox)
pi = np.array([p[0] for p in path]); pj = np.array([p[1] for p in path])
lat = g.lat90[pi]; lon = g.lon90[pj]
out = {"path_cells": len(path), "start": [float(lat[0]), float(lon[0])], "end": [float(lat[-1]), float(lon[-1])]}
for name, S in [("raw", S10["raw"]), ("closing R=10", S10["closing"]), ("closing R=15", S15["closing"]), ("linear R=10", S10["linear"]), ("linear R=15", S15["linear"])]:
    prof = S[pi, pj]; k = int(np.argmax(prof))
    out[name] = dict(max_along_path_m=round(float(prof[k]), 1), at=[round(float(lat[k]), 3), round(float(lon[k]), 3)],
                     p90_m=round(float(np.percentile(prof, 90)), 1), median_m=round(float(np.median(prof)), 1))
    print(name, out[name], flush=True)
print("river bed at the path max (raw):", round(float(Z[pi, pj].max()), 1), "m ; path length km ~", round(len(path)*g.dy90*g.MLAT/1000*1.2, 0))
json.dump(out, open("data/dem/g1_river_path.json", "w"), indent=1)
