"""Whole upper Colorado River basin DEM (12 arc-second, ~370 m) from USGS 3DEP, fetched as parallel tiles.
Purpose (Outline Section 11S): the earlier basin DEM stopped at 37.6 N, inside the upper Colorado basin, so the
domain edge acted as a false outlet. This one reaches past the Continental Divide on every side."""
import io, os, time, urllib.request, numpy as np, rasterio
from concurrent.futures import ThreadPoolExecutor
from rasterio.transform import from_origin
W, S, E, N, PX = -115.0, 33.5, -105.0, 43.5 + 0.5, 300
D = 1.75
CACHE = "data/dem/_tiles"          # finished tiles are kept, so a dropped connection only costs the missing ones
OUT = "data/dem/dem_12as_upper_basin.tif"
URL = ("https://elevation.nationalmap.gov/arcgis/rest/services/3DEPElevation/ImageServer/exportImage"
       "?bbox={w},{s},{e},{n}&bboxSR=4326&imageSR=4326&size={nx},{ny}&format=tiff&pixelType=F32"
       "&interpolation=RSP_BilinearInterpolation&f=image")
nr, nc = round((N-S)*PX), round((E-W)*PX)
def fetch(t):
    w, s = t; e, n = min(w+D, E), min(s+D, N); nx, ny = round((e-w)*PX), round((n-s)*PX)
    f = f"{CACHE}/{w}_{s}.npy"
    if os.path.exists(f): return round((N-n)*PX), round((w-W)*PX), np.load(f)
    err = None
    for k in range(6):
        try:
            with urllib.request.urlopen(URL.format(w=w, s=s, e=e, n=n, nx=nx, ny=ny), timeout=50) as r: data = r.read()
            with rasterio.open(io.BytesIO(data)) as src: a = src.read(1)
            np.save(f, a); return round((N-n)*PX), round((w-W)*PX), a
        except Exception as ex: err = ex; time.sleep(1.5*(k+1))
    raise RuntimeError(f"tile {t}: {err}")
if __name__ == "__main__":
    os.makedirs(CACHE, exist_ok=True)
    mos = np.full((nr, nc), np.nan, "float32")
    tiles = [(w, s) for s in np.arange(S, N-1e-9, D) for w in np.arange(W, E-1e-9, D)]
    with ThreadPoolExecutor(4) as ex:
        for r0, c0, a in ex.map(fetch, tiles): mos[r0:r0+a.shape[0], c0:c0+a.shape[1]] = a
    with rasterio.open(OUT, "w", driver="GTiff", height=nr, width=nc, count=1, dtype="float32", crs="EPSG:4326",
                       transform=from_origin(W, N, 1/PX, 1/PX), nodata=np.nan, compress="deflate", predictor=3) as d: d.write(mos, 1)
    print(mos.shape, np.nanmin(mos), np.nanmax(mos), int(np.isnan(mos).sum()), "nodata")
