"""Gate G1 re-test on the whole upper Colorado basin (Section 11S).
Question: with no false outlet at the 37.6 N map edge, where does Hopi Lake spill, at what level, and by what route?
Method: canyons filled as before (closing radius R km, depth threshold D m); minimax route = path on the minimum
spanning tree of the grid (edge weight = higher of the two cells), from the lake to the domain edge. Then each pour
point is blocked (6 km disc) to list the next outlet. Usage: python -m model.g1_true_outlet R D [n_outlets]"""
import json, sys, numpy as np, rasterio
from scipy import ndimage as ndi
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import minimum_spanning_tree, breadth_first_order

R, D = float(sys.argv[1]), float(sys.argv[2]); NOUT = int(sys.argv[3]) if len(sys.argv) > 3 else 6
r = rasterio.open("data/dem/dem_12as_upper_basin.tif"); Z = r.read(1).astype("float64"); res = r.res[0]
MLAT, MLON = 111320., 111320.*np.cos(np.radians(36.5))
ry, rx = [2*int(round(R*1000/(res*m)))+1 for m in (MLAT, MLON)]
cl = ndi.minimum_filter(ndi.maximum_filter(Z, size=(ry, rx)), size=(ry, rx))
Zf = np.where(ndi.binary_closing((cl-Z) > D, iterations=1), cl, Z)
h, w = Z.shape; Zf = Zf[:h//2*2, :w//2*2].reshape(h//2, 2, w//2, 2).mean(axis=(1, 3)); H, W = Zf.shape; d = 2*res
lat = lambda i: r.bounds.top-(i+.5)*d; lon = lambda j: r.bounds.left+(j+.5)*d
ij = lambda la, lo: int((r.bounds.top-la)/d)*W+int((lo-r.bounds.left)/d)
idx = np.arange(H*W).reshape(H, W)
def tree(z):
    a, b = [], []
    for s, t in ((np.s_[:, :-1], np.s_[:, 1:]), (np.s_[:-1, :], np.s_[1:, :]), (np.s_[:-1, :-1], np.s_[1:, 1:]), (np.s_[:-1, 1:], np.s_[1:, :-1])):
        a.append(idx[s].ravel()); b.append(idx[t].ravel())
    a, b = np.concatenate(a), np.concatenate(b); zz = z.ravel(); wt = np.maximum(zz[a], zz[b])
    e = np.concatenate([idx[0], idx[-1], idx[:, 0], idx[:, -1]]); e = np.unique(e); S = H*W    # super-node = domain edge
    T = minimum_spanning_tree(coo_matrix((np.concatenate([wt, zz[e]]), (np.concatenate([a, e]), np.concatenate([b, np.full(e.size, S)]))), shape=(S+1, S+1)))
    return breadth_first_order(T, S, directed=False)[1]
def path(par, k):
    p = [k]
    while par[p[-1]] >= 0 and par[p[-1]] != H*W: p.append(par[p[-1]])
    return np.array(p)
riv = np.load("data/dem/phase2_path_latlon.npy"); km = np.concatenate([[0], np.cumsum(np.hypot(np.diff(riv[:, 0])*MLAT, np.diff(riv[:, 1])*MLON))])/1000
def describe(z, par, k):
    p = path(par, k); zz = z.ravel()[p]; c = int(np.argmax(zz)); la, lo = lat(p//W), lon(p % W)
    dd = np.array([np.min(np.hypot((riv[:, 0]-a)*MLAT, (riv[:, 1]-o)*MLON)) for a, o in zip(la[c:], lo[c:])])/1000
    nr = np.flatnonzero(dd < 3)
    # fraction of the canyon line (confluence to Pearce Ferry, ~360 km) that the outflow route follows within 5 km
    cov = np.mean([np.min(np.hypot((la[c:]-a)*MLAT, (lo[c:]-o)*MLON)) < 5000 for a, o in riv[km < 360][::5]])
    m = lambda i: float(km[np.argmin(np.hypot((riv[:, 0]-la[c+i])*MLAT, (riv[:, 1]-lo[c+i])*MLON))]/1.609)
    return dict(level_m=round(float(zz[c]), 1), pour=[round(la[c], 3), round(lo[c], 3)], exit=[round(la[-1], 2), round(lo[-1], 2)],
                first_joins_river_at_mile=round(m(nr[0]), 1) if nr.size else None, canyon_line_followed=round(float(cov), 2),
                way=[[round(la[i], 2), round(lo[i], 2), round(float(zz[i]))] for i in np.linspace(c, len(p)-1, 12).astype(int)])
HOPI = ij(35.8783, -111.4126); CANY = ij(37.45, -110.70)
out = dict(R=R, D=D); z = Zf.copy(); par = tree(z)
out["canyonlands_lake"] = describe(z, par, CANY); out["hopi_outlets"] = []
yy, xx = np.ogrid[:H, :W]
lvl = describe(z, par, HOPI)["level_m"]; cell = (d*MLAT)*(d*MLON)/1e6
curve = []
for L in sorted({1750, 1790, 1842, 1860, 1900, 1950, 2000, round(lvl)-1}):
    if L < lvl:
        lab, _ = ndi.label(Zf <= L, np.ones((3, 3))); m = lab == lab.flat[HOPI]
        curve.append([L, round(m.sum()*cell), round(float((L-Zf[m]).sum())*cell/1000), bool(m.flat[CANY])])
out["stage_area_km2_vol_km3_mergedWithCanyonlands"] = curve
for n in range(NOUT):
    o = describe(z, par, HOPI); out["hopi_outlets"].append(o)
    if n == NOUT-1: break
    pi, pj = (r.bounds.top-o["pour"][0])/d, (o["pour"][1]-r.bounds.left)/d
    z[((yy-pi)*d*MLAT)**2+((xx-pj)*d*MLON)**2 < 6000**2] = 9999; par = tree(z)
json.dump(out, open(f"data/dem/g1_true_outlet_R{R:g}_D{D:g}.json", "w"), indent=1)
print(f"R{R:g} D{D:g} | Canyonlands:", {k: v for k, v in out["canyonlands_lake"].items() if k != "way"}); print("  curve", curve)
for o in out["hopi_outlets"]: print("  ", {k: v for k, v in o.items() if k != "way"})
print("   way1", out["hopi_outlets"][0]["way"])
