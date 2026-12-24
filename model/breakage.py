"""Do the canyon's boulders survive the falls? (main document, Section 8.4)  ~1 min each, 6 processes:
  python -m model.breakage        impact speeds, block sizes, least water with and without breakage
  python -m model.breakage ens    120 random runs with the limestone included (no breakage): the success rate that model/one_drop.py and model/marble.py could not give

Measured (Gili et al. 2016): 56 limestone blocks, 0.2-4.8 m3, struck quarry ground at 12.5-16.9 m/s; 43% broke. Fragment volumes follow a power law, exponent 0.18-0.69.
Used here: a block breaks with chance 0.43 at a fall ONLY if it strikes at 12.5 m/s or more; no higher chance at higher speed.
  strict    blocks under 0.2 m3 never break again (smaller ones were not tested)
  extended  the same chance down to 0.1 m (an extrapolation)
Impact speed: the block rides a jet that slows to zero over its own thickness at the bed; the water drags on the block (cushioning). Drag 0.8, added mass 0.5: assumed.
RESULT: no water saved. The slope just below the leading fall sees blocks still nearly whole, and most of a broken block stays in its largest piece.
Not included: breakage of blocks by each other, loss of fine dust at impacts, blocks other than limestone (granite broke less often in the later tests)."""
import json, sys, numpy as np
G, YR = 9.81, 365.25*86400; VMIN, PB, B, TESTED = 12.5, .43, (.18, .69), .2

def impact(H, q, D, Cd=.8):
    """Speed (m/s) of a block of size D at the bed under a fall of height H (m), flow per width q (m2/s)."""
    V = np.sqrt(2*G*H); b = q/V; L = 4/3*(2.65+.5)*D/Cd; v, n = V, 2000                   # L: distance over which drag slows the block
    for x in np.linspace(b, 0, n): v = max(v-(v-V*x/b)*abs(v-V*x/b)/(v*L)*b/n, .1)
    return v
def sizes(D0, falls, floor, n=6000, seed=1):
    """Mass-median block size (m) after each fall. floor: smallest volume (m3) that can still break."""
    g = np.random.default_rng(seed); v = np.full(n, D0**3); m = np.ones(n); k = np.arange(1, 41); out = [D0]
    for _ in range(falls):
        hit = (g.random(len(v)) < PB) & (v >= floor); nv, nm = [v[~hit]], [m[~hit]]
        for a, w in zip(v[hit], m[hit]): f = k**(-1/g.uniform(*B)); f /= f.sum(); f = f[f > 1e-4]; nv.append(a*f); nm.append(w*f)
        v, m = np.concatenate(nv), np.concatenate(nm); i = np.argsort(v); c = np.cumsum(m[i]); out.append(float(v[i][np.searchsorted(c, c[-1]/2)]**(1/3)))
        if len(v) > 60000: j = g.choice(len(v), n, p=m/m.sum()); v, m = v[j], np.ones(n)
    return out
def fit(D0, floor, km=17.):
    """Size below the leading fall, and extra fining per m along the rapids (one 54 m fall every 11-23 km, one_drop.json; middle 17), over the first 5 falls."""
    s = sizes(D0, 6, floor); return dict(D=round(s[1], 3), split=float(f"{np.log(s[1]/s[6])/(5*km*1000):.2g}")), [round(x, 2) for x in s]
def least(a):
    import model.limestone as L
    nm, k = a; V = np.logspace(5.3, 6.3, 41); lo, hi = -1, 41
    while hi-lo > 1: m = (lo+hi)//2; lo, hi = (lo, m) if L.run(VF=V[m]*1e9, **k)["ends"] == "Lees Ferry" else (m, hi)
    return nm, float(f"{V[hi]:.2g}") if hi < 41 else None
def one(k):
    import model.limestone as L
    r = L.run(**k); return r["lake_yr"] is not None, r["lees_yr"] is not None

if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor
    import model.limestone as L
    OUT = "data/dem/breakage.json"; ST, stl = fit(.65, TESTED); EX, exl = fit(.65, 1e-3)
    if "ens" in sys.argv:
        n = 120; g = np.random.default_rng(11); u = lambda: (g.permutation(n)+g.random(n))/n; ln = lambda a, b: a+(b-a)*u(); lg = lambda a, b: a*(b/a)**u()
        P = dict(VF=lg(3e14, 1e15), tau=lg(1, 30)*YR, M=lg(.1, 1), a=ln(1.4, 5), Pc=lg(270, 1720), alpha=lg(.002, .05), D=lg(.3, 2), face=ln(9, 54), coarse=ln(.25, .6), sandy=ln(.25, .5), d=lg(1e-4, 1e-3)); J = [dict(land="today", **{k: float(v[i]) for k, v in P.items()}) for i in range(n)]
        with ProcessPoolExecutor(3, initializer=L.load) as e: r = np.array(list(e.map(one, J)))
        OUT = "data/dem/limestone_ensemble.json"; out = dict(setup="300,000-1,000,000 km3, all rock from the rim, limestone included, falls everywhere, no breakage; ranges as one_drop.ens", runs=n, reach_lake=int(r[:, 0].sum()), both_canyons=int(r[:, 1].sum()))
    else:
        q = {y: np.sqrt(4e14/(5*YR)*np.exp(-y/5))/3 for y in (0, 3, 6, 9)}; out = dict(impact_m_s={f"fall {H} m": {f"year {y}": round(impact(H, v, .65), 1) for y, v in q.items()} for H in (9, 20, 30, 54)})
        out["impact_drag_check_54m_year0"] = {str(cd): round(impact(54, q[0], .65, cd), 1) for cd in (.4, .8, 1.5)}; out["canyon_lake_8m_fall"] = [round(impact(8, v/53.5, .49), 1) for v in (380, 1500)]
        out["median_size_after_0-6_falls"] = dict(strict=stl, extended=exl); out["model_inputs"] = dict(strict=ST, extended=EX)
        C = {"valley": {}, "from rim": dict(land="today"), "from rim, no falls in limestone": dict(land="today", falls="none"), "from rim, plucking 0.3": dict(land="today", M=.3), "from rim, grinding 1%": dict(land="today", alpha=.01), **{f"from rim, drains over {y} yr": dict(land="today", tau=y*YR) for y in (2, 10, 15)}}
        J = [((n, b), {**k, **x}) for n, k in C.items() for b, x in (("no breakage", {}), ("strict", ST), ("extended", EX)) if x == {} or "drains" not in n]
        with ProcessPoolExecutor(4, initializer=L.load) as e: r = list(e.map(least, J))
        out["least_km3_both_canyons_limestone_included"] = {}
        for (n, b), v in r: out["least_km3_both_canyons_limestone_included"].setdefault(n, {})[b] = v
    print(json.dumps(out, indent=1)); json.dump(out, open(OUT, "w"), indent=1)
