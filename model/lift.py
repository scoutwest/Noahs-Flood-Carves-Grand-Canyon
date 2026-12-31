"""Mud makes blocks lighter, so eddies and fast flow lift them out more easily. Does that ease blockers 1, 3, 4 and 5?  Rules and results: notes/Eddies and mud together - rules and results.md
python -m model.lift [procs]     about 10 min with 7. Results: data/dem/lift.json
python -m model.lift check [procs]     blocker 3 near its mark, 20 percent mud, finer steps, fall pool and sand. About 2 min with 7. Results: data/dem/lift_check.json
The gain is muddy.lift(): 1.11 at 10 percent mud, 1.25 at 20, on top of the harder push already in model/muddy.py. ASSUMED: cutting pace rises in proportion. The breaking threshold is left alone.
  pace   least share of our cutting law that finishes (blocker 4)       ledge  least ledge pace, 74 slow miles (blocker 5), full model, no depth limit on holes
  bench  what 100 m benches add to the ledge pace, from the timing sum of model/swiss_cheese.py       grind  least grinding, ordinary rock (blocker 3)       loose  loose outlet walls (blocker 1)"""
import json, sys, numpy as np, model.muddy as M, model.fall_mill as f, model.holes_mud as hm, model.swiss_cheese as sc
def init(on): M.LIFT = on; M.start()
STEP = dict(pace=[round(.3+.02*i, 2) for i in range(36)], ledge=[round(.015+.0025*i, 4) for i in range(50)], grind=[round(.01+.0025*i, 4) for i in range(25)])
def ok(j, v, fine=1.):
    if j[0] == "pace": return f.fin(j[1], dict(f.HELP, alpha=j[3]), 0., j[2], fine, M=v)
    if j[0] == "grind": return f.fin(j[1], f.ORD, 0., j[2], fine, alpha=v)
    return f.fin("steady", f.HELP, 0., j[1], fine, slow=f.SLOW, pace=hm.Holes(v, j[2], .2, "measured") if j[2] else v)
def job(j):
    n = " | ".join(map(str, j))
    if j[0] == "bench":
        h = sc.history(j[1])[1]; L = lambda **k: next((round(float(b), 4) for b in np.arange(.01, .2, .0025) if sc.finish(h, b, kind="measured", p=.2, d=j[2], **k)), None); return n, dict(no_limit=L(), benches_100=L(cap=100.))
    if j[0] == "loose":
        r = M.one(("", dict(f.HELP, level=3000., **M.OUTLETS["loose"], mud=j[1], alpha=j[2], **(dict(vol=5490., t0=2., dur=2., cleardams=True) if j[3] else {}))))[1]; return n, dict(ends=r["ends"], miles=r["miles"], years=r["all_cut_yr"])
    V = STEP[j[0]]; lo, hi = -1, len(V)
    while hi-lo > 1: i = (lo+hi)//2; lo, hi = (lo, i) if ok(j, V[i]) else (i, hi)
    return n, dict(finishes=V[hi] if hi < len(V) else None, half_step_yr=ok(j, V[hi], .5) if hi < len(V) else None)
def again(a): k, al, fine, m, sand = a; return f"{k} | grinding {al:.2%} per km | step {fine} | mill {m} | ground rock is {'sand' if sand else 'mud'}", f.fin(k, f.ORD, m, .2, fine, sand, alpha=al)
if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor
    if sys.argv[1:2] == ["check"]:
        m = json.load(open("data/dem/fall_mill_size.json"))["ordinary, 4%"]["low"]["m"]
        J = [(k, .025, .25, 0., False) for k in f.KIND]+[(k, al, fi, 0., False) for k in f.KIND for al in (.02, .0225, .025, .03) for fi in (1., .5)]+[(k, .025, fi, m, s) for k in f.KIND for fi, s in ((1., False), (.5, False), (1., True))]
        with ProcessPoolExecutor(int(sys.argv[2]) if len(sys.argv) > 2 else 7, initializer=init, initargs=(True,)) as e: r = dict(e.map(again, J))
        json.dump(r, open("data/dem/lift_check.json", "w"), indent=1); [print(k, "|", v) for k, v in r.items()]; sys.exit()
    J = [("pace", k, m, a) for k in f.KIND for m in (.1, .2) for a in (.05, .024)]+[("ledge", m, d) for m in (.1, .2) for d in (0., .24, 2.)]+[("bench", m, d) for m in (.1, .2) for d in (.24, 2.)]+[("grind", k, m) for k in f.KIND for m in (.1, .2)]+[("loose", m, a, b) for m in (.1, .2) for a in (.05, .024) for b in (0, 1)]
    out = {}
    for on in (False, True):
        with ProcessPoolExecutor(int(sys.argv[1]) if len(sys.argv) > 1 else 7, initializer=init, initargs=(on,)) as e: out["with lift" if on else "as before"] = dict(e.map(job, J))
    json.dump(out, open("data/dem/lift.json", "w"), indent=1)
    for k in out["as before"]: print(k, "|", out["as before"][k], "->", out["with lift"][k])
