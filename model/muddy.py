"""Would a muddy flow ease blocker 1?  (rules, fixed first, and results: notes/Mud test - rules and results.md)
python -m model.muddy [main | half | bad1 | bad2 | extra | wide1 | wide2 | rock | grind | grind4 | tied | gravel] [processes]   main about 2 min with 6; the others about 1 min each with 2, side by side
  Each part writes data/dem/muddy_PART.json; the published data/dem/muddy.json is those parts merged.

model/late_dams.py (outlet model, small dams optional) with a share c of the flow taken up by fine mud. rho = 1000 + 1650 c.
  outflow    unchanged: critical flow does not depend on density, and at this depth the flow is far too turbulent for stickiness to matter (brake() below)
  boulders   lighter in mud: R = 2650/rho - 1 in the boulder law, at the main fall, on the route and below the cliffs
  sand       same R in Engelund-Hansen: more sand carried from the canyon AND from loose outlet walls (walls=False: walls wear as in clear water, granted)
  plucking   shear and power x rho/1000; with LIFT on, the pace also rises as blocks get lighter (assumed in proportion)
  mud itself carried freely, evenly mixed, no damping of turbulence (all favourable)
  cleardams  the small dams' water carries no mud, and the breaking threshold is the clear-water one
  late       mud only once the pool has fallen to the outlet's starting floor, 2,293 m. The breaking threshold uses the muddy value throughout (favourable)."""
import json, sys, numpy as np
import model.outlet as o, model.coupled_notch as c, model.ledge as g, model.plugged as pl, model.late_dams as ld, model.water_ledger as w, model.one_drop as od, model.phase2_headcut as h, model.limestone as L
YR, G = c.YR, 9.81; K0 = h.K; B0, S0, RAMP0, CAP0 = w.boulders, w.sand, od.ramp, c.Cap; NOW = dict(c=0.); WEAR = {}          # WEAR: grinding rate by mud share, when it is tied to mud (model/knocks.py)
def rel(m): return (1000+1650*m)/1000
def sub(m): return 2.65/rel(m)-1          # submerged weight of rock against the fluid; 1.65 in clear water
def ramp(q, al, H, D, Sb, n=100, it=6, bis=24, split=0., R=1.65):
    """one_drop.ramp with the 1.65 made an input."""
    q, al, H, D = (np.asarray(v, float)[..., None] for v in (q, al, H, D)); y = np.linspace(0, 12, n); dx = (y[1]-y[0])*1000/al
    d = D*np.exp(-y*(1/3+split/al)); hs = (q*d**(1/6)/(8.1*np.sqrt(G)))**.6
    def slope(qb):
        S = np.full(np.broadcast(q, y).shape, .01); e = (qb*np.exp(-y)/(5.7*np.sqrt(R*G*d**3)))**(2/3)
        for _ in range(it): S = ((e+.15*S**.25)*R*d/hs)**(1/.7)
        return S
    lo, hi = np.full(q.shape, -14.), np.full(q.shape, 4.)
    for _ in range(bis):
        m = (lo+hi)/2; S = slope(np.exp(m)); s_ = np.clip(S-Sb, 0, None); use = (s_.sum(-1, keepdims=True)-(s_[..., :1]+s_[..., -1:])/2)*dx; big = (use > H) | (S[..., :1] > .08); hi = np.where(big, m, hi); lo = np.where(big, lo, m)
    return np.exp(lo)[..., 0], slope(np.exp(lo))[..., 0]
def make(R, a):
    od.ramp = lambda *x, **k: ramp(*x, **k, R=R)
    try: return CAP0(*a)
    finally: od.ramp = RAMP0
class Cap:
    """Clear and muddy tables side by side; the one in use follows NOW."""
    def __init__(s, *a): s.t = {m: make(sub(m), (WEAR.get(m, a[0]), *a[1:])) for m in {0., MUD}}
    def __call__(s, q, H): return s.t[NOW["c"]](q, H)
LIFT = False          # True: blocks also weigh less in mud, so they come loose faster (model/lift.py). Off by default, so results from before 2026-12-31 can be repeated
def lift(m): return 1.65/(rel(m)*sub(m)) if LIFT else 1.          # 1.11 at 10 percent mud, 1.25 at 20
def setmud(m): NOW["c"] = m; h.K = K0*rel(m)*lift(m)
class Muddy(ld.Late):
    def __init__(s, *a, late=False, wallmud=True, cleardams=False, **k): super().__init__(*a, **k); s.late, s.wallmud, s.cleardams = late, wallmud, cleardams; s.solid = 0.; s.on_t = None; setmud(0. if late else MUD)
    def flow(s, z, X):
        if s.late and s.on_t is None and float(np.interp(s.v/s.part, s.V, s.g)) <= o.CREST: setmud(MUD); s.on_t = s.t
        if s.cleardams: setmud(MUD if not s.late or s.on_t is not None else 0.)          # muddy again unless the dams' water is most of the river now (until 2027-01-01 it stayed clear for good)
        m = NOW["c"]
        if not s.wallmud: NOW["c"] = 0.          # only the outlet's walls call sand() inside flow()
        q = super().flow(z, X); NOW["c"] = m
        if s.cleardams and s.feed() > s.q: setmud(0.)          # the small dams' water, clear, is now most of the river
        return q
    def advance(s, z, dt): v = s.v; f = s.feed(); r = super().advance(z, dt); s.solid += (v-s.v+f*dt)*NOW["c"]; return r
def patch(m):
    """Point the shared laws at a mud share m, for this process."""
    global MUD
    MUD = m; g.table.cache_clear(); c.Cap = Cap; setmud(m)
    w.boulders = lambda q, S, D, R=None, H=None, tc=None: B0(q, S, D, sub(NOW["c"]) if R is None else R, H, tc); w.sand = lambda q, S, d, R=None: S0(q, S, d, sub(NOW["c"]) if R is None else R)
def one(a):
    n, k = a; k = dict(k); WEAR.clear(); WEAR.update(k.pop("wear", {})); patch(k.pop("mud", 0.)); k.update(alpha=WEAR[MUD]) if WEAR else None; fine = k.pop("fine", 1.)
    kw = {q: k.pop(q) for q in ("level", "b", "walls", "vol", "t0", "dur", "late", "wallmud", "cleardams") if q in k}; k["Pc"] = k.get("Pc", 930.)/(1 if kw.get("cleardams") else rel(MUD))
    O = Muddy(p=dict(k), lakes=0, basin="doc", **kw); r = g.run(land="today", outlet=O, tmax=20., dtm=5.*fine, cfl=.5*fine, **k); H = np.array(O.log); 
    lost = lambda s: round(float(np.interp(s*O.out, np.cumsum(H[:, 2]*np.diff(H[:, 0], append=H[-1, 0]))*YR, H[:, 0])), 2)
    return n, dict(ends=r["ends"], miles=r["wall_miles"], all_cut_yr=round(float(r["all_cut_yr"]+O.skip/YR), 1) if r["all_cut_yr"] else None, width_end=round(float(H[:, 1].max())), peak_Mm3s=round(float(H[:, 2].max()/1e6), 1), half_gone_yr=lost(.5), out_km3=round(O.out/1e9), solids_km3=round(O.solid/1e9), mud_from_yr=round(O.on_t/YR, 2) if O.on_t is not None else None, ledge_left_mi=r["ledge_miles_left"])
def brake():
    """How sticky the mud must be to slow the starting outflow: laminar sheet flow, u = rho g h^2 S/(3 mu)."""
    H = 3000-o.CREST; d = 2/3*H; u = np.sqrt(G*d); return dict(depth_m=round(d), speed_m_s=round(u), viscosity_Pa_s={f"{s}x slower, slope {S}": float(f"{1660*G*d*d*S/(3*u/s):.1g}") for s in (10, 57, 300) for S in (.002, .01)})
OUTLETS = {"loose": dict(b=100., walls="plug"), **{f"held {b} m": dict(b=float(b), walls="fixed") for b in (100, 200, 400, 800, 1600)}}
def main_():
    J = {}; H = dict(pl.HELP, level=3000.)
    for n, k in OUTLETS.items():
        for m in (0., .1, .2, .4):
            for d, v in (("", {}), (" + 30 m dams", dict(vol=5490., t0=2., dur=2.))):
                J[f"{n} | mud {m:.0%}{d}"] = dict(H, **k, mud=m, **v)
                if m and n in ("loose", "held 400 m"): J[f"{n} | mud {m:.0%}, late{d}"] = dict(H, **k, mud=m, late=True, **v)
                if m and n == "loose": J[f"{n} | mud {m:.0%}, walls as in clear water (granted){d}"] = dict(H, **k, mud=m, wallmud=False, **v)
    return J
def again(kind):
    HP, D, al = pl.HELP, dict(vol=5490., t0=2., dur=2.), [tuple(b) for b in L.BASEMENT]; H = dict(HP, level=3000.); lo = dict(H, **OUTLETS["loose"]); hd = lambda b: dict(H, b=float(b), walls="fixed")
    if kind == "half": return {n+" | half step": dict(k, fine=.5) for n, k in {"loose | mud 20% + 30 m dams": dict(lo, mud=.2, **D), "loose | mud 20%, late + 30 m dams": dict(lo, mud=.2, late=True, **D), "loose | mud 10% + 30 m dams": dict(lo, mud=.1, **D), "loose | mud 20%": dict(lo, mud=.2), "held 400 m | mud 20%": dict(hd(400), mud=.2), "held 200 m | mud 10%": dict(hd(200), mud=.1)}.items()}
    if kind == "rock":
        RK = {"middle rock": {}, "grinding only": dict(alpha=.05), "blocks only": dict(D=.3), "share only": dict(coarse=.25, Dcoarse=.25), "helpful": HP}; W = {"held 200 m": hd(200), "held 400 m": hd(400), "held 800 m": hd(800), "loose": lo}; bare = lambda k: {a: b for a, b in k.items() if a not in HP}
        J = {f"{w_} | {n} | mud 20% + 30 m dams, their water clear": dict(bare(k), **v, mud=.2, cleardams=True, **D) for w_, k in W.items() for n, v in RK.items() if not (n == "helpful" and w_ in ("held 800 m", "loose"))}
        return J | {f"{w_} | middle rock | mud 20% + 30 m dams": dict(bare(k), mud=.2, **D) for w_, k in W.items() if w_ != "held 200 m"}
    if kind == "grind":
        bare = {a: b for a, b in H.items() if a not in HP}; g_ = lambda b, al_, m=.2, **v: dict(bare, **OUTLETS[b], alpha=al_, mud=m, cleardams=True, **D, **v)
        J = {f"{b} | grinding {al_:.0%} per km | mud 20% + 30 m dams, their water clear": g_(b, al_) for b in ("held 200 m", "held 400 m", "held 800 m", "loose") for al_ in (.03, .04, .05, .07, .09)}
        return J | {f"{b} | grinding {al_:.0%} per km | mud 10% + 30 m dams, their water clear": g_(b, al_, .1) for b in ("held 400 m", "held 800 m") for al_ in (.05, .07)} | {"held 800 m | grinding 7% per km | half step": g_("held 800 m", .07, fine=.5), "held 400 m | grinding 4% per km | half step": g_("held 400 m", .04, fine=.5)}
    if kind == "grind4":
        RK = {f"grinding {x:.0%} per km": dict({a: b for a, b in H.items() if a not in HP}, alpha=x) for x in (.03, .04, .05, .07)} | {"helpful": H}; f = lambda b, r, m, **v: dict(RK[r], **OUTLETS[b], mud=m, cleardams=True, **D, **v); B = ("held 200 m", "held 400 m")
        BAD = {"half pace": dict(M=.5), "85 m/day": dict(Rcap=85.), "74 slow miles at 0.05": dict(slow=al, pace=.05), "no limestone falls": dict(falls="none")}
        J = {f"{b} | {r} | mud 10%": f(b, r, .1) for b in B for r in RK if not (b == "held 400 m" and r in ("grinding 5% per km", "grinding 7% per km"))}
        return J | {f"{b} | {r} | mud 20% | {n}": f(b, r, .2, **v) for b in B for n, v in BAD.items() for r in ("grinding 4% per km", "grinding 7% per km", "helpful")}
    if kind == "tied":          # grinding tied to mud. At the main fall it follows the mud of the moment; elsewhere it stays at the muddy rate
        bare = {a: b for a, b in H.items() if a not in HP}; big, small = {0.: .05, .1: .03, .2: .02}, {0.: .023, .1: .013, .2: .008}; RK = {"A helpful": dict(H, wear=big), "B helpful, own block size": dict(H, wear=small), "C ordinary": dict(bare, wear=big)}
        J = {f"{b} | {n} | mud {m:.0%}": dict(k, **OUTLETS[b], mud=m, cleardams=True, **D) for b in ("held 200 m", "held 400 m", "held 800 m", "loose") for n, k in RK.items() for m in (0., .1, .2)}
        J |= {f"loose | {n} | mud {m:.0%}, dams muddy too": dict(RK[n], **OUTLETS["loose"], mud=m, **D) for n in list(RK)[:2] for m in (.1, .2)}
        return J | {f"held 400 m | {n} | mud {m:.0%} | half step": dict(RK[n], **OUTLETS["held 400 m"], mud=m, cleardams=True, fine=.5, **D) for n in list(RK)[:2] for m in (.1, .2)}
    if kind == "gravel":          # 0.3 m blocks at the rate measured on limestone gravel, and what they would need
        f = lambda b, x, m, **v: dict(H, **OUTLETS[b], mud=m, cleardams=True, **D, **v) | dict(alpha=x)
        J = {f"{b} | {x:.1%} per km | mud {m:.0%}": f(b, x, m) for b in ("held 200 m", "held 400 m", "held 800 m", "loose") for x in (.018, .024) for m in (0., .1, .2)}
        return J | {f"{b} | {x:.1%} per km | mud {m:.0%}": f(b, x, m) for b in ("held 200 m", "held 400 m", "held 800 m") for x in (.03, .04) for m in (.1, .2)} | {f"held 400 m | 2.4% per km | mud {m:.0%} | half step": f("held 400 m", .024, m, fine=.5) for m in (.1, .2)}
    if kind == "wide1": return {f"held {b} m | mud {m:.0%} + 30 m dams, their water clear": dict(hd(b), mud=m, cleardams=True, **D) for b in (800, 1600) for m in (.1, .2)}
    if kind == "wide2": return {"loose | mud 20%, late + 30 m dams, their water clear (switch fixed)": dict(lo, mud=.2, late=True, cleardams=True, **D), "loose | mud 20%, late + 30 m dams (switch fixed)": dict(lo, mud=.2, late=True, **D), "held 1600 m | mud 10% + 30 m dams | half step": dict(hd(1600), mud=.1, fine=.5, **D), "held 800 m | mud 20% + 30 m dams, their water clear | half step": dict(hd(800), mud=.2, cleardams=True, fine=.5, **D)}
    if kind == "extra":
        J = {f"loose | mud {m:.0%} + 30 m dams, their water clear": dict(lo, mud=m, cleardams=True, **D) for m in (.2, .4)}; J["loose | mud 20%, late + 30 m dams, their water clear"] = dict(lo, mud=.2, late=True, cleardams=True, **D)
        J |= {f"loose | mud {m:.0%} + 30 m dams": dict(lo, mud=m, **D) for m in (.14, .16, .18)}; J |= {f"loose | mud 20% + 30 m dams over {d} yr": dict(lo, mud=.2, vol=5490., t0=2., dur=d) for d in (.25, 1.)}
        J["loose | mud 20% + 15 m dams"] = dict(lo, mud=.2, vol=2745., t0=2., dur=1.); J["held 400 m | mud 20% + 30 m dams, their water clear"] = dict(hd(400), mud=.2, cleardams=True, **D); return J
    C = {"loose | mud 20% + 30 m dams": dict(lo, mud=.2, **D), "held 400 m | mud 20%": dict(hd(400), mud=.2)} if kind == "bad1" else {"held 200 m | mud 0% + 30 m dams": dict(hd(200), **D), "held 200 m | mud 20% + 30 m dams": dict(hd(200), mud=.2, **D)}; J = {}
    for n, k in C.items(): J |= {f"{n} | middle rock": {a: b for a, b in k.items() if a not in HP}, f"{n} | half pace": dict(k, M=.5), f"{n} | 85 m/day": dict(k, Rcap=85.), f"{n} | 74 slow miles at 0.05": dict(k, slow=al, pace=.05), f"{n} | no limestone falls": dict(k, falls="none")}
    return J
def start(): c.load(); g.load()
if __name__ == "__main__":
    import os
    from concurrent.futures import ProcessPoolExecutor
    kind = sys.argv[1] if len(sys.argv) > 1 else "main"; J = main_() if kind == "main" else again(kind); F = f"data/dem/muddy_{kind}.json"
    with ProcessPoolExecutor(int(sys.argv[2]) if len(sys.argv) > 2 else 6, initializer=start) as e: r = dict(e.map(one, J.items()))
    out = json.load(open(F)) if os.path.exists(F) else {}; out["brake"] = brake(); out[kind] = r; json.dump(out, open(F, "w"), indent=1)
    if kind == "main": print(out["brake"])
    for n, v in r.items(): print(n, "|", *(f"{a}={x}" for a, x in v.items()))
