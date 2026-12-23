"""Section 11S physics audit: independent checks of the discharge, calibration and budget formulas. Runs in ~1 s."""
import json, numpy as np
# Legacy formulas, kept literally so the audit still shows the before/after now that model/breach.py is fixed.
def legacy_weir(W, H): return 0.36*(2/3)*np.sqrt(2*9.81/3)*W*H**1.5
def legacy_depth(q): return (q/0.36)**(2/3)/(2*9.81/3)**(1/3)
def legacy_K(): return 21.0/((9810*legacy_depth(2000/50)*0.03-50)*3*86400)
g, rho = 9.81, 1000.0
out = {}
# 1. Broad-crested weir: critical flow over the sill gives q = (2/3)^1.5 sqrt(g) H^1.5 = 1.705 H^1.5 (SI)
theory = (2/3)**1.5*np.sqrt(g); code = legacy_weir(1.0, 1.0)
out["weir_coeff"] = dict(textbook=round(theory, 3), code=round(code, 3), code_is_low_by=round(theory/code, 2))
# 2. Flow depth used in the calibration vs critical depth, at the calibration discharge
q = 2000/50; h_code = legacy_depth(q); yc = (q*q/g)**(1/3)
out["calibration_depth_m"] = dict(code=round(h_code, 2), critical_depth=round(yc, 2))
# 3. K from measured Canyon Lake Gorge values (Lamb & Fonstad 2010): 7.2 m mean incision, 1461 m3/s, 53.5 m wide, 3 days
def K_of(dz, Q, W, S, tau_c): 
    h = ((Q/W)**2/g)**(1/3); return dz/((rho*g*h*S - tau_c)*3*86400), rho*g*h*S
K_old = legacy_K(); K_new, tau = K_of(7.2, 1461, 53.5, 0.03, 50)
out["K_m_per_Pa_s"] = dict(old=K_old, measured_inputs=K_new, ratio=round(K_new/K_old, 2), tau_new_Pa=round(tau))
# 4. Gate G2: C_v counts solid grains, so void bulking must not be added (voids are filled by the same water)
V = 4100.0
out["G2_min_Cv"] = {str(L): dict(old=round(V*1.3/(L+V*1.3), 3), corrected=round(V/(L+V), 3)) for L in (3840, 12500, 24700)}
# 5. Water-to-rock yield (km3 rock per km3 water) measured on real outbursts vs the requirement
out["yield_rock_per_water"] = {
  "Canyon Lake Gorge 2002 (2.3e5 m3 rock / 3 d at 1461 m3/s)": 2.3e5/(1461*3*86400),
  "Channeled Scabland, one 2500 km3 flood credited with everything (200 loess + 84 rock)": 284/2500,
  "Grand Canyon from 12,500 km3": V/12500}
# water needed for 4,100 km3 at fixed transport concentrations
out["water_km3_at_Cv"] = {f"{c:.0%}": round(V*(1-c)/c) for c in (0.01, 0.02, 0.05, 0.10, 0.15)}
# 6. measured sink: Salton Trough + northern Gulf (Dorsey 2010)
out["sink_ratio_to_canyon"] = [round(2.2e5/V), round(3.4e5/V)]
# 7. energy: potential energy of the lake vs energy to lift/cut rock (specific energy ~ UCS for efficient crushing)
E = rho*g*12500e9*(1842-370); out["lake_energy_J_per_m3_rock_MPa"] = round(E/(V*1e9)/1e6, 1)
# 8. ordinary river, 4,600 yr, at measured pre-dam load (200.2 million short tons/yr at Grand Canyon, 1929-41)
out["river_4600yr_km3_rock"] = round(200.2e6*907/2650/1e9*4600)
out["sink_flux_needed_km3_per_yr_in_4600yr"] = [round(2.2e5/4600), round(3.4e5/4600)]
print(json.dumps(out, indent=1)); json.dump(out, open("data/dem/review_physics.json", "w"), indent=1)
