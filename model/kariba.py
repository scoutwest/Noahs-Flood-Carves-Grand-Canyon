"""Kariba Dam's plunge pool, 1962-67, as a drilling speed and an energy cost for hard gneiss, run against blocker 5's standing mark.  Notes: notes/Bulging and new evidence for blockers 4 and 5.md
python -m model.kariba [procs]     about 4 min with 6. Results: data/dem/kariba.json, saved as each case ends
Measured (Mason, Reclamation PAP-576): 50 m deep, almost 400,000 m3 of sound gneiss, 1962 to 1967. Search extract only: 375 km3 spilled 1962-76, so about 27 a year.
ASSUMED: 5 seasons, 60-150 spill days each ("several months at a time"), 90 m drop.
Least ledge pace is found to the nearest 0.005 at full step (model/lift.py uses 0.0025); 0.24 m a day repeats a case of lift.py as a check."""
import json, sys, model.lift as L
G = 9810.; DEPTH, ROCK, SEASONS, DROP = 50., 4e5, 5, 90.
def cost(km3=27.*SEASONS): return km3*1e9*G*DROP/ROCK
SPEEDS = [round(DEPTH/(SEASONS*150), 2), round(DEPTH/(SEASONS*60), 2), .24, .4]     # .24 Ricobayo, a season; .4 = 80 m in 200 days, an unconfirmed search extract
V = [round(.02+.005*i, 3) for i in range(23)]
def job(j):
    if j[0] == "bench": return L.job(j)
    lo, hi = -1, len(V)
    while hi-lo > 1: i = (lo+hi)//2; lo, hi = (lo, i) if L.ok(j, V[i]) else (i, hi)
    return " | ".join(map(str, j)), V[hi] if hi < len(V) else None
def slowing(q=160., H=DROP, water=20., pit=DEPTH, n=2000):
    """Second look: a falling sheet keeps its strength for 6.2 times its thickness, then fades as (6.2 B/Z)^1.5 (the rule in model/scour_depth.py). If digging speed follows the strength at the pit's floor, how much faster was Kariba's start than its average?
    q = one gate, about 1,500 m3/s (ASSUMED) over 9.1 m; water over the rock at the start 15-25 m (ASSUMED). Returns first speed / average speed, strength at the start and at the pit's floor, kW/m2."""
    v = (2*G/1000*H)**.5; B = q/v; f = lambda Z: min(1., 6.2*B/Z)**1.5; z = [water+pit*(i+.5)/n for i in range(n)]
    return round(sum(f(water)/f(Z) for Z in z)/n, 2), round(500*v**3*f(water)/1000), round(500*v**3*f(water+pit)/1000)
if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor, as_completed
    J = [("ledge", m, d) for d in SPEEDS for m in (.1, .2)]+[("bench", m, d) for d in SPEEDS for m in (.1, .2)]
    out = dict(speeds_m_per_day=SPEEDS, joules_per_m3=cost(), times_copeton=cost()/1.5e9, runs_with_lift={})
    with ProcessPoolExecutor(int(sys.argv[1]) if len(sys.argv) > 1 else 6, initializer=L.init, initargs=(True,)) as e:
        for r in as_completed([e.submit(job, j) for j in J]):
            k, v = r.result(); out["runs_with_lift"][k] = v; print(k, v, flush=True); json.dump(out, open("data/dem/kariba.json", "w"), indent=1)
    print("J per m3 %.2g, %d times Copeton" % (cost(), cost()/1.5e9))
