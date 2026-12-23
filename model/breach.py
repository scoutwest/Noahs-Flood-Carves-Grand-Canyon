"""Phase 1: breach initiation and Day-1 growth, bedrock spillway (NOT an earthen-dam breach; the Kaibab
Upwarp is mapped bedrock, so embankment-breach regressions such as Froehlich are the wrong material class
and are not used here, per Gate G5). Physics used, both established hydraulics (R1):

  1. Broad-crested weir discharge over the growing notch:
       Q = Cd * (2/3) * sqrt(2g/3) * W * H^1.5      (Cd ~ 0.35-0.40 for a broad-crested weir, [M] textbook range)
  2. Bedrock incision by excess bed shear stress (stream-power / detachment-limited erosion,
     e.g. Whipple & Tucker 1999; Lamb & Fonstad 2010 for a rock-spillway analog):
       tau = rho * g * h * S            (h = flow depth in the notch, S = local bed/face slope)
       dZ/dt = K * max(tau - tau_c, 0)  (linear excess-shear law, exponent = 1, the simplest documented case)
  3. Notch width grows in proportion to depth increase, using the width:depth ratio OBSERVED at the
     Canyon Lake Gorge analog (2002), not assumed: ~130-200 ft wide over up to ~70 ft (21 m) deep -> W/D ~ 2.1-2.8.

Calibration (R7, hindcast before use): K is back-calculated from the Canyon Lake Gorge event (peak flow
about 2,000 m3/s = 69,300 cfs, Lamb & Fonstad 2010; USACE record) so that the model reproduces about
21 m of incision in 3 days under a comparable discharge and slope. This is a coarse, order-of-magnitude
calibration (the real event's discharge varied through the 3 days; a constant peak Q is used here), and
K is tagged [D] with the stated uncertainty, not [M].
"""
import numpy as np

G = 9.81
RHO = 1000.0
CD = 0.36                     # [M] broad-crested weir coefficient, standard hydraulics texts, range 0.32-0.40
WD_RATIO = 2.5                # [D] Canyon Lake Gorge width:depth ratio (130-200 ft wide / up to 70 ft deep), range 2.1-2.8
TAU_C = 50.0                  # [F] critical shear stress for jointed limestone/sandstone, Pa; documented range
                               #     for well-jointed bedrock is roughly 10-1000 Pa (needs a dedicated lit. search
                               #     for THIS project's rock units; treated as a swept unknown, central value used here)

def weir_discharge(W, H, Cd=CD):
    """Broad-crested weir discharge (m3/s). W = notch width (m), H = head above the sill (m)."""
    H = max(H, 0.0)
    # Fixed (Section 11S): Cd = 0.36 belongs with sqrt(2g) (1.59 W H^1.5; textbook critical flow is 1.705).
    # The old line paired it with (2/3)sqrt(2g/3), which gave 0.61 W H^1.5, 2.8 times too little discharge.
    return Cd * np.sqrt(2 * G) * W * H ** 1.5

def critical_depth(q):
    """Flow depth (m) at critical flow for unit discharge q (m2/s)."""
    return (max(q, 0.0) ** 2 / G) ** (1.0 / 3.0)

def calibrate_K(Q_ref=1461.0, W_ref=53.5, S_ref=0.03, target_depth_m=7.2, duration_s=3 * 86400):
    """Back-calculate K from the Canyon Lake Gorge analog: constant Q_ref over a channel of width W_ref
    and slope S_ref should erode target_depth_m in duration_s seconds, under the same excess-shear law."""
    # Section 11S: inputs are now the measured ones in Lamb & Fonstad 2010 (7.2 m mean incision, 1,461 m3/s peak
    # daily flow, 53.5 m wide); they were 21 m and 2,000 m3/s. Depth is critical depth. S_ref is still an [F] choice.
    h = critical_depth(Q_ref / W_ref)
    tau = RHO * G * h * S_ref
    excess = max(tau - TAU_C, 1e-6)
    K = target_depth_m / (excess * duration_s)
    return K, dict(h_ref=h, tau_ref=tau, excess_ref=excess)

def run_day(hours=24, dt_s=60.0, Z_dam=2135.0, Z_base=2000.0, S=0.05,
            W0=5.0, D0=1.0, K=None, area_km2=51800.0, vol_km3=12500.0, Pc_kWm2=22.4):
    """Simulate the first `hours` of overtopping and notch growth.
    Z_dam: pre-breach dam-crest / lake-surface elevation at t=0 (m). Z_base: local base the Day-1 notch
    cuts toward (m; NOT the modern river bed -- see the Phase-1 scope note in Outline.md). S: notch face slope.
    Returns a list of hourly rows."""
    if K is None:
        K, _ = calibrate_K()
    lake_vol = vol_km3 * 1e9          # m3
    lake_area = area_km2 * 1e6        # m2 (held constant over 1 day; the drop from a 12,500 km3 lake is negligible)
    z_lake = Z_dam
    W, D = W0, D0
    z_sill = Z_dam - D                # sill elevation = base of the notch (fixed: was ignoring D0, so
                                        # every run started with zero head regardless of the assumed
                                        # initial notch depth)
    t = 0.0
    rows = []
    STABLE_ANGLE_DEG = 50.0   # [F] documented range for jointed/fractured rock slopes is roughly 43-65 deg
    while t <= hours * 3600 + 1e-6:
        H = max(z_lake - z_sill, 0.0)
        Q = weir_discharge(W, H)
        h_weir = critical_depth(Q / max(W, 1e-6))
        # Physical constraint (fixes a runaway found in Phase 2): confined-channel flow depth cannot
        # exceed the notch's own depth. If the weir equation implies a deeper flow than the notch is
        # deep, the excess head is expressed as a PLUNGING JET over the notch crest, a different regime
        # (Annandale/Veronese plunge-pool scour) not modelled here; flagged, not solved, by capping h.
        h_flow = min(h_weir, max(D, 0.01))
        tau = RHO * G * h_flow * S
        # Gate G3 tie-in: erosion is also gated by the Annandale stream-power threshold (model/erodibility.py),
        # not only by the ad hoc excess-shear tau_c. Pc_kWm2 defaults to the "typical faulted/jointed
        # monocline zone" case; erosion is suppressed below this even if tau > TAU_C.
        q_unit = Q / max(W, 1e-6)
        P_kWm2 = RHO * G * q_unit * S / 1000.0
        dzdt = K * max(tau - TAU_C, 0.0) if P_kWm2 >= Pc_kWm2 else 0.0
        if int(t) % 3600 < dt_s:
            rows.append(dict(hour=round(t / 3600, 2), lake_level_m=round(z_lake, 2), sill_level_m=round(z_sill, 2),
                              head_m=round(H, 2), notch_width_m=round(W, 1), notch_depth_m=round(D, 2),
                              flow_depth_m=round(h_flow, 3), shear_pa=round(tau, 1), discharge_m3s=round(Q, 1),
                              incision_rate_m_per_hr=round(dzdt * 3600, 4)))
        dD = dzdt * dt_s
        D = min(D + dD, Z_dam - Z_base)
        z_sill = Z_dam - D
        # Wall-stability floor (Gate G3b): a notch cannot stand with vertical walls beyond a stable
        # slope angle for jointed rock (documented range ~43-65 deg; 50 deg used, [F]); if the empirical
        # width:depth ratio implies a narrower notch than stability allows, use the stability-limited width.
        w_stable = W0 + 2 * D / np.tan(np.radians(STABLE_ANGLE_DEG))
        W = max(W0 + WD_RATIO * D, w_stable)
        dV = Q * dt_s
        lake_vol = max(lake_vol - dV, 0.0)
        z_lake = max(z_lake - dV / lake_area, z_sill)   # crude: assumes a flat-area lake draining only through this notch
        t += dt_s
    return rows

if __name__ == "__main__":
    K, cal = calibrate_K()
    print("Calibration against Canyon Lake Gorge (2002):", cal, "-> K =", K, "m/(Pa*s)")
    rows = run_day(K=K)
    for r in rows: print(r)
    import json
    json.dump(dict(K_calibration=cal, K_value=K, hourly=rows), open("outputs/phase1_days/day1_hourly.json", "w"), indent=1)
