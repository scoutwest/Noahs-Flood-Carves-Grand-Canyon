"""Option 1: reconstruct the PRE-CANYON surface across the Kaibab arch from measured rim elevations, three ways, and
recompute the barriers on each. Window: lat 35.2-37.2, lon -112.4 to -111.4 (3DEP 1 arc-second, block-averaged 3x then 2x).

Surfaces
  raw      : modern DEM (canyons open)
  closing  : morphological closing (fills to the LOWER rim; lower bound of the pre-canyon surface)
  linear   : canyon cells replaced by linear (triangulated) interpolation between the surrounding plateau/rim cells
             (uses BOTH rims and the measured dip; smooth structural-surface estimate)
Canyon mask: (closing_R - z) > DEPTH within the reconstruction box (lat 35.95-36.75 N).
"""
import heapq, json, numpy as np, rasterio
from scipy import ndimage as ndi
from scipy.interpolate import LinearNDInterpolator

r = rasterio.open("data/dem/dem_1as_merged_ns.tif"); Z30 = r.read(1).astype("float64")
def blk(a, f):
    h, w = (a.shape[0]//f)*f, (a.shape[1]//f)*f
    return a[:h, :w].reshape(h//f, f, w//f, f).mean(axis=(1, 3))
Z90 = blk(Z30, 3); dy90, dx90 = r.res[1]*3, r.res[0]*3
MLAT, MLON = 111320., 111320.*np.cos(np.radians(36.2))
top, left = r.bounds.top, r.bounds.left
H90, W90 = Z90.shape
lat90 = top - (np.arange(H90) + .5)*dy90; lon90 = left + (np.arange(W90) + .5)*dx90
LON90, LAT90 = np.meshgrid(lon90, lat90)
def closing_sep(zz, R_km):
    ry = int(round(R_km*1000/(dy90*MLAT))); rx = int(round(R_km*1000/(dx90*MLON)))
    d = ndi.maximum_filter1d(ndi.maximum_filter1d(zz, 2*ry+1, axis=0, mode="nearest"), 2*rx+1, axis=1, mode="nearest")
    return ndi.minimum_filter1d(ndi.minimum_filter1d(d, 2*ry+1, axis=0, mode="nearest"), 2*rx+1, axis=1, mode="nearest")

def surfaces(R=10, depth=250):
    cl = closing_sep(Z90, R)
    box = (LAT90 >= 35.95) & (LAT90 <= 36.75)
    mask = ((cl - Z90) > depth) & box; mask = ndi.binary_closing(mask, iterations=2)
    zc = np.where(mask, cl, Z90)
    # linear interpolation from the ring of cells just outside the mask
    ring = ndi.binary_dilation(mask, iterations=1) & ~mask
    pts = np.column_stack([LON90[ring]*MLON, LAT90[ring]*MLAT]); vals = Z90[ring]
    f = LinearNDInterpolator(pts, vals)
    zl = Z90.copy(); qi = np.column_stack([LON90[mask]*MLON, LAT90[mask]*MLAT]); v = f(qi)
    v = np.where(np.isnan(v), zc[mask], v); zl[mask] = v
    return dict(raw=Z90.copy(), closing=zc, linear=zl), mask

NB = [(-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,0),(1,1)]
def minimax(Z, seeds):
    H, W = Z.shape; B = np.full((H, W), np.inf); heap = []
    for (i, j) in seeds: B[i, j] = Z[i, j]; heap.append((Z[i, j], i, j))
    heapq.heapify(heap)
    while heap:
        b, i, j = heapq.heappop(heap)
        if b > B[i, j]: continue
        for di, dj in NB:
            a, c = i+di, j+dj
            if 0 <= a < H and 0 <= c < W:
                v = b if b > Z[a, c] else Z[a, c]
                if v < B[a, c]: B[a, c] = v; heapq.heappush(heap, (v, a, c))
    return B
def ij(la, lo): return int((top - la)/dy90), int((lo - left)/dx90)
def box(la0, la1, lo0, lo1):
    i0, j0 = ij(la1, lo0); i1, j1 = ij(la0, lo1); return [(i, j) for i in range(i0, i1+1) for j in range(j0, j1+1)]

if __name__ == "__main__":
    out = {}
    SRC = ij(35.8783, -111.4126)
    targets = {"west_Coconino (36.00-36.10 N, -112.25..-112.15)": (36.00, 36.10, -112.25, -112.15),
               "canyon_axis_west (36.15-36.30 N, -112.40..-112.30)": (36.15, 36.30, -112.40, -112.30),
               "north_Kanab_side (36.95-37.15 N, -112.40..-112.30)": (36.95, 37.15, -112.40, -112.30)}
    for R, depth in [(10, 250), (15, 250)]:
        S, mask = surfaces(R, depth)
        print(f"R={R} depth>{depth}: mask cells {int(mask.sum())} ({mask.mean():.3f} of window)", flush=True)
        # crest values on each surface
        for name, Z in S.items():
            Z2 = blk(Z, 2)   # 180 m for routing
            def ij2(la, lo, d=2): return int((top - la)/(dy90*2)), int((lo - left)/(dx90*2))
            def box2(la0, la1, lo0, lo1):
                i0, j0 = ij2(la1, lo0); i1, j1 = ij2(la0, lo1); return [(i, j) for i in range(i0, i1+1) for j in range(j0, j1+1)]
            Bs = minimax(Z2, [ij2(35.8783, -111.4126)]); row = {}
            for tn, tb in targets.items():
                Bt = minimax(Z2, box2(*tb)); M = np.maximum(Bs, Bt)
                row[tn] = dict(basin_to_target_saddle_m=round(float(Bs[box2(*tb)[len(box2(*tb))//2]]), 1))
                # saddle across the Kaibab arch along the canyon axis window
                for wn, wb in {"across arch, axis window (36.10-36.35 N, -112.25..-111.95)": (36.10, 36.35, -112.25, -111.95),
                               "south limb window (35.90-36.10 N, -112.05..-111.80)": (35.90, 36.10, -112.05, -111.80)}.items():
                    v, i, j = min((M[a, b], a, b) for a, b in box2(*wb))
                    row[tn][wn] = dict(saddle_m=round(float(v), 1), at=[round(top - (i+.5)*dy90*2, 3), round(left + (j+.5)*dx90*2, 3)])
            out[f"R={R},D={depth} | {name}"] = row; print(f"R={R}, D={depth}, {name}:", json.dumps(row), flush=True)
            json.dump(out, open("data/dem/g1_reconstruct.json", "w"), indent=1)
