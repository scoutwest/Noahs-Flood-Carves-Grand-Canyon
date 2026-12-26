import sys; S=sys.argv[1]; sys.path[:0]=['.',S]
from second import *
if __name__=="__main__":
    H=pl.HELP; B=dict(H,level=3000.,b=100.,walls="plug"); J={"check: 1950 free":dict(B,Lu=1950.,rel='free')}
    for Lu,r in ((2293.,('even',3.)),(2293.,('even',4.)),(2510.,('even',3.)),(2700.,('even',3.)),(2700.,('even',4.)),(3000.,('even',3.)),(2293.,100.),(2510.,100.),(2700.,100.),(2700.,50.),(3000.,100.),(2510.,200.),(3000.,200.)): J[f"loose | {Lu:.0f} m, {r}"]=dict(B,Lu=Lu,rel=r)
    go(J,"a",4)
