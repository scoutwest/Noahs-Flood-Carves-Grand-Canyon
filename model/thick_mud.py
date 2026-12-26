"""Could settled, thicker mud far from the outlet creep out slowly enough?  Hand estimate, not a model run.  (notes/Mud test - rules and results.md, last section)   python -m model.thick_mud   a few seconds
Mud settles into one layer. The clear water on top is taken as gone. The layer drains to the outlet over L = 300 km through a front B = 200 km wide (both assumed), as Bingham mud (yield stress Y, viscosity mu) on its own surface slope h/L.
Never faster than free flow through a 5 km washed-open outlet. Rule, fixed first: help needs 54,000 km3 (8.22) leaving over a year or more for half, with a stickiness that has been measured in real mud."""
import numpy as np, model.log_plugs as p, model.catchment as c
G, L, B, CREST, DAY = 9.81, 300e3, 200e3, 2293., 86400.
def pool(): z, a, _, _ = p.basin(); lv = np.arange(1700., 3001., 5.); return lv, c.store(z, a, lv)
def drain(top, C, mu, Y, lv, V):
    rho = 1000+1650*C; l = np.linspace(top, CREST+1, 800); v = np.interp(l, lv, V); h = .5*(l[1:]+l[:-1])-CREST; tb = rho*G*h*h/L; r = np.minimum(Y/tb, 1)
    q = np.minimum(B*rho*G*h**3*(h/L)/(3*mu)*(1-1.5*r+.5*r**3), 1.704*h**1.5*5000); dv = -np.diff(v); ok = q > 0; t = np.cumsum(np.where(ok, dv/np.where(ok, q, 1), 0)); out = np.cumsum(dv*ok)
    return float(np.interp(.5*out[-1], out, t)/DAY) if out[-1] else None, out[-1]/1e9, (dv.sum()-out[-1])/1e9
if __name__ == "__main__":
    lv, V = pool(); full, crest = np.interp([3000., CREST], lv, V)
    for m in (.1, .2):
        S = m*full; print(f"\nmud {m:.0%}: solids {S/1e9:.0f} km3 of a {full/1e9:.0f} km3 pool")
        for C in (.3, .4, .5):
            vol = min(S/C, full); top = float(np.interp(vol, V, lv)); print(f"  settled to {C:.0%}: layer {vol/1e9:.0f} km3, holding {vol*(1-C)/1e9:.0f} km3 of water; top at {top:.0f} m; above the crest {max(vol-crest, 0)/1e9:.0f} km3")
            if top > CREST+5:
                print("     half gone, days (km3 that leave / stay stuck):", {f"mu {mu:g} Pa s, yield {Y:g} Pa": "%s (%.0f/%.0f)"%(None if (d := drain(top, C, mu, Y, lv, V))[0] is None else round(d[0], 1), d[1], d[2]) for mu, Y in ((5, 90), (5, 700), (1e3, 700), (1e5, 0), (1e6, 0), (1e7, 0))})
                g = np.logspace(2, 10, 400); T = [drain(top, C, x, 0, lv, V)[0] for x in g]; print("     stickiness for half in 1 and 3 years, Pa s: %.1e, %.1e"%tuple(np.interp([365, 1095], T, g)))
    print("\nsettling through 700 m, days:", {n: round(700/(w*1e-3)/DAY) for n, w in (("clay 3.5% by volume, .028 mm/s", .028), ("silt 20 micron, 20% mud, .36 x (1-.2)^4.65 mm/s", .36*.8**4.65))})
