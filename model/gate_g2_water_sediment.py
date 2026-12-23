"""Gate G2: water and sediment budget. Is there enough water in the lake(s) to carry the excavated
canyon material away, at documented sediment-transport concentrations?

V_rock       = intact canyon volume to remove                          [cited literature value]
V_sediment   = V_rock * (1 + bulking factor)                            bulking: broken rock has more
               void space than intact rock; documented swell/bulking factors for surficial rock do not
               typically exceed 40% (search summaries, EngineeringToolbox-type sources; range 20-40% used)
V_water      = V_sediment * (1 - C_v) / C_v      for a sustained mixture at volumetric concentration C_v
Documented concentration classes: normal rivers <1-2% by volume even in flood; hyperconcentrated flow
20-60% by volume; debris flow >60% by volume (search summaries of the sedimentology/hazards literature).
"""
V_ROCK_KM3 = 4100.0          # [M]-cited, Meek 1989 via Oard 2021 (Section 14)
BULKING = (0.20, 0.30, 0.40)  # [F] documented range, central 0.30
CONCENTRATIONS = (0.01, 0.10, 0.20, 0.40, 0.60)   # volumetric fraction sediment

LAKES_KM3 = {
    "Real DEM-contained lake, no assumptions (Section 14, G1)": 3840,
    "Austin et al. 2020 literature lake (Section 11A working scenario)": 12500,
    "Douglass/Gootee-style lake at ~2,000-2,250 m (rough, from Section 14 flood-fill checks)": 24700,  # 1800 m row, Section 14 lake_stage_storage
}

def water_needed_km3(v_rock, bulking, c_v):
    v_sed = v_rock * (1 + bulking)
    return v_sed * (1 - c_v) / c_v, v_sed

if __name__ == "__main__":
    print(f"Canyon volume to remove: {V_ROCK_KM3} km3 (cited)\n")
    print("Bulked sediment volume and water required, by bulking factor and concentration:")
    print(f"{'bulking':>8} {'V_sed km3':>10}", *[f"C={c:>4.0%}" for c in CONCENTRATIONS])
    for bk in BULKING:
        v_sed = V_ROCK_KM3 * (1 + bk)
        row = [water_needed_km3(V_ROCK_KM3, bk, c)[0] for c in CONCENTRATIONS]
        print(f"{bk:>7.0%} {v_sed:>10,.0f}", *[f"{v:>7,.0f}" for v in row])
    print("\nCompared with available lake volumes (km3):")
    for name, vol in LAKES_KM3.items():
        # what concentration would this lake volume require, at central bulking 0.30?
        v_sed = V_ROCK_KM3 * 1.30
        c_needed = v_sed / (vol + v_sed)
        print(f"  {name}: {vol:,} km3 -> needs sustained C_v >= {c_needed:.1%} (at 30% bulking) to move all the sediment in one pass")
