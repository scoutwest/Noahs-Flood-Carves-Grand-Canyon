"""Which rock layer is at which elevation along the canyon: samples USGS mapping through the Macrostrat map API
(CC-BY 4.0; mostly Billingsley's 30' x 60' quadrangles) on short lines across the river, each point tagged with DEM elevation.
Mapped ages are not used (P1). Output: data/dem/canyon_geology_points.json. Resumable; polite (4 at a time)."""
import json, os, time, urllib.request, numpy as np, rasterio
from concurrent.futures import ThreadPoolExecutor
OUT = "data/dem/canyon_geology_points.json"; STEP_MI, HALF_KM, N = 5, 9, 23
def query(p):
    u = f"https://macrostrat.org/api/v2/geologic_units/map?lat={p['lat']:.5f}&lng={p['lon']:.5f}&scale=large"
    for k in range(3):
        try:
            with urllib.request.urlopen(u, timeout=15) as r: d = json.load(r)["success"]["data"]
            return {**p, "units": [dict(name=x["name"], strat=x["strat_name"], lith=x["lith"], src=x["source_id"]) for x in d]}
        except Exception: time.sleep(1+k)
    return None
if __name__ == "__main__":
    d = np.load("data/dem/phase2_profile_modern.npz"); r = rasterio.open("data/dem/dem_6as_full_v2.tif"); Z = r.read(1)
    have = json.load(open(OUT)) if os.path.exists(OUT) else []; seen = {(p["mile"], p["off"]) for p in have}; todo = []
    for mi in np.arange(0, 224, STEP_MI):
        i = int(mi*2); a, b = max(i-6, 0), i+6; dy = (d["lat"][b]-d["lat"][a])*111.32; dx = (d["lon"][b]-d["lon"][a])*89.9; L = np.hypot(dx, dy)
        for off in np.sign(np.linspace(-1, 1, N))*HALF_KM*np.abs(np.linspace(-1, 1, N))**1.6:      # denser near the river
            la, lo = d["lat"][i]+off*dx/L/111.32, d["lon"][i]-off*dy/L/89.9
            if (float(mi), round(float(off), 2)) not in seen: todo.append(dict(mile=float(mi), off=round(float(off), 2), lat=float(la), lon=float(lo), z=round(float(Z[r.index(lo, la)]), 1)))
    t0 = time.time()
    with ThreadPoolExecutor(4) as ex:
        for k in range(0, len(todo), 40):
            if time.time()-t0 > 85: break
            have += [q for q in ex.map(query, todo[k:k+40]) if q]
    json.dump(have, open(OUT, "w")); print(len(have), "points;", len(todo)+len(seen)-len(have), "missing;", round(time.time()-t0), "s")
