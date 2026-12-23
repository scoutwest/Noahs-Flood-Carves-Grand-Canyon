"""SUPERSEDED by model/phase2_headcut.py (Outline 11T): this one moves the cut downstream; headcuts retreat upstream.

Phase 2, v2: a retreating knickpoint (headcut/waterfall), not a local-slope diffusion model.

Why v1 (model/phase2_incision.py) failed: it computed erosion from the LOCAL bed slope between
adjacent 0.5-mile grid points. The pre-canyon (closing-reconstructed) profile is nearly flat at that
spacing (there was no channel yet), so the local slope stayed near zero everywhere except right at the
breach, and almost no downstream incision occurred in 8 weeks even at ~100,000 m3/s. This is reported as
a genuine finding, not patched away: a smooth-profile, local-slope erosion law cannot represent a
breach cutting into an undissected plateau. The physically appropriate representation is a headward-
retreating knickpoint (waterfall), which is how the Outline's own Phase 2 storyboard describes it
("headcuts that rapidly worked their way upstream/downstream" -- Section 6.5, and Douglass et al.'s
"top-down spillover" stream-table model, Section 14).

FIXED (superseding the original version): knickpoint retreat rate was originally a SEPARATE empirical
law, R = R_ref*(Q/Q_ref)**0.5, fit to a single point (Canyon Lake Gorge's retreat, not its incision) and
extrapolated across about a 50,000-fold range of discharge by the time the model reached its documented-
maximum discharge ceiling. A user-prompted comparison against a second real analog (the Toutle River
"Little Grand Canyon," Section 11K) showed the result of that extrapolation, a full 195-mile canyon in
30-60 minutes, was not credible: Toutle, the best available real-world analog for very weak material,
took about a day to cut a far smaller, localized feature. That result is retracted as a finding (it
remains recorded, flagged, in Section 11J/11K's "Follow-up check").

Retreat is now computed from the SAME excess-shear erosion law already calibrated against Canyon Lake
Gorge's INCISION rate (model/breach.py's K, tau_c = 50 Pa), applied to the knickpoint face instead of
being given its own, separately-fit discharge-scaling law. The face is treated as a near-vertical
headwall (S=1), with flow depth at the face capped at the LOCAL WATERFALL HEIGHT (the drop between the
already-eroded level just upstream and the still-pre-breach level just ahead), the same "flow depth
cannot exceed the physical feature's own size" fix already applied to the origin notch (Section 11C).
This removes the separate R_ref/Q_ref/exponent parameters entirely: retreat and vertical incision now
share one calibration, not two. It is checked (R7), not fit, against Canyon Lake Gorge's own retreat
rate in `model/g1_dam_segments.py`-style validation, see `model/validate_retreat_law.py`. Retreat is
still gated off (R=0) where the local unit stream power at the face is below the assigned Annandale
threshold Pc (model/erodibility.py), exactly as before.

Once the knickpoint passes a point, that point is assumed to erode down to the real modern elevation
within one time step (a simplification: it does not model the slower "residual sifting" of Phase 3).
"""
import numpy as np
import model.breach as b

RHO, G = 1000.0, 9.81
DX_MI = 0.5
DX_M = DX_MI * 1609.34
Q_CAP = 1.0e8                        # [M] largest documented terrestrial flood: Zanclean flood refilling the
                                      # Mediterranean, ~68-100 million m3/s (Garcia-Castellanos et al. 2009,
                                      # as reported); used as an explicit, stated ceiling, not a fitted value.
FACE_SLOPE = 1.0                     # near-vertical retreating headwall, S=1 (same convention as the old P_face check)

def load_profile():
    d = np.load("data/dem/phase2_profile_modern.npz")
    # z_bed_predam (Section 11O): z_modern with the Lake Mead reservoir surface replaced by the pre-1935 riverbed
    zb = d["z_bed_predam"] if "z_bed_predam" in d.files else d["z_modern"]
    return d["mile"], zb, d["z_precanyon_closing"]

LAKE_AREA_KM2 = 51800.0              # [A] Section 11A working scenario (Austin et al. 2020), treated as constant with stage

def run(weeks=8, dt_hr=6.0, Pc_kWm2=22.4, K_rate=None, verbose=True,
        fix_units=True, fix_face=True, drain_lake=True,
        lake_km3=12500.0, lake_area_km2=LAKE_AREA_KM2):
    """The three fix_* / drain_lake flags exist only so the pre-Section-11N behaviour can be reproduced for
    comparison. All three default to the corrected physics (Section 11N):
      fix_units  : R is in m/day but x_knick is in river miles; the old code added metres to miles (1,609x too fast).
      fix_face   : the waterfall height was z[upstream eroded] - z0[ahead], which is negative wherever the ground
                   ahead is higher than the cut behind (almost everywhere), so it always fell to the 1 m floor.
                   Now the magnitude of the drop, z0[ahead] - z[behind], as the docstring above describes.
      drain_lake : the lake volume was decremented but never used, so z_lake stayed at the dam crest and the outlet
                   kept discharging up to 100 million m3/s after the 12,500 km3 lake had (on paper) emptied.
                   Now z_lake drops by Q*dt / LAKE_AREA and discharge stops when the head is gone. No inflow is
                   added: the water source is unresolved (Section 11J, assumption 1)."""
    mile, z_modern, z0 = load_profile()
    n = len(mile)
    z = z0.copy()
    if K_rate is None:
        K_rate, _ = b.calibrate_K()
    # Consistency fix: the DEM-reconstructed pre-canyon ground at the origin (z0[0], here about 1,920 m,
    # from a different closing radius/box than Gate G1's own reconstruction) is LOWER than the working
    # scenario's assumed dam crest / lake stage (2,135 m, Section 11A, Austin et al.'s figure). Using
    # z0[0] directly would start the simulation with an already-existing, unearned ~215 m of head before
    # any erosion occurs -- a numerical artifact of two pieces of this project using different reconstructions,
    # not a real result. The origin is pinned to the Section 11A working value (Z_dam) for consistency with
    # Phase 1; this mismatch is itself flagged in the write-up as a further, real G1-family inconsistency.
    Z_DAM_ORIGIN = 1842.0   # confluence-route outlet (Gate G1 outlet ladder rank 5), not Grandview
    z0 = z0.copy(); z0[0] = Z_DAM_ORIGIN
    day1 = b.run_day(hours=24, W0=5.0, D0=1.0, K=K_rate, Z_dam=Z_DAM_ORIGIN, Z_base=Z_DAM_ORIGIN - 100.0)[-1]
    z[0] = z0[0] - day1["notch_depth_m"]
    width0 = day1["notch_width_m"]
    x_knick = 0.0                      # river-mile position of the retreating knickpoint
    z_lake = Z_DAM_ORIGIN              # bug fix: this was hardcoded to 2135.0 (the old Grandview value)
                                        # regardless of Z_DAM_ORIGIN, giving every confluence-outlet run an
                                        # unearned ~294 m head from step 0. Caught when this run's numbers
                                        # would not reproduce a hand-traced replica of the same physics.
    lake_vol_km3 = lake_km3            # Section 11S: 12,500 km3 belongs to a ~2,135 m stage; the DEM holds ~4,000 km3 at 1,797 m
    steps = int(weeks * 7 * 24 / dt_hr); dt_s = dt_hr * 3600.0
    dt_day = dt_hr / 24.0
    hist = dict(t_days=[], Q=[], x_knick=[], vol_km3=[], z_lake=[])
    snaps = {}
    for step in range(steps + 1):
        t_days = step * dt_day
        H_head = max(z_lake - z[0], 0.0)
        Q = min(b.weir_discharge(width0, H_head), Q_CAP)
        if drain_lake:
            Q = min(Q, lake_vol_km3 * 1e9 / dt_s)          # cannot release more water than the lake holds
        # origin notch keeps deepening/widening (same fixed physics as Phase 1, model/breach.py):
        # flow depth capped at the notch's own depth (a plunging jet, not a confined channel, above that);
        # width floored by a wall-stability angle; erosion gated by the Annandale stream-power threshold.
        D_origin = max(z0[0] - z[0], 0.01)
        h_weir0 = b.critical_depth(Q / max(width0, 1e-6))
        h0 = min(h_weir0, D_origin)
        tau0 = RHO * G * h0 * 0.05
        q0 = Q / max(width0, 1e-6)
        P0_kWm2 = RHO * G * q0 * 0.05 / 1000.0
        dz0 = K_rate * max(tau0 - 50.0, 0.0) * dt_s if P0_kWm2 >= Pc_kWm2 else 0.0
        z[0] = max(z[0] - dz0, z_modern[0])
        w_stable0 = day1["notch_width_m"] + 2 * D_origin / np.tan(np.radians(50.0))
        width0 = min(max(width0 + b.WD_RATIO * dz0, w_stable0, day1["notch_width_m"]), 5000.0)
        # knickpoint retreat: physically derived (see module docstring), not a separate empirical law.
        i_k = min(int(x_knick / DX_MI), n - 1)
        q_face = Q / max(width0, 1e-6)
        if fix_face:
            face_height = max(z0[i_k] - z[max(i_k - 1, 0)], 1.0)   # height of the uncut face ahead of the eroded reach
        else:
            face_height = max(z[max(i_k - 1, 0)] - z0[i_k], 1.0)   # legacy (sign error): almost always the 1 m floor
        h_weir_face = b.critical_depth(q_face)
        h_face = min(h_weir_face, face_height)               # flow depth cannot exceed the drop itself
        tau_face = RHO * G * h_face * FACE_SLOPE
        P_face_kWm2 = RHO * G * q_face * FACE_SLOPE / 1000.0
        if P_face_kWm2 >= Pc_kWm2 and x_knick < mile[-1]:
            R = K_rate * max(tau_face - 50.0, 0.0) * 86400.0   # m/day; same K, tau_c as vertical incision
            x_knick = min(x_knick + R * dt_day / (1609.34 if fix_units else 1.0), mile[-1])   # m -> river miles
            i_k = min(int(x_knick / DX_MI), n - 1)
            z[:i_k] = z_modern[:i_k]     # passed reaches re-equilibrate to modern grade (Phase-2 simplification)
            z[0] = max(z[0], z_modern[0])  # keep the origin's own notch-depth tracking consistent
        if drain_lake:
            z_lake -= Q * dt_s / (lake_area_km2 * 1e6)
        lake_vol_km3 = max(lake_vol_km3 - Q * dt_s / 1e9, 0.0)
        hist["t_days"].append(t_days); hist["Q"].append(Q); hist["x_knick"].append(x_knick)
        hist["vol_km3"].append(float(np.sum(np.clip(z0 - z, 0, None)) * DX_M * 7350.0 / 1e9))  # 7,350 m: literature-consistent avg width (Section 14 cross-check)
        hist["z_lake"].append(z_lake)
        if abs(t_days - round(t_days)) < 1e-6 and int(round(t_days)) % 7 == 0 and int(round(t_days)) not in snaps:
            snaps[int(round(t_days))] = z.copy()
    for k in hist: hist[k] = np.array(hist[k])
    return dict(mile=mile, z_modern=z_modern, z0=z0, snaps=snaps, final_z=z, **hist)

if __name__ == "__main__":
    for label, Pc in [("typical jointed monocline (Pc=22.4 kW/m2)", 22.4), ("fault-gouge zone (Pc=0.3 kW/m2)", 0.3)]:
        res = run(weeks=8, Pc_kWm2=Pc)
        print(f"\n{label}")
        print(f"  end of week 8: knickpoint at mile {res['x_knick'][-1]:.1f} of {res['mile'][-1]:.0f}, "
              f"Q={res['Q'][-1]:,.0f} m3/s, volume excavated ~{res['vol_km3'][-1]:,.0f} km3 (real canyon: ~4,100 km3)")
        for wk in (1, 2, 4, 8):
            d = wk * 7
            idx = np.searchsorted(res["t_days"], d)
            idx = min(idx, len(res["x_knick"]) - 1)
            print(f"    week {wk}: knickpoint at mile {res['x_knick'][idx]:.1f}, Q={res['Q'][idx]:,.0f} m3/s")
