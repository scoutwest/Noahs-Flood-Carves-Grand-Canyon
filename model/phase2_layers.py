"""Phase 2 with a cutting rate for every rock layer (Outline Section 11U). ~20 s: python -m model.phase2_layers

Same water, valley and headcut law as model/phase2_headcut.py (11T), but the face is split into the mapped layers:
  rate of layer j = M (s_ref / s_j)^2 x Canyon Lake Gorge rate     s = tensile strength; inverse-square law, Sklar & Dietrich 2001
  threshold of j  = Pc (s_j / s_limestone)^0.75                    Annandale: K ~ strength, Pc = K^0.75
M (1 down to Niagara) stands for everything strength does not cover: joint spacing, bed thickness, plunge-pool shape.
Each layer has its own front. Two brackets for how layers interact:
  'collapse'  a layer falls as soon as the one below it is cut away (fast)
  'hold'      a layer cannot be cut until the one above it is gone (slow)
Fronts are solved in 'exposure' E(t) = integral of the Canyon Lake rate, so no time stepping is needed."""
import json, numpy as np
import model.phase2_headcut as h
from model.canyon_layers import layers, GROUPS
YR, MI = h.YR, h.MI
# [F] generic lab tensile strength by rock type, MPa (Penn State 'Some Useful Numbers': limestone 5-25, sandstone 4-25, shale 2-10,
# granite 7-25, gneiss 5-20, quartzite 10-30). NOT formation tests: those (Bursztyn et al. 2015) could not be obtained.
S = {"Kaibab-Toroweap": (5, 25), "Coconino": (4, 25), "Hermit": (2, 10), "Supai": (4, 25), "Redwall-Temple Butte": (5, 25), "Muav": (5, 25),
     "Bright Angel": (2, 10), "Tapeats": (4, 25), "Supergroup": (2, 30), "Basement": (5, 25)}
LO, HI = np.array([S[g] for g in GROUPS], float).T; MID = np.sqrt(LO*HI); REF = (3., 8.)      # [F] Glen Rose: marly, softer limestone
NL = len(GROUPS)

def bases(T):
    st, B, err, _ = layers(); B = B.copy(); k = st >= 20; st, B = st[k], B[k]
    B = np.array([np.interp(T["x"]/MI, st, B[:, j]) for j in range(NL-1)]).T          # constant above mile 20: no large-scale map there
    B[T["x"]/MI < 16, 8] = -1e4                                                       # [A] Supergroup, not basement, at river level there
    return np.c_[B, np.full(len(B), -1e5)], err

def solve(T, B, p, mode):
    """Exposure at which each layer front passes each node. Returns full-grade and lake-release exposure."""
    n = len(p["M"]); N = len(T["x"]); f = p["M"][:, None]*(p["ref"][:, None]/p["s"])**2; dx = np.gradient(T["x"])
    top = np.c_[np.full(N, 1e5), B[:, :-1]]; prev = np.zeros((n, NL)); pp = np.zeros((n, NL), bool); full = np.zeros(n); lake = np.zeros(n); zl = T["stage"][0]
    for i in range(N-1, -1, -1):
        up = np.minimum(top[i], p["z0"][:, i, None]); lo = np.maximum(B[i], T["bed"][i]); on = up-lo > 5
        grade = np.where(pp, prev, 0).max(1); first = np.where(pp, prev, np.inf).min(1); first[~np.isfinite(first)] = 0
        lowest = np.where(pp.any(1), NL-1-np.argmax(pp[:, ::-1], 1), -1); start = np.where(pp, prev, np.where(np.arange(NL) > lowest[:, None], grade[:, None], first[:, None]))
        t = start+dx[i]/f; t = np.where(t <= p["Ecut"], t, np.inf)
        if mode == "collapse":
            for j in range(NL-2, -1, -1): 
                below = np.where(on[:, j+1:], t[:, j+1:], np.inf).min(1); t[:, j] = np.minimum(t[:, j], below)
        else:
            for j in range(1, NL):
                above = np.where(on[:, :j], t[:, :j], 0).max(1); q = np.maximum(start[:, j], above)+dx[i]/f[:, j]; t[:, j] = np.where(q <= p["Ecut"][:, j], q, np.inf)
        full = np.maximum(full, np.where(on, t, 0).max(1))
        lake = np.maximum(lake, np.where(on & (up > zl+5), t, 0).max(1)); prev, pp = np.where(on, t, 0), on
    return full, lake

def clock(p, tmax=4600*YR, m=500):
    """Time grid, exposure, and the exposure at which each layer's threshold is no longer met (flow only falls)."""
    n = len(p["M"]); t = np.r_[0, np.geomspace(1e4, tmax, m)]; Q = p["Qin"][:, None]+(p["VF"]/p["tau"])[:, None]*np.exp(-t/p["tau"][:, None])
    q = np.sqrt(Q)/p["a"][:, None]; R = h.K*np.maximum(h.RHO*h.G*(q*q/h.G)**(1/3)-h.b.TAU_C, 0)
    E = np.c_[np.zeros(n), np.cumsum((R[:, 1:]+R[:, :-1])/2*np.diff(t), 1)]; P = h.RHO*h.G*q/1000
    pc = p["Pc"][:, None]*(p["s"]/MID[0])**.75; cut = np.array([[E[r, -1]*(1+1e-9) if P[r, -1] >= c else (np.interp(-c, -P[r], E[r]) if P[r, 0] >= c else -1) for c in pc[r]] for r in range(n)])
    return t, E, cut

def run(T, B, p, horizon=100*YR):
    n = len(p["M"]); t, E, p["Ecut"] = clock(p); cap = p["Cv"]/(1-p["Cv"])
    H = np.maximum(p["z0"]-T["bed"], 0); W = p["a"]*np.sqrt(p["Qin"]+p["VF"]/p["tau"]); slot = ((W[:, None]*H+H*H/h.TAN)*np.gradient(T["x"])).sum(1)
    carried = lambda x: cap*(p["Qin"]*x+p["VF"]*(1-np.exp(-x/p["tau"]))); C = np.array([cap[r]*(p["Qin"][r]*t+p["VF"][r]*(1-np.exp(-t/p["tau"][r]))) for r in range(n)])
    tslot = np.array([np.interp(slot[r], C[r], t, right=np.inf) for r in range(n)]); below = np.array([h.split(T, z)[0] for z in p["z0"]]); enough = carried(horizon) >= below; out = {}
    for mode in ("collapse", "hold"):
        full, lake = solve(T, B, p, mode); tt = lambda e: np.array([np.interp(e[r], E[r], t, right=np.inf) if np.isfinite(e[r]) else np.inf for r in range(n)])
        F = np.maximum(tt(full), tslot); out[mode] = dict(full=F, lake=np.minimum(np.maximum(tt(lake), 0), F), ok=(F < horizon) & enough)
    return out

def sample(T, n, seed):
    q = h.sample(n, T, "flood", seed); rng = np.random.default_rng(seed+1000); lh = lambda: (rng.permutation(n)+rng.random(n))/n
    q["M"] = q.pop("f"); q["ref"] = REF[0]*(REF[1]/REF[0])**lh(); q["s"] = np.array([LO[j]*(HI[j]/LO[j])**lh() for j in range(NL)]).T; return q
def one(T, **k):
    d = dict(M=1., a=3., Pc=22.4, Cv=.1, Qin=100., VF=4e13, tau=5*YR, ref=float(np.sqrt(REF[0]*REF[1]))); s = k.pop("s", MID); d.update(k)
    p = {a: np.array([v]) for a, v in d.items()}; p["s"] = np.array([s], float); p["z0"] = h.floor(T, 1790, .6)[None]; return p

if __name__ == "__main__":
    T = h.terrain(); B, err = bases(T); out = dict(map_points_misplaced=round(err, 3)); y = lambda v: None if not np.isfinite(v) else round(float(v/YR), 1)
    ref = float(np.sqrt(REF[0]*REF[1])); c = run(T, B, one(T, s=[ref]*NL, Pc=5.)); out["check_all_layers_like_Canyon_Lake_yr"] = {m: round(float(c[m]["full"][0]/YR), 2) for m in c}
    out["relative_rate_mid"] = {g: round(float((ref/m)**2), 2) for g, m in zip(GROUPS, MID)}; tab = []
    for name, k in (("mid strengths, M = 1", {}), ("M = 0.3", dict(M=.3)), ("M = 0.1", dict(M=.1)), ("basement at 20 MPa", dict(s=np.r_[MID[:-1], 20.])), ("all layers at weak end", dict(s=LO)), ("all layers at strong end", dict(s=HI)), ("mid strengths, 150,000 km3", dict(VF=1.5e14))):
        r = run(T, B, one(T, **k)); tab.append(dict(run=name, **{f"{m}_{w}_yr": y(r[m][w][0]) for m in r for w in ("lake", "full")}))
    out["named_runs"] = tab; sens = {}                    # one layer at a time to its weak / strong end, all others mid
    for j, g in enumerate(GROUPS):
        sens[g] = {}
        for w, v in (("weak", LO[j]), ("strong", HI[j])):
            s = MID.copy(); s[j] = v; r = run(T, B, one(T, s=s)); sens[g][w] = {m: y(r[m]["full"][0]) for m in r}
    out["one_layer_at_a_time_full_yr"] = sens; out["ensemble"] = []
    for seed in (11, 1, 2, 3):
        p = sample(T, 2000, seed); r = run(T, B, p); e = dict(seed=seed)
        for m in r:
            ok = r[m]["ok"]; hi = p["M"] >= 1/3; e[m] = dict(success=round(float(ok.mean()), 3), success_M_above_third=round(float(ok[hi].mean()), 3), lake_reached_100yr=round(float((r[m]["lake"] < 100*YR).mean()), 3), min_M=round(float(p["M"][ok].min()), 3) if ok.any() else None)
        out["ensemble"].append(e)
        if seed == 11: np.savez("data/dem/phase2_layers_ensemble.npz", M=p["M"], ok_collapse=r["collapse"]["ok"], ok_hold=r["hold"]["ok"])
    print(json.dumps(out, indent=1)); json.dump(out, open("data/dem/phase2_layers.json", "w"), indent=1)
