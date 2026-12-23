"""Fetch a USGS 3DEP DEM for the East Kaibab study area in small tiles and mosaic it.

Source: USGS 3DEP ImageServer (elevation.nationalmap.gov), best-available bare-earth
elevation resampled to 1 arc-second (~30 m). Large single requests are reset by the
server, so the area is fetched as 0.25 x 0.20 degree tiles and merged.
"""
import io, time, urllib.request
import numpy as np
import rasterio
from rasterio.transform import from_origin

import sys
W, S, E, N = (float(x) for x in sys.argv[1:5]) if len(sys.argv) >= 5 else (-112.4, 35.8, -111.4, 36.6)
OUT = sys.argv[5] if len(sys.argv) >= 6 else "data/dem/dem_1as_east_kaibab.tif"
DX, DY = 0.25, 0.20  # usage: python fetch_dem.py W S E N out.tif
PX_PER_DEG = 3600  # 1 arc-second
URL = ("https://elevation.nationalmap.gov/arcgis/rest/services/3DEPElevation/ImageServer/exportImage"
       "?bbox={w},{s},{e},{n}&bboxSR=4326&imageSR=4326&size={nx},{ny}&format=tiff&pixelType=F32"
       "&interpolation=RSP_BilinearInterpolation&f=image")

ncols, nrows = round((E - W) * PX_PER_DEG), round((N - S) * PX_PER_DEG)
mosaic = np.full((nrows, ncols), np.nan, dtype="float32")

def fetch(w, s, e, n, tries=4):
    nx, ny = round((e - w) * PX_PER_DEG), round((n - s) * PX_PER_DEG)
    url = URL.format(w=w, s=s, e=e, n=n, nx=nx, ny=ny)
    for k in range(tries):
        try:
            with urllib.request.urlopen(url, timeout=120) as r:
                data = r.read()
            with rasterio.open(io.BytesIO(data)) as src:
                return src.read(1)
        except Exception as ex:
            print("  retry", k + 1, type(ex).__name__, ex)
            time.sleep(3)
    raise RuntimeError("tile failed")

lons = np.arange(W, E - 1e-9, DX)
lats = np.arange(S, N - 1e-9, DY)
for lat0 in lats:
    for lon0 in lons:
        w, s, e, n = lon0, lat0, lon0 + DX, lat0 + DY
        print(f"tile W{w:.2f} S{s:.2f}", flush=True)
        a = fetch(w, s, e, n)
        r0 = round((N - n) * PX_PER_DEG); c0 = round((w - W) * PX_PER_DEG)
        mosaic[r0:r0 + a.shape[0], c0:c0 + a.shape[1]] = a

transform = from_origin(W, N, 1 / PX_PER_DEG, 1 / PX_PER_DEG)
with rasterio.open(OUT, "w", driver="GTiff", height=nrows, width=ncols,
                   count=1, dtype="float32", crs="EPSG:4326", transform=transform, nodata=np.nan,
                   compress="deflate") as dst:
    dst.write(mosaic, 1)
print("done", mosaic.shape, float(np.nanmin(mosaic)), float(np.nanmax(mosaic)), int(np.isnan(mosaic).sum()), "nodata px")
