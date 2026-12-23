"""True saddle of the 'Grandview route': min over cells x in the crest window of max(B_src(x), B_tgt(x)),
where B_* is the minimax (lowest possible highest point) path value from the basin source / from a target west of the crest.
Uses the canyon-filled basin DEM (~360 m). This replaces the earlier use of the crest MAXIMUM (2,296 m) as the barrier."""
import heapq, json, numpy as np
import model.g1_outlets as o
Z, H, W = o.Zf, *o.Zf.shape
NB = [(-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,0),(1,1)]
def minimax_from(seeds):
    B = np.full((H, W), np.inf); heap = []
    for (i, j) in seeds: B[i, j] = Z[i, j]; heap.append((Z[i, j], i, j))
    heapq.heapify(heap)
    while heap:
        b, i, j = heapq.heappop(heap)
        if b > B[i, j]: continue
        for di, dj in NB:
            a, c = i+di, j+dj
            if 0 <= a < H and 0 <= c < W:
                v = max(b, Z[a, c])
                if v < B[a, c]: B[a, c] = v; heapq.heappush(heap, (v, a, c))
    return B
def box(la0, la1, lo0, lo1):
    i0, i1 = o.ij(la1, lo0)[0], o.ij(la0, lo0)[0]; j0, j1 = o.ij(la0, lo0)[1], o.ij(la0, lo1)[1]
    return [(i, j) for i in range(i0, i1+1) for j in range(j0, j1+1)]
if __name__ == "__main__":
    Bs = minimax_from([o.SRC])
    res = {}
    for name, tgt in {"target: Coconino side, Grand Canyon Village (36.00-36.10 N, -112.25..-112.15)": (36.00, 36.10, -112.25, -112.15),
                      "target: north Kaibab, Kanab side (36.90-37.10 N, -112.40..-112.30)": (36.90, 37.10, -112.40, -112.30)}.items():
        Bt = minimax_from(box(*tgt)); M = np.maximum(Bs, Bt)
        wins = {"crest window (35.95-36.10 N, -112.05..-111.85)": (35.95, 36.10, -112.05, -111.85),
                "whole Kaibab arch south limb (35.90-36.25 N, -112.20..-111.80)": (35.90, 36.25, -112.20, -111.80)}
        for wn, wb in wins.items():
            cells = box(*wb); vals = [(M[i, j], i, j) for i, j in cells]; v, i, j = min(vals)
            res[f"{name} | {wn}"] = dict(saddle_m=round(float(v), 1), lat=round(o.lat(i), 3), lon=round(o.lon(j), 3),
                                          B_src=round(float(Bs[i, j]), 1), B_tgt=round(float(Bt[i, j]), 1))
            print(f"{name} | {wn}: {res[f'{name} | {wn}']}", flush=True)
    json.dump(res, open("data/dem/g1_crest_saddle.json", "w"), indent=1)
