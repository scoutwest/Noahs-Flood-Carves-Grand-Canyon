import sys; S=sys.argv[1]; sys.path[:0]=['.',S]
from small import *
import small
if __name__=="__main__":
    from concurrent.futures import ProcessPoolExecutor
    o,n=sys.argv[2],int(sys.argv[3]); J={f"{o} | LF 1800 | {v} km3 over {d} yr ({v*1e9/(d*YR)/1e3:.0f} thousand m3/s)":dict(K[o],Lu=1800.,rel='free',Vs=float(v),dur=d) for v,d in ((1109,.25),(1109,.4),(3697,.5),(3697,1.),(3697,1.4),(4260,1.),(4260,1.6))}
    with ProcessPoolExecutor(n,initializer=second.start) as e:
        for k,v in e.map(one2,J.items()): print(k,"|",*v.values())
