"""Does mud slow grinding if wear follows travel speed, not landing speed? Hand estimate, not part of the model run. Results: notes/Mud test - rules and results.md, last section. Run: python -m model.travel
RULE, fixed before running. Ratio = wear per km in mud / in clear water, travel-speed rule (Attal & Lave eq 5-6: wear ~ speed^2).
Existing penalty: 0.6 at 10% mud, 0.4 at 20%.  At 20% mud:
  TOO HARSH if every case is >= 0.8;  SUPPORTED if every case is <= 0.6;  otherwise NOT SETTLED.
Cases: flow per m width 100/600/3000 m2/s, drop 300/1000 m, stones 0.65/0.3 m, and three ways to compare:
  slope = same flow, same bed slope;  load = same flow, same boulder load;  model = slope the model itself settles on at full load.
Below strength 3.3 wear is held flat, as the paper does. Stones never faster than the water."""
import numpy as np
import model.water_ledger as w, model.one_drop as od, model.muddy as M, model.knocks as k
G=9.81; Sb=.0015
def state(q,S,D,m,flat=True):
    R=M.sub(m); H=w.depth(q,S,D); U=q/H; T=H*S/(R*D*w.tcrit(S)); 
    if T<=1: return None
    t=max(T,3.3) if flat else T
    up=min(1.56*np.sqrt(R*G*D)*(t-1)**.5,U)
    n,v=k.hops(D,T,m); v1=k.hops(.06,3.5); p=np.log(k.K/(.004/v1[0]))/np.log((2*G)**.5/v1[1])
    land=100*(1-np.exp(-n*k.K*(v/(2*G)**.5)**p))
    return dict(T=T,U=U,up=up,travel=.15*up**2,land=land,v=v,n=n)
def sameload(q,D,S0,m):
    b=w.boulders(q,S0,D,M.sub(0)); lo,hi=1e-5,.2
    for _ in range(60):
        s=(lo*hi)**.5; lo,hi=(s,hi) if w.boulders(q,s,D,M.sub(m))<b else (lo,s)
    return hi
out={}
print("mode   D    q    drop | S clear S mud | T clear T mud | water m/s | stone m/s clear mud | A&L %/km clear mud | ratio travel | ratio landing")
for m in (.1,.2):
    print("MUD",m)
    for D in (.65,.3):
        for q in (100.,600.,3000.):
            for H in (300.,1000.):
                S0=float(od.ramp(q,.05,H,D,Sb)[1]); 
                for mode in ("slope","load","model"):
                    S=dict(slope=S0,load=sameload(q,D,S0,m),model=float(M.ramp(q,.05,H,D,Sb,R=M.sub(m))[1]))[mode]
                    a,b=state(q,S0,D,0.),state(q,S,D,m)
                    if not a or not b: print(mode,D,q,H,"no motion"); continue
                    rt,rl=b['travel']/a['travel'],b['land']/a['land']; out.setdefault((m,mode),[]).append((rt,rl))
                    print(f"{mode:5} {D:4} {q:5.0f} {H:5.0f} | {S0:.4f} {S:.4f} | {a['T']:.1f} {b['T']:.1f} | {a['U']:.1f} {b['U']:.1f} | {a['up']:.1f} {b['up']:.1f} | {a['travel']:.1f} {b['travel']:.1f} | {rt:.2f} | {rl:.2f}")
for key,v in out.items(): v=np.array(v); print(key,"travel",v[:,0].min().round(2),np.median(v[:,0]).round(2),v[:,0].max().round(2),"landing",v[:,1].min().round(2),np.median(v[:,1]).round(2),v[:,1].max().round(2))
