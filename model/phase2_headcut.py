"""SUPERSEDED for results by model/water_ledger.py (Section 8), which reuses its terrain and lake drain.
Phase 2 rebuilt (spec Section 11T): an UPSTREAM-retreating headcut over years to decades.

Sequence (premise A of 11S): a valley already crosses the Kaibab with its floor at the lake sill. Water runs down it
and falls over the Grand Wash Cliffs. The headcut retreats upstream to the lake; only then can the lake drain.
Physics
  width      W = a Q^0.5 (hydraulic geometry; a = 1.4 at Canyon Lake Gorge)      depth = critical depth of q = Q/W
  retreat    R = f K (rho g h - tau_c), zero unless rho g q >= Pc. K from Canyon Lake Gorge; f = 1 there, ~1e-4 at Niagara
  transport  rock leaves no faster than Cv/(1-Cv) Q (solids by volume), so R is also capped by the slot being cut
  lake       Q = 1.6 W H^1.5; sill lowers at the retreat rate (45-degree face), storage from the measured DEM curve
  routing    outflow follows the valley, which falls continuously to the cliffs; water and rock balances are checked
Two water cases: 'lake' (lake + ordinary inflow) and 'flood' (adds receding Flood water V_F exp(-t/T)/T, premise P2).
Runs in under a minute: python -m model.phase2_headcut"""
import json, os, numpy as np, rasterio
from scipy import ndimage as ndi
from scipy.spatial import cKDTree
import model.breach as b
G, RHO, YR, CW, TAN = 9.81, 1000., 365.25*86400, b.CD*np.sqrt(2*9.81), np.tan(np.radians(50))
K, _ = b.calibrate_K(); MI = 1609.34; LIP_MI = 223.5
NIAGARA = dict(Q=5184., W=670., R_m_yr=1.0)

def terrain():
    """Profile, rock volume below the valley floor per river node, and lake storage curve; all from the DEM."""
    d = np.load("data/dem/phase2_profile_modern.npz"); k = d["mile"] <= LIP_MI
    x = d["mile"][k]*MI; bed = np.minimum.accumulate(d["z_bed_predam"][k]); rim = d["z_precanyon_closing"][k]
    r = rasterio.open("data/dem/dem_12as_upper_basin.tif"); Zall = r.read(1).astype(float); s = r.res[0]; L, T = r.bounds.left, r.bounds.top
    MLA, MLO = 111320., 111320.*np.cos(np.radians(36.2)); cell = s*MLA*s*MLO
    w = np.s_[int((T-37.3)/s):int((T-35.2)/s), int((-114.4-L)/s):int((-111-L)/s)]; Z = Zall[w]
    la = T-(np.arange(w[0].start, w[0].stop)+.5)*s; lo = L+(np.arange(w[1].start, w[1].stop)+.5)*s; LO, LA = np.meshgrid(lo, la)
    def close(z, R):
        n = [2*int(round(R*1000/(s*m)))+1 for m in (MLA, MLO)]; return ndi.minimum_filter(ndi.maximum_filter(z, size=n), size=n)
    cl = close(Z, 10); m = ((cl-Z) > 250) & (LO > -113.97) & (LO < -111.55) & (LA > 35.6) & (LA < 36.87)
    lab, _ = ndi.label(m, np.ones((3, 3))); j = int((-111.816+114.4)/s); i = int((37.3-36.1401)/s)
    i = max(range(i-4, i+5), key=lambda q: cl[q, j]-Z[q, j]); m = lab == lab[i, j]
    node = cKDTree(np.c_[d["lat"][k]*MLA, d["lon"][k]*MLO]).query(np.c_[LA[m]*MLA, LO[m]*MLO])[1]
    ok = node > 0                                    # node 0 collects Marble Canyon, upstream of this reach
    B = np.s_[int((T-37.4)/s):int((T-34.0)/s), int((-112.4-L)/s):int((-108.3-L)/s)]; Zb = Zall[B]; c3 = close(Zb, 3)
    Zb = np.where(ndi.binary_closing((c3-Zb) > 120), c3, Zb); sd = (int((37.4-35.8783)/s), int((-111.4126+112.4)/s))
    st = np.arange(np.ceil(Zb[sd]/10)*10, 1800, 10.); st[-1] = 1795.; V, Ar = [], []
    for lv in st:
        lb, _ = ndi.label(Zb <= lv, np.ones((3, 3))); q = lb == lb[sd]; V.append((lv-Zb[q]).sum()*cell); Ar.append(q.sum()*cell)
    return dict(x=x, bed=bed, rim=rim, node=node[ok], zc=Z[m][ok], cl=cl[m][ok], cell=cell, stage=st, vol=np.array(V), area=np.array(Ar))

def floor(T, sill, S): return np.minimum.accumulate(np.minimum(sill-S*T["x"]/1000, T["rim"]))
def split(T, z0):
    f = z0[T["node"]]; return np.clip(np.minimum(T["cl"], f)-T["zc"], 0, None).sum()*T["cell"], np.clip(T["cl"]-np.maximum(f, T["zc"]), 0, None).sum()*T["cell"]

def rate(Q, a, f, Pc):
    """Headwall retreat, m/s."""
    q = np.sqrt(np.maximum(Q, 0))/a; h = (q*q/G)**(1/3)
    return np.where(RHO*G*q/1000 >= Pc, f*K*np.maximum(RHO*G*h-b.TAU_C, 0), 0)

def headcut(T, p, tmax=4600*YR, frac=1.0):
    """Vectorised over runs. Returns arrival time at the lake (s, inf if never), final position and history of run 0."""
    n = len(p["f"]); X = np.full(n, T["x"][-1]); t = np.zeros(n); hist = [(0., X[0])]; dx = 0.5*MI*frac
    live = np.ones(n, bool)
    for _ in range(200000):
        if not live.any(): break
        Q = p["Qin"]+p["VF"]/p["tau"]*np.exp(-t/p["tau"]); W = p["a"]*np.sqrt(Q)
        i = np.clip(np.searchsorted(T["x"], X)-1, 0, len(T["x"])-1); H = np.maximum(p["z0"][np.arange(n), i]-T["bed"][i], 1)
        R = np.minimum(rate(Q, p["a"], p["f"], p["Pc"]), p["Cv"]/(1-p["Cv"])*Q/(W*H+H*H/TAN))
        dt = np.minimum(np.where(R > 0, dx/np.maximum(R, 1e-30), np.inf), np.maximum(0.03*p["tau"], 0.03*t)*frac)
        dt = np.where(live, dt, 0); X = X-R*dt; t = t+dt; live = live & (X > 0) & (t < tmax); hist.append((t[0], max(X[0], 0)))
    return np.where(X <= 0, t, np.inf), np.maximum(X, 0), np.array(hist)

WD_CLG = 53.5/7.2      # measured width:depth of Canyon Lake Gorge (Lamb & Fonstad 2010)
def drain(stage, vol, sill0, zmin, a, f, Pc, Cv, Qin=0., wd=WD_CLG, step=0.25, gorge=True):
    """Lake drains as its sill lowers. Returns dict(peak Q, volume out, duration above half peak, history)."""
    v = v0 = float(np.interp(sill0, stage, vol)); zs = sill0-1.; t = out = 0.; h = []; W0 = max(a*np.sqrt(Qin), 10.)
    while t < 500*YR and len(h) < 60000:
        zl = float(np.interp(v, vol, stage)); H = max(zl-zs, 0)
        # The breach widens only as it deepens. (A first version let it widen instantly to a Q^0.5; it failed the Bonneville test.)
        W = W0+wd*(sill0-zs); Q = CW*W*H**1.5; q = Q/W; hc = (q*q/G)**(1/3)
        r = f*K*max(RHO*G*hc-b.TAU_C, 0) if RHO*G*q/1000 >= Pc else 0.
        if gorge: D = max(sill0-zs, 1); r = min(r, Cv/(1-Cv)*Q/(W+2*D/TAN)/max(D, 1))
        if zs <= zmin: r = 0.
        A = np.interp(zl, stage, np.gradient(vol, stage)); net = Q-Qin
        dt = min(step/max(r, 1e-30), step*max(H, .2)*.2*A/max(abs(net), 1e-9), 5*YR)
        v = max(v-net*dt, 0); out += Q*dt; zs = max(zs-r*dt, zmin); t += dt; h.append((t, Q, zl, zs))
        if v <= vol[0]*1.001 or (zs <= zmin and H < 1) or (r == 0 and abs(net) < 1e-3*max(Q, 1)) : break
    h = np.array(h); dt = np.diff(h[:, 0], prepend=0); i = h[:, 1].argmax()
    return dict(Qpeak=h[i, 1], out=out, err=abs(out-Qin*t-(v0-v))/v0, days_half=dt[h[:, 1] > .5*h[i, 1]].sum()/86400, days_over_half_Sv=dt[h[:, 1] > 5e5].sum()/86400, drop=sill0-h[-1, 2], hist=h)

def f_niagara():
    n = NIAGARA; q = n["Q"]/n["W"]; return n["R_m_yr"]/YR/(K*(RHO*G*(q*q/G)**(1/3)-b.TAU_C))
def bonneville(f, wd=WD_CLG, step=0.25):
    """Independent hindcast: sill 1,552 m, 115 m drop to resistant rock, ~5,200 km3 (O'Connor et al. 2021)."""
    s = np.linspace(1350, 1552, 60); A = 5200e9/115; return drain(s, 1e9+A*(s-1350), 1552, 1437, 3., f, 0, .15, wd=wd, step=step, gorge=False)

def sample(n, T, case, seed=11):
    rng = np.random.default_rng(seed); u = np.array([(rng.permutation(n)+rng.random(n))/n for _ in range(10)])
    lg = lambda c, lo, hi: 10**(np.log10(lo)+u[c]*np.log10(hi/lo)); ln = lambda c, lo, hi: lo+u[c]*(hi-lo)
    p = dict(f=lg(0, f_niagara(), 1), a=ln(1, 1.4, 5), sill=ln(2, 1750, 1795), S=ln(3, .3, 1), Pc=lg(4, 22.4, 1554), Cv=ln(5, .02, .15),
             Qin=lg(6, 7, 500), VF=lg(7, 4e12, 2e14) if case == "flood" else np.zeros(n), tau=lg(8, 1, 30)*YR, wd=ln(9, 2.5, WD_CLG))
    p["z0"] = np.array([floor(T, a, s) for a, s in zip(p["sill"], p["S"])]); return p

def evaluate(T, p, horizon):
    """Share of the below-floor rock that the water passed by `horizon` could CARRY (capacity only; success also needs the headcut to arrive)."""
    n = len(p["f"]); arr, X, _ = headcut(T, p); below = np.array([split(T, z)[0] for z in p["z0"]])
    water = p["Qin"]*horizon+p["VF"]*(1-np.exp(-horizon/p["tau"])); got = arr < horizon
    lakev = np.interp(p["sill"], T["stage"], T["vol"]); lakeout = np.zeros(n); Qp = np.zeros(n); err = 0.
    for i in np.flatnonzero(got):
        o = drain(T["stage"], T["vol"], p["sill"][i], T["stage"][0], p["a"][i], p["f"][i], p["Pc"][i], p["Cv"][i], p["Qin"][i], wd=p["wd"][i], step=1.)
        hh = o["hist"]; m = hh[:, 0] <= horizon-arr[i]; lakeout[i] = min(lakev[i], (np.diff(hh[:, 0], prepend=0)*hh[:, 1])[m].sum()); Qp[i] = o["Qpeak"]; err = max(err, o["err"])
    cap = p["Cv"]/(1-p["Cv"])
    return dict(arr=arr, X=X, below=below, share=np.minimum(cap*(water+lakeout)/below, 1), lake_share=cap*lakeout/below, Qp=Qp, err=err, got=got)

if __name__ == "__main__":
    T = terrain(); out = dict(K=K, f_niagara=f_niagara()); z = floor(T, 1790, .6); lo, up = split(T, z)
    out["volumes_km3"] = dict(below_valley_floor=round(lo/1e9), above_valley_floor=round(up/1e9), lake_at_1795=round(T["vol"][-1]/1e9), lake_floor_m=float(T["stage"][0]))
    out["bonneville_hindcast"] = [dict(f=f, wd=round(w, 1), **{k: float(f"{v:.3g}") for k, v in bonneville(f, w).items() if k != "hist"}) for w in (2.5, WD_CLG) for f in (1., .1, .01, .001)]
    out["hopi_lake_drain"] = [dict(f=f, **{k: float(f"{v:.3g}") for k, v in drain(T["stage"], T["vol"], 1790, T["stage"][0], 3., f, 22.4, .1, 100., step=s).items() if k != "hist"}) for f, s in ((1., 1.), (1., .25), (.1, 1.), (.1, .25))]
    base = dict(f=1., a=3., Pc=22.4, Cv=.1, Qin=100., VF=0., tau=5*YR, wd=WD_CLG); tab = []
    for name, ch in (("lake, 7 m3/s inflow", dict(Qin=7.)), ("lake, 100 m3/s inflow", {}), ("lake, 500 m3/s inflow", dict(Qin=500.)),
                     ("flood 40,000 km3 over ~5 yr", dict(VF=4e13)), ("same, f = 0.1", dict(VF=4e13, f=.1)), ("same, f = 0.01", dict(VF=4e13, f=.01)), ("same, Niagara f", dict(VF=4e13, f=f_niagara()))):
        p = {k: np.array([v]) for k, v in {**base, **ch}.items()}; p["z0"] = z[None]; p["sill"] = np.array([1790.])
        e = evaluate(T, p, 100*YR); tab.append(dict(run=name, reaches_lake_yr=None if np.isinf(e["arr"][0]) else round(float(e["arr"][0]/YR), 2),
             miles_cut=round(float((T["x"][-1]-e["X"][0])/MI), 1), carrying_capacity_share_100yr=round(float(e["share"][0]), 3), of_which_lake=round(float(e["lake_share"][0]), 3), lake_peak_Q=float(f"{e['Qp'][0]:.3g}")))
        if "40,000" in name:
            arrs = [headcut(T, p, frac=fr)[0][0]/YR for fr in (1, .5, .25)]; out["convergence_arrival_yr"] = [round(float(x), 3) for x in arrs]
            np.savez("data/dem/phase2_headcut_example.npz", hist=headcut(T, p)[2], x=T["x"], bed=T["bed"], z0=z, rim=T["rim"])
    out["named_runs"] = tab; out["ensemble"] = {}; sv = {}
    for case in ("lake", "flood"):
        p = sample(2000, T, case); e = evaluate(T, p, 100*YR); ok = e["got"] & (e["share"] >= 1)
        rk = lambda v: np.argsort(np.argsort(v)).astype(float); score = np.minimum(e["share"], 1)*e["got"]+(1-e["X"]/T["x"][-1])
        out["ensemble"][case] = dict(reach_lake_100yr=float(e["got"].mean()), reach_lake_4600yr=float(np.isfinite(e["arr"]).mean()), enough_carrying_capacity_100yr=float((e["share"] >= 1).mean()), both_100yr=float(ok.mean()),
             median_lake_share=round(float(np.median(e["lake_share"][e["got"]])), 3) if e["got"].any() else None, max_lake_share=round(float(e["lake_share"].max()), 3), max_water_balance_error=float(e["err"]),
             min_f_reach=float(f"{p['f'][e['got']].min():.2g}") if e["got"].any() else None, min_f_success=float(f"{p['f'][ok].min():.2g}") if ok.any() else None,
             min_VF_success_km3=round(p["VF"][ok].min()/1e9) if ok.any() else None,
             rank_correlation={k: round(float(np.corrcoef(rk(p[k]), rk(score))[0, 1]), 2) for k in ("f", "a", "Pc", "Cv", "Qin", "VF", "tau", "S", "sill") if np.ptp(p[k]) > 0})
        sv.update({case+"_f": p["f"], case+"_got": e["got"], case+"_ok": ok})
    np.savez("data/dem/phase2_headcut_ensemble.npz", **sv); print(json.dumps(out, indent=1)); json.dump(out, open("data/dem/phase2_headcut.json", "w"), indent=1)
