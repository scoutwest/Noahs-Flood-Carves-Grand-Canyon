"""Least ledge pace that still finishes in today's model, by which basement miles are slow. Settings as model/slowest_pace.py. Results: notes/Basement papers - results.md.
python -m model.ledge_today     about 10 min, 7 processes; to split it: python -m model.ledge_today 'steady 3' 4 '74 (all)' (release, processes, basement sets)"""
import sys, model.plugged as p, model.muddy as M, model.overview_timeline as o
from model.basement import KNOWN, rest
HELP=dict(p.HELP)
un=rest(KNOWN);SETS={"74 (all)":[(18.,52.),(162.,202.)],"34 (upper only)":[(18.,52.)],"40 (lower only)":[(162.,202.)],"24.5 (upper, no crack dips)":[u for u in un if u[0]<100]}
def fin(kind,slow,v,mud,al):
    if kind=="held 400":
        r=M.one(("",dict(HELP,level=3000.,**M.OUTLETS["held 400 m"],mud=mud,vol=5490.,t0=2.,dur=2.,cleardams=True,fine=1.)|dict(alpha=al,slow=slow,pace=v)))[1];return r["ends"]=="finished"
    M.WEAR.clear();p.HELP.clear();p.HELP.update(HELP,alpha=al,slow=slow,pace=v);r=o.run(("run",True,1.,3.,mud))[1];p.HELP.clear();p.HELP.update(HELP);return bool(r["finished_yr"])
def f(a):
    k,n,mud,al=a;s=SETS[n]
    if not fin(k,s,1.,mud,al): return a,"fails even at 1.0"
    lo,hi=.01,1.
    for _ in range(6): m=(lo*hi)**.5; lo,hi=(lo,m) if fin(k,s,m,mud,al) else (m,hi)
    return a,f"fails {lo:.3f}, finishes {hi:.3f}"
if __name__=="__main__":
    from concurrent.futures import ProcessPoolExecutor
    A=sys.argv[1:]; J=[(k,n,m,al) for k in("steady 3","held 400") for n in SETS for m,al in((.2,.05),(.2,.024),(.1,.05)) if not A or (k==A[0] and n in A[2:])]
    with ProcessPoolExecutor(int(A[1]) if A else 7,initializer=M.start) as e:
        for a,r in e.map(f,J): print(*a,"|",r,flush=True)
