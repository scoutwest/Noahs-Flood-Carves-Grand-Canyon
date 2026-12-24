"""Can a plug of logs, brush and mud hold the water?  (main document, Section 8.15)  about 10 s: python -m model.plug_strength

RULE, fixed before running, for every plug on the rim at a given water level:
  PASS  the plug stands with strengths measured for such material, using no more wood and brush than the user's figures and a mud or sand layer of 1 m or less over the basin.
  OPEN  it stands only with some other body material, or more of it.      FAIL  it does not stand with any of these.
Standing = the base must not shear: thrust 0.5 x 9.81 x h^2 (kN per metre) against
  fresh mud   its undrained strength c x base. Mud this thick cannot drain in years (time = (h/2)^2 / cv), so friction does not help it.
              c: fresh mud 1-10 kPa; matted with brush up to 50 (assumed, from the size of root reinforcement in soils)
  sand/gravel drains freely, so friction counts: 32 degrees, side slopes 1 in 2 (base = 4 x height), brush-and-mud skin on the wet face.
RIBS AND PLANKS (upright trees with rock in their roots, logs lying across): tree 20 m x 0.4 m.
  row       one tight row of upright trees as a wall against water: bending strength 40 MPa, held firmly at the foot (kind).
  tied      logs tie a sand body together so that it can stand twice as steep (sides 1 in 1, base 2 x height). Pull needed 0.5 x 0.12 x 19 x h^2 kN per metre (0.12: from charts for reinforced slopes, from memory);
            supplied by the wood in the plugs, spread evenly, half of it lying the right way, at 10 MPa (usual allowance) or 40 (breaking).
Strengths, cv (1e-7 m2/s) and densities are textbook values from memory, to verify. Left out, all of which would make it worse: water over the top, slumping, the skin tearing, earthquakes."""
import json, numpy as np, model.log_plugs as p
TREES, BRUSH = 3e9, .25          # user's figures: 3 billion trees; 250 million m3 of brush and mud
if __name__ == "__main__":
    z, a, h, w = p.basin(); wood = TREES*p.WOOD/1e9; o = dict(wood_km3=wood, brush_km3=BRUSH, levels={})
    for l in (2293, 2510, 2700, 3000, 3500):
        q = np.clip(l-h, 0, None); k = q > 0; v = lambda b: float((b*q*q/2*w).sum()/1e9)
        o["levels"][l] = dict(tallest_m=round(q.max()), mean_m=round(float((q*w).sum()/w[k].sum())), thickness_if_only_user_material_m=round((wood+BRUSH)*1e9/float((q*w).sum()), 1), mud={f"c = {c} kPa": dict(base_over_height_at_tallest=round(4.905*q.max()/c), km3=round(v(np.maximum(4.905*q/c, 1))), layer_over_basin_m=round(v(np.maximum(4.905*q/c, 1))*1e9/a.sum(), 1)) for c in (5, 20, 50)}, strength_needed_at_base_4x_height_kPa=round(4.905*q.max()/4), sand=dict(km3=round(v(4)), layer_over_basin_m=round(v(4)*1e9/a.sum(), 2), safety_sealed_and_drained=round(float(np.tan(np.radians(32))*(4/2*1.9+4/4)/.5), 1)))
    o["tallest_mud_plug_m_at_base_4x_height"] = {f"c = {c} kPa": round(4*c/4.905, 1) for c in (5, 20, 50)}; o["years_to_drain"] = {f"{H} m": float(f"{(H/2)**2/1e-7/p.YR:.2g}") for H in (5, 100, 950)}
    o["row_of_upright_trees_holds_m"] = round(float((np.pi*.4**3/32*40e6*6/(9810*.4))**(1/3)), 1); o["tied_sand_plug_stands_to_m"] = {}
    q = np.clip(2510-h, 0, None); V2 = float((q*q*w).sum()/1e9)
    for n in (3e9, p.TREES/p.LAND*a.sum()):
        for f in (10e3, 40e3): o["tied_sand_plug_stands_to_m"][f"{n/1e9:.0f} billion trees, {f/1e3:.0f} MPa"] = round(.5*f*n*p.WOOD/1e9/V2/(.5*.12*19))
    o["tied_body_km3_at_2510"] = round(V2); o["wood_share_of_body_3bn"] = round(wood/V2, 4)
    o["rim_share_at_2510_no_taller_than"] = {k: round(float(w[(q > 0) & (q <= k)].sum()/w[q > 0].sum()), 2) for k in (30, 110, 440)}
    print(json.dumps({k: v for k, v in o.items() if k != "levels"}, indent=1)); json.dump(o, open("data/dem/plug_strength.json", "w"), indent=1)
