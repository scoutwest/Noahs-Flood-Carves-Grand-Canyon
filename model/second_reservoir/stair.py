"""Staircase of tall dams above Lees Ferry, failing one at a time from the bottom up.
RULE fixed before running. HELP: the loose Kaibab outlet finishes within 4.5 years with every dam 600 m or less (tallest natural dam known). WEAK: only with a held Kaibab outlet, or taller dams, or only if the release is even. else FAIL.
Lees Ferry goes when the main fall reaches the confluence, or when cutting stops if sooner. Dam j goes j x gap months later (interval GRANTED). Each lake empties with time constant tau days. All lake water is taken out of the main pool."""
import sys; S=sys.argv[1]; sys.path[:0]=['.',S]
import json, numpy as np, model.outlet as o, model.coupled_notch as c, model.ledge as g, model.plugged as pl
YR,DAY=c.YR,86400.; NEED=81500.; H=pl.HELP
SITES={"3 dams":(0,120,270),"5 dams":(0,120,270,330,450),"10 dams":(0,120,150,240,270,300,330,360,390,450)}
GROUND={0:1130,120:1310,150:1332,240:1326,270:1333,300:1522,330:1560,360:1508,390:1328,450:1415}
def tables():
    q=np.load(S+"/stair.npz"); rec,p,km,zc,A=q["rec"],q["p"],q["km"],q["zc"],q["A"]; rl=rec.tolist(); LV=np.arange(1100,3601,10.); out={}
    for n,ks in SITES.items():
        at={int(p[np.searchsorted(km,k)]):i for i,k in enumerate(ks)}; lab=[0]*len(rl)
        for i in range(len(rl)): lab[i]=at[i] if i in at else (lab[rl[i]] if rl[i]>=0 else 0)
        lab=np.array(lab); T=[]
        for i in range(len(ks)):
            m=lab==i; s=np.argsort(zc[m]); z=zc[m][s]; a=A[m][s]; ca,cz=np.r_[0,np.cumsum(a)],np.r_[0,np.cumsum(a*z)]; j=np.searchsorted(z,LV); T.append((LV*ca[j]-cz[j])/1000)
        out[n]=np.array(T)
    np.savez(S+"/stair_tab.npz",LV=LV,**{k.replace(" ","_"):v for k,v in out.items()})
def tops(n,h):
    """h: tallest dam allowed; None: every top at 2,293 m."""
    return [min(GROUND[k]+h,2293.) if h else 2293. for k in SITES[n]]
class Stair(o.Outlet):
    def __init__(s,n=None,h=600.,gap=3.,tau=11.,even=None,**k):
        super().__init__(lakes=0,basin='doc',**k); s.skip=0.; s.t_op=None; s.sp=False; s.vj=np.zeros(1); s.even=even
        if not n: return
        q=np.load(S+"/stair_tab.npz"); T=q[n.replace(" ","_")]; LV=q["LV"]; L=tops(n,h); held=sum(np.interp(np.minimum(s.g,l),LV,t) for l,t in zip(L,T))*1e9
        s.V=np.maximum.accumulate(s.V-held)+np.arange(len(s.V)); s.v=float(np.interp(k["level"],s.g,s.V)); s.vj=np.array([np.interp(l,LV,t)*1e9 for l,t in zip(L,T)]); s.v0=s.vj.copy(); s.tj=np.arange(len(L))*gap*YR/12; s.tau=tau*DAY
    def qj(s):
        if s.t_op is None: return 0*s.vj
        if s.even: return np.where(s.vj>0,s.v0/(s.even*YR),0)
        return np.where(s.t-s.t_op>=s.tj,s.vj/s.tau,0)
    def move(s,dt):
        n=max(int(np.ceil(dt/DAY)),1); d=dt/n
        for _ in range(n):
            q=np.minimum(s.qj()*d,s.vj); s.vj=s.vj-q
            if not s.sp: s.v+=q.sum()
    def flow(s,z,X):
        Q=super().flow(z,X); has=s.vj.sum()>1e9; f=s.qj().sum() if has and s.sp else 0.; n=0
        while Q+f<NEED and has and n<30000:
            n+=1
            if s.t_op is None: s.t_op=s.t
            d=.25*DAY; s.v=max(s.v-s.weir(s.v)*d,0.); s.move(d); s.t+=d; s.skip+=d; Q=s.weir(s.v)+s.p["Qin"]; f=s.qj().sum() if s.sp else 0.; has=s.vj.sum()>1e9
            if not has and Q+f<NEED and s.weir(s.v)<2e4: break
        s.Q_=max(Q+f,1.); return s.Q_
    def dtmax(s,cfl):
        d=super().dtmax(cfl)
        if s.t_op is not None and s.vj.sum()>1e9 and not s.even:
            d=min(d,s.tau/6); w=s.tj-(s.t-s.t_op); w=w[w>0]
            if len(w): d=min(d,w.min()+1.)
        return d
    def advance(s,z,dt):
        z=super().advance(z,dt)
        if s.vj.sum()>0: s.move(dt)
        return z
    def split(s,share):
        s.sp=True
        if s.t_op is None: s.t_op=s.t
        super().split(.1 if s.vj.sum()>0 else share)
def one(a):
    n,k=a; k=dict(k); fine=k.pop("fine",1.); w={q:k.pop(q) for q in ("level","b","walls","n","h","gap","tau","even") if q in k}
    O=Stair(p=dict(k),**w); r=g.run(land="today",outlet=O,tmax=40.,dtm=5.*fine,cfl=.5*fine,**k)
    return n,dict(ends=r["ends"],miles=r["wall_miles"],yr=round(float(r["all_cut_yr"]+O.skip/YR),2) if r["all_cut_yr"] else None,held=round(float(getattr(O,"v0",np.zeros(1)).sum())/1e9),yrs_total=round(O.t/YR,1))
def start(): c.load(); g.load()
K={"loose":dict(H,level=3000.,b=100.,walls="plug"),"held 400":dict(H,level=3000.,b=400.,walls="fixed"),"held 100":dict(H,level=3000.,b=100.,walls="fixed")}
A={"x":{f"loose | {n}, {h or 'tops at 2293'} , every {m} mo":dict(K["loose"],n=n,h=h,gap=float(m)) for n,h,m in (("5 dams",600.,3),("5 dams",600.,6),("10 dams",600.,2),("10 dams",600.,4),("5 dams",None,6),("10 dams",None,4),("10 dams",None,5))}|{"loose | 10 dams, tops 2293, even 4 yr":dict(K["loose"],n="10 dams",h=None,even=4.),"loose | 10 dams, 600, even 3 yr":dict(K["loose"],n="10 dams",h=600.,even=3.)},
"y":{f"held 400 | {n}, 600, every {m} mo, tau {t}":dict(K["held 400"],n=n,h=600.,gap=float(m),tau=float(t)) for n,m,t in (("3 dams",3,11),("5 dams",3,11),("5 dams",3,30),("5 dams",3,3),("5 dams",6,11),("10 dams",2,11))}|{"held 400 | 5 dams, 600, even 2 yr":dict(K["held 400"],n="5 dams",h=600.,even=2.),"half step 5 dams 3 mo":dict(K["held 400"],n="5 dams",h=600.,gap=3.,fine=.5)},
"z":{"check none (289)":dict(K["held 100"])}|{f"held 100 | {n}, {h:.0f}, every {m} mo":dict(K["held 100"],n=n,h=h,gap=float(m)) for n,h,m in (("3 dams",600.,3),("5 dams",600.,3),("5 dams",400.,3),("10 dams",600.,2),("10 dams",300.,2))}}
if __name__=="__main__":
    from concurrent.futures import ProcessPoolExecutor
    if sys.argv[2]=="tab":
        tables(); q=np.load(S+"/stair_tab.npz")
        for n in SITES:
            for h in (300.,400.,600.,None): L=tops(n,h); v=[np.interp(l,q["LV"],t) for l,t in zip(L,q[n.replace(" ","_")])]; print(n,h,"tops",[round(x) for x in L],"km3",[round(float(x)) for x in v],"sum",round(sum(v)))
        sys.exit()
    with ProcessPoolExecutor(int(sys.argv[3]),initializer=start) as e:
        for k,v in e.map(one,A[sys.argv[2]].items()): print(k,"|",*v.values())
