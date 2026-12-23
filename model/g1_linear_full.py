"""Fully consistent test on the LINEAR reconstruction (interpolated between both rims, respects the measured dip;
more defensible than the closing filter, which only fills to the lower rim). One surface, used for BOTH the lowest
basin outlet H1 and the Kaibab-arch crossing saddle H_G, by the same minimax/priority-flood method throughout.
"""
import heapq, json, numpy as np
import model.g1_reconstruct as g

def biggest_mask_surface(R=12, depth=200):
    """Reconstruct over a window wide enough to cover the whole canyon corridor, not just the arch box,
    so H1 (which can route far north/east) sees the same surface as H_G."""
    cl = g.closing_sep(g.Z90, R)
    box = (g.LAT90 >= 35.15) & (g.LAT90 <= 37.15)         # whole basin-to-outlet corridor
    mask = ((cl - g.Z90) > depth) & box
    mask = __import__("scipy.ndimage", fromlist=["binary_closing"]).binary_closing(mask, iterations=2)
    ring = __import__("scipy.ndimage", fromlist=["binary_dilation"]).binary_dilation(mask, iterations=1) & ~mask
    from scipy.interpolate import LinearNDInterpolator
    pts = np.column_stack([g.LON90[ring]*g.MLON, g.LAT90[ring]*g.MLAT]); vals = g.Z90[ring]
    f = LinearNDInterpolator(pts, vals)
    zl = g.Z90.copy(); qi = np.column_stack([g.LON90[mask]*g.MLON, g.LAT90[mask]*g.MLAT]); v = f(qi)
    v = np.where(np.isnan(v), cl[mask], v); zl[mask] = v
    return zl, mask

NB = g.NB
def flood_lowest_outlet(Z, seed):
    H, W = Z.shape; n = H*W; zf = Z.ravel(); filled = zf.copy(); closed = np.zeros(n, bool); heap = []
    edge = np.zeros((H, W), bool); edge[0,:]=edge[-1,:]=edge[:,0]=edge[:,-1]=True
    for k in np.flatnonzero(edge.ravel()): closed[k]=True; heap.append((zf[k], k))
    heapq.heapify(heap); parent = np.full(n, -1, np.int64)
    while heap:
        e,k = heapq.heappop(heap); i,j = divmod(k, W)
        for di,dj in NB:
            a,b = i+di,j+dj
            if 0<=a<H and 0<=b<W:
                m=a*W+b
                if not closed[m]:
                    closed[m]=True; parent[m]=k; v=zf[m] if zf[m]>e else e; filled[m]=v; heapq.heappush(heap,(v,m))
    s = seed[0]*W+seed[1]; return float(filled[s])

def minimax(Z, seeds):
    H, W = Z.shape; B = np.full((H, W), np.inf); heap = []
    for (i,j) in seeds: B[i,j]=Z[i,j]; heap.append((Z[i,j],i,j))
    heapq.heapify(heap)
    while heap:
        b,i,j = heapq.heappop(heap)
        if b>B[i,j]: continue
        for di,dj in NB:
            a,c=i+di,j+dj
            if 0<=a<H and 0<=c<W:
                v = b if b>Z[a,c] else Z[a,c]
                if v<B[a,c]: B[a,c]=v; heapq.heappush(heap,(v,a,c))
    return B

if __name__ == "__main__":
    out = {}
    for R, D in [(10, 200), (12, 250), (15, 300)]:
        zl, mask = biggest_mask_surface(R, D)
        SRC = g.ij(35.8783, -111.4126)
        H1 = flood_lowest_outlet(zl, SRC)
        west_box = g.box(36.00, 36.10, -112.25, -112.15)
        Bs = minimax(zl, [SRC]); Bt = minimax(zl, west_box); M = np.maximum(Bs, Bt)
        search = g.box(35.90, 36.60, -112.30, -111.75)     # broad search: confluence-to-Grandview corridor
        v, i, j = min((M[a,b], a, b) for a, b in search)
        row = dict(mask_frac=round(float(mask.mean()),3), H1_lowest_outlet_m=round(H1,1),
                   H_G_min_saddle_m=round(float(v),1), H_G_at=[round(g.lat90[i],3), round(g.lon90[j],3)],
                   differential_m=round(float(v)-H1,1))
        out[f"R={R},D={D}"] = row; print(f"R={R}, D={D}:", row, flush=True)
        json.dump(out, open("data/dem/g1_linear_full.json", "w"), indent=1)
