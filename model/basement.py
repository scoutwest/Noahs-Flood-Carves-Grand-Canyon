"""Would the basement rock stall the main fall?  (main document, Section 8.8)  about 1.5 min, 6 processes: python -m model.basement

Cracks and layering in the basement, set against the river's direction, then a pace for each reach through model/limestone.py (its "stall" input).
NOTE: the runs here slow the WHOLE canyon wall, which is wrong for a stall in basement rock (only the bottom eighth of the wall). Use model/ledge.py for results; the crack and layering tables here stand.
"Against the flow" = dipping UPSTREAM. Checked on the photographs of Anton et al. 2015, figures 4d, 4e and 4g, where the flow is drawn as an arrow. "Toward" = dipping downstream.
Along-flow dip of a plane: atan(tan(dip) x cos(dip direction - flow direction)). Plus = downstream, minus = upstream (against).
Sources of the readings
  layering  USGS I-2688 digital map (Billingsley 2000), gcatd.shp: 154 basement foliation and cleavage readings, right-hand rule (checked: Supergroup beds come out dipping north-east, and Hakatai
            north-west, as USGS WSP 556 states). River direction: this project's river line, 1.5 miles of it centred on the reading.
  cracks    CRACKS below. None of the 562 joints in the USGS data release (P1OXUWOP) and three USGS digital maps (I-2688, I-2766, SIM 2900) is in the basement.
  maps      Bureau of Reclamation dam-site maps by Murdock, 1942-43, scanned in USGS Professional Paper 1909, figure 10. Lines measured on the page, against the river on the same page. No joint dips are given."""
import json, os, numpy as np
MI = 1609.344
# river miles (model mile + 61.5); what the source says; class: K = measured and not leaning steeply upstream, U = not known
CRACKS = [(77.8, "Mineral Canyon", "irregular, near vertical; trends slightly west of north and N 60 E", "WSP 556", "U"), (85.1, "Granite Wall", "main cracks dip steeply north, across a west-flowing river", "WSP 556", "K"),
          (87.5, "Kaibab Trail to Bright Angel", "near vertical, mostly N 55-80 W", "Hodgson 1961, figure in NASA report 19690023421", "K"), (105.5, "Ruby to Serpentine", "sheeting strikes north-west, dips 20-30 NE, 4 square miles of gabbro", "Noble & Hunter 1916, PP 98-I", "K"),
          (110.7, "Hakatai", "numerous, irregular", "WSP 556", "U"), (225.9, "Diamond Creek", "irregular, large blocks; the clearest run slightly west of north; dip not given", "WSP 556", "U"), (228.6, "Travertine Canyon", "irregular", "WSP 556", "U"),
          (236.3, "Upper Gneiss", "2 joints mapped, dip not given", "PP 1909", "U"), (237.5, "Lower Gneiss", "8 joints mapped, dip not given", "PP 1909", "U"), (239.3, "Upper Separation", "3 joints mapped, dip not given; 2 shear planes dip 60-65 across the river", "PP 1909", "U"),
          (240.2, "Lower Separation", "4 joints mapped, dip not given", "PP 1909", "U"), (246.2, "Spencer Canyon", "main cracks flat, near vertical, and about 45 degrees dipping DOWNSTREAM", "WSP 556", "K"), (255.5, "Devils Slide", "few cracks", "WSP 556", "U")]
KNOWN = [(23., 29.), (42.5, 46.), (182.7, 186.7)]       # model miles covered by the K sites: to the next change of rock, or 2 miles either side
ROSE = [(281.5, 265), (306, 198), (300, 185), (326, 115), (357, 58), (20, 86), (38.5, 132), (78, 54)]      # Hodgson stations 13-16 (on the basement): direction of each petal, its length on the page (a share, not a count)
# page x, y of both ends of each mapped joint (190 dots per inch), and the river's downstream line on the same page
MAPS = {"Upper Gneiss": (((1580, 720), (330, 775)), [((1007, 362), (910, 592)), ((1268, 385), (1294, 655))]),
        "Lower Gneiss": (((1540, 1010), (400, 540)), [((552, 670), (565, 700)), ((588, 684), (600, 720)), ((604, 690), (622, 724)), ((631, 700), (645, 738)), ((1165, 420), (1415, 742)), ((600, 577), (700, 475)), ((720, 1105), (830, 1035)), ((895, 1110), (945, 1042))]),
        "Upper Separation": (((1540, 760), (440, 890)), [((1157, 716), (980, 628)), ((1028, 873), (1014, 958)), ((1197, 860), (1172, 1020))]),
        "Lower Separation": (((1500, 745), (160, 755)), [((855, 537), (861, 657)), ((1352, 548), (1403, 700)), ((1307, 805), (1318, 900)), ((317, 563), (355, 650))])}
def acute(a): a = abs(a) % 180; return min(a, 180-a)
def along(dipdir, dip, flow): return float(np.degrees(np.arctan(np.tan(np.radians(min(dip, 89.9)))*np.cos(np.radians(dipdir-flow)))))
def river():
    from pyproj import Transformer
    d = np.load("data/dem/phase2_profile_modern.npz"); x, y = Transformer.from_crs(4326, 26712, always_xy=True).transform(d["lon"], d["lat"]); m = d["mile"]
    f = lambda q, h=.75: float(np.degrees(np.arctan2(np.interp(q+h, m, x)-np.interp(q-h, m, x), np.interp(q+h, m, y)-np.interp(q-h, m, y))) % 360); return m, x, y, f
def layering():
    """Every basement layering reading: mile, km from river, dip direction, dip, flow, angle between layer and river, along-flow dip."""
    f = "data/geology/basement_layering.json"
    if os.path.exists(f): return json.load(open(f))
    import shapefile
    m, x, y, flow = river(); o = []
    r = shapefile.Reader("refs/basement/i2688/shapefiles/gcatd")
    for s, a in zip(r.shapes(), r.records()):
        if "foliation" not in a["PTTYPE"] and "crenulation" not in a["PTTYPE"] or "magmatic" in a["PTTYPE"]: continue
        d = np.hypot(x-s.points[0][0], y-s.points[0][1]); k = int(d.argmin()); dip = 90 if "vertical" in a["PTTYPE"] else a["DIP"]; q = flow(m[k]); dd = (a["STRIKE"]+90) % 360
        o.append(dict(type=a["PTTYPE"], mile=float(m[k]), km=round(float(d[k])/1000, 2), strike=a["STRIKE"], dip=dip, flow=round(q), angle=round(acute(a["STRIKE"]-q)), along=round(along(dd, dip, q))))
    json.dump(o, open(f, "w"), indent=0); return o
def lean(L):
    a = np.array([l["along"] for l in L]); g = np.array([l["angle"] for l in L])
    return dict(readings=len(L), middle_angle_to_river=round(float(np.median(g))), share_within_30_deg_of_square=round(float((g >= 60).mean()), 2), dips_upstream_20_to_75=round(float(((a <= -20) & (a >= -75)).mean()), 2), dips_downstream_20_to_75=round(float(((a >= 20) & (a <= 75)).mean()), 2), steeper_than_75_or_flat=round(float(((abs(a) > 75) | (abs(a) < 20)).mean()), 2))
def patches(against, v): return [(a, b, v) for a, b in against]
def rest(spans):
    """The basement miles not in spans."""
    from model.limestone import BASEMENT
    o = []
    for a, b in BASEMENT:
        c = a
        for u, v in sorted(s for s in spans if s[1] > a and s[0] < b): o += [(c, u)] if u > c else []; c = v
        o += [(c, b)] if b > c else []
    return o
def even(f, v): return 1/(f/v+1-f)               # one pace for basement of which a share f, in many short stretches, runs at v and the rest at the full law
def go(a): import model.limestone as L; return a[0], L.run(land="today", **a[1])
def most(a):
    """Largest share of basement that may run at pace v."""
    import model.limestone as L
    nm, V, v = a; ok = lambda f: L.run(land="today", VF=V, stall=even(f, v))["ends"] == "Lees Ferry"
    if ok(1.): return nm, 1.
    lo, hi = 0., 1.
    for _ in range(7): m = (lo+hi)/2; lo, hi = (m, hi) if ok(m) else (lo, m)
    return nm, round(lo, 3)
if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor
    import model.limestone as L
    from model.joints import Pc
    m, x, y, flow = river(); F = layering(); near = [l for l in F if l["km"] <= 1 and l["dip"] >= 10]
    out = {"crack_sites": [dict(river_mile=r, site=s, says=t, source=u, flow_direction=round(flow(r-61.5)), known=c == "K") for r, s, t, u, c in CRACKS]}
    f0 = flow(26.); w = np.array([l for _, l in ROSE], float); g = np.array([acute(a-f0) for a, _ in ROSE]); out["hodgson_basement_joints"] = dict(flow=round(f0), share_within_30_deg_of_river=round(float(w[g <= 30].sum()/w.sum()), 2), share_within_30_deg_of_square=round(float(w[g >= 60].sum()/w.sum()), 2))
    out["gabbro_sheeting_along_flow_dip"] = [round(along(45, d, flow(q))) for q in (42.5, 44., 46.) for d in (20, 30)]
    ang = lambda s: np.degrees(np.arctan2(s[1][1]-s[0][1], s[1][0]-s[0][0])); J = {k: [round(acute(ang(j)-ang(r))) for j in js] for k, (r, js) in MAPS.items()}; al = sum(J.values(), []); out["mapped_joints_angle_to_river"] = dict(**J, all=len(al), within_30_of_square=sum(a >= 60 for a in al), within_30_of_river=sum(a <= 30 for a in al))
    out["layering_upper_gorge_within_1_km"] = {"miles 18-52": lean([l for l in near if 18 <= l["mile"] <= 52]), **{f"miles {a}-{b}": lean([l for l in near if a <= l["mile"] < b]) for a, b in ((18, 23), (23, 29), (29, 36), (36, 46), (46, 52))}}
    ag = []                                      # layering read as if it were cracks: each mile of the upper gorge goes to its nearest reading; the two Separation sites (miles 176.5-180) dip upstream by map
    for q in range(18, 52): l = min(near, key=lambda l: (abs(l["mile"]-q-.5), l["km"])); ag += [(q, q+1)] if -75 <= l["along"] <= -20 else []
    ag += [(176.5, 180.)]; out["layering_against_miles"] = sum(b-a for a, b in ag)
    q7 = {k: 9.81*v for k, v in json.load(open("data/dem/steady.json"))["scenario_flow_per_m"].items()}; out["power_at_a_fall_kW_m2"] = {k: round(v) for k, v in q7.items()}
    out["threshold_kW_m2"] = {n: round(Pc(*a)) for n, a in {"cracks 0.65 m, vertical": (159, .65, 2.73, 1.5, 1., 1.14), "same, 80 deg downstream": (159, .65, 2.73, 1.5, 1., .67), "same, 80 deg upstream": (159, .65, 2.73, 1.5, 1., 1.26), "same, 45 deg downstream": (159, .65, 2.73, 1.5, 1., .51), "same, 45 deg upstream": (159, .65, 2.73, 1.5, 1., .51),
        "worst: strongest rock, 3 m, one set, rough, 85 deg upstream, long blocks": (191, 3., 1.22, 3., 1., 1.77)}.items()}
    out["ricobayo_after_the_stall"] = dict(retreat_m=40, flood_days=630, m_per_day=round(40/630, 3), share_of_law=[round(40/630/24.7, 4), round(40/630/12.8, 4)])
    c = 59e3; out["grand_coulee_share_of_law_if_floods"] = {n: round(c/(n*100/24)/544.3, 2) for n in (6, 15, 19, 52, 108)}
    un = rest(KNOWN); out["basement_miles"] = dict(all=sum(b-a for a, b in L.BASEMENT), cracks_known=sum(b-a for a, b in KNOWN), cracks_not_known=sum(b-a for a, b in un))
    P = {}
    for V in (6e14, 1e15):
        n = f"{V/1e9:,.0f} km3"; P[f"{n}, nothing stalls"] = dict(VF=V)
        for v in (.11, .06, .004): P[f"{n}, unknown miles at {v}"] = dict(VF=V, stall=patches(un, v)); P[f"{n}, layering acts as cracks, {v}"] = dict(VF=V, stall=patches(ag, v)); P[f"{n}, all basement at {v}"] = dict(VF=V, stall=v)
        for v in (.11, .06): P[f"{n}, lower gorge only at {v}"] = dict(VF=V, stall=[(162., 202., v)]); P[f"{n}, upper gorge only at {v}"] = dict(VF=V, stall=[(18., 52., v)])
        for a, b in ((176., 178.), (176., 180.), (30., 32.)): P[f"{n}, miles {a:.0f}-{b:.0f} at 0.004"] = dict(VF=V, stall=[(a, b, .004)])
    Q = [(f"{V/1e9:,.0f} km3 at {v}", V, v) for V in (6e14, 1e15) for v in (.11, .06, .004)]
    with ProcessPoolExecutor(6, initializer=L.load) as e: s = e.map(most, Q); r = dict(e.map(go, P.items())); s = dict(s)
    out["runs"] = {k: {j: v[j] for j in ("ends", "lake_yr", "lees_yr", "miles_main", "miles_marble")} for k, v in r.items()}; T = out["basement_miles"]["all"]; out["most_basement_that_may_stall"] = {k: dict(share=v, miles=round(v*T, 1)) for k, v in s.items()}
    json.dump(out, open("data/dem/basement.json", "w"), indent=1); print(json.dumps({k: v for k, v in out.items() if k not in ("crack_sites", "runs")}, indent=0)); [print(k, "|", *v.values()) for k, v in out["runs"].items()]
