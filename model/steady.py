"""Does a long flood keep cutting fast?  (main document, Section 8.8)  about 1 min, 6 processes: python -m model.steady

1. Gorges on one scale: pace seen over the WHOLE flood, pauses included, against this project's cutting law at the same flow per metre of width.
     Ricobayo       Anton et al. 2015: 230 m in the first season (166 days); season-mean flow bracketed 150-400 m3/s; about 90 m wide
     Tuttle Creek   Kansas, 1993, flat limestone and shale: about 300,000 m3 (Tuttle Creek modelling paper, abstract only) over a 30 m total drop, canyon about 177 m wide; daily flows
                    from the Corps of Engineers as printed in CRSQ 31(2). Pace = volume/(width x drop): the shift of the whole profile, which is what the model's R means
     Canyon Lake    the calibration, so 1 by construction
     Grand Coulee   Lehnigk et al. 2024: 67.8 km3, 169 m mean depth, 3.1 million m3/s, at most 15-19 floods before the cut was complete, 100 h each (their assumption). Length from their own
                    numbers (2,360 m/day x 6 floods x 100 h). Holds only if all the cutting was in the last glaciation, which others dispute
2. The full model (limestone.run, all rock from the rim) with pauses and ceilings."""
import json, numpy as np
DAY, YR = 86400., 365.25*86400
TC = np.array([16.25, 22.5, 26.5, 44.5, 55.8, 60, 60, 59, 58, 57, 56, 54, 53, 48, 46, 43, 38, 34, 30, 25, 20])*28.3168-5*28.3168       # 20 July-9 Aug, less about 5,000 cfs through the outlet gates
def law(q): import model.lava_dams as l; return l.law(q, 1.)
def row(pace, q): L = [law(v) for v in q]; return dict(flow_per_m=[round(v, 1) for v in q], pace_m_day=[round(v, 1) for v in pace], law_m_day=[round(v, 1) for v in L], pace_over_law=[round(min(pace)/max(L), 2), round(max(pace)/min(L), 2)])
def gorges():
    o = {"Ricobayo, first season": row([230/166], [150/90, 400/90])}
    o["Tuttle Creek 1993"] = row([3e5/(177*30)/21], [TC.mean()/250, TC.mean()/177]); o["Tuttle Creek 1993"]["energy_J_per_m3_rock"] = float(f"{TC.mean()*21*DAY*9810*30/3e5:.2g}")
    L = 2360*6*100/24; W = 67.8e9/169/L; o["Upper Grand Coulee"] = row([L/(n*100/24) for n in (19, 15)], [3.1e6/W]); o["Upper Grand Coulee"].update(length_km=round(L/1e3), width_km=round(W/1e3, 1), days_of_flood=[round(n*100/24) for n in (15, 19)])
    o["Canyon Lake (calibration)"] = dict(flow_per_m=[round(1000/53.5, 1), round(1500/53.5, 1)]); return o
def go(a): import model.limestone as L; return a[0], L.run(land="today", **a[1])
def least(a):
    """Lowest value of one input that still finishes both canyons."""
    import model.limestone as L
    nm, k, key, lo, hi = a
    if L.run(land="today", **{**k, key: hi})["ends"] != "Lees Ferry": return nm, None
    for _ in range(5): m = np.sqrt(lo*hi); lo, hi = (lo, m) if L.run(land="today", **{**k, key: m})["ends"] == "Lees Ferry" else (m, hi)
    return nm, float(f"{hi:.2g}")
if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor
    import model.limestone as L
    out = dict(gorges=gorges()); q = lambda v, y: float(np.sqrt(v/(5*YR)*np.exp(-y/5))/3); out["scenario_flow_per_m"] = {f"600,000 km3, year {y}": round(6e14/(5*YR)*np.exp(-y/5)/min(3*np.sqrt(6e14/(5*YR)*np.exp(-y/5)), 5000)) for y in (0, 3, 7)}
    J = {f"{v/1e9:,.0f} km3, {n}": dict(VF=v, **k) for v in (6e14, 1e15) for n, k in (("base", {}), ("basement at 0.11", dict(stall=.11)), ("basement at 0.06", dict(stall=.06)), ("whole route at 0.11", dict(M=.11)), ("speed ceiling 85 m/day", dict(Rcap=85.)))}
    B = [("600,000 km3: least long-run pace, share of the law", dict(VF=6e14), "M", .06, 1.), ("1,000,000 km3: same", dict(VF=1e15), "M", .06, 1.), ("600,000 km3: least pace in basement only", dict(VF=6e14), "stall", .02, 1.), ("1,000,000 km3: same, basement only", dict(VF=1e15), "stall", .02, 1.), ("600,000 km3: lowest speed ceiling, m/day", dict(VF=6e14), "Rcap", 80., 1000.), ("1,000,000 km3: same ceiling", dict(VF=1e15), "Rcap", 80., 1000.)]
    with ProcessPoolExecutor(6, initializer=L.load) as e:
        f = e.map(least, B); out["runs"] = {n: {k: r[k] for k in ("ends", "lake_yr", "lees_yr", "miles_main", "miles_marble")} for n, r in e.map(go, J.items())}; out["least_needed"] = dict(f)
    print(json.dumps(out, indent=1)); json.dump(out, open("data/dem/steady.json", "w"), indent=1)
