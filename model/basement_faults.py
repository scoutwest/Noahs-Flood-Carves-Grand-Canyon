"""How much of the basement ledge is broken by mapped faults, and is our flood as strong there as the floods at Copeton and Dartmouth dams?  Results: notes/Broken rock on the ledge - faults, cracks and two dams.md
python -m model.basement_faults     a few seconds. Results: data/dem/basement_faults.json
Faults: USGS digital maps I-2688, I-2766 and SIM 2900 (refs/basement), all fault lines, certain, approximate, inferred and concealed. River: this project's line, a median 30 m from the mapped river edge, so widths under 50 m are rough.
A crossing is a run of river points within 15 m of a fault; runs less than 150 m apart count once."""
import json, numpy as np, shapefile
from model.basement import river
from model.scour_depth import gather
B = "refs/basement/"; SRC = ((B+"i2688/shapefiles/gcglg", "LTYPE"), (B+"i2766/mtr_shapefiles_v1.2/mtrglg_arc", "LTYPE100K"), (B+"sim2900/ps_shapefiles_v1.1/psglg_arc", "LTYPE"))
GORGE = {"upper": (18., 52.), "lower": (162., 202.)}          # model miles; river mile = +61.5
def faults():
    o = []
    for f, t in SRC:
        r = shapefile.Reader(f, encoding="latin1")
        for s, a in zip(r.iterShapes(), r.iterRecords()):
            if "flt" in str(a[t]) or "fault" in str(a[t]): P = s.points; q = list(s.parts)+[len(P)]; o += [(*P[k], *P[k+1]) for i, j in zip(q[:-1], q[1:]) for k in range(i, j-1)]
    return np.array(o)
def dist(px, py, A): ax, ay, bx, by = A.T; vx, vy = bx-ax, by-ay; u = np.clip(((px-ax)*vx+(py-ay)*vy)/np.maximum(vx*vx+vy*vy, 1e-9), 0, 1); return np.hypot(px-ax-u*vx, py-ay-u*vy)
if __name__ == "__main__":
    m, x, y, flow = river(); F = faults(); out = {}; hit = {}
    for n, (a, b) in GORGE.items():
        d = np.arange(a, b, 10/1609.344); X, Y = np.interp(d, m, x), np.interp(d, m, y); g = np.arange(0, len(d), 20); fl = np.interp(np.arange(len(d)), g, np.unwrap(np.radians([flow(d[i]) for i in g])))
        A = F[(np.maximum(F[:, 0], F[:, 2]) > X.min()-500) & (np.minimum(F[:, 0], F[:, 2]) < X.max()+500) & (np.maximum(F[:, 1], F[:, 3]) > Y.min()-500) & (np.minimum(F[:, 1], F[:, 3]) < Y.max()+500)]
        D = np.array([dist(p, q, A) for p, q in zip(X, Y)]); near = D.min(1); along = np.where(np.abs(np.degrees(np.arcsin(np.sin(np.arctan2(A[:, 2]-A[:, 0], A[:, 3]-A[:, 1])[None]-fl[:, None])))) <= 30, D, 1e9).min(1)
        c = np.flatnonzero(near <= 15); cr = [round(float(d[q].mean())+61.5, 1) for q in np.split(c, np.flatnonzero(np.diff(c) > 15)+1)]; hit[n] = near, along
        out[n] = dict({f"within {w} m": round(float((near <= w).mean()), 3) for w in (50, 100, 225)}, **{f"fault along the river within {w} m": round(float((along <= w).mean()), 3) for w in (50, 100, 225)}, crossings_river_mile=cr, longest_gap_mi=round(float(np.diff([a+61.5, *cr, b+61.5]).max()), 1))
    for i, k in ((0, "any fault"), (1, "fault along the river")): v = np.concatenate([hit[n][i] for n in GORGE]); out[f"both gorges, {k}"] = {f"within {w} m": round(float((v <= w).mean()), 3) for w in (50, 100, 225)}
    # power on the bed, kW/m2, our flood behind the main fall: 530 m2/s, 43 m deep, slope 0.0013, 10 and 20 percent mud; in a 450 m slot 0-100 m deep; at a 54 m fall spent over 100 m
    g_ = [gather(530, 43.3, z)[1] for z in range(101)]; P = [r*9.81*530*.0013 for r in (1.165, 1.33)]
    out["our flood, kW per m2"] = {"wide river": [round(p, 1) for p in P], "slot, mean over 0-100 m": [round(p*float(np.mean(g_)), 1) for p in P], "slot 100 m deep": [round(p*g_[-1], 1) for p in P], "54 m fall over 100 m": [round(r*9.81*530*54/100) for r in (1.165, 1.33)]}
    out["Copeton slot, mean of each 1976 flood"] = [[round(.52*v) for v in (32, 37)], [round(.39*v) for v in (73, 84)]]          # thesis Table B.5 at peak flow, scaled by mean/peak flow
    json.dump(out, open("data/dem/basement_faults.json", "w"), indent=1); [print(k, v) for k, v in out.items()]
