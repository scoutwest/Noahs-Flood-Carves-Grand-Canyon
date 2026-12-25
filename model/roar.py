"""How loud, how far heard, and does the spray make rain?  (main document, Section 8.20)   instant: python -m model.roar

Scaled from Niagara's Horseshoe Falls, same drop, same share of power turned to sound (ASSUMED). An order-of-magnitude sum, not a noise model.
  flow   the 4-year overview run (model/plugged.py story), before the crest is cut: reservoir + rain + 20 lakes, averaged
  close  a long line of falling water: loudness follows flow per metre of width
  far    a point source over open ground, less loss in the air; wind, hills and canyon walls are left out
Horseshoe: 2,000 m3/s, 670 m wide, 90-95 dB at about 100 m (flow, width and distance from memory). Air loss 0.3-1 dB per km for low rumble, and a quiet background of 35 dB: assumed."""
import json, numpy as np
from scipy.optimize import brentq
YR = 3.156e7; Q = 117544e9/(3.6*YR)+366e9*10/YR+20*2221e9/(4*YR); W = 3*np.sqrt(Q); H = 54.; NQ, NW = 2000., 670.
o = dict(flow_Mm3s=round(Q/1e6, 2), width_m=round(W), fall_power_GW=round(9810*Q*H/1e9), close_dB=[round(d+10*np.log10((Q/W)/(NQ/NW))) for d in (90, 95)], heard_km={})
for d in (90, 95):
    P = 10**(d/10-12)*np.pi*100*NW*Q/NQ                       # sound power, W
    lev = lambda r, a: 10*np.log10(P/(2*np.pi*(r*1e3)**2)/1e-12)-a*r
    for a in (.3, 1.): o["heard_km"][f"{d} dB at Niagara, air loss {a} dB/km"] = round(brentq(lambda r: lev(r, a)-35, 1, 1000))
o["most_the_fall_could_evaporate_share_of_flow"] = float(f"{9.81*H/2.45e6:.1g}")
days = 3.9*365.25; o["rock_km3_per_day"] = round(3372/days, 2); o["retreat_ft_per_day"] = round(290*5280/days)
print(json.dumps(o, indent=1)); json.dump(o, open("data/dem/roar.json", "w"), indent=1)
