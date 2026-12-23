"""Gate G1 support: find the spill level (sill) between the Bidahochi/LCR basin and the
Grand Canyon corridor using the modern 3DEP DEM with the incised canyons masked out.

Method (transparent, reproducible):
 1. Canyon mask = cells lying more than DELTA m below a morphological closing (window
    half-width R km) of the DEM. Closing fills valleys narrower than ~2R, so Marble
    Canyon, the LCR gorge and the inner Grand Canyon are masked; wide basins are not.
 2. For a water level L, the lake = cells with z <= L, not canyon-masked, connected (8-way)
    to the SOURCE cell in the basin.
 3. Spill level L* = lowest L at which the lake touches (is 8-adjacent to) the TARGET set
    = canyon-masked cells of the Grand Canyon downstream (west) of the Colorado/LCR
    confluence. Found by bisection. The sill is the connecting cell(s) at L*.
Limits: only routes inside the DEM window are seen, so L* is an upper bound on the true sill.
"""
import sys, json
import numpy as np, rasterio
from scipy import ndimage as ndi

r = rasterio.open("data/dem/dem_1as_east_kaibab.tif")
z = r.read(1).astype("float64")
H, W = z.shape
lon = r.bounds.left + (np.arange(W) + 0.5) * r.res[0]
lat = r.bounds.top - (np.arange(H) + 0.5) * r.res[1]
LON, LAT = np.meshgrid(lon, lat)
M_LAT, M_LON = 111320.0, 111320.0 * np.cos(np.radians(36.2))

def rc(la, lo):
    return int((r.bounds.top - la) / r.res[1]), int((lo - r.bounds.left) / r.res[0])

def closing(zz, R_km):
    ry = int(round(R_km * 1000 / (r.res[1] * M_LAT)));  rx = int(round(R_km * 1000 / (r.res[0] * M_LON)))
    d = ndi.maximum_filter(zz, size=(2 * ry + 1, 2 * rx + 1), mode="nearest")
    return ndi.minimum_filter(d, size=(2 * ry + 1, 2 * rx + 1), mode="nearest")

SRC = (35.8783, -111.4126)          # LCR basin floor near Cameron
STRUCT = np.ones((3, 3), bool)

def run(R_km, delta, verbose=False):
    cl = closing(z, R_km)
    canyon = (cl - z) > delta
    # fill single-pixel holes/edges so masks are contiguous
    canyon = ndi.binary_closing(canyon, iterations=1)
    target = canyon & (LON < -111.83) & (LAT < 36.19) & (LAT > 35.95)
    si, sj = rc(*SRC)
    if canyon[si, sj]:
        return None
    def connected(L):
        flooded = (z <= L) & ~canyon
        lab, _ = ndi.label(flooded, structure=STRUCT)
        k = lab[si, sj]
        if k == 0: return False, None, None
        lake = lab == k
        touch = ndi.binary_dilation(lake, structure=STRUCT) & target
        return bool(touch.any()), lake, touch
    lo, hi = float(z[si, sj]), 2800.0
    if not connected(hi)[0]:
        return dict(R=R_km, delta=delta, Lstar=None)
    while hi - lo > 0.25:
        mid = 0.5 * (lo + hi)
        if connected(mid)[0]: hi = mid
        else: lo = mid
    ok, lake, touch = connected(hi)
    # sill cells: lake cells at level within 1 m of L* that touch the target
    near_target = ndi.binary_dilation(target, structure=STRUCT)
    sill = lake & near_target
    # among lake cells adjacent to the target, the highest cell is the controlling sill
    idx = np.argwhere(sill)
    if len(idx):
        zz = z[sill]; k = np.argmax(zz); i, j = idx[k]
        loc = (float(LAT[i, j]), float(LON[i, j]), float(z[i, j]))
    else:
        loc = None
    return dict(R=R_km, delta=delta, Lstar=round(hi, 1), sill=loc,
                lake_km2=round(float(lake.sum()) * (r.res[1] * M_LAT) * (r.res[0] * M_LON) / 1e6),
                canyon_frac=round(float(canyon.mean()), 3))

if __name__ == "__main__":
    out = []
    for R in (2, 3, 5):
        for d in (80, 120, 200):
            res = run(R, d); print(res, flush=True); out.append(res)
    json.dump(out, open("data/dem/g1_saddle_sensitivity.json", "w"), indent=1)
