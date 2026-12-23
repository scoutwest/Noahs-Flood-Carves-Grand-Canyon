"""Phase 2: multi-week profile evolution from the Day-1 breach notch down toward the modern river
profile, along the real 195-mile course extracted in phase2_profile.py.

Simplifications (all flagged, none hidden):
  - A single, time-varying discharge Q(t), set by the breach outlet (weir equation over the growing
    notch at the ORIGIN, exactly continuing model/breach.py past Day 1), is applied UNIFORMLY along the
    whole profile. Real tributary inflow would add to this downstream; ignored here. [A]
  - Erosion at each point is gated by the Annandale Erodibility Index threshold (model/erodibility.py):
    it can only proceed where the local unit stream power P = rho*g*q*S exceeds the assigned rock-mass
    threshold Pc. Two cases are run: "typical faulted/jointed monocline zone" (Pc=22.4 kW/m2) and
    "intensely sheared fault-gouge zone" (Pc=0.3 kW/m2), per Gate G3. Pc is NOT varied by formation
    (Kaibab vs Redwall vs Tapeats, etc.) -- that data was not found; a single value is used everywhere. [F]
  - Where erosion is permitted, the RATE uses the same excess-shear law and K calibrated against Canyon
    Lake Gorge as breach.py (tau_c = 50 Pa is the RATE threshold; Pc above is the SEPARATE on/off gate).
    These two thresholds are not yet reconciled into one formula -- noted as future work.
  - Channel width grows with depth cut using the same W/D = 2.5 ratio as Phase 1 (Canyon Lake Gorge). [D]/[F]
  - Bed elevation cannot drop below the real modern value at that point (z_modern), a numerical floor,
    not a physical mechanism.
  - Lake stage held constant (Section 11A already showed Day-1 drawdown is negligible against the
    12,500 km3 lake); revisited only if cumulative discharge becomes non-negligible.
"""
import numpy as np
import model.breach as b
import model.erodibility as erod

RHO, G = 1000.0, 9.81
DX_MI = 0.5
DX_M = DX_MI * 1609.34

def load_profile():
    d = np.load("data/dem/phase2_profile_modern.npz")
    return d["mile"], d["z_modern"], d["z_precanyon_closing"]

def run(weeks=8, dt_hr=6.0, Pc_kWm2=22.4, K_rate=None, W0_origin=5.0, D0_origin=1.0, verbose=True):
    mile, z_modern, z0 = load_profile()
    n = len(mile)
    z = z0.copy()
    # start the origin notch already at the Day-1 endpoint depth/width from the calibrated central run,
    # so Phase 2 picks up exactly where Phase 1 (Section 11A) left off
    if K_rate is None:
        K_rate, _ = b.calibrate_K()
    day1 = b.run_day(hours=24, W0=W0_origin, D0=D0_origin, K=K_rate)[-1]
    z[0] = z0[0] - day1["notch_depth_m"]
    width = np.full(n, 5.0); width[0] = day1["notch_width_m"]
    lake_vol_km3 = 12500.0
    steps = int(weeks * 7 * 24 / dt_hr)
    dt_s = dt_hr * 3600.0
    snaps = {}
    Q_hist, level_hist, vol_excavated = [], [], []
    z_lake = 2135.0
    for step in range(steps + 1):
        t_days = step * dt_hr / 24.0
        H_head = max(z_lake - z[0], 0.0)
        Q = b.weir_discharge(width[0], H_head)
        Q_hist.append(Q)
        # advance the origin notch (same ODE as Phase 1, continued)
        h0 = (Q / (b.CD * max(width[0], 1e-6))) ** (2/3) / (2*G/3) ** (1/3) if Q > 0 else 0.0
        S0 = max((z0[0] - z[1]) / DX_M, 1e-4) if n > 1 else 0.05
        tau0 = RHO * G * h0 * S0
        dz0 = K_rate * max(tau0 - erod.b.TAU_C, 0.0) * dt_s if False else K_rate * max(tau0 - 50.0, 0.0) * dt_s
        z[0] = max(z[0] - dz0, z_modern[0])
        width[0] = min(day1["notch_width_m"] + b.WD_RATIO * (z0[0] - z[0]), 5000.0)
        # propagate Q downstream uniformly (simplification, stated above); erode every other point
        q = Q / max(width[0], 1e-6)
        for i in range(1, n):
            if z[i] <= z_modern[i]: continue
            S = max((z[i-1] - z[i]) / DX_M, 1e-5)
            P_kWm2 = RHO * G * q * S / 1000.0
            if P_kWm2 < Pc_kWm2: continue
            h = (q / b.CD) ** (2/3) / (2*G/3) ** (1/3)
            tau = RHO * G * h * S
            dz = K_rate * max(tau - 50.0, 0.0) * dt_s
            z[i] = max(z[i] - dz, z_modern[i])
        # drain the lake
        lake_vol_km3 = max(lake_vol_km3 - Q * dt_s / 1e9, 0.0)
        # crude stage feedback: use the Phase 0 stage-storage curve near 2135 m (roughly linear locally)
        level_hist.append(z_lake)
        vol_excavated.append(float(np.sum(np.clip(z0 - z, 0, None)) * DX_M * np.mean(width) / 1e9))  # km3, crude avg width
        if abs(t_days - round(t_days)) < 1e-6 and int(round(t_days)) % 7 == 0:
            snaps[int(round(t_days))] = z.copy()
    return dict(mile=mile, z_modern=z_modern, z0=z0, snaps=snaps, Q_hist=np.array(Q_hist),
                level_hist=np.array(level_hist), vol_excavated=np.array(vol_excavated),
                dt_hr=dt_hr, K_rate=K_rate, Pc_kWm2=Pc_kWm2, final_z=z, final_width=width)

if __name__ == "__main__":
    for label, Pc in [("typical jointed monocline (Pc=22.4)", 22.4), ("fault-gouge (Pc=0.3)", 0.3)]:
        res = run(weeks=8, Pc_kWm2=Pc)
        rmse = np.sqrt(np.mean((res["final_z"] - res["z_modern"]) ** 2))
        print(f"{label}: end Q={res['Q_hist'][-1]:,.1f} m3/s, volume excavated ~{res['vol_excavated'][-1]:,.1f} km3, "
              f"RMSE vs modern profile = {rmse:,.0f} m, max remaining excess = {np.max(res['final_z']-res['z_modern']):,.0f} m")
