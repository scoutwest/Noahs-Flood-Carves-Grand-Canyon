"""Which stretches of the plateau's rim let the water out, and which would have to have been higher?  ~1 min, 4 processes: python -m model.rim_sectors"""
import json, numpy as np
import model.drain_logs as d, model.falling_sea as s
SEC = ("west (Grand Wash to High Plateaus)", "south (Mogollon Rim)", "east (New Mexico, Rio Grande side)", "northeast (Colorado Rockies)", "north (Uinta, Wyoming)")
def sector(P):
    """0-4 by position of the pass: lat, lon."""
    la, lo = P[:, 2], P[:, 3]; r = np.full(len(P), 0)
    r[(la < 36.0) & (lo < -109.0)] = 1; r[(la < 37.2) & (lo >= -109.0)] = 2; r[(la >= 37.2) & (lo > -108.6)] = 3; r[(la >= 39.9) & (lo <= -108.6)] = 4; return r
def job(a):
    nm, seal, kv, L0 = a; z, ar, P = d.basin(); q = ~np.isin(sector(P), seal); return nm, s.run((z, ar, P[q]), L0, .6, kv, 1., n=1500)
if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor
    z, ar, P = d.basin(); r = sector(P); out = dict(sectors={})
    for i, n in enumerate(SEC):
        h, w = P[r == i, 0], P[r == i, 1]/1e3; k = np.argmin(h); out["sectors"][n] = dict(rim_km=round(w.sum()), lowest_m=round(h.min()), at=[round(v, 2) for v in P[r == i][k, 2:]], km_below={str(v): round(w[h < v].sum()) for v in (2000, 2200, 2500, 3000, 3650)}, mean_rise_to_3000_m=round(float((np.clip(3000-h, 0, None)*w).sum()/w[h < 3000].sum())))
    J = [("none sealed, valley 1x", (), 1, 3000.), ("none sealed, valley 50x", (), 50, 3000.)]+[(f"only {n} left open, valley 50x", tuple(j for j in range(5) if j != i), 50, 3000.) for i, n in enumerate(SEC)]+[("west+south sealed, valley 50x", (0, 1), 50, 3000.), ("west+south+east sealed, valley 50x", (0, 1, 2), 50, 3000.), ("all sealed, valley 50x", (0, 1, 2, 3, 4), 50, 3000.)]
    J += [(f"west+south+east sealed, start {L} m, valley 50x", (0, 1, 2), 50, float(L)) for L in (2200, 2500)]
    with ProcessPoolExecutor(4) as e: out["runs"] = dict(e.map(job, J))
    print(json.dumps(out, indent=1)); json.dump(out, open("data/dem/rim_sectors.json", "w"), indent=1)
