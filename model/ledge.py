"""If the basement stalls, does the whole canyon stall?  The wall above the basement and the basement ledge are cut separately.  (main document, Section 8.8)  about 6 min, 6 processes: python -m model.ledge   ("extra" instead adds the longest stalled stretch and the least water, ~1.5 min)

model/basement.py slowed the WHOLE wall wherever basement is at river level. The basement is only the bottom eighth of that wall. Here, in the reaches named as slow:
  wall     the main fall cuts only the rock above the basement, at the full law, and lands on the ledge (all other physics as in model/limestone.py).
  ledge    left standing at the basement's top (USGS map points, model/canyon_layers.py). It holds up the bed upstream at the river's own grade: the main fall cannot cut below that line, so
           flat-lying rock under it is left as well, and its drop is smaller.
  its fall each ledge ends downstream in a step. That step moves upstream at 'pace' x the law, starting when the main fall has passed; once through its ledge it goes on at the full law through the
           held-up flat rock behind it, as far as the next ledge (or Lees Ferry). Every step shares the flow's sand and boulder capacity with everything else being cut.
           The ledge does NOT wear down along its top: at Ricobayo, floods larger than these did no significant work in the spillway until there was a waterfall (Anton et al. 2015, p. 9).
  burden   a step carries the boulders shed UPSTREAM of it only. Until 2026-12-30 it was also charged for steps downstream, which froze the upper gorge's ledge while the lower one was cut
           (notes/Pothole test - rules and results.md).
  flow     once the main fall passes the lake, only 'share' of the flow runs in Marble Canyon. Below the Little Colorado the whole flow still runs, over the ledges and the limestone. Until 2027-01-01
           the code cut it to 'share' there too, which made the ledge results too harsh.
  rubble   just below the main fall the boulders need a steeper slope than the river's, so they pile up. Where that pile (one_drop.ramp's own law, model/grind.py) stands higher than the ledge,
           the ledge's step is buried and waits (bury=False: ignore this, as in the first version).
           It changes no result: at those times the main fall's boulders already use up the river's whole carrying capacity, so front() has stopped the step anyway.
  grind    test: passing rubble and sand wear the ledge's top as well (model/grind.py)
  down     test only: the ledge's whole top wears down as well, at Ricobayo's deepening after the stall, about 45 m (100 m in all, less 35 m before the stall and about 20 m in January 1939) in
           630 flood days = 0.07 m/day as measured, or 0.004 of the law. There it happened under a waterfall, so spreading it along 34-40 miles of ledge is NOT supported by that case.
           With 'down', a step crosses rock already worn to the river's level at the full law (2026-12-30; before, it still crept through it).
  pace     a number, or a function of (step's place, main fall's place, time, ledge height) (model/holes_mud.py)
  grade    1 = the held-up bed rises upstream at the river's average grade (needed to carry the sand); 0 = a flat pool, the kindest case.
  stop     a step moves only while 9.81 q is over its rock's threshold: 930 kW/m2 as everywhere else in the model, or another value for the ledge (Pcb).
Paces for the ledge, from Ricobayo after its waterfall stalled, as shares of the law:
  0.004        lip retreat only (about 40 m in about 630 flood days)
  0.04 - 0.08  all rock removed, down and sideways included: (302,561 + 687,857 m3)/630 days against 369,300 m3/166 days in the first season, times that season's 0.06-0.11
  0.06 / 0.11  the first season itself
Qf(t, time the crest was cut or None): any other flow history, m3/s, with dtm the longest time step in days (model/plugged.py).
'counter' leaves out the holding-up and never cuts the ledge: the reviewer's counter-test."""
import functools, json, sys, numpy as np
import model.coupled_notch as c, model.water_ledger as w, model.phase2_headcut as h, model.limestone as L, model.grind as gr
from model.basement import KNOWN, rest
G, YR, DAY, MI, TAN = c.G, c.YR, c.DAY, c.MI, c.TAN
FLOOD_DAYS = 630.; REMOVAL = ((302561+687857)/FLOOD_DAYS)/(369300/166)      # share of the first season's daily rock removal that went on after the stall
def load():
    global TOP
    from model.canyon_layers import layers
    L.load(); st, B, _, _ = layers(); mb = (c.R["x"]-c.R["x"][c.NM-1])/MI; k = np.abs(mb[:, None]-st[None]).argmin(1); t = B[k, 8]; bad = (t < -5e3) | (t > 5e3)
    for a, b in L.BASEMENT:                                    # stations just outside the outcrop read as 'none': use the nearest station inside
        q = np.where((mb >= a) & (mb <= b))[0]; g = q[~bad[q]]; t[q] = t[g[np.abs(q[:, None]-g[None]).argmin(1)]]
    TOP = np.where(np.any([(mb >= a) & (mb <= b) for a, b in L.BASEMENT], axis=0), np.maximum(t, c.R["bed"]), c.R["bed"])
@functools.lru_cache(maxsize=8)
def table(kind, *a): return kind(*a)          # same inputs, same table
def run(slow=(), pace=1., mode="full", Pcb=None, down=None, grade=1., grind=None, bury=True, keep=False, track=None, **k):
    """slow: list of (from mile, to mile) where the basement is left as a ledge."""
    p = {**L.BASE, "land": "today", "VF": 6e14, **k}; R = c.R; x, rim, bed = R["x"], R["rim"], R["bed"]; n = len(x); Lc = x[-1]; DX = c.DX; mb = (x-x[c.NM-1])/MI; ni = np.arange(n); z = c.surface({**c.BASE, "land": p["land"]}); D = L.D; cap = [table(c.Cap, p["alpha"], p["D"], float(s), p["split"]) for s in (R["Sm"], R["Sb"])]; Pcb = Pcb or p["Pc"]
    own = np.zeros(n, bool)
    for a, b in slow: own |= (mb >= a) & (mb <= b)
    grade = grade*np.where(ni < c.NM, R["Sm"], R["Sb"])
    lev = np.where(own, TOP, bed); own &= lev > bed+1; held = lev.copy()      # lev: rock standing now. held: what the main fall left, never cleared, so a step's height is not blended with rock it has already cut
    edge = np.flatnonzero(np.diff(np.r_[0, own.astype(int), 0])); ends = [(int(a), int(b)-1) for a, b in zip(edge[::2], edge[1::2])]; ends.sort(key=lambda e: -e[1])       # (upstream node, downstream node) of each ledge
    steps = [dict(X=min(e[1]*DX+DX, Lc), end=(ends[i+1][1]*DX+DX if i+1 < len(ends) else 0.), live=False, t=None) for i, e in enumerate(ends)]
    area = lambda i, l: float(np.interp(l, c.LEV, R["A"][i])); y = L.start(p["shape"], p["top"], p["end"]); y0 = y.copy(); ny = len(y); F = np.zeros(ny); dec = np.exp(-p["alpha"]*DX/1000); Sg = np.logspace(-6, 0, 240); X = Lc; t = rock = 0.; C, ZL = [0.], [y[0]]; lake = lees = ledge_t = crest_t = tele_t = None; up_ = np.maximum.accumulate(z); ic = x[np.argmax(z > 2200)]; it = x[np.argmax(up_ > 1759)]; why = "time"; Fc = 0.; seen = n; left3 = None; worn = np.zeros(n); tools = np.zeros(n); lead = []; buried = [0., 0.]; ground = 0.; below = True; O = p.get("outlet"); z = O.z0.copy() if O else z; Fr = 0.          # O: outlet, pool and route above the main fall worked out together (model/outlet.py)
    while True:
        Q = O.flow(z, X) if O else p["Qf"](t, crest_t)*(p["share"] if lake else 1) if p.get("Qf") else p["Qin"]+p["VF"]/p["tau"]*np.exp(-t/p["tau"])*(p["share"] if lake else 1); W = min(p["a"]*np.sqrt(Q), p["Wmax"]); q = Q/W; hc = (q*q/G)**(1/3); on = 9.81*q >= p["Pc"]; onb = 9.81*q >= Pcb; Rp = min(p["M"]*h.K*max(9810*hc-h.b.TAU_C, 0), p["Rcap"]/DAY); lim = float(w.sand(q, R["Sb"], p["d"]))/p["sandy"]*Q
        Wm, qm, Rm, onm, limm = W, q, Rp, on, lim          # the flow at the main fall. From here on W, q, Rp, on, lim are the flow below the Little Colorado: the same until the lake is reached, the whole flow after it
        if lake:
            side = O.side(p["share"]) if O else (Q if p.get("Qf") else Q-p["Qin"])*(1/p["share"]-1); Qa = Q+side; W = min(p["a"]*np.sqrt(Qa), p["Wmax"]); q = Qa/W; hc = (q*q/G)**(1/3); on = 9.81*q >= p["Pc"]; onb = 9.81*q >= Pcb; Rp = min(p["M"]*h.K*max(9810*hc-h.b.TAU_C, 0), p["Rcap"]/DAY); lim = float(w.sand(q, R["Sb"], p["d"]))/p["sandy"]*Qa
        if not on and p.get("wait"):                               # the flow comes in pulses (model/flood_only.py): nothing is cut between them, so step on to the next
            t += p.get("dtm", 10.)*DAY
            if track is not None: track.append((t/YR, X/MI, q, 0., []))
            if t > p["tmax"]*YR: break
            continue
        # --- below the cliffs: unchanged from model/limestone.py (small falls everywhere)
        if below and (not on or p["falls"] == "none" or not (y > D["bed"]+.01).any()): below = False; E = np.zeros(ny); rd = 0.       # nothing left to cut there, now or later: skip the sum
        if below:
            S = np.zeros(ny); S[:-1] = np.maximum((y[:-1]-y[1:])/DX, 0); qc = np.maximum.accumulate(w.boulders(q, Sg, p["D"]))*W; cy = lambda s: np.interp(s, Sg, qc); B = W+2*(y0-y)/TAN; Fin = np.r_[Fc*p["burden"], F[:-1]]*dec; mk = p["Dcoarse"]*B*DX; lo, hi = np.zeros(ny), np.ones(ny)
            for _ in range(9): m = (lo+hi)/2; g = cy((1-m)*S) > Fin+m*S*Rp*mk; lo = np.where(g, m, lo); hi = np.where(g, hi, m)
            E = np.where((S > 0) & (y > D["bed"]+.01) & on & (p["falls"] != "none"), lo*S*Rp, 0); rd = float((E*B).sum()*DX)
            if rd > lim: E *= lim/rd; rd = lim
            F = np.minimum(Fin+E*mk, cy(S))
        sand = max(lim-rd, 0); Fc = 0.
        def front(X, top, low, extra, v, bcap, sand):
            """Speed of one step standing at X: rock from level 'low' to 'top', against its own drop, the shared sand capacity and the boulders already in the river."""
            i = min(int(X/DX), n-2); u = X/DX-i; A = max((1-u)*(area(i, top[0])-area(i, low[0]))+u*(area(i+1, top[1])-area(i+1, low[1])), 1.); q_, W_ = (qm, Wm) if X <= x[c.NM-1] else (q, W); HH = max((1-u)*(top[0]-low[0])+u*(top[1]-low[1])-extra-p["face"], 60.); cp = cap[0 if X < x[c.NM-1] else 1]; lo, hi = 0., 1.
            for _ in range(12):
                m = (lo+hi)/2; Hc = max(HH*(1-m), 1.); g = min(max(cp(q_, Hc)*min(Hc/60, 1)*W_-bcap, 0)/p["coarse"], sand)/A; lo, hi = (m, hi) if g > m*v else (lo, m)
            return lo*v, A
        if O: rr, Fr = O.route(z, X, Q, Wm, qm, Rm, onm, min(sand, limm)); sand = max(sand-rr, 0)
        # --- main fall: cuts down to the line the ledges downstream hold up, or to today's bed
        r = 0.
        if X > 0:
            felt = float(np.interp(C[-1]-(Lc-X), C, ZL)); i = min(int(X/DX), n-2); hold = bed.copy()
            if mode == "full": 
                dist = np.cumsum(np.r_[0, grade[:-1]*DX]); up = np.where(lev > bed+1, lev+dist, -1e9); hold = np.maximum(bed, np.maximum.accumulate(up[::-1])[::-1]-dist)          # each point is at least as high as the river's grade up from any ledge still standing below it
            hold = np.maximum(hold, np.where(own, lev, bed)); hold = np.minimum(hold, z)
            r, A = front(X, (z[i], z[i+1]), (hold[i], hold[i+1]), max(felt-D["bed"][0], 0), Rm if onm else 0., Fr, min(sand, limm)); sand = max(sand-r*A, 0); Fc += (r*A*p["coarse"]+Fr)*np.exp(-p["alpha"]*(Lc-X)/1000); rock_r = r*A; qb0 = rock_r*p["coarse"]/W
        else: rock_r = qb0 = 0.
        src = [(X, rock_r)]
        # --- the steps at the ledges
        dt = min(p["cfl"]*DX/max(Rp, 1e-9), p.get("dtm", 10.)*DAY); mv = []
        if O: dt = min(dt, O.dtmax(p["cfl"]))
        for s in steps if mode == "full" else []:
            if not s["live"] and X < s["X"]-DX: s["live"] = True
            v = 0.
            stop = max(s["end"], X+DX if X > 0 else 0.)
            if s["live"] and s["X"] > stop:
                Rs, ons = (Rm, onm) if s["X"] <= x[c.NM-1] else (Rp, on); i = min(int(max(s["X"]-1., 0)/DX), n-2); inside = bool(own[i] or own[i+1]) if not down else bool(own[i] and lev[i] > bed[i]+1 or own[i+1] and lev[i+1] > bed[i+1]+1); vv = (Rp*(pace(s["X"], X, t, float(held[i]-bed[i])) if callable(pace) else pace) if onb else 0.) if inside else (Rs if ons else 0.)
                if max(held[i]-bed[i], held[i+1]-bed[i+1]) < 1: v, A = vv, 0.
                else: v, A = front(s["X"], (held[i], held[i+1]), (bed[i], bed[i+1]), 0., vv, (rock_r*p["coarse"]+Fr)*np.exp(-p["alpha"]*max(s["X"]-X, 0)/1000)+sum(u.get("b", 0.)*np.exp(-p["alpha"]*(s["X"]-u["X"])/1000) for u in steps if u["X"] < s["X"]), sand); sand = max(sand-v*A, 0); Fc += v*A*p["coarse"]*np.exp(-p["alpha"]*(Lc-s["X"])/1000)
                if inside and bury and qb0 > 0:                     # rubble from the main fall stands higher than the ledge here: no step, no fall
                    dep = gr.rubble_depth((s["X"]-X)/1000, qb0, q, R["Sb"], p["alpha"], p["D"]); buried[1] += dt; tall = max(held[i]-bed[i], held[i+1]-bed[i+1])
                    if dep >= tall: v = 0.; buried[0] += dt
                src.append((s["X"], v*A))
            s["b"] = v*A*p["coarse"] if v > 0 else 0.          # boulders this step sheds; those of steps upstream are taken from the time step before
            mv.append((s, v, stop))
        if r > 0: dt_ = min(dt, max(X, 1.)/r)
        else: dt_ = dt
        if O: z = O.advance(z, dt_)
        y = np.maximum(y-E*dt_, D["bed"]); Xn = max(X-r*dt_, 0.); t += dt_; rock += rock_r*dt_; C.append(C[-1]+(Rp if on else 0.)*dt_); ZL.append(y[0])
        if X > 0:
            a, b = int(np.ceil(Xn/DX)), seen
            if a < b: lev[a:b] = held[a:b] = hold[a:b]; seen = a
        X = Xn
        if grind:                                                  # rubble and sand wear the ledge's top behind the main fall
            k = np.flatnonzero(own & (x > X) & (lev > bed)); 
            if len(k):
                e, Fe, m_ = gr.wear(x[k], X, src, q, W, R["Sb"], grind, p["alpha"], p["D"], p["coarse"], p["sandy"]); dz = np.minimum(e*dt_, lev[k]-bed[k]); ground += sum(area(i, lev[i])-area(i, lev[i]-z_) for i, z_ in zip(k, dz))*DX; worn[k] += e*dt_; tools[k] += m_*dt_/1e9; lev[k] -= dz; held[k] = lev[k]
        if down:                                                   # the whole top of the ledge wears down behind the main fall, at down[0] m/day or down[1] x the law
            k = own & (x > X) & (lev > bed); dz = np.where(k & onb, np.minimum((down[0]/DAY+down[1]*Rp)*dt_, lev-bed), 0); vol = sum(area(i, lev[i])-area(i, lev[i]-dz[i]) for i in np.flatnonzero(dz > 0))*DX; f_ = min(1., sand*dt_/vol) if vol > 0 else 1.; lev -= dz*f_
            for s, e in zip(steps, ends):
                if s["live"] and s["X"] > e[0]*DX and X < e[0]*DX and (lev[e[0]:e[1]+1]-bed[e[0]:e[1]+1]).max() < 1: s["X"] = max(e[0]*DX, s["end"])
            mv = [(s, v if s["X"] >= stop else 0., stop) for s, v, stop in mv]
        for s, v, stop in mv:
            new = max(s["X"]-v*dt_, stop) if s["X"] > stop else s["X"]; j = np.arange(int(np.ceil(new/DX)), min(int(np.ceil(s["X"]/DX))+1, n)); lev[j[(x[j] >= new)]] = bed[j[(x[j] >= new)]]; s["X"] = new
            if s["t"] is None and s["live"] and s["X"] <= s["end"]+1: s["t"] = t
        if track is not None: track.append((t/YR, X/MI, q, Rp*DAY, [(s["X"]/MI, v*DAY) for s, v, _ in mv]))
        if crest_t is None and X <= ic: crest_t = t                # through the 2,293 m high ground; tele_t: no land left on the route above the lowest other way out (1,759 m on the rim map)
        if tele_t is None and X <= it: tele_t = t
        if lake is None and X <= x[c.NM-1]: 
            lake = t
            if O: O.split(p["share"])
        if lees is None and X <= 0: lees = t; left3 = p["VF"]*np.exp(-t/p["tau"])/1e9
        done = mode == "counter" or all(s["t"] is not None for s in steps)
        if X <= 0 and done: ledge_t = t; why = "finished"; break
        if not on: why = "wall stalled" if X > 0 else "ledge left"; break
        if not onb and X <= 0 and all(own[i] or own[i+1] for i in [min(int(max(s["X"]-1., 0)/DX), n-2) for s in steps if s["t"] is None]): why = "ledge left"; break
        if t > p["tmax"]*YR: break
    f = lambda v: round(float(v/YR), 1) if v is not None else None; km3 = sum(area(i, lev[i])-area(i, bed[i]) for i in range(n) if x[i] >= X)*DX/1e9
    o = dict(ends=why, wall_at_lake_yr=f(lake), wall_at_lees_yr=f(lees), all_cut_yr=f(ledge_t), wall_miles=round(float((Lc-X)/MI)), wall_rock_km3=round(rock/1e9), water_left_when_wall_done_km3=round(left3) if left3 else None, left_standing_km3=round(float(km3), 1),
        ledge_miles_left=round(float((own & (lev > bed+1)).sum()*DX/MI), 1), dam_at_little_colorado_m=round(float(lev[c.NM-1]-bed[c.NM-1])) if X <= x[c.NM-1] else None, dam_at_lees_ferry_m=round(float(lev[0]-bed[0])) if X <= 0 else None)
    for nm, v in (("crest", crest_t), ("below_1759", tele_t)): o[nm+"_yr"] = round(float(v/YR), 2) if v else None; o[nm+"_share_gone"] = round(float(1-np.exp(-v/p["tau"])), 3) if v else None
    o["buried_share"] = round(buried[0]/buried[1], 2) if buried[1] else None
    if grind: o["ground_off_km3"] = round(ground/1e9, 2)
    return (o, lev, worn, tools) if keep else o
def job(a): return a[0], run(**a[1])
def least_pace(a):
    """Lowest ledge pace with which everything is cut."""
    n, k = a; lo, hi = np.log(.001), 0.
    if run(pace=1., **k)["ends"] != "finished": return n, None
    for _ in range(9): m = (lo+hi)/2; lo, hi = (lo, m) if run(pace=float(np.exp(m)), **k)["ends"] == "finished" else (m, hi)
    return n, float(f"{np.exp(hi):.2g}")
def longest(a):
    """Longest single stretch of ledge at pace 0.004, running upstream from 'foot' (miles), with which everything is still cut."""
    n, foot, k = a; lo, hi = 0., 20.
    for _ in range(7): m = (lo+hi)/2; lo, hi = (m, hi) if run(slow=[(foot-m, foot)], pace=.004, **k)["ends"] == "finished" else (lo, m)
    return n, round(lo, 1)
def water(a):
    """Least water, km3, 10 percent steps, 5-year drain."""
    n, k = a; V = 2e14*1.1**np.arange(24); lo, hi = -1, 24
    while hi-lo > 1: m = (lo+hi)//2; lo, hi = (lo, m) if run(**{**k, "VF": V[m]})["ends"] == "finished" else (m, hi)
    return n, float(f"{V[hi]/1e9:.2g}") if hi < 24 else None
if __name__ == "__main__" and "extra" in sys.argv:
    from concurrent.futures import ProcessPoolExecutor
    B = [tuple(b) for b in L.BASEMENT]; un = rest(KNOWN)
    A = [(f"{n}, foot at mile {f}, {g_}", f, dict(VF=v, grade=gr)) for n, v in (("600,000", 6e14), ("1,000,000", 1e15)) for f in (180., 52.) for g_, gr in (("river grade", 1.), ("flat pool", 0.))]
    H = dict(alpha=.05, D=.3, coarse=.25, Dcoarse=.25); W = [("no ledge", {})]+[(f"{nm}, ledge at {q}", dict(slow=s, pace=q)) for nm, s in (("all 74 miles", B), ("60.5 unknown miles", un)) for q in (.004, .042, .078)]+[("helpful inputs, no ledge", H), ("helpful inputs, all 74 miles at 0.11", dict(H, slow=B, pace=.11)), ("helpful inputs, all 74 miles at 0.042", dict(H, slow=B, pace=.042))]
    with ProcessPoolExecutor(6, initializer=load) as e: x_ = e.map(longest, A); y_ = dict(e.map(water, W)); x_ = dict(x_)
    out = json.load(open("data/dem/ledge.json")); out["longest_stretch_at_0.004_miles"] = x_; out["least_water_km3"] = y_; json.dump(out, open("data/dem/ledge.json", "w"), indent=1); print(json.dumps([x_, y_], indent=0)); sys.exit()
if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor
    B = [tuple(b) for b in L.BASEMENT]; L_ = json.load(open("data/geology/basement_layering.json")); near = [l for l in L_ if l["km"] <= 1 and l["dip"] >= 10]; ag = []
    for q in range(18, 52): l = min(near, key=lambda l: (abs(l["mile"]-q-.5), l["km"])); ag += [(q, q+1)] if -75 <= l["along"] <= -20 else []
    ag += [(176.5, 180.)]; un = rest(KNOWN); V = dict((("600,000", 6e14), ("1,000,000", 1e15))); P = [.004, round(.06*REMOVAL, 3), round(.11*REMOVAL, 3), .06, .11, .23]      # .23: Ricobayo's single 10-day flood of January 1939 (model/grind.py)
    J = {}
    for n, v in V.items():
        J[f"{n}, no ledge"] = dict(VF=v); J[f"{n}, counter-test, all basement"] = dict(VF=v, slow=B, mode="counter")
        for nm, s in (("all 74 miles", B), ("60.5 unknown miles", un), ("layering upstream, 12.5 miles", ag), ("miles 176-178", [(176., 178.)]), ("miles 176-180", [(176., 180.)])):
            for a in P: J[f"{n}, {nm}, ledge at {a}"] = dict(VF=v, slow=s, pace=a)
        for a in (.06, .11, 1.):
            for pc in (1066., 4894.): J[f"{n}, all 74 miles, ledge at {a}, threshold {pc:.0f}"] = dict(VF=v, slow=B, pace=a, Pcb=pc)
        for a in (.06,): J[f"{n}, all 74 miles, ledge at {a}, half step"] = dict(VF=v, slow=B, pace=a, cfl=.25)
        for a in (.004, .06): J[f"{n}, all 74 miles, ledge at {a}, flat pool"] = dict(VF=v, slow=B, pace=a, grade=0.)
        for nm, d in (("0.07 m/day", (.07, 0.)), ("0.004 of the law", (0., .004))): J[f"{n}, all 74 miles, ledge at 0.004 and wearing down at {nm}"] = dict(VF=v, slow=B, pace=.004, down=d)
        for a in (.042, .078, .11): J[f"{n}, all 74 miles, ledge at {a}, burial ignored"] = dict(VF=v, slow=B, pace=a, bury=False); J[f"{n}, 60.5 unknown miles, ledge at {a}, burial ignored"] = dict(VF=v, slow=un, pace=a, bury=False)
        for g_ in ("middle", "most favourable"): J[f"{n}, all 74 miles, ledge at 0.06, grinding added, {g_}"] = dict(VF=v, slow=B, pace=.06, grind=gr.CASES[g_]); J[f"{n}, 60.5 unknown miles, ledge at 0.042, grinding added, {g_}"] = dict(VF=v, slow=un, pace=.042, grind=gr.CASES[g_])
        J[f"{n}, all 74 miles, ledge at 0.06, wall at 0.7"] = dict(VF=v, slow=B, pace=.06/.7, M=.7)
    M = {f"{n}, {nm}": dict(VF=v, slow=s) for n, v in V.items() for nm, s in (("all 74 miles", B), ("60.5 unknown miles", un), ("layering upstream, 12.5 miles", ag), ("miles 176-178", [(176., 178.)]), ("miles 176-180", [(176., 180.)]))}
    M |= {f"{n}, all 74 miles, flat pool": dict(VF=v, slow=B, grade=0.) for n, v in V.items()}
    with ProcessPoolExecutor(6, initializer=load) as e: a = e.map(least_pace, M.items()); r = dict(e.map(job, J.items())); a = dict(a)
    load(); x = c.R["x"]; mb = (x-x[c.NM-1])/MI; g = {}
    for u, v in B: q = (mb >= u) & (mb <= v); g[f"{u:.0f}-{v:.0f}"] = dict(ledge_m=round(float((TOP-c.R["bed"])[q].mean())), wall_m=round(float((c.R["rim"]-c.R["bed"])[q].mean())), highest_top_m=round(float(TOP[q].max())), ledge_km3=round(sum(float(np.interp(TOP[i], c.LEV, c.R["A"][i])) for i in np.flatnonzero(q))*c.DX/1e9, 1))
    out = dict(geometry=g, removal_after_stall_over_before=round(REMOVAL, 2), least_ledge_pace=a, runs=r); json.dump(out, open("data/dem/ledge.json", "w"), indent=1)
    print(json.dumps({k: v for k, v in out.items() if k != "runs"}, indent=0)); [print(k, "|", *list(v.values())[:12]) for k, v in r.items()]
