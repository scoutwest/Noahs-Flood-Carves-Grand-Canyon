"""Is there a gap in the plateau's rim with rock on both sides?  (rules and results: notes/Rock outlet search - rules and results.md)
python -m model.rock_outlet build FILL | rim FILL PART/PARTS | necks FILL PART/PARTS      FILL: raw | close10 | close15 | linear.  Needs model/fetch_dem_z9.py's terrain.

build  fills Grand Canyon, Marble Canyon and their side canyons only (raw: not at all), then finds the drainage divide of everything upstream of the filled canyon: the rim, as an ordered loop
rim    walks the rim.  At each level: how large is the body of ground, all above that level, to which each point of the rim belongs?
necks  the same question off the divide line: at each level, the narrowest places water must pass between the inside and the outside, up to 25 km either side of the divide"""
import json, sys, numpy as np, rasterio
from scipy import ndimage as ndi
TMP = "data/dem/_tiles/rock_"; RE = 6378137.; MARBLE = [(36.86, -111.60), (36.55, -111.80), (36.30, -111.87), (36.14, -111.816)]; LCR = [(36.14, -111.816), (36.0, -111.60), (35.88, -111.42)]
class Grid:
    def __init__(s, f):
        with rasterio.open("data/dem/dem_z9_basin.tif") as r: s.w, s.n, s.px, h, w = r.bounds.left, r.bounds.top, r.res[0]*f, r.height//f, r.width//f
        s.shape = (h, w); s.lat = np.degrees(2*np.arctan(np.exp((s.n-(np.arange(h)+.5)*s.px)/RE))-np.pi/2); s.lon = np.degrees((s.w+(np.arange(w)+.5)*s.px)/RE); s.k = s.px*np.cos(np.radians(s.lat))/1000          # k: cell size on the ground, km, by row
    def ij(s, lat, lon): return int((s.n-RE*np.log(np.tan(np.pi/4+np.radians(lat)/2)))/s.px), int((np.radians(lon)*RE-s.w)/s.px)
def corridor(g, km=30.):
    """Cells within km of the river, Lees Ferry to the cliffs, or of the Little Colorado gorge."""
    d = np.load("data/dem/phase2_profile_modern.npz"); q = d["mile"] <= 226; L = [MARBLE, LCR, list(zip(d["lat"][q], d["lon"][q]))]; M = np.ones(g.shape, bool)
    for l in L:
        l = np.array(l); t = np.linspace(0, len(l)-1, 6000)
        for a, b in zip(np.interp(t, np.arange(len(l)), l[:, 0]), np.interp(t, np.arange(len(l)), l[:, 1])): M[g.ij(a, b)] = False
    i0, j0 = g.ij(37.35, -114.5); i1, j1 = g.ij(35.3, -110.9); C = np.zeros(g.shape, bool); C[i0:i1, j0:j1] = ndi.distance_transform_edt(M[i0:i1, j0:j1])*g.k[g.ij(36.2, -112)[0]] < km; return C, (slice(i0, i1), slice(j0, j1))
def fill(Z, g, how, depth=100.):
    if how == "raw": return Z
    C, b = corridor(g); z = Z[b]; R = 15. if how == "close15" else 10.; n = 2*int(round(R/g.k[g.ij(36.2, -112)[0]]))+1; cl = ndi.minimum_filter(ndi.maximum_filter(z, n), n); m = C[b] & (cl-z > depth); m = ndi.binary_closing(m, iterations=2) & C[b]; o = np.where(m, np.maximum(cl, z), z)
    if how == "linear":
        from scipy.interpolate import LinearNDInterpolator
        ring = ndi.binary_dilation(m, iterations=1) & ~m; I = np.argwhere(ring); I = I[::3]; q = np.argwhere(m); v = LinearNDInterpolator(I, z[I[:, 0], I[:, 1]])(q); o[m] = np.where(np.isnan(v), o[m], v)          # may cut below today's land where the rims are lower: then today's land stands
        o = np.maximum(o, z)
    Z = Z.copy(); Z[b] = o; return Z
def pool(Z, f, fn): h, w = Z.shape[0]//f, Z.shape[1]//f; return getattr(Z[:h*f, :w*f].reshape(h, f, w*f), fn)(1).reshape(h, w, f).__getattribute__(fn)(2)
def build(how):
    from skimage.segmentation import watershed
    from skimage.measure import find_contours
    with rasterio.open("data/dem/dem_z9_basin.tif") as r: Z = pool(r.read(1).astype("float32"), 2, "mean")
    g = Grid(2); Z = fill(Z, g, how); M = np.zeros(g.shape, np.int8); M[0] = M[-1] = M[:, 0] = M[:, -1] = 2
    i, j = g.ij(36.12, -113.99); M[i-6:i+7, j-6:j+7] = 2          # below the Grand Wash Cliffs
    for a, b in ((35.95, -111.40), (36.95, -111.45), (38.2, -109.9)): i, j = g.ij(a, b); M[i-3:i+4, j-3:j+4] = 1          # Little Colorado above Cameron, Lees Ferry lowland, Canyonlands
    lab = watershed(Z, M, connectivity=2) == 1; lab = ndi.binary_fill_holes(lab); l, n = ndi.label(lab); lab = l == np.bincount(l.ravel())[1:].argmax()+1
    c = max(find_contours(lab.astype("uint8"), .5), key=len); a = np.floor(c).astype(int); b = np.ceil(c).astype(int); ha, hb = Z[a[:, 0], a[:, 1]], Z[b[:, 0], b[:, 1]]; hi = np.where((ha >= hb)[:, None], a, b); h = np.maximum(ha, hb); k = g.k[a[:, 0]]; d = np.hypot(*np.diff(c, axis=0).T)*k[1:]; s = np.r_[0, np.cumsum(d)]
    zc = np.sort(Z[lab]); ar = np.broadcast_to((g.k**2)[:, None], g.shape)[lab]
    np.savez(TMP+how, Z=Z.astype("float32"), lab=lab, cell=hi, h=h, s=s, lat=g.lat[hi[:, 0]], lon=g.lon[hi[:, 1]])
    print(how, "area km2", round(ar.sum()), "rim km", round(s[-1]), "lowest", h.min(), g.lat[hi[h.argmin(), 0]], g.lon[hi[h.argmin(), 1]])
LV = np.arange(1700, 4001, 20)
def rim(how, part):
    g = Grid(2); q = np.load(TMP+how+".npz"); Z, c = q["Z"], q["cell"]; i, k = part; lv = LV[i::k]; ak = np.broadcast_to((g.k**2)[:, None], g.shape); A = np.zeros((len(lv), len(c)), "float32"); ID = np.zeros((len(lv), len(c)), np.int32)
    for n, L in enumerate(lv): l, m = ndi.label(Z >= L, np.ones((3, 3))); a = np.bincount(l.ravel(), ak.ravel()); a[0] = 0; ID[n] = l[c[:, 0], c[:, 1]]; A[n] = a[ID[n]]
    np.savez(f"{TMP}rim_{how}_{i}", lv=lv, A=A, ID=ID)
def necks(how, part, reach=25., f=2, box=None):
    from skimage.segmentation import watershed
    g = Grid(2*f); q = np.load(TMP+how+".npz"); Zf = q["Z"]; Z = pool(Zf, f, "min"); lab = pool(q["lab"].astype("uint8"), f, "max") > 0
    if box: (i0, j0), (i1, j1) = g.ij(box[3], box[0]), g.ij(box[1], box[2]); Z, lab = Z[i0:i1, j0:j1].copy(), lab[i0:i1, j0:j1].copy(); g.lat, g.lon, g.k, g.shape = g.lat[i0:i1], g.lon[j0:j1], g.k[i0:i1], Z.shape
    k = float(g.k[len(g.k)//2]); lv = np.arange(1500, 2821, 20) if box else np.arange(1740, 3801, 40)
    far = lambda m: ndi.distance_transform_edt(m)*k; di, do = far(lab), far(~lab); band = (di < reach) & (do < reach); ak = np.broadcast_to((g.k**2)[:, None], g.shape); i, n = part; out = []
    for L in lv[i::n]:
        w = Z < L; D = ndi.distance_transform_edt(w); M = np.zeros(Z.shape, np.int8); M[w & (di >= reach)] = 1; M[w & (do >= reach)] = 2; W = watershed(-D, M, mask=w, connectivity=2); B = (W == 1) & ndi.binary_dilation(W == 2, np.ones((3, 3))); hl, _ = ndi.label(~w, np.ones((3, 3))); ar = np.bincount(hl.ravel(), ak.ravel()); ar[0] = 0
        bl, m = ndi.label(B, np.ones((3, 3))); sl = ndi.find_objects(bl)
        for u in range(m):
            s = tuple(slice(max(x.start-2, 0), x.stop+2) for x in sl[u]); mine = bl[s] == u+1; dd = np.where(mine, D[s], -1); p = np.unravel_index(dd.argmax(), dd.shape); width = 2*float(dd.max())*g.k[s[0].start+p[0]]
            touch = np.unique(hl[s][ndi.binary_dilation(mine, np.ones((3, 3)), iterations=2)]); touch = [round(float(x)) for x in sorted(ar[touch[touch > 0]])[::-1][:3]]; zz = np.where(mine, Z[s], 9e9); v = np.unravel_index(zz.argmin(), zz.shape)
            out.append((int(L), round(float(g.lat[s[0].start+v[0]]), 3), round(float(g.lon[s[1].start+v[1]]), 3), round(float(zz.min())), round(width, 2), touch))
    json.dump(out, open(f"{TMP}{'near' if box else 'necks'}_{how}_{i}.json", "w"))
def sides(how):
    """At each mile of the route: highest level at which a body of 100 km2 or more stands within 2.5, 15 or 40 km of the river on each side.  Side: by the river's line, extended at both ends."""
    g = Grid(2); q = np.load(TMP+how+".npz"); (i0, j0), (i1, j1) = g.ij(37.35, -114.4), g.ij(34.9, -110.9); Z = q["Z"][i0:i1, j0:j1]; k = float(g.k[g.ij(36.2, -112)[0]]); d = np.load("data/dem/phase2_profile_modern.npz"); m = d["mile"] <= 226; la, lo = np.r_[np.array(MARBLE)[:-1, 0], d["lat"][m]], np.r_[np.array(MARBLE)[:-1, 1], d["lon"][m]]; mile = np.r_[-61., -38., -17., d["mile"][m]]
    ij = np.array([g.ij(a, b) for a, b in zip(la, lo)])-[i0, j0]; t = np.linspace(0, len(ij)-1, 40000); r = np.array([np.interp(t, np.arange(len(ij)), ij[:, u]) for u in (0, 1)]).round().astype(int); wall = np.zeros(Z.shape, bool); wall[r[0], r[1]] = True; wall[:r[0, 0]+1, r[1, 0]] = True; wall[r[0, -1], :r[1, -1]+1] = True; l, _ = ndi.label(~wall); north = l == l[2, 2]
    top = np.zeros(Z.shape, "float32")
    for L in range(1300, 2821, 20):
        b, _ = ndi.label(Z >= L, np.ones((3, 3))); a = np.bincount(b.ravel())*k*k; a[0] = 0; top[a[b] >= 100] = L
    out = []
    for M in range(-60, 226, 5):
        u = np.abs(mile-M).argmin(); y, x = ij[u]; e = [M, round(float(Z[y, x]))]
        for R in (2.5, 15, 40):
            n = int(R/k); s = (slice(max(y-n, 0), y+n+1), slice(max(x-n, 0), x+n+1)); yy, xx = np.ogrid[s]; c = (yy-y)**2+(xx-x)**2 <= n*n; e += [int(np.where(c & v[s], top[s], 0).max()) for v in (north, ~north)]
        out.append(e)
    json.dump(out, open(f"{TMP}sides_{how}.json", "w"))
if __name__ == "__main__":
    import time; t = time.time(); a = sys.argv; p = tuple(map(int, a[3].split("/"))) if len(a) > 3 else None; {"build": lambda: build(a[2]), "rim": lambda: rim(a[2], p), "necks": lambda: necks(a[2], p), "near": lambda: necks(a[2], p, f=1, box=(-114.4, 35.0, -110.6, 37.7)), "sides": lambda: sides(a[2])}[a[1]](); print(a[1:], round(time.time()-t), "s")
