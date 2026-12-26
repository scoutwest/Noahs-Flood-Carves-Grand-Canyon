"""How many hard knocks does a boulder take per km, and how much does it lose? Hand estimate, not part of the model run.
Hops: Sklar & Dietrich 2004 fits (length 8 D T^0.88, checked in Lamb 2008 eq. 7; fall speed 0.4 sqrt(RgD) T^0.18, FROM MEMORY; impact = 2 x that). T = flow strength / strength that just moves the stone, minus 1.
Loss per hit: 'energy' scales the drum result (Domokos 2014 raw data, 0.3% per drop) with impact energy. 'fitted' is a power law through that drum and the limestone flume (Attal & Lave 2009). Run: python -m model.knocks"""
import numpy as np
G = 9.81; K = .003
def hops(D, s, m=0.):
    R = 2.65/(1+1.65*m)-1; T = s-1; return 1000/(8*D*T**.88), .8*(R*G*D)**.5*T**.18          # hits per km, impact speed m/s
def rates(D, s, m=0., drop=1., pebble=.4):
    v0 = (2*G*drop)**.5; n, v = hops(D, s, m); n1, v1 = hops(.06, 3.5); p = np.log(K/(pebble/100/n1))/np.log(v0/v1)
    f = lambda e: 100*(1-np.exp(-n*K*(v/v0)**e)); return n, v, f(2), f(p), p
if __name__ == "__main__":
    n, v, e, f, p = rates(.06, 3.5); print(f"CHECK 6 cm pebble: {n:.0f} hits/km at {v:.2f} m/s; energy rule {e:.1f}%/km, measured 0.3-0.5; fitted power {p:.1f}")
    for m in (0., .1, .2):
        for s in (1.6, 2.4, 3.7, 5.4, 7.4, 9.3):
            n, v, e, f, p = rates(.65, s, m); a = [rates(.65, s, m, d, q)[3] for d in (.7, 1.) for q in (.3, .5, 1.15)]
            print(f"mud {m:.0%} strength {s}: {n:.0f} hits/km, {v:.1f} m/s, energy rule {e:.1f}, fitted {f:.1f} (range {min(a):.1f}-{max(a):.1f}) %/km")
