"""How slowly could the falls move and still finish?  (rules, fixed first, and results: notes/Slowest pace test - rules and results.md)
python -m model.slowest_pace [main | half] [processes]     main about 1.5 min with 7
  main  halves between a pace that fails and one that finishes: share of the cutting law (M), or top speed in m/day (Rcap)
  half  the last failing and first finishing pace of each steady 20 percent mud series again at half the time step"""
import json, sys, model.plugged as p, model.muddy as M, model.overview_timeline as o
HELP = dict(p.HELP); LO = dict(M=.2, Rcap=85.); HI = dict(M=1., Rcap=1500.)
def go(kind, mud, al, key, v, fine=1.):
    if kind == "held 400 m":
        r = M.one(("", dict(HELP, level=3000., **M.OUTLETS[kind], mud=mud, vol=5490., t0=2., dur=2., cleardams=True, fine=fine) | {"alpha": al, key: v}))[1]; return dict(share_or_cap=round(v, 3), finished_yr=r["all_cut_yr"] if r["ends"] == "finished" else None, miles=r["miles"])
    M.WEAR.clear(); p.HELP.clear(); p.HELP.update(HELP, alpha=al); p.HELP[key] = v; r = o.run(("run", True, fine, 3., mud))[1]; p.HELP.clear(); p.HELP.update(HELP)
    return dict(share_or_cap=round(v, 3), finished_yr=r["finished_yr"], miles=r["miles"])
def series(a):
    n, kind, mud, al, key = a; lo, hi, T = LO[key], HI[key], []
    for _ in range(4):
        v = (lo+hi)/2 if key == "M" else (lo*hi)**.5; T.append(go(kind, mud, al, key, v)); lo, hi = (lo, v) if T[-1]["finished_yr"] else (v, hi)
    return n, dict(fails_at=round(lo, 3), finishes_at=round(hi, 3), runs=T)
def again(a): n, k, v = a; return n, go(*k, v, .5)
S = [(f"{k} | mud {m:.0%} | grinding {al:.1%} | {key}", k, m, al, key) for k in ("steady 3 yr", "held 400 m") for m in (.1, .2) for al, key in ((.05, "M"), (.024, "M"))] + [(f"steady 3 yr | mud {m:.0%} | grinding 5.0% | Rcap", "steady 3 yr", m, .05, "Rcap") for m in (.1, .2)]
if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor
    part = sys.argv[1] if len(sys.argv) > 1 else "main"; n = int(sys.argv[2]) if len(sys.argv) > 2 else 6; F = "data/dem/slowest_pace.json"
    if part == "half": R = json.load(open(F)); J = [(f"{s[0]} at {R[s[0]][e]} | half step", s[1:], R[s[0]][e]) for s in S if s[1] == "steady 3 yr" and s[2] == .2 and s[4] == "M" for e in ("fails_at", "finishes_at")]; f = again; F = F.replace(".json", "_half.json")
    else: J, f = S, series
    with ProcessPoolExecutor(n, initializer=M.start) as e: out = dict(e.map(f, J))
    json.dump(out, open(F, "w"), indent=1)
    for k, v in out.items(): print(k, v)
