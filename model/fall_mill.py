"""Do boulders grind in the churning pool under the main fall, and does that ease blockers 3, 4 and 5?  Rules, fixed first, and results: notes/Fall pool mill test - rules and results.md
python -m model.fall_mill size                       the share m ground in the pool (one run, under a minute)
python -m model.fall_mill grind|pace|ledge [procs]   least grinding, cutting pace and ledge pace that finish; they can run side by side. Results: data/dem/fall_mill_*.json
python -m model.fall_mill check [procs]              deciding cases at half step, and with ground rock counted as sand"""
import json, sys, numpy as np, model.plugged as p, model.muddy as M, model.overview_timeline as o, model.ledge as g, model.coupled_notch as c
HELP = dict(p.HELP); ORD = dict(alpha=.02, D=.65, coarse=.36, Dcoarse=.36); SLOW = [(18., 52.), (162., 202.)]; KIND = ("steady", "held 400")
POOL = dict(low=(100., 10., .084e-3), middle=(200., 15., .11e-3*1.4), high=(300., 25., .11e-3*2))
def fin(kind, rock, m, mud, fine=1., sand=False, **k):
    r0 = dict(rock); s = r0["coarse"]; r0.update(k, coarse=s*(1-m), Dcoarse=s*(1-m)); r0.update(sandy=.40+s*m) if sand else None
    if kind == "held 400":
        r = M.one(("", dict(r0, level=3000., **M.OUTLETS["held 400 m"], mud=mud, vol=5490., t0=2., dur=2., cleardams=True, fine=fine)))[1]; return r["all_cut_yr"] if r["ends"] == "finished" else None
    M.WEAR.clear(); p.HELP.clear(); p.HELP.update(r0); r = o.run(("run", True, fine, 3., mud))[1]; p.HELP.clear(); p.HELP.update(HELP); return r["finished_yr"]
def size():
    M.start(); out = {}
    for n, rock in (("ordinary, 4%", dict(ORD, alpha=.04)), ("helpful", HELP)):
        M.patch(.2); from model.log_plugs import held
        up, low = held(3000); T = 2.7*c.YR; tr = []; Qf = lambda t, crest: 100.+(up*1e9/T if t < T else 0.)+(low*1e9/max(3*c.YR-crest, 30*c.DAY) if crest is not None else 0.)
        g.run(land="today", Qf=Qf, tmax=4., dtm=2., track=tr, Pc=930./M.rel(.2), **rock); R = c.R; A = np.array([np.interp(R["rim"][i], c.LEV, R["A"][i])-np.interp(R["bed"][i], c.LEV, R["A"][i]) for i in range(len(R["x"]))]); qb = []; w = []
        for a, b in zip(tr[:-1], tr[1:]):
            dt = (b[0]-a[0])*c.YR; X = b[1]*c.MI; Q = Qf(b[0]*c.YR, None); W = min(3*Q**.5, 5000.)
            if a[1] > b[1] and dt > 0: rock_ = (a[1]-b[1])*c.MI*A[min(int(X/c.DX), len(A)-1)]; qb.append(rock["coarse"]*rock_/dt/W); w.append(rock_)
        qb = float(np.sum(np.array(w))/np.sum(np.array(w)/np.array(qb)))          # rock-weighted mean time in the pool goes as 1/qb
        out[n] = dict(boulders_m2_s=round(qb, 3), **{k: dict(minutes=round(.65*L*H/qb/60, 1), m=round(float(1-np.exp(-r*.65*L*H/qb)), 3)) for k, (L, H, r) in POOL.items()})
    return out
def least(a):
    """Smallest value that finishes, and the next one down that fails."""
    n, kind, rock, m, mud, key, V, extra = a; lo, hi = -1, len(V)
    while hi-lo > 1: i = (lo+hi)//2; lo, hi = (lo, i) if fin(kind, rock, m, mud, **extra, **{key: V[i]}) else (i, hi)
    return n, dict(finishes=V[hi] if hi < len(V) else None, fails=V[lo] if lo >= 0 else None)
def jobs(part, S):
    G = [.015, .02, .025, .03, .035, .04, .045, .05, .06, .07]; P = [round(.25+.05*i, 2) for i in range(16)]; E = [.02, .03, .04, .05, .06, .07, .08, .09, .1, .11, .12, .14, .17, .2, .25, .3, .35, .4, .5, .6, .8]
    rock, key, V, x = {"grind": (ORD, "alpha", G, {}), "pace": (HELP, "M", P, {}), "ledge": (HELP, "pace", E, dict(slow=SLOW))}[part]; ms = dict(none=0., **{k: S["ordinary, 4%" if part == "grind" else "helpful"][k]["m"] for k in POOL})
    return [(f"{k} | mud {mud:.0%} | mill {n} {m}", k, rock, m, mud, key, V, x) for k in KIND for mud in (.1, .2) for n, m in ms.items()]
def one(a): n, args, k = a; return n, fin(*args, **k)
if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor
    part = sys.argv[1]; F = "data/dem/fall_mill_%s.json"
    if part == "size": r = size()
    else:
        S = json.load(open(F % "size"))
        with ProcessPoolExecutor(int(sys.argv[2]) if len(sys.argv) > 2 else 4, initializer=M.start) as e:
            if part == "check":
                J = []; 
                for q, key, rock, x in (("grind", "alpha", ORD, {}), ("ledge", "pace", HELP, dict(slow=SLOW)), ("pace", "M", HELP, {})):
                    for n, v in json.load(open(F % q)).items():
                        k, mud, m = n.split(" | "); m_ = float(m.split()[-1])
                        if "20" in mud and ("low" in m or "middle" in m) and v["finishes"]:
                            J += [(f"{q} | {n} | {key} {v['finishes']} | half step", (k, rock, m_, .2), dict(x, fine=.5, **{key: v["finishes"]})), (f"{q} | {n} | {key} {v['finishes']} | ground rock is sand", (k, rock, m_, .2), dict(x, sand=True, **{key: v["finishes"]}))]
                r = dict(e.map(one, J))
            else: r = dict(e.map(least, jobs(part, S)))
    json.dump(r, open(F % part, "w"), indent=1); [print(k, v) for k, v in r.items()]
