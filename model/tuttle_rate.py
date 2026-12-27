"""Does a waterfall keep speeding up at flows like ours?  Blocker 4 (main document, Section 8.8; notes/Slowest pace test - rules and results.md)
<5 s: python -m model.tuttle_rate      Results: data/dem/tuttle_rate.json
Equation 4 of Mathews et al. 1998 (Corps of Engineers, fitted to retreat measured at Tuttle Creek spillway, 1993, and a few other rock spillways):
    R = exp(3.77 - 0.57 ln K) x [(qH)^(1/3) - 1.19 K^(1/2.25)]     R ft/day, q cfs/ft, H ft, K erodibility index
Its authors say it is built to OVERPREDICT, is essentially site specific, and is drawn only to (qH)^(1/3) = 40 and K = 200."""
import json, numpy as np
from model.joints import rqd, UCS
from model.erodibility import K_index
from model.steady import law, TC
FT = .3048
def attack(q, H): return (q/FT**2*H/FT)**(1/3)                                     # q m2/s, H m -> the paper's (qH)^(1/3)
def rate(q, H, K): return float(max(0., np.exp(3.77-.57*np.log(K))*(attack(q, H)-1.19*K**(1/2.25)))*FT)       # m/day
def ki(ucs, s, jn=2.73, jr=1.5, ja=1., js=1.1): return float(K_index(ucs, rqd(s), jn, jr, ja, js))
def kneed(R, q, H):
    """Largest erodibility index (strongest rock) that still gives R m/day."""
    lo, hi = 1e-3, 1e5
    for _ in range(80): m = (lo*hi)**.5; lo, hi = (m, hi) if rate(q, H, m) >= R else (lo, m)
    return round(lo, 1)
if __name__ == "__main__":
    o = {}
    # Table 3: average and greatest retreat of each step, ft, over 21 days
    T = {"1": (130, 130), "2": (86, 130), "3": (129, 250), "4": (82, 210), "5": (38, 65), "6+7": (125, 173), "8": (172, 275)}
    o["tuttle_measured_m_day"] = {k: [round(v*FT/21, 2) for v in t] for k, t in T.items()}; q = [TC.mean()/w for w in (839*FT, 200*FT)]
    o["tuttle_flow_per_m_wide_and_narrow_end"] = [round(float(v), 1) for v in q]; o["tuttle_law_m_day"] = [round(law(v), 1) for v in q]
    o["tuttle_equation_step_6+7_K31_and_57"] = [[round(rate(v, 26.2*FT, K), 1) for v in q] for K in (31, 57)]
    # Perlea et al. 2010, Fig. 6: step 3, three intervals: flow per metre of width, measured m/day, their K
    o["step_3_over_time"] = [dict(q=v, measured=r, law=round(law(v), 1), share_of_law=round(r/law(v), 3), equation=round(rate(v, 1.2, K), 2)) for v, r, K in ((3.37, 7.92, 7), (7.16, .85, 13), (5.30, .16, 41))]
    CL = [ki(u, .7) for u in (14, 86)]; o["canyon_lake"] = dict(K=[round(k) for k in CL], equation_m_day={f"q {v}, step {h} m": [round(rate(v, h, k), 1) for k in CL] for v, h in ((19, 7), (28, 9))}, law=[round(law(v)) for v in (19, 28)])
    o["ricobayo_100m_fall"] = {f"K {K}": [round(rate(v, 100, K), 1) for v in (1.7, 4.4)] for K in (100, 1000, 5000)}
    o["grand_coulee_192m_fall"] = {f"K {K}": [round(rate(v, 192, K)) for v in (260, 310)] for K in (30, 100, 1000)}
    KC = {k: round(ki(u, .65)) for k, u in UCS.items()}; KC["Redwall, weakest reading"] = round(ki(151, .3, 3.34, 1, 2, 1.05)); KC["Muav, weakest reading"] = round(ki(113, .3, 3.34, 1, 2, 1.05)); o["canyon_K"] = KC
    o["ours_m_day"] = {f"q {v}, fall {h} m": dict(attack=round(attack(v, h)), law=round(law(v)), **{f"K {K}": round(rate(v, h, K), 1) for K in (10, 30, 100, 200, 1000, *sorted(set(KC.values())))}, K_for_430=kneed(430, v, h)) for v in (200, 300, 500, 700) for h in (54, 200)}
    print(json.dumps(o, indent=1)); json.dump(o, open("data/dem/tuttle_rate.json", "w"), indent=1)
