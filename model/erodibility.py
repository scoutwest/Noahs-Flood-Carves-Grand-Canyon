"""Gate G3 support: Annandale Erodibility Index Method (EIM), read directly from the source figure
(Annandale 1995, 2006, as reproduced in Comrie, Annandale et al., "Towards quantifying rate of scour
using the Erodibility Index Method: case study," and in USGS/USBR Best Practices D-1, "Erosion of
Rock and Soil," July 2019). Verified from the rendered PDF page (refs/hrw_eim_p2.png), not from memory.

  K  = Ms * Kb * Kd * Js                       (erodibility index, Eq. 1)
  Pc = 0.48 * K**0.44          for K <= 0.1     (Eq. 2, threshold unit stream power, kW/m2)
  Pc = K**0.75                 for K > 0.1      (Eq. 3)

Ms = mass strength number = UCS (MPa) if UCS > 10 MPa, else 0.78*UCS**1.05.   [M], per-case UCS is [F]
Kb = RQD / Jn        (Jn from Table D-1-2, USBR)
Kd = Jr / Ja         (Jr, Ja from Tables D-1-3/4, USBR, after Barton 1977)
Js = relative ground structure number (Table D-1-5, USBR, after Annandale 2006), depends on dip and
     block length:thickness ratio.

No formation-specific (Kaibab/Coconino) test data for UCS, RQD or joint spacing was found in this
project's search. The three cases below use DOCUMENTED GENERAL ranges for limestone/sandstone UCS
(ISRM classification: 30-250 MPa for limestone, 20-170 MPa for sandstone) and jointing descriptions
drawn from the structural geology actually read for this area (Wells 1960: "joints abundant... faults
with offsets of several hundred feet... drag folds"; a monocline/fault-zone setting). All case
parameters are tagged [F] pending formation-specific testing.
"""
JN = {"intact": 1.00, "1 set": 1.22, "1 set + random": 1.50, "2 sets": 1.83, "2 sets + random": 2.24,
      "3 sets": 2.73, "3 sets + random": 3.34, "4 sets": 4.09, ">4 sets": 5.00}

def Ms(ucs_mpa):
    return ucs_mpa if ucs_mpa > 10 else 0.78 * ucs_mpa ** 1.05

def K_index(ucs_mpa, rqd_pct, jn, jr, ja, js):
    return Ms(ucs_mpa) * (rqd_pct / jn) * (jr / ja) * js

def Pc_kWm2(K):
    return 0.48 * K ** 0.44 if K <= 0.1 else K ** 0.75

CASES = {
    "massive, lightly jointed plateau limestone (away from the monocline)":
        dict(ucs_mpa=100, rqd_pct=90, jn=JN["1 set + random"], jr=3.0, ja=1.0, js=1.0),
    "typical faulted/jointed monocline zone (Wells 1960 description; the plausible breach site)":
        dict(ucs_mpa=50, rqd_pct=25, jn=JN["4 sets"], jr=1.5, ja=4.0, js=0.55),
    "intensely sheared fault-gouge zone (most erodible end-member)":
        dict(ucs_mpa=5, rqd_pct=5, jn=JN[">4 sets"], jr=1.0, ja=8.0, js=0.40),
}

if __name__ == "__main__":
    for name, p in CASES.items():
        K = K_index(**p); Pc = Pc_kWm2(K)
        print(f"{name}\n   K = {K:,.2f}   Pc (threshold unit stream power) = {Pc:,.1f} kW/m2\n")

    print("Stream power implied by the breach.py Day-1 runs (P = rho*g*q*S, S=0.05 notch-face slope):")
    import model.breach as b
    RHO, G, S = 1000.0, 9.81, 0.05
    K0, _ = b.calibrate_K()
    for name, kw in [("central (5 m notch)", dict(W0=5.0, D0=1.0, K=K0)),
                     ("wide notch (50 m)", dict(W0=50.0, D0=2.0, K=K0)),
                     ("K x10", dict(W0=5.0, D0=1.0, K=K0 * 10))]:
        rows = b.run_day(hours=24, **kw)
        for hr_target in (6, 12, 24):
            r = next((x for x in rows if abs(x["hour"] - hr_target) < 0.6), rows[-1])
            q = r["discharge_m3s"] / max(r["notch_width_m"], 1e-6)
            P = RHO * G * q * S / 1000.0
            print(f"  {name:22s} hour {r['hour']:5.1f}: Q={r['discharge_m3s']:>10,.1f} m3/s  W={r['notch_width_m']:>6.1f} m"
                  f"  unit stream power P={P:>10,.2f} kW/m2")
