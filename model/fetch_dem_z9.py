"""Upper Colorado and Little Colorado basin at about 120 m, raw, from the public AWS Terrain Tiles (zoom 9; USGS 3DEP).  python -m model.fetch_dem_z9
Purpose: find narrow gaps in the rim (model/rock_outlet.py).  Output: data/dem/dem_z9_basin.tif, whole metres (not committed)."""
import io, time, urllib.request, numpy as np, rasterio
from concurrent.futures import ThreadPoolExecutor
from rasterio.transform import from_origin
R = 20037508.342789244; OUT = "data/dem/dem_z9_basin.tif"
def num(lat, lon, z):
    n = 2**z; return (lon+180)/360*n, (1-np.arcsinh(np.tan(np.radians(lat)))/np.pi)/2*n
def get(t, z):
    u = f"https://s3.amazonaws.com/elevation-tiles-prod/geotiff/{z}/{t[0]}/{t[1]}.tif"
    for k in range(6):
        try:
            with urllib.request.urlopen(u, timeout=60) as r: b = r.read()
            with rasterio.open(io.BytesIO(b)) as s: return s.read(1).astype("float32")
        except Exception as e: err = e; time.sleep(1+k)
    raise RuntimeError(f"{u}: {err}")
def mosaic(W, S, E, N, z, workers=8):
    """Terrain covering the box: array, west edge, north edge, pixel (EPSG:3857 metres)."""
    x0, y0 = (int(v) for v in num(N, W, z)); x1, y1 = (int(v) for v in num(S, E, z)); T = 2*R/2**z; J = [(x, y) for x in range(x0, x1+1) for y in range(y0, y1+1)]; M = np.zeros((512*(y1-y0+1), 512*(x1-x0+1)), "float32")
    with ThreadPoolExecutor(workers) as e:
        for (x, y), a in zip(J, e.map(lambda t: get(t, z), J)): M[(y-y0)*512:(y-y0+1)*512, (x-x0)*512:(x-x0+1)*512] = a
    return M, -R+x0*T, R-y0*T, T/512
if __name__ == "__main__":
    M, w, n, px = mosaic(-114.6, 33.2, -105.0, 43.8, 9)
    with rasterio.open(OUT, "w", driver="GTiff", height=M.shape[0], width=M.shape[1], count=1, dtype="int16", crs="EPSG:3857", transform=from_origin(w, n, px, px), compress="deflate", tiled=True) as d: d.write(np.round(M).astype("int16"), 1)
    print(M.shape, M.min(), M.max(), px)
