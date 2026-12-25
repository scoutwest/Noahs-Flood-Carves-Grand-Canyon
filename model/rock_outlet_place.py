"""For the best gaps: mapped rock on each wall (Macrostrat, mostly USGS and state maps), which river takes the water, water stored, and plugs needed elsewhere.   python -m model.rock_outlet_place"""
import json, time, urllib.request, numpy as np
from concurrent.futures import ThreadPoolExecutor
import model.catchment as ct
from model.log_plugs import basin
from model.rock_outlet_show import rows
from model.rock_outlet_list import load, plugs
def unit(p):
    for k in range(6):          # the most detailed map there is; statewide maps where nothing better is mapped
        u = f"https://macrostrat.org/api/v2/geologic_units/map?lat={p[0]:.5f}&lng={p[1]:.5f}"+("&scale=large" if k < 1 else "&scale=medium" if k < 2 else "")
        try:
            with urllib.request.urlopen(u, timeout=20) as r: d = json.load(r)["success"]["data"]
            if d: return [(x["name"][:60], (x["lith"] or "")[:60], x["source_id"]) for x in d][:2]
        except Exception as e: time.sleep(1+k)
    return [("none mapped or no answer", "", 0)]
def points(e):
    """Floor middle, then on each side the wall at the water line, 0.3 and 0.8 km behind it."""
    a, b = map(np.array, e); v = b-a; m = np.array([1, np.cos(np.radians(a[0]))])*111.2; ln = np.hypot(*(v*m)); u = v/ln; return [tuple((a+b)/2)]+[tuple(a-u*d) for d in (0, .3, .8)]+[tuple(b+u*d) for d in (0, .3, .8)]
if __name__ == "__main__":
    R = [r for r in rows() if r["depth"] >= 60]; K = {"Kaibab, south wall": [(36.00, -111.99), (35.96, -111.955), (35.93, -112.03), (36.04, -111.84)], "Kaibab, north wall": [(36.18, -112.02), (36.21, -112.06), (36.27, -112.10)], "Telegraph Flat": [(37.067, -112.155), (37.03, -112.16), (37.12, -112.16)]}
    J = [points(r["ends"]) for r in R]+list(K.values())
    with ThreadPoolExecutor(4) as e: U = list(e.map(unit, [p for j in J for p in j]))
    Z, lab, lat, lon, px = ct.load(); names = list(ct.SEEDS); z, a, _, _ = basin(); g = np.arange(1500., 4000., 5.); V = ct.store(z, a, g)/1e9; rim = load("close10"); out = []; i = 0
    for r, j in zip(R, J):
        r["rock"] = U[i:i+len(j)]; i += len(j); y, x = abs(lat-r["at"][0]).argmin(), abs(lon-r["at"][1]).argmin(); w = lab[y-6:y+7, x-6:x+7]; r["water_goes"] = sorted({names[k-1] if k else "off map or closed" for k in np.unique(w)}-{"colorado"}); r["km3_above_floor"] = round(float(np.diff(np.interp([r["floor"], r["level"]], g, V))[0])); r["plugs"] = plugs(rim, r["level"]); out.append(r)
    geo = {}
    for (n, j) in K.items(): geo[n] = U[i:i+len(j)]; i += len(j)
    json.dump(dict(gaps=out, other_rock=geo), open("data/dem/rock_outlet.json", "w"), indent=1)
    for r in out: print({k: v for k, v in r.items() if k not in ("section", "ends", "coarse", "bodies", "rock")}); [print("    ", t, q) for t, q in zip(("floor", "A", "A+.3", "A+.8", "B", "B+.3", "B+.8"), r["rock"])]
    for n, q in geo.items(): print(n, q)
