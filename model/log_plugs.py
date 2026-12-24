"""Could logs, brush and mud plug the low exits of the basin?  (main document, Section 8.15)  about 10 s: python -m model.log_plugs

Basin: Upper Colorado and Little Colorado, today's rim (model/catchment.py). Our own outlet, at the 2,293 m Kaibab crest, is left out: it is the funnel.
  wood      5 trillion trees on 149 million km2 of land, 0.18 m3 of wood each (both assumed); brush 0.2 km3 (user). Triangular plugs; a log pile is taken as half wood, half gaps.
  mud       the bulk of the plug is mud, with brush to bind it: a beaver dam scaled up. Not limited by the trees.
  standing  a plug of saturated mud and brush, 1.7 t/m3 (assumed), must not slide: thrust 0.5 h^2 against weight x friction. Best case: face sealed, plug drained. Worst: water pressure right through it.
  seal      the brush as a quarter of a mud skin (assumed) spread over the wet face of every plug.
  mini dams on a slope S a dam h high holds h^2/(2S) of water per metre of width, whatever its height: water / wood = 2/(S x base/height x 0.5)."""
import json, numpy as np, model.catchment as c
YR, FLOOR, SILL = c.YR, 1710., c.SILL; TREES, WOOD, LAND, BRUSH = 5e12, .18, 1.49e14, .2
def basin():
    z, a, P = c.region(("colorado",), c.load()); return z, a, P[:, 0], P[:, 1]
def held(l, B=None):
    """Water above and below the Kaibab crest when the basin stands at level l, km3."""
    z, a, _, _ = B or basin(); V = c.store(z, a, np.array([FLOOR, SILL, max(l, SILL)]))/1e9; return float(V[2]-V[1]), float(V[1]-V[0])
if __name__ == "__main__":
    B = z, a, h, w = basin(); wood = TREES/LAND*a.sum()*WOOD/1e9; o = dict(basin_km2=round(a.sum()/1e6), trees_billion=round(TREES/LAND*a.sum()/1e9, 1), wood_km3=round(wood, 2), lowest_exit_m=round(h.min()), levels={})
    vol = lambda l, r: float((r*np.clip(l-h, 0, None)**2/2*w).sum()/1e9)          # solid volume of all plugs, base = r x height
    G = np.arange(1720, 4000, 5)
    for l in (2000, 2293, 2350, 2510, 2700, 3000, 3500):
        q = np.clip(l-h, 0, None); face = float((q*w).sum()); up, low = held(l, B)
        o["levels"][l] = dict(rim_km=round(w[h < l].sum()/1e3), tallest_m=round(q.max()), mean_m=round(face/w[h < l].sum()), log_pile_km3={r: round(vol(l, r)/2, 2) for r in (1, .5, .1)}, mud_km3={r: round(vol(l, r), 1) for r in (1, 2, 4)}, mud_as_layer_over_basin_m=round(vol(l, 2)*1e9/a.sum(), 2), seal_thickness_m=round(4*BRUSH*1e9/face, 1), leak_m3_s={k: float(f"{k*float((q*q/2*w).sum())/(4*BRUSH*1e9/face):.2g}") for k in (1e-9, 1e-6)}, water_above_crest_km3=round(up), below_crest_km3=round(low if l >= SILL else np.diff(c.store(z, a, np.array([FLOOR, l])))[0]/1e9))
    o["level_the_wood_reaches_m"] = {r: int(G[np.argmax([vol(l, r)/2 > wood for l in G])]) for r in (1, .5, .1)}
    t = lambda d: np.tan(np.radians(d)); o["least_base_over_height_not_to_slide"] = {f"friction {d} deg": dict(sealed_and_drained=round(.5/(t(d)*(.5*1.7+.25)), 1), water_right_through=round(.5/(t(d)*.5*.7), 1)) for d in (20, 30)}
    box = 107062e6; o["mini_dams_water_km3"] = {f"slope {S}": {r: round(TREES/LAND*box*WOOD/1e9*2/(S*r*.5)/2) for r in (1, .1)} for S in (3e-4, 1e-3, 3e-3)}
    o["standing_trees_days_over_450_km"] = {S: round(450e3/np.sqrt(2*9.81*S/(TREES/LAND*.4))/86400, 1) for S in (1e-4, 1e-3)}; o["basin_share_above_crest"] = round(float(a[z > SILL].sum()/a.sum()), 2)
    # mini lakes with mud dams: dams h high, stepped so that each pool reaches the foot of the next, cover the land h/2 deep on average; mud layer = base ratio 2 x h x slope / 2
    up = lambda l: float(a[z > l].sum()); o["mini_lakes"] = {f"dams {d} m high": dict(green_river_to_gallup_km3=round(box*d/2/1e9), basin_land_above_the_reservoir_km3={l: round(up(l)*d/2/1e9) for l in (2510, 2700)}, mud_layer_m_at_slope_001=round(d*.01, 1)) for d in (5, 30, 100)}
    o["rain_worth_of_1000_km3_m_a_year"] = {f"{T} yr": round(1000e9/366e9/T, 2) for T in (4, 10)}
    print(json.dumps(o, indent=1)); json.dump(o, open("data/dem/log_plugs.json", "w"), indent=1)
