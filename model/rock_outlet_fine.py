"""The best gaps on finer terrain (about 30 m; AWS tiles, zoom 12): narrowest section, its true shape, and rock height each side.  python -m model.rock_outlet_fine PART/PARTS
For each candidate the narrowest crossing at each level is found again in a box 24 km wide; the section is the ground along the straight line between the two walls there."""
import json, os, sys, numpy as np, rasterio
RE = 6378137.
from scipy import ndimage as ndi
from model.fetch_dem_z9 import mosaic
from model.rock_outlet import TMP, Grid, pool
from model.rock_outlet_list import rows_necks
def candidates():
    C = [(la, lo, z, L) for _, z, L, w, la, lo, _ in rows_necks("close10")]; from model.rock_outlet_list import gaps, load, km
    for d, z, L, w, la, lo in gaps(load("close10")):
        if d >= 100 and all(km(la, lo, c[0], c[1]) > 6 for c in C): C.append((la, lo, z, L))
    return C
def one(c, Q, g9, half=12.):
    from skimage.segmentation import watershed
    la, lo, z0, L0 = c; dl = half/111.2; dn = dl/np.cos(np.radians(la)); f = f"{TMP}z12_{la}_{lo}.npz"
    if not os.path.exists(f): M, w, n, px = mosaic(lo-dn, la-dl, lo+dn, la+dl, 12, 4); np.savez(f, M=np.round(M).astype("int16"), w=w, n=n, px=px)
    q = np.load(f); Z, w, n, px = pool(q["M"].astype("float32"), 2, "mean"), float(q["w"]), float(q["n"]), 2*float(q["px"]); R = 6378137.; lat = np.degrees(2*np.arctan(np.exp((n-(np.arange(Z.shape[0])+.5)*px)/R))-np.pi/2); lon = np.degrees((w+(np.arange(Z.shape[1])+.5)*px)/R); k = px*np.cos(np.radians(la))/1000
    I = np.clip(((g9.n-(n-(np.arange(Z.shape[0])+.5)*px))/g9.px).astype(int), 0, g9.shape[0]-1); J = np.clip(((w+(np.arange(Z.shape[1])+.5)*px-g9.w)/g9.px).astype(int), 0, g9.shape[1]-1); ci, cj = g9.ij(la, lo); h = int(55/g9.k[ci]); a0, b0 = max(ci-h, 0), max(cj-h, 0); s9 = (slice(a0, ci+h), slice(b0, cj+h)); Zc, lab = Q["Z"][s9].copy(), Q["lab"][s9].copy(); I, J = I-a0, J-b0; k9 = float(g9.k[ci]); di, do = (ndi.distance_transform_edt(m)*k9 for m in (lab, ~lab)); out = []
    reach = 25. if min(di.max(), do.max()) > 26 else 12.
    with rasterio.open('data/dem/dem_z9_basin.tif') as r_: low = pool(r_.read(1, window=((2*a0, 2*(a0+Zc.shape[0])), (2*b0, 2*(b0+Zc.shape[1])))).astype('float32'), 2, 'min')
    for L in range(L0-40, L0+321, 40):
        if L > L0 and len(out) > 1 and out[-1][1] is None and out[-2][1] is None: break
        w9 = Zc < L; D9 = ndi.distance_transform_edt(w9); M9 = np.zeros(Zc.shape, np.int8); M9[w9 & (di >= reach)] = 1; M9[w9 & (do >= reach)] = 2; W9 = watershed(-D9, M9, mask=w9, connectivity=2); edge = (W9 == 1) & ndi.binary_dilation(W9 == 2, np.ones((3, 3)))
        if not edge.any(): out.append((L, None)); continue
        away = ndi.distance_transform_edt(~edge)*k9 > 2.; T9 = W9*away; wet = Z < L; D = ndi.distance_transform_edt(wet)*k; M = (T9[np.ix_(I, J)]*wet).astype(np.int8)          # sides taken from the coarse map more than 2 km from the coarse crossing; the crossing itself is found again here
        if not ((M == 1).any() and (M == 2).any()): out.append((L, None)); continue
        W = watershed(-D, M, mask=wet, connectivity=2); B = (W == 1) & ndi.binary_dilation(W == 2, np.ones((3, 3))); bl, m = ndi.label(B, np.ones((3, 3)))
        if not m: out.append((L, None)); continue
        big, _ = ndi.label(Zc >= L, np.ones((3, 3))); ar = np.bincount(big.ravel(), np.full(Zc.size, k9*k9)); ar[0] = 0; own = big[np.ix_(I, J)]
        i9 = int((n-RE*np.log(np.tan(np.pi/4+np.radians(la)/2)))/px); j9 = int((np.radians(lo)*RE-w)/px); yy, xx = np.ogrid[:Z.shape[0], :Z.shape[1]]; off = np.hypot(yy-i9, xx-j9)*k
        u = min(range(1, m+1), key=lambda u: off[bl == u].min()); b = bl == u          # the crossing nearest the coarse one
        if off[b].min() > 5: out.append((L, None)); continue
        dd = np.where(b, D, -1); c0 = np.array(np.unravel_index(dd.argmax(), dd.shape), float); _, ix = ndi.distance_transform_edt(wet, return_indices=True); e1 = ix[:, int(c0[0]), int(c0[1])].astype(float); v0 = c0-e1; ang0 = np.arctan2(v0[0], v0[1]); t = np.arange(0, 12/k, .5); far = None
        for da in np.radians(np.arange(-60, 61, 5)):          # from the nearest wall through the middle, on to the shortest way to the other wall
            d_ = np.array([np.sin(ang0+da), np.cos(ang0+da)]); q_ = ndi.map_coordinates(Z, [c0[0]+d_[0]*t, c0[1]+d_[1]*t], order=1, mode="constant", cval=-1); hit = np.flatnonzero(q_ >= L)
            if len(hit) and (far is None or t[hit[0]] < far[0]): far = (t[hit[0]], c0+d_*t[hit[0]])
        if far is None: out.append((L, None)); continue
        far, far2 = e1, far[1]; v = far2-far; ln = max(np.hypot(*v), 1); v /= ln; t = np.arange(0, ln+.25, .5); sec = ndi.map_coordinates(Z, [far[0]+v[0]*t, far[1]+v[1]*t], order=1, mode="nearest"); z = float(sec.min()); p = np.clip((far+v*t[sec.argmin()]).round().astype(int), 0, np.array(Z.shape)-1); far, far2 = (np.clip(q_.round().astype(int), 0, np.array(Z.shape)-1) for q_ in (far, far2))
        body = []
        for s_ in (far, far2): y, x = s_; n_ = int(.7/k); s = (slice(max(y-n_, 0), y+n_+1), slice(max(x-n_, 0), x+n_+1)); ids = np.unique(own[s]); body.append(round(float(max([ar[i] for i in ids if i > 0], default=0))))
        yy9, xx9 = np.ogrid[:Zc.shape[0], :Zc.shape[1]]; cr = np.hypot(yy9-I[int(c0[0])], xx9-J[int(c0[1])])*k9; free = (Zc < L) & ~(ndi.binary_dilation(edge, np.ones((3, 3))) & (cr > max(4., ln*k)))          # the pass: lowest level at which inside and outside join through this opening alone
        s1, s2 = (W9 == 1) & (cr > 3) & (di > 0) & free, (W9 == 2) & (cr > 3) & (do > 0) & free; far1, far2_ = s1 & (di >= reach), s2 & (do >= reach); lo_, hi_ = float(sec.min()), float(L)
        def joined(l):
            t_, _ = ndi.label(free & (low < l), np.ones((3, 3))); A_, B_ = (np.unique(t_[x][t_[x] > 0]) for x in (far1, far2_)); return len(np.intersect1d(A_, B_)) > 0
        if joined(lo_+1): pas = lo_
        elif not joined(hi_): pas = None
        else:
            for _ in range(8): mid = (lo_+hi_)/2; lo_, hi_ = (lo_, mid) if joined(mid) else (mid, hi_)
            pas = hi_
        wid = lambda l: float((sec < l).sum()*.5*k*1000); fl = float(sec.min()); lv = np.arange(np.floor(fl), L+1, 5.); T = [wid(l) for l in lv]; dep = L-fl
        out.append((L, dict(floor=round(z), pass_m=pas and round(pas), at=[round(float(lat[p[0]]), 4), round(float(lon[p[1]]), 4)], ends=[[round(float(lat[a]), 4), round(float(lon[b_]), 4)] for a, b_ in (far, far2)], opening_m=round(wid(L)), floor_width_m=round(wid(fl+max(20, .1*dep))), mean_width_m=round(sum(T)*5/max(dep, 1)), openings=m, bodies_km2=body, section=[[round(float(a-fl)), round(b_)] for a, b_ in zip(lv[::2], T[::2])])))
    return out
if __name__ == "__main__":
    i, n = map(int, sys.argv[1].split("/")); C = candidates()[i::n]; Q = np.load(TMP+"close10.npz"); Q = {k: Q[k] for k in ("Z", "lab")}; g = Grid(2)
    json.dump([dict(coarse=c, levels=one(c, Q, g)) for c in C], open(f"{TMP}fine_{i}.json", "w"))
