"""Stress tests of 8.18 and 8.19.   python -m model.plug_checks flush | rain   (under 1 min each, 3 processes for rain)"""
import json, sys, numpy as np
if __name__ == "__main__":
    if sys.argv[1] == "flush":
        import model.plug_break as b; z, a, P, S = b.rim(); h, wd = P[:, 0], P[:, 1]; H = np.clip(b.TOP-h, 0, None); need = 2*H**2; tall = H > b.CREDIT; o = {}; sand0 = b.w.sand
        for nm, cap, sl, d in (("as run", .25, 1, .001), ("sand capped at 10%", .10, 1, .001), ("sand capped at 5%", .05, 1, .001), ("half the slope", .25, .5, .001), ("a quarter of the slope", .25, .25, .001), ("coarse sand 2 mm", .25, 1, .002), ("half slope, cap 5%, 2 mm", .05, .5, .002)):
            b.w.sand = lambda *q, cap=cap: np.minimum(sand0(*q), cap)
            for x in (20, 50, 100):
                s, _, lost, r = b.drain(z, a, P, S*sl, b.CREST, lambda L: L-h <= x, d=d); o[f"{nm}, {x} m"] = dict(sand_gone=round(float((np.minimum(s, need)*wd)[tall].sum()/(need*wd)[tall].sum()), 2), by_canyon_km3=r["by_canyon_km3"])
        b.w.sand = sand0
        for D in (.005, .01, .02, .03): _, gr, _, _ = b.drain(z, a, P, S, b.CREST, lambda L: L-h <= 50, D=D); o[f"gravel {D*1000:.0f} mm, 50 m"] = round(float((np.minimum(gr, need)*wd)[tall].sum()/(need*wd)[tall].sum()), 2)
    else:
        from concurrent.futures import ProcessPoolExecutor; import model.plug_then_rain as t, model.ledge as g, model.plugged as pl, model.limestone as L
        al = [tuple(q) for q in L.BASEMENT]; u = t.held(2700)[0]; J = {}
        for T, R in ((4., 14.9), (10., 9.5)):
            for p in (.05, .04): J[f"half step: 74 miles at {p}, plugs {T}, rain {R}"] = dict(pl.HELP, hold=T, rain=R, up=u, slow=al, pace=p, fine=.5)
            for n, k in (("blocks 0.65 m", dict(D=.65)), ("grinding 2%", dict(alpha=.02)), ("36% boulders", dict(coarse=.36, Dcoarse=.36)), ("half pace", dict(M=.5))): J[f"{n} too, plugs {T}, rain {R}, 74 miles at 0.05"] = {**pl.HELP, **dict(hold=T, rain=R, up=u, slow=al, pace=.05), **k}
        with ProcessPoolExecutor(4, initializer=g.load) as e: F = {n: e.submit(t.go, **k) for n, k in J.items()}; o = {n: {q: f.result()[q] for q in ("ends", "crest_yr", "all_cut_yr", "wall_miles", "ledge_miles_left")} for n, f in F.items()}
    json.dump(o, open(f"data/dem/plug_checks_{sys.argv[1]}.json", "w"), indent=1); [print(k, "|", v) for k, v in o.items()]
