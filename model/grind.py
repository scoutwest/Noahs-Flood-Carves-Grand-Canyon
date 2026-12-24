"""Can passing rubble grind the basement ledge down? Can the wall run ahead of it, and can the rubble cross it?  (main document, Section 8.8)  ~1.5 min, 6 processes: python -m model.grind

Wear by rolling and bouncing rubble   Sklar & Dietrich 2004, as written in Mueller-Hagmann et al. 2020 eq. 2:  E = 0.08 g (s-1) Y/(kv sig^2) x (mass per width per second) x (1 - load/capacity) x T^-0.5 x (1-(u*/ws)^2)^1.5
Wear by suspended sand                Lamb, Dietrich & Sklar 2008 eq. 36, with their eq. 21, 24-26, 28, 35 (settling at full speed: true for sand in deep water)
Cover                                 1 - load/capacity at the river's own slope. Where the rubble needs a steeper slope than that, the bed is buried and wear is zero.
kv    1e6 = laboratory value for rock (Sklar & Dietrich); 1.4e7 = granite blocks in the Pfaffensprung sediment tunnel (5.3 mm in 4 years under 1.4 million t of cobbles, tunnel 4.4 m wide)
sig   tensile strength of the canyon's own schist and granite: 3.8 / 7.7 / 11.2 MPa, weakest site, mean, strongest (Bursztyn 2015, 21 tests). Y 59 GPa (granite, same tunnel); 50 is Sklar & Dietrich's general value.
Tools counted: only rock the flood cuts upstream of a point after the main fall has passed it, plus rock from the ledge steps upstream. Rock worn off boulders is counted as sand, which favours grinding.
Nothing is taken off the plucking law. That law already contains Canyon Lake's own grinding, so adding wear to a ledge moving at a share of the law counts some of it twice, in favour of the scenario (notebook 11Q, point 3)."""
import json, numpy as np
import model.water_ledger as w, model.phase2_headcut as h
G, RS, R, YR, DAY = 9.81, 2650., 1.65, h.YR, 86400.
CASES = {"low": dict(kv=1.4e7, sig=11.2), "middle": dict(kv=1.4e7, sig=7.7), "lab constant": dict(kv=1e6, sig=7.7), "most favourable": dict(kv=1e6, sig=3.8), "most favourable, rubble gathered in a 315 m slot": dict(kv=1e6, sig=3.8, slot=315.), "middle, no cover at all": dict(kv=1.4e7, sig=7.7, bare=1), "most favourable, no cover at all": dict(kv=1e6, sig=3.8, bare=1)}
def bed_wear(m, T, us, ws, kv, sig, Y=59e9):
    """Metres per second for m kg/m/s of rubble on bare rock."""
    return .08*G*R*Y/(kv*(sig*1e6)**2)*m*np.maximum(T, .05)**-.5*np.maximum(1-(us/ws)**2, 0)**1.5
def sand_wear(qs, q, S, kv, sig, Y=59e9, D=3e-4):
    """Metres per second for qs m2/s of suspended sand on bare rock."""
    H = w.depth(q, S, .1); us = np.sqrt(G*H*S); ws = R*G*D*D/(18e-6+np.sqrt(.75*.4*R*G*D**3)); ts = us*us/(R*G*D)/.03; Hb = min(1.44*D*(ts-1)**.5, H); z = np.geomspace(Hb, H*.999, 200); u = us/.41*np.log(z/(.1/30)); P = ws/(.41*us); zb = Hb/H; c = (((1-z/H)/(z/H))/((1-zb)/zb))**P
    U = q/H; flux = np.sum((c*u)[1:]*np.diff(z))+min(1.56*np.sqrt(R*G*D)*(ts-1)**.56, U)*Hb; wp = np.linspace(-ws, 6*us, 400); w3 = np.sum((wp+ws)**3*np.exp(-wp**2/(2*us*us)))*(wp[1]-wp[0])/np.sqrt(2*np.pi)/us
    return .36*RS*Y/(kv*(sig*1e6)**2)*qs/flux*w3
def ramp_slope(qb, q, d):
    """Slope that just carries qb m2/s of boulders of size d (the law of one_drop.ramp)."""
    hs = (q*d**(1/6)/(8.1*np.sqrt(G)))**.6; e = (np.maximum(qb, 0)/(5.7*np.sqrt(R*G*d**3)))**(2/3); S = np.full(np.shape(d), .01)
    for _ in range(12): S = ((e+.15*S**.25)*R*d/hs)**(1/.7)
    return S
def rubble_depth(km, qb0, q, Sb, alpha=.02, D=.65):
    """Rubble left standing above the river's own grade, km below a fall that sheds qb0 m2/s of boulders: the height its steeper slope needs from there on down."""
    x = np.linspace(km, km+400, 400); f = np.exp(-alpha*x); ex = np.maximum(ramp_slope(qb0*f, q, D*f**(1/3))-Sb, 0)*(qb0*f > 1e-6); ex = np.where(np.cumsum(ex <= 0) > 0, 0, ex); return float(ex.sum()*(x[1]-x[0])*1000)
def wear(x, X, sources, q, W, Sb, g, alpha=.02, D=.65, coarse=.36, sandy=.40):
    """Wear in m/s at nodes x. sources: (position, m3/s of rock) of everything being cut; only those upstream of a node count."""
    qb = np.zeros(len(x)); qs = np.zeros(len(x)); d = np.full(len(x), 1e-3)
    for s, v in sources:
        k = x >= s; f = np.where(k, np.exp(-alpha*np.maximum(x-s, 0)/1000), 0); qb += coarse*v*f/W; qs += np.where(k, sandy*v+coarse*v*(1-f), 0)/W; d = np.maximum(d, D*f**(1/3)*(v > 0))
    slot = g.get("slot"); m = W/slot if slot else 1.; qb = qb*m; H = w.depth(q, Sb, d); us = np.sqrt(G*H*Sb); T = H*Sb/(R*d)/w.tcrit(Sb)-1; cap = w.boulders(q, Sb, d); Fe = np.where(cap > 0, np.maximum(1-qb/np.maximum(cap, 1e-12), 0), 0.); Fe = np.where((qb < 1e-9) | bool(g.get("bare")), 1., Fe)
    ws = np.sqrt(4*R*G*d/3); a = dict(kv=g["kv"], sig=g["sig"]); return Fe*(bed_wear(RS*qb, T, us, ws, **a)+sand_wear(1., q, Sb, **a)*qs*m), Fe, RS*qb/m
def checks():
    o = {}; a = dict(kv=1.4e7, sig=10.); T = .04/.005-1                       # Pfaffensprung: theta 0.040, threshold 0.005 for a smooth floor
    o["tunnel granite, mm in 4 years"] = dict(law=round(float(bed_wear(1.4e9/4.4, T, 0., 1., **a)*1000), 1), measured=5.3)
    o["measured_mm_per_million_t_per_m"] = {"Pfaffensprung granite, cobbles": round(5.3/(1.4/4.4), 1), "LiWu River schist and quartzite, 2 years, all sediment (about 10 million t/yr, channel taken as 40 m)": [round(v/(20/40), 1) for v in (6, 8.5)]}
    return o
def ricobayo():
    """Rock removal by season against flow. Volumes are printed in Anton et al. 2015 (1935-37 split by their figure 7); flows are read off the bars of figure 7, so about +/-10 percent."""
    v = dict(zip(("1933-34", "1934-35", "1935-36", "1936-37", "Jan 1939"), ((369300, 250, 60), (302561, 210, 120), (379000, 560, 250), (309000, 500, 180), (221495, 800, 30)))); o = {}; base = None
    for k, (rock, mean, ann) in v.items():
        days = 365*ann/mean if k != "Jan 1939" else 10.; Q = mean if k != "Jan 1939" else 1500.; q = Q/90; law = float(h.K*(9810*(q*q/G)**(1/3)-h.b.TAU_C)*DAY); o[k] = dict(rock_m3=rock, mean_flow=Q, days=round(days), m3_per_day=round(rock/days), law_m_day=round(law, 1)); base = base or (rock/days, 230/days); o[k]["share_of_law"] = round(rock/days/base[0]*base[1]/law, 3)
    f = lambda ks: round(float(np.polyfit(np.log([o[k]["mean_flow"] for k in ks]), np.log([o[k]["m3_per_day"] for k in ks]), 1)[0]), 2); P = ["1934-35", "1935-36", "1936-37"]
    o["exponent of removal on flow"] = dict(after_stall_without_1939=f(P), after_stall_with_1939=f(P+["Jan 1939"]), all=f(["1933-34"]+P+["Jan 1939"]), our_law="about 0.67 (a little more near the threshold)"); return o
def topple(q, L_, eta, p=.5):
    """Factor of safety of a rock column at a fall's lip (Lamb & Dietrich 2009, eq. 4, level column; its height cancels). Below 1 it falls. eta: how far it sticks up into the flow; drag coefficient 1, bed friction 0.004."""
    U2 = (G*q)**(2/3); return round(float(G*L_*L_*(RS-1000*p)/2/(4*U2*L_+500*U2*eta)), 2)
def falls():
    from model.joints import Pc
    from model.phase2_layers import C
    F = json.load(open("data/dem/steady.json"))["scenario_flow_per_m"]; q = [v for k, v in F.items()]
    return dict(power_kW_m2=[round(9.81*v) for v in q], threshold_kW_m2={k: [round(Pc(v[0], .3)), round(Pc(v[1], .65)), round(Pc(v[2], 1.))] for k, v in C.items()}, toppling_safety={f"blocks {b} m, sticking up {e*100:.0f} cm": [topple(v, b, e) for v in q] for b in (.65, 1.) for e in (.02, .05, .1)},
        drop_of_water_at_a_34_m_step=[round(34+(v*v/G)**(1/3)-float(w.depth(v, .00132, .65)), 1) for v in q])
def cross():
    """Boulders against the river's own slope, on the ledge: how far below the main fall the rubble stops needing a steeper slope, and how high it stands. Rock cut per second is the model's own."""
    import model.ledge as g, model.limestone as L
    B = [tuple(b) for b in L.BASEMENT]; tr = []; g.run(slow=B, pace=.06, track=tr); o = {}
    for a, b in zip(tr[:-1], tr[1:]):
        for yr in (.5, 1, 2, 3, 4, 5, 6):
            if a[0] < yr <= b[0]:
                q = b[2]; W = 9*q; X = b[1]; i = int(X*1609.344/g.c.DX); rate = (a[1]-b[1])*1609.344/((b[0]-a[0])*YR); A = float(np.interp(g.c.R["rim"][i], g.c.LEV, g.c.R["A"][i])); qb = .36*rate*A/W; Sb = g.c.R["Sb"]; D = [rubble_depth(k, qb, q, Sb) for k in range(0, 300, 5)]
                o[f"year {yr}"] = dict(fall_at_mile=round(X-67), wall_m_day=round(rate*DAY), wall_share_of_law=round(rate*DAY/b[3], 2), boulders_m2_s=round(qb, 3), river_can_carry_m2_s=round(float(w.boulders(q, Sb, .65)), 4), pile_ends_km_below=next((5*j for j, v in enumerate(D) if v < 1), None), pile_height_m_at_km={k: round(D[k//5]) for k in (0, 25, 50, 100, 150)})
    return o
def grindrun(a):
    import model.ledge as g, model.limestone as L
    n, V, k = a; tr = []; B = [tuple(b) for b in L.BASEMENT]; o, lev, worn, tools = g.run(VF=V, slow=B, pace=.004, grind=k, keep=True, track=tr); x = g.c.R["x"]; mb = (x-x[g.c.NM-1])/g.MI; need = g.TOP-g.c.R["bed"]; r = {}
    for m in (20, 25, 30, 35, 40, 45, 50, 163, 170, 175, 180, 185, 190, 195, 200): i = int(np.argmin(abs(mb-m))); r[f"mile {m}"] = dict(need_m=round(float(need[i])), million_t_per_m=round(float(tools[i]), 1), worn_m=round(float(worn[i]), 2))
    P = lambda m: next(t[0] for t in tr if t[1] <= m+67); end = o["wall_at_lees_yr"]
    for m in (20, 30, 40, 50, 163, 175, 185, 200): d = r[f"mile {m}"]; d.update(fall_passed_yr=round(P(m), 1), needed_m_per_yr=round(d["need_m"]/(end-P(m)), 1), had_m_per_yr=round(d["worn_m"]/(end-P(m)), 3))
    for a_, b_ in B: q = (mb >= a_) & (mb <= b_); r[f"miles {a_:.0f}-{b_:.0f}"] = dict(need_m=round(float(need[q].mean())), million_t_per_m=round(float(tools[q].mean()), 1), worn_m=round(float(worn[q].mean()), 2), worn_enough_share=round(float((worn[q] >= need[q]).mean()), 2))
    return n, dict(ground_off_km3=o["ground_off_km3"], rubble_done_yr=o["wall_at_lees_yr"], by_place=r)
if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor
    import model.ledge as g
    with ProcessPoolExecutor(6, initializer=g.load) as e:
        c_ = e.submit(cross); J = [(f"{n}, {k}", V, dict(v)) for n, V in (("600,000", 6e14), ("1,000,000", 1e15)) for k, v in CASES.items()]; wr = dict(e.map(grindrun, J)); out = dict(checks=checks(), ricobayo=ricobayo(), upper_falls=falls(), rubble_on_the_ledge=c_.result(), grinding=wr)
    json.dump(out, open("data/dem/grind.json", "w"), indent=1)
    for k, v in out.items(): print("##", k); [print("  ", a, json.dumps(b)) for a, b in v.items()]
