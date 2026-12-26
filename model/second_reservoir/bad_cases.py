import sys; S=sys.argv[1]; sys.path[:0]=['.',S]
from second import *
if __name__=="__main__":
    H=pl.HELP; F=dict(H,level=3000.,b=100.,walls="fixed"); T=dict(Lu=1950.,rel=('even',2.)); al=[tuple(x) for x in L.BASEMENT]; J={}
    for nm,k in (("middle rock",None),("half pace",dict(M=.5)),("85 m/day",dict(Rcap=85.)),("74 slow miles",dict(slow=al,pace=.05)),("no limestone falls",dict(falls="none"))):
        base=dict(level=3000.,b=100.,walls="fixed") if k is None else {**F,**k}
        J[nm+" | none"]=dict(base,Lu=0); J[nm+" | 1950 even 2"]=dict(base,**T)
    for l in (2510.,2700.): J[f"main {l:.0f} held 100 | none"]=dict(F,level=l,Lu=0); J[f"main {l:.0f} held 100 | 1950 even 2"]=dict(F,level=l,**T)
    go(J,"b",3)
