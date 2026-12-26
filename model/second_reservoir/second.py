"""Second reservoir above Lees Ferry. Two pools in series on model/outlet.py.
RULES (fixed before running). Helpful rock unless said.
 B1 HELP: loose-walled Kaibab outlet goes from fail to finish with the Lees Ferry dam emptying by itself. WEAK: only if the Kaibab outlet is held, or the Lees Ferry release is granted as even.
 B2 HELP: finishes with the main water at 2,700 m or lower where it did not before.  B3-5 HELP: a bad case that fails becomes a finish.
Upper water is taken OUT of the main reservoir (same basin, no double counting) unless extra=True.
Upper water enters the lower pool and must pass the Kaibab outlet until the main fall reaches the confluence; after that it goes straight to the fall in Marble Canyon.
rel: 'free' whole measured gap; number = gap held at that width, m; ('even', years). t0: years, or 'cue' = when the main fall reaches the confluence."""
import sys, json, numpy as np
sys.path.insert(0,'.')
SC=sys.argv[1]
import model.outlet as o, model.coupled_notch as c, model.ledge as g, model.plugged as pl, model.limestone as L
YR=c.YR; DAY=86400.
class Two(o.Outlet):
    def __init__(s,Lu=1950.,rel='free',t0='cue',extra=False,own=.1,**k):
        super().__init__(lakes=0,basin='doc',**k); s.skip=0.; s.Lu,s.rel,s.t0,s.sh=Lu,rel,t0,own; P=np.load(SC+"/part.npz"); s.has=bool(Lu)
        tot=P["VU"]+P["VL"]; frac=np.interp(s.g,P["lv"],P["VU"]/np.maximum(tot,1e-9)); s.Vu=frac*s.V; s.Vu=np.maximum.accumulate(s.Vu)
        s.op=False; s.vu=0.; s.done_split=False; s.level0=s.lev_main=k.get('level',3000.)
        if not Lu: return
        s.vu=float(np.interp(Lu,s.g,s.Vu)); s.vu0=s.vu
        if not extra:
            s.V=s.V-np.interp(np.minimum(s.g,Lu),s.g,s.Vu); s.V=np.maximum.accumulate(s.V)+np.arange(len(s.V))*1.; s.v=float(np.interp(k.get('level',3000.),s.g,s.V))
        m=P["h"]<Lu; s.dh,s.dk=np.maximum(P["h"][m],1130.),P["k"][m]*950.
    def lo(s): return float(np.interp(s.v/s.part,s.V,s.g)) if s.v>1e8 else 1130.
    def feed(s):
        if not s.has or s.vu<=1e8: return 0.
        if not s.op and s.t0!='cue' and s.t>=s.t0*YR: s.op=True
        if not s.op: return 0.
        if isinstance(s.rel,tuple): return s.vu0/(s.rel[1]*YR)
        lu=float(np.interp(s.vu,s.Vu,s.g)); tail=1130. if s.done_split else s.lo()
        if lu<=tail+.5: return 0.
        return float((1.7*np.maximum(lu-np.maximum(s.dh,tail),0)**1.5*s.dk).sum()) if s.rel=='free' else 1.7*s.rel*max(lu-max(tail,1130.),0)**1.5
    def move(s,dt):
        n=max(int(np.ceil(dt/(.05*DAY if s.op and s.rel=='free' else .5*DAY))),1); n=min(n,400); d=dt/n; tot=0.
        for _ in range(n):
            q=min(s.feed(),.05*s.vu/d if not isinstance(s.rel,tuple) else s.vu/d); s.vu-=q*d; tot+=q*d
            if not s.done_split: s.v+=q*d
        return tot/dt
    def flow(s,z,X):
        Q=super().flow(z,X); f=s.feed() if s.done_split else 0.; need=81500.; n=0
        while Q+f<need and s.has and s.vu>1e9 and n<20000:          # nothing being cut: pools run on by themselves
            n+=1
            if not s.op:
                if s.t0=='cue': s.op=True                              # favourable: it lets go as soon as cutting stops, or at the cue
                else: s.skip+=max(s.t0*YR-s.t,0); s.t=max(s.t,s.t0*YR); s.op=True
            dt=.25*DAY; s.v=max(s.v-s.weir(s.v)*dt,0.); s.move(dt); s.t+=dt; s.skip+=dt; q=s.weir(s.v); f=s.feed() if s.done_split else 0.; Q=q+s.p["Qin"]
            if s.op and q<2e4 and s.feed()<2e4: break          # what is left is trapped behind the Kaibab floor
        s.f=min(f,.05*s.vu/(.1*DAY)) if f else 0.; s.Q_=max(Q+s.f,1.); return s.Q_
    def dtmax(s,cfl):
        d=super().dtmax(cfl)
        if s.op and s.vu>1e9: d=min(d,max(.05*s.vu/max(s.feed(),1.),.02*DAY))
        if s.has and not s.op and s.t0!='cue' and s.t<s.t0*YR: d=min(d,s.t0*YR-s.t+1.)
        return d
    def advance(s,z,dt):
        z=super().advance(z,dt)
        if s.has: s.move(dt)
        return z
    def split(s,share):
        s.lev_split=s.lo()
        if s.has:
            share=share if s.lev_split>s.Lu else s.sh; s.done_split=True
            if s.t0=='cue': s.op=True
        super().split(share)
def one(a):
    n,k=a; k=dict(k); fine=k.pop("fine",1.); w={q:k.pop(q) for q in ("level","b","walls","Lu","rel","t0","extra","own") if q in k}
    O=Two(p=dict(k),**w); r=g.run(land="today",outlet=O,tmax=40.,dtm=5.*fine,cfl=.5*fine,**k)
    return n,dict(ends=r["ends"],miles=r["wall_miles"],yr=round(float(r["all_cut_yr"]+O.skip/YR),2) if r["all_cut_yr"] else None,lake_yr=r["wall_at_lake_yr"],sill_end=round(O.sill),split_level=round(getattr(O,"lev_split",0)),V2=round(getattr(O,"vu0",0)/1e9),peak=round(max(x[2] for x in O.log)/1e6,1),skip=round(O.skip/YR,2))
def start(): c.load(); g.load()
def go(J,out,n=8):
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(n,initializer=start) as e: R=dict(e.map(one,J.items()))
    json.dump(R,open(f"{SC}/{out}.json","w"),indent=1)
    for k,v in R.items(): print(k,"|",*v.values())
if __name__=="__main__":
    H=pl.HELP; J={}
    for nm,b,w in (("loose",100.,"plug"),("held 100",100.,"fixed"),("held 400",400.,"fixed"),("held 1000",1000.,"fixed")):
        J[f"{nm} | none"]=dict(H,level=3000.,b=b,walls=w,Lu=0)
        for Lu in (1800.,1950.,2293.,2700.):
            for r in ('free',200.,('even',.5),('even',2.)):
                J[f"{nm} | {Lu:.0f} m, {r}"]=dict(H,level=3000.,b=b,walls=w,Lu=Lu,rel=r)
    print("ends miles yr lake_yr sill split_level V2 peak skip"); go(J,"main")
