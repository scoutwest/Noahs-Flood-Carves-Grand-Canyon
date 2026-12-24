"""Would a wetter river clear the lava dams?  (main document, Section 8.8)  about 10 s: python -m model.lava_wet
model/lava_dams.py's sum with the measured pre-dam daily flows multiplied by 1-10. Width 100 m as there, or growing as 3 x flow^0.5. Grinding 2 percent per km."""
import json, numpy as np, model.lava_dams as l, model.one_drop as o
V = np.array([d[1] or l.VMISS for d in l.DAMS.values()]); H = [d[0] or 300. for d in l.DAMS.values()]; DS = (.1, .15, .2, .3, .5)
B = json.load(open("data/dem/gauge_grand_canyon_predam.json"))["bins"]; Q = np.array([b["flow_m3_s"] for b in B]); s = np.array([b["share_of_days"] for b in B])
def years(m, wide):
    q = Q*m; W = np.maximum(100., 3*np.sqrt(q)) if wide else np.full(len(q), 100.); g = np.meshgrid(q/W, H, DS, indexing="ij"); f = o.ramp(g[0], .02, g[1], g[2], .0015, 200, 12, 32)[0]*W[:, None, None]*l.YR/1e9
    return {f"{d} m": float(f"{y:.2g}") for d, y in zip(DS, (V[:, None]/np.maximum(np.tensordot(s, f, 1), 1e-12)).sum(0))}
if __name__ == "__main__":
    out = {f"flows x{m}, width {'grows' if w else '100 m'}": years(m, w) for w in (False, True) for m in (1, 2, 3, 5, 10)}; out["largest_daily_flow_m3_s"] = float(Q.max())
    json.dump(out, open("data/dem/lava_wet.json", "w"), indent=1); [print(k, v) for k, v in out.items()]
