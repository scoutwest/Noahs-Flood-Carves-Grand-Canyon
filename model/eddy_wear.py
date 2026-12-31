"""Do eddies wear down RESTING limestone boulders fast enough to matter? Hand estimate, not part of the model run. Results: notes/Pothole test - rules and results.md. Run: python -m model.eddy_wear
Rest time per km = 1000 m / (boulder load / (a layer two boulders deep, 65 percent solid)). While it rests, every face is worn by suspended sand and by passing 5 cm stones (30 percent of the boulder load), with model/grind.py's laws.
Limestone tensile strength 5 MPa and dissolution of 1 mm a year are ASSUMED, not looked up. kv: laboratory constant 1e6, and 1.4e7 as fitted to granite in the Pfaffensprung tunnel."""
import numpy as np, model.water_ledger as w, model.grind as gr
G = 9.81
print("flow m2/s, slope, boulder m | rest h per km | percent of mass per km, lab constant | tunnel constant")
for q in (200., 400., 700.):
    for S in (.0013, .005):
        for D in (.3, .65):
            qb = float(w.boulders(q, S, D)); d = .05; H = float(w.depth(q, S, d)); us = (G*H*S)**.5; ws = (4*1.65*G*d/3)**.5; T = H*S/(1.65*d)/float(w.tcrit(S))-1; o = []
            if qb <= 0: print(q, S, D, "| does not move"); continue
            h = 1000/(qb/(2*D*.65))/3600
            for kv in (1e6, 1.4e7): e = float(gr.sand_wear(float(w.sand(q, S, 3e-4)), q, S, kv, 5., Y=50e9))+float(gr.bed_wear(2650*.3*qb, T, min(us, .9*ws), ws, kv, 5., Y=50e9)); o.append(600*e*h*3600/D)
            print(f"{q:.0f} {S} {D} | {h:.1f} | {o[0]:.2f} | {o[1]:.3f}")
print("dissolution, 1 mm a year, 10 h per km, 0.3 m boulder:", round(600*1e-3*10/8766/.3, 4), "percent per km")
# Added 2026-12-30: the table above has NO eddy in it, only the river's average flow. Here an eddy doubles the local speed (4 times the drag on the bed); same sand, same rest time.
# Generous: a boulder that feels four times the drag would normally move on instead of resting. Passing stones are left out: at that drag they are carried in suspension, outside bed_wear's law.
print("with an eddy, sand only: flow, slope, boulder m | percent of mass per km, lab constant | tunnel constant")
for q in (200., 400., 700.):
    for S in (.0013, .005):
        for D in (.3, .65):
            qb = float(w.boulders(q, S, D)); h = 1000/(qb/(2*D*.65))/3600; c = float(w.sand(q, S, 3e-4))
            print(f"{q:.0f} {S} {D} | " + " | ".join(f"{600*float(gr.sand_wear(c, q, S*4**(1/.7), kv, 5., Y=50e9))*h*3600/D:.3f}" for kv in (1e6, 1.4e7)))      # depth goes as slope^-0.3, so this slope gives 4 times the drag
