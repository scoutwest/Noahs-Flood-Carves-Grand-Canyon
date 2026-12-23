"""Gate G1, Step 1: complete OUTLET LADDER for the Little Colorado / Bidahochi basin.

Method
  1. Modern 3DEP DEM (6 arc-second, ~180 m) over lat 34.0-37.6, lon -113.5 to -107.5, block-averaged 2x (~360 m).
  2. Incised canyons filled by a rim-to-rim closing surface (pre-canyon proxy, R=3 km, depth threshold 120 m).
  3. Priority-flood from the domain edge gives, for the SOURCE cell in the basin (LCR floor near Cameron), the level at
     which the (merged) lake first leaves the domain: H_i = min over paths of max elevation (minimax saddle).
     The pour cell is the highest cell on that path, first met from the basin side.
  4. Block a 6 km disc around that pour cell and repeat: this lists every distinct outlet in increasing H_i.
Stops when the pour cell is at the Grandview crest (36.0 N, -112.0 W area) or after MAXIT iterations.
"""
import heapq, json, sys, numpy as np, rasterio
from scipy import ndimage as ndi

r = rasterio.open("data/dem/dem_6as_basin.tif"); Z0 = r.read(1).astype("float64")
F = 2
def blk(a):
    h, w = (a.shape[0]//F)*F, (a.shape[1]//F)*F
    return a[:h, :w].reshape(h//F, F, w//F, F).mean(axis=(1, 3))
res_y, res_x = r.res[1], r.res[0]; MLAT, MLON = 111320., 111320. * np.cos(np.radians(36.0))
def closing(zz, R):
    ry = int(round(R*1000/(res_y*MLAT))); rx = int(round(R*1000/(res_x*MLON)))
    return ndi.minimum_filter(ndi.maximum_filter(zz, size=(2*ry+1, 2*rx+1), mode="nearest"), size=(2*ry+1, 2*rx+1), mode="nearest")
cl = closing(Z0, 3); canyon = ndi.binary_closing((cl - Z0) > 120, iterations=1)
Zf = blk(np.where(canyon, cl, Z0)); H, W = Zf.shape
top, left = r.bounds.top, r.bounds.left; dy, dx = res_y*F, res_x*F
lat = lambda i: top - (i + .5)*dy; lon = lambda j: left + (j + .5)*dx
ij = lambda la, lo: (int((top - la)/dy), int((lo - left)/dx))
SRC = ij(35.8783, -111.4126)
NB = [(-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,0),(1,1)]

def flood(z):
    n = H*W; zf = z.ravel(); filled = zf.copy(); parent = np.full(n, -1, dtype=np.int64); closed = np.zeros(n, bool); heap = []
    edge = np.zeros((H, W), bool); edge[0, :] = edge[-1, :] = edge[:, 0] = edge[:, -1] = True
    for k in np.flatnonzero(edge.ravel()):
        closed[k] = True; heap.append((zf[k], k))
    heapq.heapify(heap)
    while heap:
        e, k = heapq.heappop(heap); i, j = divmod(k, W)
        for di, dj in NB:
            a, b = i+di, j+dj
            if 0 <= a < H and 0 <= b < W:
                m = a*W + b
                if not closed[m]:
                    closed[m] = True; parent[m] = k; v = zf[m] if zf[m] > e else e
                    filled[m] = v; heapq.heappush(heap, (v, m))
    return filled, parent

def pour(z, src):
    filled, parent = flood(z); s = src[0]*W + src[1]; Hs = filled[s]; chain = [s]
    while parent[chain[-1]] >= 0: chain.append(parent[chain[-1]])
    zf = z.ravel()
    for c in chain:                      # first cell from the basin side that reaches the pour level
        if zf[c] >= Hs - 1e-6: p = c; break
    end = chain[-1]; pi, pj = divmod(p, W); ei, ej = divmod(end, W)
    return float(Hs), (lat(pi), lon(pj)), (lat(ei), lon(ej)), (pi, pj)

if __name__ == "__main__":
    MAXIT = int(sys.argv[1]) if len(sys.argv) > 1 else 14
    z = Zf.copy(); out = []; rad_y = 6000/(dy*MLAT); rad_x = 6000/(dx*MLON)
    for it in range(1, MAXIT+1):
        Hs, pc, endc, (pi, pj) = pour(z, SRC)
        row = dict(rank=it, H_m=round(Hs, 1), pour_lat=round(pc[0], 4), pour_lon=round(pc[1], 4), drains_to_edge_at=[round(endc[0], 2), round(endc[1], 2)])
        out.append(row); print(row, flush=True)
        json.dump(out, open("data/dem/g1_outlet_ladder.json", "w"), indent=1)
        if 35.9 <= pc[0] <= 36.15 and -112.1 <= pc[1] <= -111.8: print("pour cell reached the Grandview crest"); break
        if Hs >= 2400: print("ladder above 2,400 m: stop"); break
        yy, xx = np.ogrid[:H, :W]; z[((yy - pi)/rad_y)**2 + ((xx - pj)/rad_x)**2 <= 1.0] = 9999.0
