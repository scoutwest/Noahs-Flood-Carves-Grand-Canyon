"""Could a valley floor at about 1,700 m have crossed the Kaibab?  (main document, Section 8.13)  under 1 min each: python -m model.kaibab_valley coarse | fine | lees
Rule fixed before running: RULED OUT if rock standing today at the floor's level leaves less room than the flood's own width, 3 x 300,000^0.5 = 1.64 km.
A fit is ROOM ONLY, not evidence: today's canyon may simply have removed the proof.
Method: every point of today's land above the level is rock the valley cannot have removed, buttes included. Among all ways through the land below that level, find the one whose narrowest place is widest.
Any width found is an upper limit, and only if the land has not moved. Where a level opens dead-end side pockets the reported place is unreliable; the width is not. Widths use straight-line distance to the nearest higher ground, so they are good to about two cells."""
import json, sys, numpy as np, rasterio
from scipy import ndimage as ndi
P = dict(cameron=(35.88, -111.42), confluence=(36.141, -111.816), lees_ferry=(36.86, -111.60), cliffs=(36.125, -113.975), east_end=(36.3, -112.38), telegraph=(37.0659, -112.1563))
FLOW = 3*np.sqrt(3e5)/1000
def grid(f, south=35.8, corridor=20.):
    """Land within 'corridor' km of today's river (Lees Ferry to the cliffs) or on the lake side east of 111.9 W; everything else is closed, so no path can slip round through Utah."""
    r = rasterio.open(f); s = r.res[0]; b = r.bounds; n = int(round((b.top-max(south, b.bottom))/s)); Z = r.read(1)[:n].astype(float); Z[Z < -100] = 9999; c = (s*111.32, s*111.32*np.cos(np.radians(36.2)))
    d = np.load("data/dem/phase2_profile_modern.npz"); q = d["mile"] <= 226; la, lo = d["lat"][q], d["lon"][q]; k = np.linspace(0, len(la)-1, 4000); la, lo = np.interp(k, np.arange(len(la)), la), np.interp(k, np.arange(len(lo)), lo)
    M = np.ones(Z.shape, bool); y, x = ((b.top-la)/s).astype(int), ((lo-b.left)/s).astype(int); g = (y >= 0) & (y < n) & (x >= 0) & (x < Z.shape[1]); M[y[g], x[g]] = False; far = ndi.distance_transform_edt(M, sampling=c) > corridor
    lat = b.top-(np.arange(n)+.5)*s; lon = b.left+(np.arange(Z.shape[1])+.5)*s; east = (lon[None, :] > -111.9) & (lon[None, :] < -111.2) & (lat[:, None] < 36.95); Z[far & ~east] = 9999
    return Z, s, b, c
def node(p, g):
    """Cell of a named point: the lowest ground within about 2 km."""
    Z, s, b, c = g; i, j = int((b.top-P[p][0])/s), int((P[p][1]-b.left)/s); k = max(int(2/c[0]), 2); w = Z[max(i-k, 0):i+k+1, max(j-k, 0):j+k+1]; a = np.unravel_index(w.argmin(), w.shape); return max(i-k, 0)+a[0], max(j-k, 0)+a[1]
def widest(g, level, a, b):
    """Widest floor (km) that fits all the way from a to b on land below the level, and where it pinches."""
    Z, s, bd, c = g; low = Z <= level; d = ndi.distance_transform_edt(low, sampling=c); A, B = node(a, g), node(b, g); eight = np.ones((3, 3))
    def near(l, q): k = max(int(6/c[0]), 2); w = l[max(q[0]-k, 0):q[0]+k+1, max(q[1]-k, 0):q[1]+k+1]; return set(np.unique(w[w > 0]))          # the path may start anywhere within 6 km of the named point
    def ok(w): l, _ = ndi.label(d >= max(w/2, 1e-9), eight); return near(l, A) & near(l, B)
    if not ok(0): return 0., None
    lo, hi = 0., 60.
    for _ in range(14): m = (lo+hi)/2; lo, hi = (m, hi) if ok(m) else (lo, m)
    l, _ = ndi.label(d >= hi/2*1.002, eight); l2, _ = ndi.label(d >= lo/2, eight); keep = np.isin(l2, list(near(l2, A) & near(l2, B))); sa = np.isin(l, list(near(l, A))); da = ndi.distance_transform_edt(~sa, sampling=c); fa = ndi.label(keep & ~sa, eight)[0]
    # the pinch is the piece of the just-fitting path that joins the start's side to the rest: its lowest clearance next to the start's side
    q = keep & ~sa & (da < 3*c[0]) & (d < hi/2*1.01); y = np.argwhere(q); at = sorted({(round(float(bd.top-(u+.5)*s), 2), round(float(bd.left+(v+.5)*s), 2)) for u, v in y}); return round((lo+hi)/2, 2), at[:4]
if __name__ == "__main__":
    part = sys.argv[1]; fine = part != "coarse"; g = grid(dict(coarse="data/dem/dem_6as_full_v2.tif", fine="data/dem/dem_1as_east_kaibab.tif", lees="data/dem/dem_1as_merged_ns.tif")[part], south=35.9 if part == "lees" else 35.8); out = dict(flow_width_km=round(FLOW, 2), cell_km=round(g[3][0], 3))
    J = [("lees_ferry", "confluence")] if part == "lees" else [("cameron", "confluence"), ("confluence", "east_end")] if fine else [("confluence", "cliffs"), ("cameron", "confluence"), ("lees_ferry", "confluence"), ("lees_ferry", "cliffs")]
    P["east_end"] = (36.237, -112.36)
    for a, b in J:
        out[f"{a} to {b}"] = {str(l): widest(g, l, a, b) for l in ((1690, 1715) if fine else (1500, 1600, 1690, 1715, 1800))}; print(f"{a} to {b}", out[f"{a} to {b}"], flush=True)
    json.dump(out, open(f"data/dem/kaibab_valley_{sys.argv[1]}.json", "w"), indent=1)
