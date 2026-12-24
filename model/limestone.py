"""Can the flood cut down through the limestone lake floor below the cliffs in time?  (main document, Section 8.6)  ~1 min, 6 processes: python -m model.limestone   ("least" instead finds the least water per case, ~1 min)

model/coupled_notch.py (given water, no notch) with the route carried on past the Grand Wash Cliffs to Laughlin, 135 miles. The level the main fall lands on is now an output.
  start     limestone floor at 900 m at the cliffs (measured cap of Grapevine Mesa: 840-930 m). Farther down the old surface is NOT known: three shapes.
  cutting   the same law as above the main fall, E = f S Rp. Small falls: everywhere / only where flow is supercritical / none. 'soft' = the rock erodes on the bare slope and only 5% of it makes boulders (both assumed);
            'layered' = 300 m (or 60 m) of hard limestone over soft beds, in the trough only (to mile 240, before Virgin Canyon); harder rock farther down.
  boulders  the reach must also carry what the canyon sends down (burden 1) or not (burden 0, favourable).
  delay     a drop at the cliffs is felt at the main fall only after travelling up the canyon at the plucking speed.
  floor     today's river bed. Gorge = flow width plus 50-degree walls."""
import json, os, sys, numpy as np, rasterio
import model.coupled_notch as c, model.water_ledger as w, model.phase2_headcut as h
G, YR, DAY, MI, TAN = c.G, c.YR, c.DAY, c.MI, c.TAN
def load():
    global D
    c.load(); d = np.load("data/dem/phase2_profile_modern.npz"); mi = np.arange(h.LIP_MI, d["mile"][-1], c.DX/MI); bed = np.interp(mi, d["mile"], np.minimum.accumulate(d["z_bed_predam"]))
    r = rasterio.open("data/dem/dem_12as_upper_basin.tif"); Z = r.read(1).astype(float); s = r.res[0]; med = []
    for a, b in zip(np.interp(mi, d["mile"], d["lat"]), np.interp(mi, d["mile"], d["lon"])): i, j = int((r.bounds.top-a)/s), int((b-r.bounds.left)/s); med.append(np.median(Z[i-13:i+14, j-16:j+17]))
    D = dict(mi=mi, bed=bed, med=np.array(med))
def start(shape, top, end):
    mi, bed = D["mi"], D["bed"]; e = max(end, bed[-1]); u = (mi-mi[0])/(mi[-1]-mi[0])
    if shape == "straight": z = top-(top-e)*u
    elif shape == "flat": k = np.clip((mi-286)/(mi[-1]-286), 0, 1); z = top-(top-e)*k                         # lake floor level as far as the head of Black Canyon
    else: z = np.minimum(np.where(mi < 232, top, D["med"]), top); z[-1] = e; z = np.maximum.accumulate(z[::-1])[::-1]     # today's middle ground within 5 km, hollows filled
    return np.maximum(z, bed)
BASE = dict(VF=4e14, tau=5*YR, land="valley", shape="straight", top=900., end=0., falls="all", soft=0., cap=0., softmi=999., burden=1., Dcoarse=.36, M=1., a=3., Pc=930., alpha=.02, face=54., D=.65, split=0., d=3e-4, coarse=.36, sandy=.40, Qin=100., Wmax=5000., share=.8, cfl=.5, tmax=60., stall=1., Rcap=np.inf)      # stall: pace of the main fall while it is in basement rock, or a list of (from mile, to mile, pace) (model/basement.py); Rcap: ceiling on the plucking speed, m/day (both for model/steady.py)
BASEMENT = ((18., 52.), (162., 202.))      # miles below the confluence with basement at river level (model/canyon_layers.py)
def pace(mb, s): return next((v for a, b, v in ([(a, b, s) for a, b in BASEMENT] if np.isscalar(s) else s) if a <= mb <= b), 1.)
def run(**k):
    p = {**BASE, **k}; R = c.R; x, rim = R["x"], R["rim"]; n = len(x); Lc = x[-1]; col = np.arange(n); z = c.surface({**c.BASE, "land": p["land"]}); cap = [c.Cap(p["alpha"], p["D"], s, p["split"]) for s in (R["Sm"], R["Sb"])]
    y = start(p["shape"], p["top"], p["end"]) if p["top"] else D["bed"].copy(); y0 = y.copy(); ny = len(y); F = np.zeros(ny); dec = np.exp(-p["alpha"]*c.DX/1000); Sg = np.logspace(-6, 0, 240); X = Lc; t = rock = rockd = 0.; C, ZL, T = [0.], [y[0]], [0.]; split = None; why = "time"; Fc = 0.; cut = {}
    while True:
        Q = p["Qin"]+p["VF"]/p["tau"]*np.exp(-t/p["tau"])*(p["share"] if split else 1); W = min(p["a"]*np.sqrt(Q), p["Wmax"]); q = Q/W; hc = (q*q/G)**(1/3); on = 9.81*q >= p["Pc"]; Rp = min(p["M"]*h.K*max(9810*hc-h.b.TAU_C, 0), p["Rcap"]/DAY); lim = float(w.sand(q, R["Sb"], p["d"]))/p["sandy"]*Q
        # --- below the cliffs
        S = np.zeros(ny); S[:-1] = np.maximum((y[:-1]-y[1:])/c.DX, 0); qc = np.maximum.accumulate(w.boulders(q, Sg, p["D"]))*W; cy = lambda s: np.interp(s, Sg, qc); B = W+2*(y0-y)/TAN; Fin = np.r_[Fc*p["burden"], F[:-1]]*dec; can = (S > 0) & (y > D["bed"]+.01) & on
        if p["falls"] == "fast": dn = w.depth(q, np.maximum(S, 1e-9), p["D"]); can &= q/dn/np.sqrt(G*dn) > 1
        if p["falls"] == "none": can &= False
        soft = (p["soft"] > 0) & (9.81*q*S >= max(p["soft"], 1e-9)) & (y > D["bed"]+.01) & (y0-y >= p["cap"]) & (D["mi"] < p["softmi"]); mk = np.where((y0-y >= p["cap"]) & (D["mi"] < p["softmi"]) & (p["soft"] > 0), .05, p["Dcoarse"])*B*c.DX; lo, hi = np.zeros(ny), np.ones(ny)
        for _ in range(9): m = (lo+hi)/2; g = cy((1-m)*S) > Fin+m*S*Rp*mk; lo = np.where(g, m, lo); hi = np.where(g, hi, m)
        E = np.where(can, lo*S*Rp, 0); E = np.where(soft, np.maximum(E, np.minimum(S*Rp, np.maximum(cy(S)-Fin, 0)/mk)), E); rd = float((E*B).sum()*c.DX)
        if rd > lim: E *= lim/rd; rd = lim
        F = np.minimum(Fin+E*mk, cy(S))
        # --- main fall, over the level it feels (delayed)
        R1 = Rp if on else 0.; mb = (X-x[c.NM-1])/MI; R1 *= pace(mb, p["stall"]); felt = float(np.interp(C[-1]-(Lc-X), C, ZL)); zt = float(np.interp(X, x, z)); bd = float(np.interp(X, x, R["bed"]))+max(felt-D["bed"][0], 0); HH = max(zt-bd-p["face"], 60.); i = min(int(X/c.DX), n-2); u = X/c.DX-i; area = lambda i: float(np.interp(zt, c.LEV, R["A"][i])); Ar = max((1-u)*area(i)+u*area(i+1), 1.); cp = cap[0 if X < x[c.NM-1] else 1]
        lo, hi = 0., 1.
        for _ in range(12): m = (lo+hi)/2; Hc = max(HH*(1-m), 1.); g = min(cp(q, Hc)*min(Hc/60, 1)*W/p["coarse"], max(lim-rd, 0))/Ar; lo, hi = (m, hi) if g > m*R1 else (lo, m)
        r = lo*R1; Fc = r*Ar*p["coarse"]*np.exp(-p["alpha"]*(Lc-X)/1000)
        dt = min(p["cfl"]*c.DX/max(Rp, 1e-9), 10*DAY); dt = min(dt, max(X, 1.)/r) if r > 0 else dt
        y = np.maximum(y-E*dt, D["bed"]); X = max(X-r*dt, 0.); t += dt; rock += r*Ar*dt; rockd += rd*dt; C.append(C[-1]+R1*dt); ZL.append(y[0]); T.append(t)
        for a in (1, 2, 5):
            if a not in cut and t >= a*YR: cut[a] = (round(float(y[0])), round(float((Lc-max(X, 0))/MI)))
        if split is None and X <= x[c.NM-1]: split = t
        if X <= 0: why = "Lees Ferry"; break
        if not on: why = "stalled"; break
        if t > p["tmax"]*YR: break
    return dict(ends=why, lake_yr=round(float(split/YR), 1) if split else None, lees_yr=round(float(t/YR), 1) if X <= 0 else None, miles_main=round(float((Lc-max(X, x[c.NM-1]))/MI)), miles_marble=round(float(max(x[c.NM-1]-X, 0)/MI)), landing_m_and_miles_after_yr={str(a): v for a, v in cut.items()}, landing_end=round(float(y[0])), rock_below_cliffs_km3=round(rockd/1e9), rock_canyon_km3=round(rock/1e9))
def job(a): return a[0], run(**a[1])
def least(a):
    nm, k = a; V = np.logspace(5.4, 6.4, 21); lo, hi = -1, 21
    while hi-lo > 1: m = (lo+hi)//2; lo, hi = (lo, m) if run(VF=V[m]*1e9, **k)["ends"] == "Lees Ferry" else (m, hi)
    return nm, float(f"{V[hi]:.2g}") if hi < 21 else None
if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor
    J = {"no limestone (check: 5.8 / 8.3 yr)": dict(top=0.)}
    for v in (4e14, 6e14):
        n = f"{v/1e9:,.0f} km3"
        for s in ("straight", "land", "flat"):
            for f in ("all", "fast", "none"): J[f"{n}, {s}, falls {f}"] = dict(VF=v, shape=s, falls=f)
        J[f"{n}, straight, falls all, canyon boulders ignored"] = dict(VF=v, burden=0.); J[f"{n}, straight, soft rock"] = dict(VF=v, falls="none", soft=5.); J[f"{n}, land, soft rock"] = dict(VF=v, shape="land", falls="none", soft=5.); J[f"{n}, straight, soft, canyon boulders ignored"] = dict(VF=v, falls="none", soft=5., burden=0.)
        J[f"{n}, straight, water below Laughlin stands at 550 m"] = dict(VF=v, end=550.); J[f"{n}, straight, plucking 0.3"] = dict(VF=v, M=.3)
    for v in (4e14, 6e14):
        n = f"{v/1e9:,.0f} km3"
        for s in ("straight", "land"):
            for f in ("all", "fast"): J[f"{n}, {s}, layered 300 m, falls {f}"] = dict(VF=v, shape=s, falls=f, soft=5., cap=300., softmi=240.)
        J[f"{n}, straight, layered 60 m, falls all"] = dict(VF=v, soft=5., cap=60., softmi=240.); J[f"{n}, straight, layered 300 m, plucking 0.06"] = dict(VF=v, soft=5., cap=300., softmi=240., M=.06)
    J["400,000 km3, straight, start 840 m"] = dict(top=840.); J["400,000 km3, straight, half step"] = dict(cfl=.25); J["400,000 km3, straight, drain 15 yr"] = dict(tau=15*YR); J["600,000 km3, straight, all rock from rim"] = dict(VF=6e14, land="today")
    N = {"no limestone": dict(top=0.), "straight, falls all": {}, "land, falls all": dict(shape="land"), "flat, falls all": dict(shape="flat"), "straight, soft": dict(falls="none", soft=5.), "straight, falls none": dict(falls="none"), "straight, layered": dict(soft=5., cap=300., softmi=240.), "straight, water below Laughlin at 550 m": dict(end=550.), "straight, from rim": dict(land="today")}
    OUT = "data/dem/limestone.json"; out = json.load(open(OUT)) if os.path.exists(OUT) else {}; old = out.get("least_km3_both_canyons")
    with ProcessPoolExecutor(6, initializer=load) as e:
        if "least" in sys.argv: out["least_km3_both_canyons"] = dict(e.map(least, N.items()))
        else: out = dict(e.map(job, J.items())); out["least_km3_both_canyons"] = old
    load(); out["start_level_every_16_miles"] = {s: [round(float(v)) for v in start(s, 900., 0.)[::32]] for s in ("straight", "land", "flat")}
    json.dump(out, open(OUT, "w"), indent=1)
    for k, v in out.items(): print(k, "|", v if not isinstance(v, dict) or "ends" not in v else list(v.values()))
