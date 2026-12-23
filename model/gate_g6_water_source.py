"""Gate G6: can the assumed water source (Scenario A, Flood runoff; Scenario B, Ice Age glacial
meltwater) actually fill Hopi Lake to the needed volume within the stated timeframe?

Lake volumes already established elsewhere in this project (Sections 14, 11A, 11E):
  3,840 km3   real DEM-contained lake, no assumptions (Gate G1)
  12,500 km3  Austin et al. 2020 literature lake (Section 11A working scenario)
  24,700 km3  larger flood-fill scenario (Section 11E)
Timeframe (Section 3): Scenario A, 1-10 yr after the Flood; Scenario B, 500-700 yr after the Flood.
"""
LAKE_KM3 = {"3,840 km3 (real, no assumptions)": 3840, "12,500 km3 (Austin et al. literature)": 12500,
            "24,700 km3 (larger flood-fill scenario)": 24700}
LCR_CATCHMENT_KM2 = 69000.0      # [M] documented Little Colorado River watershed area
LOCAL_CATCHMENT_KM2 = 7000.0     # [D] this project's own DEM-derived local catchment ringing the lake (Section 11F-adjacent)

def volume_from_rate(catchment_km2, rate_m_per_yr, years, runoff_eff=1.0):
    return catchment_km2 * (rate_m_per_yr / 1000.0) * years * runoff_eff  # km3

if __name__ == "__main__":
    print("=== Scenario A: precipitation-driven runoff, at documented rainfall rates ===")
    for label, rate in [("Cherrapunji single-year world record (25 m/yr)", 25.0),
                        ("Cherrapunji long-term average (11.4 m/yr)", 11.4),
                        ("Very generous sustained 'extremely wet' rate", 3.0),
                        ("Wettest large-basin sustained rate (documented mid-latitude max ~2-3 m/yr)", 2.0)]:
        for years in (1, 10):
            v = volume_from_rate(LCR_CATCHMENT_KM2, rate, years, 1.0)
            print(f"  {label}, {years} yr, {LCR_CATCHMENT_KM2:,.0f} km2 catchment, 100% runoff: {v:,.0f} km3")
    print("\n=== Scenario B: Ice Age alpine glacial meltwater (San Francisco Peaks; no continental ice sheet reached Arizona) ===")
    for label, ice_km3 in [("Single Inner-Basin-scale alpine glacier, order-of-magnitude estimate", 1.0),
                           ("Generous upper estimate for all San Francisco Peaks glaciation combined", 10.0),
                           ("Very generous, all documented Arizona alpine glaciation combined", 50.0)]:
        print(f"  {label}: ~{ice_km3} km3 of ice (melts to about {ice_km3*0.9:.1f} km3 water)")
    print("\n=== Comparison ===")
    for name, vol in LAKE_KM3.items():
        print(f"  Lake needed: {name}")
