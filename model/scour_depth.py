"""Would the flood over the basement ledge keep drilling pits?  Published scour formulas.  Rules, fixed first, and results: notes/Scour formula test - rules and results.md
python -m model.scour_depth     under 1 min. Results: data/dem/scour_depth.json
veronese  Veronese 1937: depth below TAILWATER = 1.90 H^0.225 q^0.54 (USBR Best Practices D-1, eq. D-1-10)
mason     Mason & Arumugam 1985: K q^x H^y h^w/(g^v d^z), d = 0.25 m (same, eq. D-1-12)
          Both give depth below the water surface. The pit in rock is that less h, the water already standing over the rock. Both are fits to jets falling below dams.
power     power per m2 in a sheet of water at speed V is rho V^3/2. Turned down into a pit it holds for 6.2 times the sheet's thickness B, then falls as (6.2 B/Z)^1.5 (standard flat-jet result: speed ~ (6.2 B/Z)^0.5).
speed     Ricobayo's rock per joule: rock cut = power of the falling water x time / E. Inputs from Anton et al. 2015 and model/grind.py; the 70-100 m drop there is our reading, 90 used."""
import json, numpy as np
G = 9.81
def veronese(q, H, h): return 1.90*H**.225*q**.54-h
def mason(q, H, h): return (6.42-3.1*H**.10)*q**(.6-H/300)*H**(.15+H/200)*h**.15/(G**.3*.25**.1)-h
RIC = {"January 1939": 1500*G*1000*90*86400/22000, "1935-37": 530*G*1000*90*86400/2325}          # J per m3 of granite
def rate(q, H, E, L=90., rho=1000.): return rho*G*q*H*86400/E/L          # m a day in a pit L long, all of the drop spent in it
def gather(q, h, d, b=450., Wmax=5000.):
    """Energy per m2 of bed in a slot b wide cut d deep into the ledge, against that of the whole wide river (W = 3 Q^0.5, at most Wmax). The river's total flow and slope are kept; flow shares go as area x (hydraulic radius)^(2/3), so drag on the slot's walls counts."""
    Q = min(9*q*q, Wmax*q); W = Q/q; k = q/h**(5/3); slot = lambda y: k*b*(y+d)*(b*(y+d)/(b+2*d))**(2/3); lo, hi = 0., h
    for _ in range(60): y = (lo+hi)/2; lo, hi = (y, hi) if slot(y)+k*(W-b)*y**(5/3) < Q else (lo, y)
    s = slot(lo); return s/Q, s/b/q
if __name__ == "__main__":
    o = {}
    # checks: flow per metre, drop, water depth over the rock (READ OR ASSUMED, see the notes), range of each
    C = {"Ricobayo": ([(q, H, h) for q in (1000/90, 3000/90) for H in (70., 100.) for h in (5., 20.)], (50, 100)), "Kariba": ([(q, H, h) for q in (120., 170.) for H in (85., 100.) for h in (15., 25.)], (70, 85))}
    for n, (cs, seen) in C.items():
        for f in (veronese, mason): v = [f(*c) for c in cs]; m = float(np.median(v)); o[f"check {n} {f.__name__}"] = dict(low=round(min(v)), middle=round(m), high=round(max(v)), seen=seen, passes=bool(seen[0]/1.5 <= m <= seen[1]*1.5))
    for q, h in ((471, 40.4), (530, 43.3), (802, 55.6), (977, 62.5)):
        V = q/h
        for n, H in ((f"own speed, head {V*V/2/G:.0f} m", V*V/2/G), ("15 m", 15.), ("54 m", 54.)):
            v = (2*G*H)**.5; B = q/v; P = lambda Z, rho=1330.: rho*v**3/2/1000*min(1., 6.2*B/Z)**1.5
            o[f"flow {q} | drop {n}"] = dict(pit_veronese=round(veronese(q, H, h)), pit_mason=round(mason(q, H, h)), power_top_kW_m2=round(P(1.)), power_at_100_m=round(P(100+h)), power_at_200_m=round(P(200+h)), m_per_day=[round(rate(q, H, E), 1) for E in RIC.values()])
    o["J per m3 at Ricobayo"] = {k: float(f"{v:.2g}") for k, v in RIC.items()}; o["Ricobayo m/day by this rule, 1939"] = round(rate(1500/90, 90., RIC["January 1939"]), 1)
    for y in (100.,):          # drop needed for a 100 m pit
        for f in (veronese, mason): o[f"drop needed for a 100 m pit, flow 530, {f.__name__}"] = next((round(float(H), 1) for H in np.arange(1, 150, .5) if f(530, H, 43.3) >= y), None)
    o["main fall passing at 800 m a day, trench m"] = [round(rate(530, 54., E, L=1.)/800, 1) for E in RIC.values()]
    # energy budget: behind the main fall the river's only income is its slope. Share of ALL that energy needed to drill holes over a share p of the ledge at 2 m a day (flow 530, slope 0.0013, water 1165-1330 kg/m3)
    CL = 1070*G*1000*30*3*86400/2.3e5          # Canyon Lake Gorge: 1,070 m3/s for 3 days down about 30 m (3 percent of 1 km) took 230,000 m3 (Lamb & Fonstad 2010)
    o["J per m3 at Canyon Lake"] = float(f"{CL:.2g}")
    for p in (.06, .13, .2):
        for n, E in (*RIC.items(), ("Canyon Lake", CL)): o[f"energy needed for 2 m a day | holes {p:.0%} | {n}"] = [f"{2*p*E/(r_*G*530*.0013*86400):.0%}" for r_ in (1165., 1330.)]
    # corrected 2026-12-31: the lines above spread the river's energy over its full width, about 4.8 km, but the ledge is 450 m wide. As a slot deepens it gathers the flow. Mean over a bench 0-100 m deep.
    for q, h in ((471, 40.4), (530, 43.3), (802, 55.6), (977, 62.5)): o[f"slot 450 m, flow {q}: share of river, energy per m2 against wide river, at 0/30/100 m"] = [[round(float(v), 2) for v in gather(q, h, d)] for d in (0, 30, 100)]
    g_ = float(np.mean([gather(530, 43.3, d)[1] for d in np.linspace(0, 100, 101)])); o["slot 450 m, flow 530: mean gathering over 0-100 m"] = round(g_, 2)
    for p in (.06, .13, .2):
        for n, E in (*RIC.items(), ("Canyon Lake", CL)): o[f"GATHERED energy needed for 2 m a day | holes {p:.0%} | {n}"] = [f"{2*p*E/(r_*G*530*.0013*86400)/g_:.0%}" for r_ in (1165., 1330.)]
    json.dump(o, open("data/dem/scour_depth.json", "w"), indent=1); [print(k, "|", v) for k, v in o.items()]
