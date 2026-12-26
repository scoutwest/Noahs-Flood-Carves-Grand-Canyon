import sys; S=sys.argv[1]; sys.path[:0]=['.',S]
from stair import *
if __name__=="__main__":
    from concurrent.futures import ProcessPoolExecutor
    J={f"{o} | 5 dams, {h or 'tops 2293'}, every {m} mo, tau {t} d":dict(K[o],n="5 dams",h=h,gap=float(m),tau=float(t)) for o,h,m,t in (("held 400",600.,3,60),("held 400",600.,3,120),("held 100",600.,3,30),("held 100",600.,3,60),("loose",600.,6,90),("loose",None,6,60),("loose",None,6,120),("loose",None,9,180))}
    with ProcessPoolExecutor(7,initializer=start) as e:
        for k,v in e.map(one,J.items()): print(k,"|",*v.values())
