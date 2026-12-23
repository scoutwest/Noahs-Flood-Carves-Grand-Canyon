"""Gate G6, step 1: delineate the catchment draining into the Bidahochi/Hopi Lake basin.

Method: D8 steepest-descent flow direction per cell (on the canyon-filled basin DEM, model/g1_outlets.py,
~360 m grid). This defines one downhill pointer per cell. The catchment of the lake is every cell whose
pointer-chain eventually reaches a lake cell, found by breadth-first search over the REVERSE pointer graph
starting from the lake cells. [D] -- single-flow-direction, not a full accumulation model, but standard
and adequate for a total catchment AREA estimate (which is all Gate G6 needs).
"""
import numpy as np, json
from collections import deque
from scipy import ndimage as ndi
import model.g1_outlets as o

Z = o.Zf; H, W = Z.shape
NB = [(-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,0),(1,1)]
DIST = [1.41421,1.0,1.41421,1.0,1.0,1.41421,1.0,1.41421]
cellkm2 = (o.dy * o.MLAT / 1000) * (o.dx * o.MLON / 1000)

def steepest_descent():
    ii, jj = np.meshgrid(np.arange(H), np.arange(W), indexing='ij')
    best_dz = np.full((H, W), 0.0); tgt_i = ii.copy(); tgt_j = jj.copy()
    for (di, dj), d in zip(NB, DIST):
        a = np.clip(ii + di, 0, H - 1); b = np.clip(jj + dj, 0, W - 1)
        dz = (Z - Z[a, b]) / d
        better = dz > best_dz
        best_dz = np.where(better, dz, best_dz)
        tgt_i = np.where(better, a, tgt_i); tgt_j = np.where(better, b, tgt_j)
    return tgt_i, tgt_j   # each cell's single downhill neighbour (itself if it is a local sink)

def catchment_for_stage(L, tgt_i, tgt_j):
    lab, _ = ndi.label(Z <= L, structure=np.ones((3, 3), bool))
    lake = lab == lab[o.SRC]
    # reverse graph: for each cell, list of cells pointing into it -- build via BFS using a "predecessor map"
    flat_tgt = tgt_i * W + tgt_j
    n = H * W
    # sort cells by target to group predecessors (bucket via argsort, avoids building an explicit adjacency list)
    order = np.argsort(flat_tgt.ravel())
    sorted_tgt = flat_tgt.ravel()[order]
    bounds = np.searchsorted(sorted_tgt, np.arange(n + 1))
    in_catchment = lake.copy()
    q = deque(np.flatnonzero(lake.ravel()).tolist())
    while q:
        c = q.popleft()
        lo, hi = bounds[c], bounds[c + 1]
        for p in order[lo:hi]:
            if not in_catchment.ravel()[p] and p != c:
                in_catchment.ravel()[p] = True
                q.append(p)
    return lake, in_catchment

if __name__ == "__main__":
    tgt_i, tgt_j = steepest_descent()
    results = {}
    for L in (1798.0, 1860.0, 1975.0, 2135.0):
        lake, catch = catchment_for_stage(L, tgt_i, tgt_j)
        area_lake = float(lake.sum()) * cellkm2
        area_catch = float(catch.sum()) * cellkm2
        area_contributing = area_catch - area_lake
        results[L] = dict(lake_km2=round(area_lake), total_catchment_km2=round(area_catch), contributing_land_km2=round(area_contributing))
        print(f"L={L} m: lake area {area_lake:,.0f} km2, total catchment (incl. lake) {area_catch:,.0f} km2, "
              f"contributing land {area_contributing:,.0f} km2")
    json.dump(results, open("data/dem/gate_g6_catchment.json", "w"), indent=1)
