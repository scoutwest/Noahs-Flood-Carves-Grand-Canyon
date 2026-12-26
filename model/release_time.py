"""How long must the even release last?  (rules and results: notes/Release time check - rules and results.md)
python -m model.release_time     Results: data/dem/release_time.json
The overview's timeline run (model/overview_timeline.py: 3,000 m, six lakes, helpful rock, even release GRANTED) with the release spread over 1.5 to 4 years, not only 4.
T: the water above the crest leaves evenly over 0.9 T; the rest from when the crest is cut to T (30 days at least). Runs stop one year after T."""
import json, model.plugged as p, model.ledge as g, model.overview_timeline as o
HELP = dict(p.HELP); TS = (1.5, 2., 2.5, 3., 3.5, 4.)
ROCK = {"helpful rock, 5% per km": .05, "helpful rock, 4% per km": .04, "helpful rock, 3% per km (slowed by 10% mud)": .03, "helpful rock, 2.4% per km (gravel rate)": .024}
def one(a):
    n, T, al, mud, fine = a; p.HELP.clear(); p.HELP.update(HELP, alpha=al); r = o.run(("run", True, fine, T, mud))[1]
    return n, {k: r[k] for k in ("ends", "crest_yr", "reservoir_yr", "finished_yr", "miles", "burst_times_settled")}
if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor
    J = [(f"{n} | mud {m:.0%} | release over {T} yr", T, al, m, 1.) for n, al in ROCK.items() for m in (.1, .2) for T in TS]
    J += [(f"helpful rock, 5% per km | mud 10% | release over {T} yr | half step", T, .05, .1, .5) for T in (2., 2.5, 3.)]
    with ProcessPoolExecutor(6, initializer=g.load) as e: out = dict(e.map(one, J))
    json.dump(out, open("data/dem/release_time.json", "w"), indent=1)
    for k, v in out.items(): print(k, v)
