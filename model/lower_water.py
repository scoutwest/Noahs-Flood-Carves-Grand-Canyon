"""How low could the water start and still finish?  (rules, fixed first, and results: notes/Lower water test - rules and results.md)
python -m model.lower_water [steady | outlet | half | mud15 | grind | grindhalf | dams] [processes]     each about 1 min or less; results in data/dem/lower_water_PART.json
  steady  model/overview_timeline.py's run from a lower level: even release GRANTED, six lakes
  outlet  model/muddy.py's outlet, held (granted) or loose, 30 m small dams holding clear water
  half    the deciding 20 percent mud runs again at half the time step    mud15   15 percent mud, the two deciding set-ups, also from 3,000 m        grind   20 percent mud, faster grinding, also from 2,350 m (600 m dams); grindhalf: its deciding runs at half the time step        dams  height and material of the rim dams, as in model/plug_strength.py"""
import json, sys, numpy as np, model.plugged as p, model.muddy as M, model.overview_timeline as o
from model.log_plugs import held, basin
HELP = dict(p.HELP); LV, MUDS, AL = (2510, 2700, 2850), (.1, .2), (.05, .024); SMALL = dict(vol=5490., t0=2., dur=2., cleardams=True)
def one(a):
    n, kind, l, m, al, x, fine = a
    if kind == "outlet": return n, M.one((n, dict(HELP, level=float(l), **M.OUTLETS[x], mud=m, **SMALL) | dict(alpha=al, fine=fine)))[1]
    M.WEAR.clear(); p.HELP.clear(); p.HELP.update(HELP, alpha=al); o.held = lambda _: held(l); r = o.run(("run", True, fine, x, m))[1]
    return n, {k: r[k] for k in ("ends", "crest_yr", "finished_yr", "miles", "burst_times_settled", "water_km3")}
def jobs(kind, fine=1.):
    X = (2., 3., 4.) if kind == "steady" else ("held 200 m", "held 400 m", "held 800 m", "loose"); nm = lambda x: f"release over {x:.0f} yr" if kind == "steady" else x
    return [(f"{l} m | mud {m:.0%} | grinding {al:.1%} | {nm(x)}", kind, l, m, al, x, fine) for l in LV for m in MUDS for al in AL for x in X]
def dams():
    z, a, h, w = basin(); out = {}
    for l in (2350, *LV, 3000): q = np.clip(l-h, 0, None); out[l] = dict(tallest_m=round(float(q.max())), rim_km=round(float(w[q > 0].sum()/1000)), sand_layer_m=round(float((4*q*q/2*w).sum()/a.sum()), 2), water_km3=[round(v) for v in held(l)[:2]])
    return out
if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor
    part = sys.argv[1]; n = int(sys.argv[2]) if len(sys.argv) > 2 else 6
    if part == "dams": out = dams()
    elif part.startswith("grind"):
        h = part == "grindhalf"; T = ((2700, .04, "sh"), (2510, .04, "h"), (2510, .1, "sh"), (2350, .07, "h")) if h else [(l, a, "sh") for l in (2350, 2510, 2700) for a in (.04, .07, .1)]
        J = [(f"{l} m | mud 20% | grinding {a:.0%} | {'release over 3 yr' if k == 's' else 'held 400 m'}{' | half step' if h else ''}", "steady" if k == "s" else "outlet", l, .2, a, 3. if k == "s" else "held 400 m", .5 if h else 1.) for l, a, ks in T for k in ks]
        with ProcessPoolExecutor(n, initializer=M.start) as e: out = dict(e.map(one, J))
    else:
        f = lambda l, al, k, x, fine: (f"{l} m | mud 15% | grinding {al:.1%} | {'release over 3 yr' if k == 'steady' else x}{' | half step' if fine < 1 else ''}", k, l, .15, al, x, fine); X = (("steady", 3.), ("outlet", "held 400 m"))
        J = [f(l, al, k, x, .5) for l in (2850, 3000) for al in (.024,) for k, x in X] + [f(l, al, k, x, 1.) for l in (2700, 2850, 3000) for al in (.05, .03, .024) for k, x in X] if part == "mud15" else jobs(part) if part != "half" else [j for k in ("steady", "outlet") for j in jobs(k, .5) if j[3] == .2 and j[5] in (3., "held 400 m")]
        with ProcessPoolExecutor(n, initializer=M.start) as e: out = dict(e.map(one, J))
    json.dump(out, open(f"data/dem/lower_water_{part}.json", "w"), indent=1)
    for k, v in out.items(): print(k, "|", *(f"{a}={x}" for a, x in v.items()) )
