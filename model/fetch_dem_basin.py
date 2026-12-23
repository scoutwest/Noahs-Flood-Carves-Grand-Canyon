"""Basin-scale DEM (6 arc-second, about 180 m) from the USGS 3DEP ImageServer, fetched in 0.5 degree tiles.
Domain: lat 34.0-37.6 N, lon -113.5 to -107.5 W (Little Colorado / Bidahochi basin and all its rims)."""
import io, time, urllib.request, numpy as np, rasterio
from rasterio.transform import from_origin
import sys
W, S, E, N = (float(x) for x in sys.argv[1:5]) if len(sys.argv) >= 5 else (-113.5, 34.0, -107.5, 37.6)
OUT = sys.argv[5] if len(sys.argv) >= 6 else "data/dem/dem_6as_basin.tif"
PX = 600; D = 0.5
URL = ("https://elevation.nationalmap.gov/arcgis/rest/services/3DEPElevation/ImageServer/exportImage"
       "?bbox={w},{s},{e},{n}&bboxSR=4326&imageSR=4326&size={nx},{ny}&format=tiff&pixelType=F32"
       "&interpolation=RSP_BilinearInterpolation&f=image")
nc, nr = round((E-W)*PX), round((N-S)*PX); mos = np.full((nr, nc), np.nan, dtype="float32")
def fetch(w, s, e, n):
    n_x, n_y = round((e-w)*PX), round((n-s)*PX)
    for k in range(6):
        try:
            with urllib.request.urlopen(URL.format(w=w, s=s, e=e, n=n, nx=n_x, ny=n_y), timeout=120) as r: data = r.read()
            with rasterio.open(io.BytesIO(data)) as src: return src.read(1)
        except Exception as ex:
            time.sleep(2)
    raise RuntimeError(f"tile {w},{s} failed")
for s in np.arange(S, N-1e-9, D):
    for w in np.arange(W, E-1e-9, D):
        top = min(s+D, N); right = min(w+D, E)
        a = fetch(w, s, right, top); r0 = round((N-top)*PX); c0 = round((w-W)*PX)
        mos[r0:r0+a.shape[0], c0:c0+a.shape[1]] = a
    print("row", round(s, 2), flush=True)
with rasterio.open(OUT, "w", driver="GTiff", height=nr, width=nc, count=1, dtype="float32",
                   crs="EPSG:4326", transform=from_origin(W, N, 1/PX, 1/PX), nodata=np.nan, compress="deflate") as d: d.write(mos, 1)
print("done", mos.shape, float(np.nanmin(mos)), float(np.nanmax(mos)), int(np.isnan(mos).sum()), "nodata px")
