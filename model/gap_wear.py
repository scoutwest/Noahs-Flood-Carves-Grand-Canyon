"""Has Telegraph Flat (lowest gap in the reservoir rim) worn down since the Flood? Section 8.17."""
import json
import numpy as np, rasterio
from rasterio.windows import from_bounds
from . import catchment as c

LAT, LON, LEVEL, CREDIT, YEARS = 37.08, -112.18, 2700., 437., 4370.
TREE_RING_YEARS = 1000.  # pit house near Kanab, about 33 km west, tree ring AD 1022
RATES = {"Chinle reservoirs, whole basins": .95, "Badland average": 3.5, "Fastest badland pit": 8.5, "Credit in 8.16": 100.}  # mm/yr


def main():
    z, a, P = c.region(("colorado",), c.load())
    far = np.hypot(P[:, 2] - LAT, (P[:, 3] - LON) * .79) > .35
    here, other = P[~far, 0].min(), P[far, 0].min()
    r = rasterio.open("data/dem/dem_12as_upper_basin.tif")
    w = from_bounds(-112.7, 36.9, -111.8, 37.75, r.transform)
    Z, T = r.read(1, window=w), r.window_transform(w)
    i, j = np.indices(Z.shape)
    d = np.hypot((T.f + T.e * (i + .5) - LAT) * 111.2, (T.c + T.a * (j + .5) - LON) * 88.7)
    o = dict(gap_m=float(here), next_gap_m=float(other), next_plug_m=LEVEL - float(other),
             plug_plus_rock_m=LEVEL - float(here), highest_within_10km_m=float(Z[d < 10].max()),
             nearest_ground_at_old_height_km=float(d[Z >= here + CREDIT].min()),
             need_mm_yr={"rock only": CREDIT / YEARS * 1e3, "plug and rock": (LEVEL - here) / YEARS * 1e3,
                         "plug and rock, before the pit house": (LEVEL - here) / (YEARS - TREE_RING_YEARS) * 1e3},
             worn_m={k: v * YEARS / 1e3 for k, v in RATES.items()})
    json.dump(o, open("data/dem/gap_wear.json", "w"), indent=1)
    print(json.dumps(o, indent=1))


if __name__ == "__main__":
    main()
