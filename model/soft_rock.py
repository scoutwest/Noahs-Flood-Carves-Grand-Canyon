"""What if the limestone was still soft, so that less of the rock made boulders?  (results: notebook, Section 11AT)
python -m model.soft_rock [processes]   A few minutes. Uses model/outlet.py unchanged: water at 3,000 m, no lakes, middle rock unless said.
Only the boulder-forming share is changed (used now: 0.36; helpful: 0.25). Whether soft walls could stand is not checked."""
import json, sys, model.outlet as o
def share(f): return dict(coarse=f, Dcoarse=f)
V = {"middle rock (control)": {}, "helpful (control)": o.HELP, "share .25": share(.25), "share .10": share(.10), "share .05": share(.05), "share .02": share(.02),
     "share .05, grind 5%": {**share(.05), "alpha": .05}, "share .05, half pace": {**share(.05), "M": .5}, "share .05, double pace": {**share(.05), "M": 2., "Rcap": 1e9},
     "share .05, 74 slow basement": {**share(.05), "slow": [tuple(b) for b in o.L.BASEMENT], "pace": .05}}
PLUG = ("middle rock (control)", "helpful (control)", "share .10", "share .05", "share .02", "share .05, grind 5%", "share .05, double pace")
def jobs():
    D = {f"{n} | held {b:.0f}": dict(b=b, walls="fixed", lakes=0, **k) for n, k in V.items() for b in (50., 100., 200., 400.)}
    return D | {f"{n} | PLUG 100": dict(b=100., walls="plug", lakes=0, **V[n]) for n in PLUG}
if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(int(sys.argv[1]) if len(sys.argv) > 1 else 6, initializer=o.start) as e: R = dict(e.map(o.one, jobs().items()))
    json.dump(R, open("data/dem/soft_rock.json", "w"), indent=1)
    for k, v in R.items(): print(k, "|", v["ends"], "all_cut", v["all_cut_yr"], "miles", v["miles"], "crest", v["crest_yr"])
