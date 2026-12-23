"""Phase 0: lake stage-storage curve for the Bidahochi/Hopi Lake basin, from the measured DEM.

Uses the canyon-filled basin DEM already built for Gate G1 (model/g1_outlets.py: 3DEP 6 arc-second,
~360 m grid, lat 34.0-37.6 N / lon -113.5 to -107.5 W, canyons masked and filled by a closing surface
so the basin interior east of the arch, which was never incised, keeps its real modern elevation).
For each stage L, floods the region 8-connected to SOURCE and reports area and volume.
Tag: [M] for the DEM elevations, [D] for the derived area/volume curve.
"""
import json, numpy as np
from scipy import ndimage as ndi
import model.g1_outlets as o

CELL_KM2 = (o.dy * o.MLAT / 1000) * (o.dx * o.MLON / 1000)
STRUCT = np.ones((3, 3), bool)

def stage_curve(stages):
    rows = []
    for L in stages:
        lab, _ = ndi.label(o.Zf <= L, structure=STRUCT)
        k = lab[o.SRC]
        if k == 0:
            rows.append(dict(stage_m=L, area_km2=0.0, volume_km3=0.0)); continue
        lake = lab == k
        depth = np.clip(L - o.Zf[lake], 0, None)
        rows.append(dict(stage_m=round(float(L), 1), area_km2=round(float(lake.sum()) * CELL_KM2, 1),
                          volume_km3=round(float(depth.sum()) * CELL_KM2 / 1000, 2)))
    return rows

if __name__ == "__main__":
    stages = list(np.arange(1700, 2160, 10.0))
    rows = stage_curve(stages)
    for r in rows[::5]: print(r)
    json.dump(dict(source="[M] USGS 3DEP 6 arc-second DEM, canyon-filled (g1_outlets.py); [D] derived area/volume",
                   seed_lat=35.8783, seed_lon=-111.4126, curve=rows),
              open("data/dem/lake_stage_storage.json", "w"), indent=1)
    print("saved data/dem/lake_stage_storage.json,", len(rows), "stages")
