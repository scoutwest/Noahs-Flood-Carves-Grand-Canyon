import sys; S=sys.argv[1]; sys.path[:0]=['.',S]
from plugrel import *
H=pl.HELP; P=dict(H,level=3000.,b=100.,walls="plug"); F=dict(H,level=3000.,b=400.,walls="fixed"); F1=dict(F,b=100.); E=lambda y:('even',y)
A={"c":{ "loose Kaibab, loose LF 2293":dict(P,Lu=2293.,rel='plug'),"loose Kaibab, loose LF 2700":dict(P,Lu=2700.,rel='plug'),"loose Kaibab, loose LF 3000":dict(P,Lu=3000.,rel='plug'),"held 100, loose LF 1800":dict(F1,Lu=1800.,rel='plug'),"held 100, loose LF 1950":dict(F1,Lu=1950.,rel='plug'),"held 100, loose LF 2293":dict(F1,Lu=2293.,rel='plug')},
"d":{"half step: loose 2510 even 3":dict(P,Lu=2510.,rel=E(3.),fine=.5),"half step: loose 2293 even 4":dict(P,Lu=2293.,rel=E(4.),fine=.5),"half step: held400 1800 even 2":dict(F,Lu=1800.,rel=E(2.),fine=.5),
 **{f"held 400, LF {l:.0f} even 2":dict(F,Lu=l,rel=E(2.)) for l in (1500.,1600.,1715.)},"held 400, LF 1800 even 1":dict(F,Lu=1800.,rel=E(1.)),"held 400, LF 1800 even 3":dict(F,Lu=1800.,rel=E(3.))},
"e":{**{f"extra water, loose, LF {l:.0f} free":dict(P,Lu=l,rel='free',extra=True) for l in (1950.,2293.)},**{f"extra water, held 400, LF {l:.0f} free":dict(F,Lu=l,rel='free',extra=True) for l in (1800.,1950.,2293.)},
 "extra water, loose, LF 1950 even 3":dict(P,Lu=1950.,rel=E(3.),extra=True),**{f"loose, LF 2293 free, lets go yr {t}":dict(P,Lu=2293.,rel='free',t0=t) for t in (.5,1.,2.)},"held 400, LF 1800 even 2, 30% stays":dict(F,Lu=1800.,rel=E(2.),own=.3)}}
if __name__=="__main__": go(A[sys.argv[2]],sys.argv[2],int(sys.argv[3]))
