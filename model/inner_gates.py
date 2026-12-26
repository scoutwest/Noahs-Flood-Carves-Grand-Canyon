"""Do rock gorges inside the reservoir hold water back?  (rules, fixed first, and results: notes/Inner gates test - rules and results.md)   python -m model.inner_gates   about 1 min, 6 processes
For each inner bowl and water level: the narrowest place between it and the Glen Canyon lowland, as a minimum cut (scipy maximum flow on a ~2 km grid, floors from ~370 m terrain).
Each cell passes at most critical flow over its floor, 1.704 h^1.5 per metre of width. Time to empty = sum of (volume between levels) / (flow at that level), with nothing standing below."""
import json, numpy as np, rasterio, model.catchment as c
from scipy import ndimage as ndi
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import maximum_flow, breadth_first_order
CREST, YR = 2293., 3.156e7; F = 5
BOWLS = {"Green River Basin, Wyoming": (41.6, -109.6), "Uinta Basin": (40.15, -109.7), "Grand Valley": (39.1, -108.6), "Middle Park": (40.05, -106.4), "Gunnison and Uncompahgre": (38.6, -107.95), "San Juan Basin": (36.7, -108.2), "Little Colorado": (34.95, -110.3)}
OUT = (36.95, -111.35); LV = np.arange(2300., 3001., 100.)
def grid(how):
    r = rasterio.open("data/dem/dem_12as_upper_basin.tif"); Z = r.read(1).astype(float); s = r.res[0]
    if how == "uncut": n = (2*int(round(5/(s*111.2)))+1, 2*int(round(5/(s*111.2*.77)))+1); cl = ndi.minimum_filter(ndi.maximum_filter(Z, n), n); Z = np.where(cl-Z > 100, cl, Z)
    h, w = Z.shape[0]//F, Z.shape[1]//F; B = Z[:h*F, :w*F].reshape(h, F, w*F).swapaxes(0, 0).reshape(h, F, w, F).transpose(0, 2, 1, 3).reshape(h, w, F*F)
    la, lo = r.bounds.top-(np.arange(h)+.5)*F*s, r.bounds.left+(np.arange(w)+.5)*F*s; _, lab, lt, ln, _ = c.load(); near = lambda g, v: np.abs(np.asarray(g)[None]-v[:, None]).argmin(1)
    m = ndi.binary_fill_holes(lab == 1)[np.ix_(near(lt, la), near(ln, lo))]; west = (la[:, None] < 36.95) & (la[:, None] > 35.3) & (lo[None] < -111.95); return B, m & ~west, la, lo, F*s*111200*np.cos(np.radians(la)), F*s*111200
def one(a):
    how, name = a; B, m, la, lo, dx, dy = grid(how); h, w = m.shape; ij = lambda p: (int(np.abs(la-p[0]).argmin()), int(np.abs(lo-p[1]).argmin())); area = (dx*dy)[:, None]/(F*F); rows = []
    for L in LV:
        d = np.clip(L-B, 0, None); q = 1.704*(d**1.5).mean(2)*np.minimum(dx, dy)[:, None]*m; wet = q > 0; s, t = ij(BOWLS[name]), ij(OUT)
        lb, _ = ndi.label(wet, np.ones((3, 3))); W = lambda p: (np.hypot((la[:, None]-p[0])*111, (lo[None]-p[1])*86) < 12) & wet          # a 12 km patch round each point, so the patch itself is not the narrows
        A, T = W(BOWLS[name]), W(OUT); js = set(lb[A]) & set(lb[T])
        if not A.any() or not js: rows.append((L, 0., float((np.clip(L-np.maximum(B, CREST), 0, None).sum(2)*area*(np.isin(lb, list(set(lb[A])-{0})))).sum()/1e9) if A.any() else 0., None, None)); continue
        n = h*w; I = np.arange(n).reshape(h, w); u, v, k = [I[wet]], [I[wet]+n], [np.maximum(q[wet]/10, 1)]          # units of 10 m3/s
        for di, dj in ((0, 1), (1, 0), (0, -1), (-1, 0)):
            a0 = wet & np.roll(wet, (-di, -dj), (0, 1)); a0[-1 if di > 0 else 0] &= di == 0; a0[:, -1 if dj > 0 else 0] &= dj == 0; u.append(I[a0]+n); v.append(np.roll(I, (-di, -dj), (0, 1))[a0]); k.append(np.full(a0.sum(), 2e9))
        S, E = 2*n, 2*n+1; u += [np.full(A.sum(), S), I[T]+n]; v += [I[A], np.full(T.sum(), E)]; k += [np.full(A.sum(), 2e9), np.full(T.sum(), 2e9)]
        C = coo_matrix((np.concatenate(k).astype(np.int32), (np.concatenate(u), np.concatenate(v))), shape=(2*n+2,)*2).tocsr(); f = maximum_flow(C, S, E); R = C-f.flow; R.data[R.data < 0] = 0; R.eliminate_zeros(); r = np.zeros(2*n+2, bool); r[breadth_first_order(R, S, return_predecessors=False)] = True
        b = r[:n].reshape(h, w); cut = b & ~r[n:2*n].reshape(h, w); y, x = np.where(cut)
        rows.append((L, f.flow_value*10., float((np.clip(L-np.maximum(B, CREST), 0, None).sum(2)*area*b).sum()/1e9), round(float(len(y)*np.sqrt(dx.mean()*dy)/1000), 1), [round(float(la[y].mean()), 2), round(float(lo[x].mean()), 2)] if len(y) else None))
    V = np.maximum.accumulate([r[2] for r in rows]); Q = np.array([r[1] for r in rows]); o = dict(water_above_crest_km3=round(V[-1]), levels={int(r[0]): dict(flow_Mm3s=round(r[1]/1e6, 3), behind_km3=round(r[2]), narrows_km=r[3], at=r[4]) for r in rows})
    ok = Q > 0; o["shut_below_m"] = int(LV[ok].min()) if ok.any() and not ok.all() else ("shut" if not ok.any() else None); i = int(np.argmax(ok)) if ok.any() else len(LV)-1; dt = [(V[j+1]-V[j])*1e9/np.sqrt(Q[j]*Q[j+1]) for j in range(i, len(LV)-1)]; T = np.cumsum(dt[::-1]); out = V[-1]-V[::-1][1:len(T)+1]
    o["flows_freely_km3"] = round(V[-1]-V[i]); o["trapped_behind_sill_km3"] = round(V[i]) if i or not ok.any() else 0; o["days_to_let_out_half"] = round(float(np.interp(.5*(V[-1]-V[i]), np.r_[0, out], np.r_[0, T]))/86400, 1) if len(T) else None; o["days_for_90_percent"] = round(float(np.interp(.9*(V[-1]-V[i]), np.r_[0, out], np.r_[0, T]))/86400, 1) if len(T) else None
    return f"{how} | {name}", o
if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(6) as e: out = dict(e.map(one, [(h, b) for h in ("today", "uncut") for b in BOWLS]))
    json.dump(out, open("data/dem/inner_gates.json", "w"), indent=1)
    for k, v in out.items(): print(k, {a: b for a, b in v.items() if a != "levels"}); print("   ", {l: (d["flow_Mm3s"], d["behind_km3"], d["narrows_km"], d["at"]) for l, d in v["levels"].items()})
