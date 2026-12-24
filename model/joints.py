"""Joint spacing of the canyon's rock, and the plucking threshold it gives (main document, Section 8.4).  <1 s: python -m model.joints
Spacing scores: Bursztyn 2015 (Utah State dissertation), Appendix D Table 1C, one score per outcrop, read from the scanned pages at high magnification.
Key (Selby 1980, as reproduced by Simon et al. 2015, Table 2): 30 = over 3 m, 28 = 1-3 m, 21 = 0.3-1 m, 15 = 0.05-0.3 m, 8 = under 0.05 m.
Compressive strengths: same source, Table 1B means. Threshold: Annandale index, model/erodibility.py."""
import json, numpy as np
from model.erodibility import K_index, Pc_kWm2
SCORES = {"Kaibab-Toroweap": [30, 21, 21, 21, 21, 21], "Supai (with Esplanade)": [21, 21, 21, 21, 21, 15, 28, 15, 21], "Redwall": [21, 21, 21, 21, 28, 21], "Muav": [21, 21, 21, 21, 15, 21, 8],
          "Tapeats": [15, 15, 21, 21, 21, 15, 19], "Basement": [13, 21, 21, 21, 21, 21, 21, 15, 21, 21, 21, 15, 15, 15, 15, 8, 21, 21, 21, 21, 21, 15, 21]}
UCS = {"Redwall": 151, "Muav": 113}
def rqd(s): return 100*np.exp(-.1/s)*(.1/s+1)                    # Priest & Hudson 1976, spacing s in m
def Pc(ucs, s, jn=2.73, jr=1.5, ja=1., js=1.1): return Pc_kWm2(K_index(ucs, rqd(s), jn, jr, ja, js))   # three joint sets, rough planar clean joints, flat beds
if __name__ == "__main__":
    out = {"share_of_outcrops_spaced_1m_or_less": {k: f"{sum(x < 28 for x in v)} of {len(v)}" for k, v in SCORES.items()}}
    out["threshold_kW_m2"] = {k: dict(low=round(Pc(u, .3, 3.34, 1, 2, 1.05)), middle=round(Pc(u, .65)), high=round(Pc(u, 1, 2.73, 3, 1, 1.14))) for k, u in UCS.items()}
    # Canyon Lake Gorge: 53.5 m wide, 380 (boulders start to move) to 1,500 m3/s, slope from the paper's own tau*c = 0.06 = 0.15 S^0.25, beds 0.7 m; strength 14-86 MPa is an unverified lead
    S = (.06/.15)**4; q = np.array([380, 1500])/53.5; out["canyon_lake"] = dict(slope=round(S, 4), power_on_average_slope=[round(float(9.81*v*S), 1) for v in q], power_on_a_step=[round(float(9.81*v)) for v in q],
        threshold=[round(Pc(u, .7)) for u in (14, 86)], critical_depth_m=[round(float((v*v/9.81)**(1/3)), 1) for v in q], step_heights_seen_m=[7, 9])
    q = np.sqrt(3e14/(5*365.25*86400))/3*np.exp(-np.array([0, 3, 6, 9])/10); out["example"] = dict(years=[0, 3, 6, 9], power_on_a_step=[round(float(9.81*v)) for v in q], critical_depth_m=[round(float((v*v/9.81)**(1/3)), 1) for v in q])
    print(json.dumps(out, indent=1)); json.dump(out, open("data/dem/joints.json", "w"), indent=1)
