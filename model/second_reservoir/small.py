"""Small submerged dams inside the Lees Ferry lake. The Lees Ferry dam itself breaks freely (rel='free'). Small dams keep back Vs km3, taken OUT of the lake (rest, if any, out of the main pool),
let go evenly over dur years from the moment the Lees Ferry dam goes. RULE fixed first: HELP if a failed case finishes with dams of 30 m or less; WEAK if only 30-100 m does."""
import sys; S=sys.argv[1]; sys.path[:0]=['.',S]
import second
from second import *
class Small(Two):
    def __init__(s,**k):
        s.Vs,s.dur=CUR; super().__init__(**k); s.vs=s.Vs*1e9; a=min(s.vs,.95*s.vu); s.vu-=a; s.v-=s.vs-a
    def drip(s): return s.Vs*1e9/(s.dur*YR) if s.op and s.vs>0 else 0.
    def move(s,dt):
        r=super().move(dt); q=min(s.drip()*dt,s.vs); s.vs-=q
        if not s.done_split: s.v+=q
        return r
    def flow(s,z,X):
        Q=super().flow(z,X)
        if s.done_split: Q+=s.drip()
        elif Q<81500 and s.op:                       # lake gone, pool refilling from the small dams, nothing cut meanwhile
            while Q<81500 and s.vs>1e8 and s.drip()>81500 and s.skip<10*YR: d=.5*DAY; s.v=max(s.v-s.weir(s.v)*d,0.); s.move(d); s.t+=d; s.skip+=d; Q=s.weir(s.v)+s.p["Qin"]
        s.Q_=Q; return Q
second.Two=Small; CUR=(0.,2.)
def one2(a):
    global CUR
    n,k=a; k=dict(k); CUR=(k.pop("Vs"),k.pop("dur",2.)); return second.one((n,k))
H=pl.HELP; K={"loose":dict(H,level=3000.,b=100.,walls="plug"),"held 400":dict(H,level=3000.,b=400.,walls="fixed"),"held 100":dict(H,level=3000.,b=100.,walls="fixed")}
if __name__=="__main__":
    from concurrent.futures import ProcessPoolExecutor
    o,n=sys.argv[2],int(sys.argv[3]); V={"loose":(4000,20000,50000,70000),"held 400":(0,1000,2000,4000,8000),"held 100":(0,1000,2000,4000)}[o]
    J={f"{o} | LF {l:.0f} | small dams {v}, 2 yr":dict(K[o],Lu=l,rel='free',Vs=float(v)) for l in ((1800.,1950.) if o!="loose" else (1950.,2293.)) for v in V if not(o=="loose" and l==1950. and v>20000)}
    if o=="loose": J["loose | LF 2293 | small dams 70000, 4 yr"]=dict(K[o],Lu=2293.,rel='free',Vs=70000.,dur=4.)
    if o=="held 400": J["half step: held 400 | LF 1800 | 4000"]=dict(K[o],Lu=1800.,rel='free',Vs=4000.,fine=.5); J["held 400 | LF 1800 | 4000 in 0.1 yr (chain collapse)"]=dict(K[o],Lu=1800.,rel='free',Vs=4000.,dur=.1)
    with ProcessPoolExecutor(n,initializer=second.start) as e:
        for k,v in e.map(one2,J.items()): print(k,"|",*v.values())
