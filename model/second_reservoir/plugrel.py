from second import *
class PlugTwo(Two):
    """Lees Ferry gap starts 100 m wide in loose fill and is worn by model/outlet.py's own 'plug' law, up to the measured gap."""
    bu=100.; days2x=None; days10x=None; topen=None
    def feed(s):
        if s.rel!='plug': return super().feed()
        s.rel='free'; f=super().feed(); s.rel=s.bu; h=super().feed(); s.rel='plug'; return min(f,h)
    def move(s,dt):
        if s.rel!='plug': return super().move(dt)
        n=min(max(int(np.ceil(dt/(.02*DAY))),1),2000) if s.op and s.bu<2e4 else max(int(dt/(.05*DAY)),1); d=dt/n; tot=0.
        for _ in range(n):
            q=min(s.feed(),.05*s.vu/d); s.vu-=q*d; tot+=q*d
            if not s.done_split: s.v+=q*d
            if q>1 and s.bu<2e4:
                H=(q/1.7/s.bu)**(2/3); h=2/3*H; U2=9.81*h; db=min(float(w_.sand(q/s.bu,s.n**2*U2/h**(4/3),s.p["d"])),.25)*q/(2*(s.Lu-1130.)**2*.65); s.bu=min(s.bu+min(db*d,s.bu),2e4)
        return tot/dt
import model.water_ledger as w_, second
second.Two=PlugTwo
