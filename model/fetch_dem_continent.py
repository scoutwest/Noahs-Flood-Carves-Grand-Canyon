"""Western and central North America, about 1 km, from the public AWS Terrain Tiles (zoom 6; USGS 3DEP and other public data).  python -m model.fetch_dem_continent
Purpose: the upper-basin file stops at 105 W, so it cannot show the Great Plains side of a bigger catchment.  Output: data/dem/dem_z6_continent.tif (not committed)."""
import io, time, urllib.request, numpy as np, rasterio
from concurrent.futures import ThreadPoolExecutor
from rasterio.transform import from_origin
Z, X0, X1, Y0, Y1 = 6, 9, 18, 19, 28      # about 129 W-73 W... 21 N-57 N
R = 20037508.342789244; T = 2*R/2**Z
def get(t):
    x, y = t; u = f"https://s3.amazonaws.com/elevation-tiles-prod/geotiff/{Z}/{x}/{y}.tif"
    for k in range(5):
        try:
            with urllib.request.urlopen(u, timeout=60) as r: b = r.read()
            with rasterio.open(io.BytesIO(b)) as s: return x, y, s.read(1).astype("float32")
        except Exception as e: err = e; time.sleep(1+k)
    raise RuntimeError(f"{u}: {err}")
if __name__ == "__main__":
    M = np.zeros((512*(Y1-Y0+1), 512*(X1-X0+1)), "float32")
    with ThreadPoolExecutor(4) as e:
        for x, y, a in e.map(get, [(x, y) for x in range(X0, X1+1) for y in range(Y0, Y1+1)]): M[(y-Y0)*512:(y-Y0+1)*512, (x-X0)*512:(x-X0+1)*512] = a
    with rasterio.open("data/dem/dem_z6_continent.tif", "w", driver="GTiff", height=M.shape[0], width=M.shape[1], count=1, dtype="float32", crs="EPSG:3857", transform=from_origin(-R+X0*T, R-Y0*T, T/512, T/512), compress="deflate") as d: d.write(M, 1)
    print(M.shape, M.min(), M.max())
