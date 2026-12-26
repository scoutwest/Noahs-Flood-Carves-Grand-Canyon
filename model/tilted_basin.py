"""Could a tilting basin push the water out slowly?  (rules, fixed first, and results: notes/Rising basin test - rules and results.md)
python -m model.tilted_basin [processes]
model/rising_basin.py with a tilt hinged at the Kaibab outlet in place of an even rise. Every cell of the basin is lowered by grade x distance from the hinge toward 'az', times the share of the tilt still to come, and the level table is worked out afresh for each share."""
import json, sys, numpy as np, model.muddy as M, model.outlet as o, model.ledge as g, model.plugged as pl, model.catchment as c, model.rising_basin as rb
from scipy import ndimage as ndi
YR, HEAD, HINGE = M.YR, rb.HEAD, (36.2, -111.95); N = 21; B = {}
def rise(la, lo, grade, az, reach=1e9, even=0.):
    """Rise during the tilt, m, at a place; grade in m/km, reach in km."""
    d = (la-HINGE[0])*111.2*np.cos(np.radians(az))+(lo-HINGE[1])*111.2*np.cos(np.radians(37.5))*np.sin(np.radians(az)); return even+grade*np.minimum(d, reach)
def ground():
    if not B:
        D = c.load(); z, a, P = c.region(("colorado",), D); m = ndi.binary_fill_holes(D[1] == 1); LA, LO = np.meshgrid(D[2], D[3], indexing="ij"); B.update(z=z, a=a, P=P, la=LA[m], lo=LO[m])
    return B
def dams(**t):
    G = ground(); P = G["P"]; h = P[:, 0]-rise(P[:, 2], P[:, 3], **t); L = o.CREST+HEAD; w = h < L; i = h.argmin(); r = rise(G["la"], G["lo"], **t); V = c.store(G["z"]-r, G["a"], np.array([o.CREST, L]))/1e9
    return dict(tallest_m=round(L-h[i]), at=[round(float(P[i, 2]), 1), round(float(P[i, 3]), 1)], rim_km=round(P[w, 1].sum()/1e3), water_km3=round(V[1]), mean_rise_under_pool_m=round(float(np.average(r[G["z"]-r < L], weights=G["a"][G["z"]-r < L]))))
class Tilted(M.Muddy):
    def __init__(s, *a, tilt=None, T=3., reb=0., lag=3., **k):
        super().__init__(*a, **k); G = ground(); r = rise(G["la"], G["lo"], **tilt); lv = np.arange(-1500., 6000., 5.); s.V = np.r_[0., np.geomspace(1e9, 3e15, 1500)]; s.G = []
        for f in np.linspace(0, 1, N): z = G["z"]-f*r; q = c.store(z, G["a"], lv); u = q > 0; s.G.append(np.interp(s.V, np.r_[0., q[u]], np.r_[z.min(), lv[u]])+1e-6*np.arange(len(s.V)))
        s.G = np.array(s.G); s.T_, s.reb, s.lag, s.up = T, reb, lag, 0.; s.set(); s.v = s.v0 = float(np.interp(o.CREST+HEAD, s.g, s.V)); s.H0 = 50.
    def set(s): f = max(1-s.t/(s.T_*YR), 0.)*(N-1); i = min(int(f), N-2); s.g = s.G[i]+(f-i)*(s.G[i+1]-s.G[i])-(s.reb-s.up)
    def flow(s, z, X): s.set(); return super().flow(z, X)
    def advance(s, z, dt):
        t = s.t; s.t = t+dt; s.set(); s.t = t; z = super().advance(z, dt)
        if s.reb: s.up += (s.reb*(1-s.v/s.v0)-s.up)*(1-np.exp(-dt/(s.lag*YR)))
        return z
def one(a):
    n, k = a; k = dict(k); M.WEAR.clear(); M.patch(k.pop("mud", 0.)); fine = k.pop("fine", 1.); kw = {q: k.pop(q) for q in ("tilt", "T", "reb", "lag") if q in k}; k["Pc"] = 930./M.rel(M.MUD)
    O = Tilted(p=dict(k), lakes=0, basin="doc", level=3000., b=5000., walls="plug", **kw); v0 = O.v; r = g.run(land="today", outlet=O, tmax=8., dtm=2.*fine, cfl=.5*fine, **k); H = np.array(O.log)
    return n, dict(ends=r["ends"], miles=r["wall_miles"], yr=round(float(r["all_cut_yr"]), 2) if r["all_cut_yr"] else None, crest_yr=r["crest_yr"], peak_Mm3s=round(float(H[:, 2].max()/1e6), 1), start_km3=round(v0/1e9), out_km3=round(O.out/1e9))
def jobs():
    H = pl.HELP; S = dict(H, alpha=.024); t = lambda g_=1.9, az=0., **k: dict(grade=g_, az=az, **k); J = {"check: even 707 m, 2 yr, mud 10%": dict(H, tilt=t(0., even=707.), T=2., mud=.1)}
    J |= {f"1.9 N | {T:g} yr | helpful | mud {m:.0%}": dict(H, tilt=t(), T=T, mud=m) for T in (2., 4., 10., 30.) for m in (0., .1, .2)}
    J |= {f"1.9 N | {T:g} yr | 0.3 m, 2.4% | mud 20%": dict(S, tilt=t(), T=T, mud=.2) for T in (2., 4., 10.)}
    J |= {f"1.9 {n} | {T:g} yr | helpful | mud {m:.0%}": dict(H, tilt=t(az=a), T=T, mud=m) for n, a in (("NNE", 22.), ("NE", 45.)) for T in (2., 4., 10.) for m in (.1, .2)}
    J |= {f"3.8 N | {T:g} yr | helpful | mud {m:.0%}": dict(H, tilt=t(3.8), T=T, mud=m) for T in (4., 10.) for m in (.1, .2)}
    J |= {f"1.9 N, reach {R:.0f} km | {T:g} yr | helpful | mud 20%": dict(H, tilt=t(reach=R), T=T, mud=.2) for R in (200., 400.) for T in (4., 10.)}
    J |= {f"1.9 N + half rebound | {T:g} yr | {n} | mud {m:.0%}": dict(k, tilt=t(), T=T, mud=m, reb=r) for T in (4., 10.) for n, k in (("helpful", H), ("0.3 m, 2.4%", S)) for m, r in ((.1, 172.), (.2, 200.))}
    J |= {f"1.9 N, never tilts | helpful | mud {m:.0%}": dict(H, tilt=t(), T=1e6, mud=m) for m in (.1, .2)}
    J |= {f"1.9 N | {T:g} yr | helpful | mud 10%": dict(H, tilt=t(), T=T, mud=.1) for T in (6., 15., 20.)} | {f"1.9 N | {T:g} yr | 0.3 m, {al:.1%} | mud {m:.0%}": dict(H, alpha=al, tilt=t(), T=T, mud=m) for T, al, m in ((10., .024, .1), (20., .024, .1), (10., .018, .2), (20., .018, .2), (20., .024, .2), (10., .008, .2))}
    J |= {f"1.9 N, reach 400 km | {T:g} yr | helpful | mud 10%": dict(H, tilt=t(reach=400.), T=T, mud=.1) for T in (10., 20.)} | {f"1.9 N, reach 400 km | 10 yr | 0.3 m, 2.4% | mud 20%": dict(S, tilt=t(reach=400.), T=10., mud=.2)}
    J |= {f"half step | 1.9 N | 10 yr | helpful | mud 10%": dict(H, tilt=t(), T=10., mud=.1, fine=.5)}
    return J | {f"half step | 1.9 N | 4 yr | helpful | mud {m:.0%}": dict(H, tilt=t(), T=4., mud=m, fine=.5) for m in (.1, .2)}
if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor
    D = {n: dams(**k) for n, k in {"no tilt, 2313 m": dict(grade=0., az=0.), **{f"{g_} {n}": dict(grade=g_, az=a) for g_ in (1.9, 3.8) for n, a in (("N", 0.), ("NNE", 22.), ("NE", 45.))}, **{f"1.9 N, reach {R} km": dict(grade=1.9, az=0., reach=R) for R in (200, 400)}, "1.9 N + half rebound, rim sinks too": dict(grade=1.9, az=0., even=200.), "1.9 N, reach 400 km + half rebound, rim sinks too": dict(grade=1.9, az=0., reach=400., even=200.)}.items()}
    for n, v in D.items(): print("dams |", n, "|", v)
    import os; f = "data/dem/tilted_basin.json"; old = json.load(open(f))["runs"] if os.path.exists(f) else {}          # runs already saved are kept: delete the file to run everything afresh
    with ProcessPoolExecutor(int(sys.argv[1]) if len(sys.argv) > 1 else 6, initializer=M.start) as e: r = dict(e.map(one, [(n, k) for n, k in jobs().items() if n not in old])); r = old | r
    for n, v in r.items(): print(n, "|", *(f"{a}={x}" for a, x in v.items()))
    json.dump(dict(dams=D, runs=r), open("data/dem/tilted_basin.json", "w"), indent=1)
