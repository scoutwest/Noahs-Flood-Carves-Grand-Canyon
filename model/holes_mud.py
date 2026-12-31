"""Do drill holes and muddy wear, working together, clear the basement ledge?  Rules, fixed first, and results: notes/Holes and mud together - rules and results.md
python -m model.holes_mud [main|half|need|sens|speed|speedhalf|strength|faster] [procs]     Results: data/dem/holes_mud_*.json
  main  least base pace of the ledge that finishes: neither force, holes only, mud wear only, both
  sens  the same as main, with the assumptions about the holes changed
  speed drilling speeds measured below dams, with and without a depth limit (notes/Drilling speed search - Kariba and Ricobayo.md)
  need  base pace 0.04: which mud-wear speed finishes, with and without holes"""
import json, sys, numpy as np, model.fall_mill as f, model.muddy as M
DAY = 86400.
class Holes:
    """Ledge pace, faster where holes have been drilled. d: m/day; share: part of the river's length taken up by holes."""
    def __init__(s, base, d, share=.2, n=3, cap=1e9): s.base, s.d, s.share, s.n, s.cap, s.T, s.X = base, d, share, n, cap, [], []
    def __call__(s, x, X, t, H):
        if s.T and t < s.T[-1]: s.T, s.X = [], []          # a new run
        if not s.T or t > s.T[-1]: s.T.append(t); s.X.append(X)
        i = np.searchsorted(-np.array(s.X), -x) if s.X[-1] <= x else None          # first time the main fall stood at or above x
        g = 0. if i is None else min(1., min(s.d*(t-s.T[i])/DAY, s.cap)/max(H, 1.)); 
        if s.n == "measured":          # strength of lab blocks with holes (model/swiss_cheese.py)
            from model.swiss_cheese import mult
            return min(1., s.base*float(mult("measured", s.share, max(g, 0.))))
        return min(1., s.base/(1-s.share*g)**s.n)
RATE = {"long": (.04, .04), "one hour": (.08, 1.)}; E = [.01, .02, .025, .03, .035, .04, .045, .05, .06, .07, .08, .09, .1, .11, .12]
def go(kind, mud, base, w, d, fine=1., share=.2, n=3, cap=1e9):
    k = dict(slow=f.SLOW, pace=Holes(base, d, share, n, cap) if d else base)
    if w: k["down"] = (w, 0.)
    return f.fin(kind, f.HELP, 0., mud, fine, **k)
def least(a):
    n, (kind, mud, w, d, *x) = a; lo, hi = -1, len(E)
    while hi-lo > 1: i = (lo+hi)//2; lo, hi = (lo, i) if go(kind, mud, E[i], w, d, 1., *x) else (i, hi)
    return n, E[hi] if hi < len(E) else None
def one(a): n, k = a; return n, go(*k)
if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor
    part = sys.argv[1] if len(sys.argv) > 1 else "main"; J = {}
    if part == "main":
        for mud in (.1, .2):
            J[f"mud {mud:.0%} | neither"] = ("steady", mud, 0., 0.)
            for n, (w, d) in RATE.items(): J |= {f"mud {mud:.0%} | {n} | holes only": ("steady", mud, 0., d), f"mud {mud:.0%} | {n} | mud wear only": ("steady", mud, w, 0.), f"mud {mud:.0%} | {n} | both": ("steady", mud, w, d)}
    elif part == "half": J = {f"mud {mud:.0%} | {n} | both | base {v} | half step": ("steady", mud, v, *RATE[n], .5) for mud in (.1, .2) for n in RATE for v in [json.load(open("data/dem/holes_mud_main.json"))[f"mud {mud:.0%} | {n} | both"]] if v}
    elif part == "sens": J = {f"mud {mud:.0%} | both, w 0.08 | drilling {d} m/day, share {sh}, weakening power {n}": ("steady", mud, .08, d, sh, n) for mud in (.1, .2) for d, sh, n in ((.3, .2, 3), (1., .2, 1), (1., .1, 3), (1., .3, 3))}
    elif part == "speed": J = {f"mud {mud:.0%} | drilling {d} m/day | depth limit {cap or 'none'}": ("steady", mud, 0., d, .2, 3, cap or 1e9) for mud in (.1, .2) for d in (.16, .24, 1., 2.) for cap in (0, 100)}
    elif part == "strength": J = {f"mud {mud:.0%} | measured weakening | holes {sh:.0%} | {d} m/day | no limit": ("steady", mud, 0., d, sh, "measured") for mud in (.1, .2) for sh in (.06, .13, .2) for d in (.24, 2.)}
    elif part == "faster": J = {f"mud {mud:.0%} | measured weakening | holes {sh:.0%} | 5 m/day | no limit": ("steady", mud, 0., 5., sh, "measured") for mud in (.1, .2) for sh in (.06, .13, .2)}
    elif part == "speedhalf": J = {f"{k} | base {v} | half step": ("steady", int(k[4:6])/100, v, 0., float(k.split()[4]), .5, .2, 3, 100.) for k, v in json.load(open("data/dem/holes_mud_speed.json")).items() if v and k.endswith("100") and " 0.16 " not in k}
    else: J = {f"mud {mud:.0%} | base {b} | mud wear {w} m/day | {'holes 1 m/day' if d else 'no holes'}": ("steady", mud, b, w, d) for mud in (.1, .2) for b in (.04,) for w in (.12, .2, .3) for d in (0., 1.)}
    with ProcessPoolExecutor(int(sys.argv[2]) if len(sys.argv) > 2 else 7, initializer=M.start) as e: r = dict(e.map(least if part in ("main", "sens", "speed", "strength", "faster") else one, J.items()))
    json.dump(r, open(f"data/dem/holes_mud_{part}.json", "w"), indent=1); [print(k, "|", v) for k, v in r.items()]
