"""Could the plugs have broken within the four years, then washed away?  Ray's idea.  (main document, Section 8.18)   about 15 s: python -m model.plug_break

RULE, fixed before running (it adds a process that 8.16 left out, a break-out flood; it does not change 8.16's own rule or its 0.1 m a year):
  A  EARLIEST BREAK  the overview run (2,700 m, helpful rock, 10 m of rain, 4 years) must still finish after the water behind a broken plug is lost.
  B  FLUSH           plugs over 437 m tall (those 8.16 counts against us) must lose at least 90 percent of their sand and gravel to water that is really there.
                     PASS at 1 mm sand AND 3 cm gravel; PARTLY if sand only; else FAIL.
  C  100 YEARS       what is left dry must lose its mean thickness in 100 years at wear rates measured on fresh loose deposits.  PASS only with the fading that was measured.
The plug: sides 1 in 2, volume 2 H^2 per metre of rim (model/plug_strength.py), H = 2700 - ground. Broken plugs offer no resistance (kind to the flush, unkind to the water budget).
Outflow over each metre of broken rim 1.7 h^1.5; sand by Engelund-Hansen (capped at 25 percent), gravel by model/water_ledger.boulders; slope = drop to the lowest ground outside the basin within 20 km, capped at 0.05.
NOT modelled: what starts the break and why it waits; friction; sand dropped farther down; the flood cutting rock at the gap."""
import json, sys, numpy as np
import model.catchment as c, model.water_ledger as w
from scipy import ndimage as ndi
TOP, CREST, CREDIT, TC, YR = 2700., 2293., 437., 3.58, 365.25*86400

def rim():
    D = c.load(); Z, lab, lat, lon, px = D; z, a, P = c.region(("colorado",), D); m = ndi.binary_fill_holes(lab == 1)
    I, J = np.nonzero(~m); zo = Z[~m]; from scipy.spatial import cKDTree
    xy = lambda la, lo: np.c_[la*111.2, (lo+110)*111.2*np.cos(np.radians(38.))]
    T = cKDTree(xy(lat[I], lon[J])); low = np.array([zo[q].min() if len(q) else np.nan for q in T.query_ball_point(xy(P[:, 2], P[:, 3]), 20.)])
    return z, a, P, np.clip((P[:, 0]-low)/20e3, 0, .05)

def drain(z, a, P, S, L0, opens, canyon=8e6, d=.001, D=.03):
    """opens(level) -> which rim pieces are broken. Returns water and carrying power passed over each piece."""
    g = np.arange(1100., 2701., .5); V = c.store(z, a, g); L, t, Vc = L0, 0., 0.; h, wd = P[:, 0], P[:, 1]; n = len(h); sandv = np.zeros(n); grav = np.zeros(n); lost = np.zeros(n); br = np.zeros(n, bool); first = np.full(n, np.nan); peak = 0.
    while L > h.min()+1 and t < .42*YR:
        br |= opens(L) & (h < L); q = np.where(br, 1.7*np.clip(L-h, 0, None)**1.5, 0); Q = float((q*wd).sum()); peak = max(peak, Q); vol = np.interp(L, g, V)
        dt = min(.004*(vol-np.interp(h.min(), g, V))/(Q+canyon)+60., .5*86400); k = q > .5
        if k.any():
            sandv[k] += w.sand(q[k], np.maximum(S[k], 1e-6), d)*q[k]*dt; grav[k] += w.boulders(q[k], np.maximum(S[k], 1e-6), D)*dt
        lost += q*wd*dt; Vc += canyon*dt; t += dt; L = float(np.interp(vol-(Q+canyon)*dt, V, g))
    return sandv, grav, lost, dict(days=round(t/86400, 1), by_canyon_km3=round(Vc/1e9), by_gaps_km3=round(lost.sum()/1e9), end_level_m=round(L), peak_Mm3s=round(peak/1e6))

def flush():
    z, a, P, S = rim(); h, wd = P[:, 0], P[:, 1]; H = np.clip(TOP-h, 0, None); need = 2*H**2; tall = H > CREDIT; vol = lambda k: float((need*wd)[k].sum()/1e9)
    o = dict(plugs_all_km3=round(vol(H > 0)), plugs_over_437_km3=round(vol(tall)), rim_km_over_437=round(wd[tall].sum()/1e3), highest_ground_under_a_tall_plug_m=round(h[tall].max()), water_between_crest_and_lowest_gap_km3=round(float(np.diff(c.store(z, a, np.array([h.min(), CREST])))[0]/1e9)), median_outward_slope_tall=float(f"{np.median(S[tall]):.2g}"), runs={})
    tf = (np.hypot(P[:, 2]-37.08, (P[:, 3]+112.18)*.79) < .35)
    for nm, f in [("all break when the crest is cut", lambda L: np.ones(len(h), bool))]+[(f"each breaks with {x} m of water over its foot", (lambda x: lambda L: L-h <= x)(x)) for x in (100, 50, 20, 10, 5)]+[("only Telegraph Flat breaks", lambda L: tf)]:
        s, gr, lost, r = drain(z, a, P, S, CREST, f)
        for n, k in (("tall", tall), ("telegraph", tall & tf)):
            for m, v in (("sand", s), ("gravel", gr)): r[f"{n}_{m}_share_gone"] = round(float((np.minimum(v, need)*wd)[k].sum()/(need*wd)[k].sum()), 3)
        r["dry_left_km3"] = round(float((np.clip(need-np.minimum(s, gr), 0, None)*wd)[tall].sum()/1e9), 1); o["runs"][nm] = r
    return o

def wear():
    """C: loose deposits. Pinatubo: 1-4 million m3 per km2 a year at the peak = 1-4 m a year (USGS, Fire and Mud). Fading: half-life in years, assumed 1-10; none = rain never lets up."""
    o = {}
    for H in (100, 200, 437, 700, 986):
        o[f"{H} m tall, mean thickness {H/2:.0f} m"] = {f"start {r} m/yr, half-life {hl}": round(r*100 if hl == "none" else r*hl/np.log(2)*(1-.5**(100/hl))) for r in (1, 4) for hl in (2, 10, "none")}
    return o

def early():
    """A: at time tb (years) the plugs break and the reservoir falls to 'floor'; nothing above the canyon's own supply is left but the lakes (rain too is lost until the crest is cut)."""
    import model.plugged as pl, model.ledge as g; from model.log_plugs import held; g.load(); u, lo = held(2700); o = {}; T, rain, gap, n = 4., 10., 4*pl.YR/20, 20; tau = 11*pl.DAY; Tc = .9*T*pl.YR
    def Q(tb, floor, low):
        def f(t, crest):
            i = int(t//gap); up = min(max(floor-CREST, 0)/(TOP-CREST), 1.); r = rain*pl.AREA/pl.YR; e = u*1e9/Tc if t < Tc else 0.
            if t > tb*pl.YR and crest is None: e, r = (e, r) if floor > CREST else (0., 0.)
            return 100.+r+e+(pl.HOPI*1e9/tau*np.exp(-(t-i*gap)/tau)/(1-np.exp(-gap/tau)) if i < n else 0.)+(low*1e9/max(T*pl.YR-crest, 30*pl.DAY) if crest is not None else 0.)
        return f
    def go(tb, floor, low): r = g.run(land="today", Qf=Q(tb, floor, low), tmax=T+.3, dtm=1.8, cfl=.5, **pl.HELP); return {k: r[k] for k in ("ends", "wall_miles", "all_cut_yr", "crest_yr")}
    for tb in (1., 2., 3., 3.4, 3.5, 3.55, 9.): o[f"Telegraph Flat breaks at {tb} yr"] = go(tb, 1714., 12000. if tb < 9 else lo)
    for low in (107000., 50000., 25000., 12000., 5000., 0.): o[f"breaks after the crest is cut; {low:,.0f} km3 of the water below the crest still uses the canyon"] = go(9., 1714., low)
    return o

if __name__ == "__main__":
    o = dict(flush=flush(), wear_100yr_m=wear()); print(json.dumps(o, indent=1)); o["earliest_break"] = early(); print(json.dumps(o["earliest_break"], indent=1)); json.dump(o, open("data/dem/plug_break.json", "w"), indent=1)
